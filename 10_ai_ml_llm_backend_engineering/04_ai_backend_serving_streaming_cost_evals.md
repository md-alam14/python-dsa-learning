# 04. AI Backend Serving, Streaming, Cost Control & Evals

This separates engineers who built a weekend ChatGPT wrapper from **5-YoE Senior AI Backend Engineers** who run AI in production at scale.

---

## 1. Streaming Architecture (`FastAPI` + SSE vs. WebSockets)

- **Why SSE (`text/event-stream`) is the default for LLM chat**:
  - Built on standard HTTP, auto-reconnects, works cleanly through ALBs/CDNs, and fits unidirectional server-to-client token streaming (`data: {"token": "Hello"}\n\n`).
  - Use **WebSockets** only when you need **bidirectional real-time audio/interruptions** (voice agents, live collaborative canvas).
- **Async Concurrency Trap in Python AI Backends**:
  - Never call synchronous `requests.post()` or blocking OpenAI sync SDK inside an `async def` FastAPI route — it freezes the entire uvicorn event loop!
  - Always use `AsyncOpenAI` / `httpx.AsyncClient`, bound outbound calls with `asyncio.Semaphore` + explicit timeouts, and close upstream streams properly if the client disconnects (`await request.is_disconnected()`).

---

## 2. Dual-Layer Rate Limiting (RPM + TPM)
Standard API rate limiting counts **requests/sec**. LLM gateways hit **two** independent provider quotas:
1. **RPM (Requests Per Minute)** — fixed per-call cost.
2. **TPM (Tokens Per Minute)** — proportional to `input_tokens + max_tokens`!
- **Implementation**: Use a **Redis Lua Token Bucket** that deducts `estimated_tokens` before calling the LLM, then reconciles (`refund` unused `max_tokens - actual_completion_tokens`) after the response finishes!

---

## 3. Latency & Cost Optimization Playbook

| Technique | How It Works | Savings |
| :--- | :--- | :--- |
| **Exact + Semantic Caching** | Hash `(model, system, messages)` in Redis for exact hits; embed user query and check cosine similarity `>= 0.95` in Redis/Qdrant for semantic hits (with strict `tenant_id` scoping!) | 30–70% cost & <50ms latency on FAQs |
| **Model Routing / Cascading** | Route simple classification/FAQ queries to cheap fast model (`Flash` / `mini`); escalate complex reasoning or low-confidence cases to frontier model | 5x–15x cost drop |
| **Prompt Caching** | Place static instructions + tool schemas + few-shot examples FIRST, dynamic user query LAST so prefix KV cache hits | 50–80% input cost & lower TTFT |
| **Provider Fallback & Circuit Breaker** | Primary provider returns `429`/`5xx` or exceeds timeout -> Circuit Breaker trips -> fallback to secondary region/provider (`Bedrock` <-> `Vertex` <-> `OpenAI`) | High availability |
| **Self-Hosted Serving (`vLLM`)** | Uses **Continuous Batching** (slots new requests in as soon as one finishes instead of waiting for whole batch) + **PagedAttention** (splits KV cache into non-contiguous memory pages like OS virtual memory, eliminating fragmentation!) | 2x–4x GPU throughput |

---

## 4. LLM Observability & Automated Evals (CI/CD for Prompts!)

You cannot ship prompt/chunking changes on "vibes". Build an **Eval Pipeline**:
1. **Tracing Spans**: Log `trace_id`, `user_id`, `prompt_version`, `retrieved_doc_ids`, `ttft_ms`, `total_ms`, `input_tokens`, `output_tokens`, `cost_usd`, and user thumbs-up/down.
2. **RAG Triad Metrics** (automated via **LLM-as-a-Judge** or deterministic checks):
   - **Context Precision / Recall**: Did retrieval fetch the right chunks? (Debug retrieval separately from generation!)
   - **Faithfulness (Groundedness)**: Does every claim in the answer trace back to the retrieved context? (Catches hallucinations!)
   - **Answer Relevance**: Did the response actually answer the user's question?
3. **LLM-as-a-Judge Pitfalls**:
   - **Position bias** (prefers option A over B) -> swap order and average!
   - **Verbosity bias** (prefers longer answers) -> instruct rubric strictly on accuracy/conciseness!
   - **Golden Dataset**: Maintain 50–200 real production edge cases and run evals in CI before merging prompt/model changes.
