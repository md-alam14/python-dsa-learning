"""Runnable AI/ML/LLM Backend Patterns (with line-by-line beginner explanations)."""  # _purpose: Pure-Python implementations of RAG math, RRF, Chunking, Dual RPM/TPM Rate Limiting, Semantic Cache, and Guarded Agent Loop.

from collections import defaultdict  # _purpose: Accumulate RRF fusion scores per document ID cleanly.
import heapq  # _purpose: Maintain top-k highest-similarity vectors in O(N log k) instead of sorting all N.
import math  # _purpose: Square root for vector L2 norms.
import threading  # _purpose: Thread-safe locking for the dual RPM/TPM LLM gateway limiter.
import time  # _purpose: Default monotonic clock for token-bucket refills.
from typing import Callable  # _purpose: Type hints for injectable clocks, tools, and mock LLM functions.
import unittest  # _purpose: Built-in unit testing framework.


def cosine_similarity(vec_a: list[float], vec_b: list[float]) -> float:  # _purpose: Compute cosine similarity `[-1, 1]` between two embedding vectors.
    if len(vec_a) != len(vec_b):  # _purpose: Embedding dimensions must match exactly.
        raise ValueError("Vector dimensions must match")  # _purpose: Fail fast on mismatched embedding models.
    dot = sum(a * b for a, b in zip(vec_a, vec_b))  # _purpose: Dot product `sum(a_i * b_i)`.
    norm_a = math.sqrt(sum(a * a for a in vec_a))  # _purpose: L2 magnitude of `vec_a`.
    norm_b = math.sqrt(sum(b * b for b in vec_b))  # _purpose: L2 magnitude of `vec_b`.
    if norm_a == 0.0 or norm_b == 0.0:  # _purpose: Guard against division by zero on all-zero vectors.
        return 0.0  # _purpose: Zero vector has 0 similarity with everything.
    return dot / (norm_a * norm_b)  # _purpose: Normalize dot product by product of magnitudes.


def top_k_vector_search(  # _purpose: Exact top-k retrieval filtered by `tenant_id` BEFORE ranking (no post-filtering leak!).
    query_vec: list[float],  # _purpose: Embedded user query vector.
    records: list[tuple[str, str, list[float]]],  # _purpose: Stored chunks as `(doc_id, tenant_id, embedding)`.
    tenant_id: str,  # _purpose: Authenticated caller's tenant for strict multi-tenant isolation.
    k: int,  # _purpose: Number of chunks to retrieve.
) -> list[tuple[float, str]]:  # _purpose: Return `[(score, doc_id), ...]` sorted highest score first.
    if k <= 0:  # _purpose: Guard zero or negative `k`.
        return []  # _purpose: Return empty results.
    min_heap: list[tuple[float, str]] = []  # _purpose: Keep only top `k` `(score, doc_id)` pairs in memory.
    for doc_id, rec_tenant, vec in records:  # _purpose: Scan candidate chunks.
        if rec_tenant != tenant_id:  # _purpose: Enforce tenant isolation BEFORE scoring/ranking!
            continue  # _purpose: Skip other tenants' private documents.
        score = cosine_similarity(query_vec, vec)  # _purpose: Compute semantic similarity.
        if len(min_heap) < k:  # _purpose: Fill heap up to size `k`.
            heapq.heappush(min_heap, (score, doc_id))  # _purpose: Push candidate.
        elif score > min_heap[0][0]:  # _purpose: Beats the weakest item inside our top-`k` heap -> replace it!
            heapq.heapreplace(min_heap, (score, doc_id))  # _purpose: Pop smallest and push new candidate in one O(log k) op.
    return sorted(min_heap, key=lambda item: item[0], reverse=True)  # _purpose: Return top `k` sorted descending by score.


def reciprocal_rank_fusion(ranked_lists: list[list[str]], rrf_k: int = 60) -> list[tuple[str, float]]:  # _purpose: Fuse Dense Vector + BM25 ranked doc IDs without score normalization.
    scores: dict[str, float] = defaultdict(float)  # _purpose: Map `doc_id -> cumulative RRF score`.
    for docs in ranked_lists:  # _purpose: Iterate over each retriever's ranked list (e.g. `[dense_ids, bm25_ids]`).
        for rank, doc_id in enumerate(docs, start=1):  # _purpose: 1-based rank position (`1` is best).
            scores[doc_id] += 1.0 / (rrf_k + rank)  # _purpose: Add `1 / (60 + rank)` so top ranks contribute more cleanly.
    return sorted(scores.items(), key=lambda item: item[1], reverse=True)  # _purpose: Sort fused documents highest RRF score first.


def chunk_text_with_overlap(text: str, max_words: int, overlap_words: int) -> list[str]:  # _purpose: Sliding-window word chunker preserving context across boundaries.
    if max_words <= 0 or overlap_words < 0 or overlap_words >= max_words:  # _purpose: Prevent infinite loops (`step <= 0`) on invalid chunk configs.
        raise ValueError("Require 0 <= overlap_words < max_words")  # _purpose: Fail fast on invalid parameters.
    words = text.split()  # _purpose: Split whitespace into tokens.
    if not words:  # _purpose: Empty text yields zero chunks.
        return []  # _purpose: Return `[]`.
    chunks: list[str] = []  # _purpose: Collected text chunks.
    step = max_words - overlap_words  # _purpose: How many new words we advance per chunk.
    for start in range(0, len(words), step):  # _purpose: Slide window forward by `step`.
        end = min(start + max_words, len(words))  # _purpose: Slice up to `max_words` or end of text.
        chunks.append(" ".join(words[start:end]))  # _purpose: Rejoin chunk words cleanly.
        if end == len(words):  # _purpose: Stop once we reached the final word (avoids tiny trailing duplicate chunk!).
            break  # _purpose: Finished chunking.
    return chunks  # _purpose: Return overlapping chunks.


class DualTokenBucketLimiter:  # _purpose: LLM Gateway limiter enforcing BOTH Requests/Min (RPM) and Tokens/Min (TPM) with reconciliation.
    """Tracks per-tenant RPM and TPM budgets with post-call token reconciliation."""  # _purpose: Explain pre-reserve + refund pattern for streaming/completion APIs.

    def __init__(  # _purpose: Configure RPM cap, TPM cap, and injectable clock.
        self,  # _purpose: Instance reference.
        rpm_capacity: float,  # _purpose: Max burst requests per minute.
        tpm_capacity: float,  # _purpose: Max burst tokens per minute.
        clock: Callable[[], float] = time.monotonic,  # _purpose: Injectable monotonic clock for deterministic tests.
    ) -> None:  # _purpose: Constructor returns `None`.
        self.rpm_cap = float(rpm_capacity)  # _purpose: Max request tokens.
        self.tpm_cap = float(tpm_capacity)  # _purpose: Max LLM tokens.
        self.rpm_rate = self.rpm_cap / 60.0  # _purpose: Request refill rate per second.
        self.tpm_rate = self.tpm_cap / 60.0  # _purpose: Token refill rate per second.
        self._clock = clock  # _purpose: Clock helper.
        self._state: dict[str, tuple[float, float, float]] = {}  # _purpose: `tenant -> (rpm_avail, tpm_avail, last_ts)`.
        self._lock = threading.Lock()  # _purpose: Protect state across async/threaded workers.

    def _refill(self, tenant: str, now: float) -> tuple[float, float]:  # _purpose: Compute refilled `(rpm, tpm)` balances at timestamp `now`.
        rpm, tpm, last = self._state.get(tenant, (self.rpm_cap, self.tpm_cap, now))  # _purpose: New tenants start with full buckets.
        elapsed = max(0.0, now - last)  # _purpose: Seconds elapsed since last update.
        rpm = min(self.rpm_cap, rpm + elapsed * self.rpm_rate)  # _purpose: Refill request quota up to cap.
        tpm = min(self.tpm_cap, tpm + elapsed * self.tpm_rate)  # _purpose: Refill token quota up to cap.
        return rpm, tpm  # _purpose: Return updated balances.

    def acquire(self, tenant: str, estimated_tokens: int) -> bool:  # _purpose: Atomically reserve 1 request AND `estimated_tokens` before calling LLM.
        now = self._clock()  # _purpose: Read current time.
        with self._lock:  # _purpose: Atomic check-and-deduct across both RPM and TPM!
            rpm, tpm = self._refill(tenant, now)  # _purpose: Calculate refilled quotas.
            if rpm >= 1.0 and tpm >= estimated_tokens:  # _purpose: Both limits must have enough room.
                self._state[tenant] = (rpm - 1.0, tpm - estimated_tokens, now)  # _purpose: Deduct 1 request + estimated tokens.
                return True  # _purpose: Request allowed.
            self._state[tenant] = (rpm, tpm, now)  # _purpose: Save refilled timestamp even when rejected.
            return False  # _purpose: Rate limited (`429 Too Many Requests`).

    def reconcile(self, tenant: str, estimated_tokens: int, actual_tokens: int) -> None:  # _purpose: Refund unused reserved tokens once actual LLM usage returns.
        diff = estimated_tokens - actual_tokens  # _purpose: Positive if we over-estimated; negative if response used slightly more.
        if diff == 0:  # _purpose: Exact estimate needs no adjustment.
            return  # _purpose: Nothing to adjust.
        now = self._clock()  # _purpose: Read current time.
        with self._lock:  # _purpose: Safely adjust TPM balance.
            rpm, tpm = self._refill(tenant, now)  # _purpose: Refill up to `now` first.
            tpm = min(self.tpm_cap, max(0.0, tpm + diff))  # _purpose: Clamp adjusted TPM inside `[0, tpm_cap]`.
            self._state[tenant] = (rpm, tpm, now)  # _purpose: Persist reconciled balance.


class SemanticPromptCache:  # _purpose: Tenant-scoped semantic cache returning cached LLM response if query cosine similarity >= threshold.
    def __init__(self, threshold: float = 0.95) -> None:  # _purpose: High threshold (`0.95+`) avoids false-positive wrong answers!
        self.threshold = threshold  # _purpose: Minimum cosine similarity to count as a cache hit.
        self._entries: dict[str, list[tuple[list[float], str]]] = defaultdict(list)  # _purpose: `tenant_id -> [(query_vec, cached_answer)]` prevents cross-tenant leaks!

    def lookup(self, tenant_id: str, query_vec: list[float]) -> str | None:  # _purpose: Find best matching cached response above `threshold` for `tenant_id`.
        best_score = -1.0  # _purpose: Track closest cached query.
        best_answer: str | None = None  # _purpose: Cached answer for closest match.
        for vec, answer in self._entries.get(tenant_id, ()):  # _purpose: Search ONLY within this tenant's cache namespace!
            score = cosine_similarity(query_vec, vec)  # _purpose: Measure semantic closeness.
            if score >= self.threshold and score > best_score:  # _purpose: Qualifies as hit and beats previous candidate.
                best_score = score  # _purpose: Save best score.
                best_answer = answer  # _purpose: Save cached answer.
        return best_answer  # _purpose: Return cached response or `None` on miss.

    def store(self, tenant_id: str, query_vec: list[float], answer: str) -> None:  # _purpose: Store `(query_vec, answer)` under `tenant_id`.
        self._entries[tenant_id].append((query_vec, answer))  # _purpose: Append entry to tenant bucket.


def run_react_agent(  # _purpose: Production-safe ReAct tool loop enforcing `max_steps` and duplicate-call loop breaking.
    prompt: str,  # _purpose: Initial user request.
    llm_step: Callable[[list[dict[str, str]]], dict[str, str]],  # _purpose: Mockable LLM function returning `{"type": "tool", "name": ..., "arg": ...}` or `{"type": "final", "text": ...}`.
    tools: dict[str, Callable[[str], str]],  # _purpose: Allowlisted server-side tool functions.
    max_steps: int = 5,  # _purpose: Hard safety cap preventing runaway LLM token loops!
) -> str:  # _purpose: Return final answer string or raise RuntimeError on unsafe loop/unknown tool.
    history: list[dict[str, str]] = [{"role": "user", "content": prompt}]  # _purpose: Conversation state passed to `llm_step`.
    seen_calls: set[tuple[str, str]] = set()  # _purpose: Detect identical repeated tool calls (`(name, arg)`).
    for _ in range(max_steps):  # _purpose: Cap agent reasoning steps.
        action = llm_step(history)  # _purpose: Ask LLM for next action.
        if action["type"] == "final":  # _purpose: Model finished and emitted final answer.
            return action["text"]  # _purpose: Return final response.
        if action["type"] == "tool":  # _purpose: Model requested a tool execution.
            name, arg = action["name"], action["arg"]  # _purpose: Extract tool name and argument.
            if name not in tools:  # _purpose: Security guardrail: reject hallucinated or unapproved tool names!
                raise ValueError(f"Blocked unknown tool: {name}")  # _purpose: Fail fast rather than executing arbitrary names.
            if (name, arg) in seen_calls:  # _purpose: Loop-breaker: model is stuck repeating the exact same call.
                raise RuntimeError("Agent loop detected: repeated tool call")  # _purpose: Abort runaway loop cleanly.
            seen_calls.add((name, arg))  # _purpose: Record executed `(name, arg)`.
            observation = tools[name](arg)  # _purpose: Execute validated tool on backend.
            history.append({"role": "tool", "content": f"{name}({arg}) -> {observation}"})  # _purpose: Feed observation back into context.
    raise RuntimeError("Agent exceeded max_steps budget")  # _purpose: Guard against exceeding step/cost limit.


class FakeClock:  # _purpose: Deterministic clock for testing RPM/TPM refill math.
    def __init__(self, start: float = 0.0) -> None:  # _purpose: Start simulated time at `0.0`.
        self.now = start  # _purpose: Current simulated seconds.

    def __call__(self) -> float:  # _purpose: Callable returning `self.now`.
        return self.now  # _purpose: Return current time.

    def advance(self, sec: float) -> None:  # _purpose: Fast-forward simulated time by `sec` seconds.
        self.now += sec  # _purpose: Update clock.


class TestAIBackendPatterns(unittest.TestCase):  # _purpose: Unit tests verifying all AI Backend Engineering components.
    def test_vector_search_and_tenant_isolation(self):  # _purpose: Ensure tenant B's closer vector never leaks into tenant A's results.
        records = [  # _purpose: `(doc_id, tenant_id, vector)` corpus.
            ("doc_secret_b", "tenant_b", [1.0, 0.0]),  # _purpose: Exact match for query `[1, 0]`, but owned by `tenant_b`!
            ("doc_a1", "tenant_a", [0.8, 0.6]),  # _purpose: Valid `tenant_a` doc (cos = 0.8).
            ("doc_a2", "tenant_a", [0.0, 1.0]),  # _purpose: Valid `tenant_a` orthogonal doc (cos = 0.0).
        ]  # _purpose: End records.
        hits = top_k_vector_search([1.0, 0.0], records, tenant_id="tenant_a", k=2)  # _purpose: Query as `tenant_a`.
        self.assertEqual([doc_id for _, doc_id in hits], ["doc_a1", "doc_a2"])  # _purpose: `doc_secret_b` is strictly excluded!

    def test_rrf_and_chunking(self):  # _purpose: Verify RRF boosts documents ranked high in BOTH dense and BM25 lists.
        fused = reciprocal_rank_fusion([["d1", "d2", "d3"], ["d2", "d4", "d1"]])  # _purpose: `d1` (ranks 1 & 3) and `d2` (ranks 2 & 1) appear in both.
        self.assertEqual(fused[0][0], "d2")  # _purpose: `d2` (`1/62 + 1/61`) edges out `d1` (`1/61 + 1/63`).
        chunks = chunk_text_with_overlap("one two three four five six", max_words=4, overlap_words=2)  # _purpose: Slide window with 2-word overlap.
        self.assertEqual(chunks, ["one two three four", "three four five six"])  # _purpose: Overlapping chunks preserve `"three four"`.

    def test_dual_rpm_tpm_limiter(self):  # _purpose: Test RPM cap, TPM cap, reconciliation refund, and time refill.
        clk = FakeClock()  # _purpose: Deterministic clock.
        lim = DualTokenBucketLimiter(rpm_capacity=2, tpm_capacity=100, clock=clk)  # _purpose: Allow 2 req/min and 100 tok/min.
        self.assertTrue(lim.acquire("t1", estimated_tokens=80))  # _purpose: Reserves 1 req + 80 tok (20 tok left).
        self.assertFalse(lim.acquire("t1", estimated_tokens=50))  # _purpose: Rejected by TPM (only 20 left < 50).
        lim.reconcile("t1", estimated_tokens=80, actual_tokens=30)  # _purpose: Refund 50 unused tokens -> 70 tok available!
        self.assertTrue(lim.acquire("t1", estimated_tokens=50))  # _purpose: Now succeeds (2nd RPM slot used, 20 tok left).
        self.assertFalse(lim.acquire("t1", estimated_tokens=10))  # _purpose: Rejected by RPM (0 requests left).
        clk.advance(30.0)  # _purpose: Advance 30s -> refills 1 request (`2/60 * 30`) and 50 tokens!
        self.assertTrue(lim.acquire("t1", estimated_tokens=40))  # _purpose: Succeeds after refill.

    def test_semantic_cache_and_react_agent(self):  # _purpose: Verify tenant-scoped semantic cache and guarded ReAct agent loop.
        cache = SemanticPromptCache(threshold=0.95)  # _purpose: Require >= 0.95 cosine similarity.
        cache.store("acme", [1.0, 0.0], "Cached answer")  # _purpose: Store for `"acme"`.
        self.assertEqual(cache.lookup("acme", [0.99, 0.1]), "Cached answer")  # _purpose: `0.99 / sqrt(0.99^2 + 0.01) = 0.9949 >= 0.95` -> hit!
        self.assertIsNone(cache.lookup("other_tenant", [1.0, 0.0]))  # _purpose: Other tenant gets cache miss!

        step = {"n": 0}  # _purpose: Track mock LLM turn counter.

        def mock_llm(_hist):  # _purpose: Simulates 1 tool call followed by final answer.
            step["n"] += 1  # _purpose: Increment step.
            if step["n"] == 1:  # _purpose: Turn 1: call `get_price` tool.
                return {"type": "tool", "name": "get_price", "arg": "puja_1"}  # _purpose: Emit tool request.
            return {"type": "final", "text": "Price is 501"}  # _purpose: Turn 2: emit final answer.

        ans = run_react_agent("Cost?", mock_llm, tools={"get_price": lambda _id: "501"})  # _purpose: Run guarded agent.
        self.assertEqual(ans, "Price is 501")  # _purpose: Confirm final response.

        with self.assertRaises(RuntimeError):  # _purpose: Repeating the same tool call must trigger loop-breaker!
            run_react_agent("Loop?", lambda _h: {"type": "tool", "name": "get_price", "arg": "same"}, tools={"get_price": lambda x: x})  # _purpose: Infinite loop aborted.


if __name__ == "__main__":  # _purpose: Direct script execution guard.
    unittest.main()  # _purpose: Execute all AI Backend unit tests.
