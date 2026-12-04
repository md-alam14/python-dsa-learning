# 05. AI Backend Engineering — 25+ 20-Year Interviewer Q&A & HLD Drills

---

## Part A: Rapid-Fire AI Backend Interview Questions

1. **Why is Time-To-First-Token (TTFT) driven by prompt size while Time-Per-Output-Token (TPOT) is mostly independent of prompt length (until huge contexts)?**
   - Prefill computes attention across all prompt tokens in parallel (compute-bound, scales with input length). Decode generates 1 token/step and is bottlenecked by reading model weights + KV cache from GPU HBM memory bandwidth.
2. **Your RAG chatbot gives wrong answers even when the right document exists in the database. How do you debug whether it's a Retrieval failure or a Generation failure?**
   - Inspect the exact retrieved chunks first! If the gold chunk isn't in top-K -> Retrieval problem (fix chunk size, add BM25 hybrid search, add metadata filters, tune reranker). If the gold chunk IS in top-K but the LLM ignored/twisted it -> Generation problem (Lost in the Middle, weak grounding prompt, conflicting chunks, or temperature > 0).
3. **Explain Bi-Encoder vs. Cross-Encoder and why we don't run Cross-Encoders over 1,000,000 documents.**
   - Bi-encoder embeds query and doc separately -> precomputable vectors, `O(log N)` ANN search. Cross-encoder concatenates `[query, doc]` for full token-to-token attention -> far higher accuracy, but requires `N` neural forward passes per query (`O(N)`), so it only reranks the top 50 candidates.
4. **Why does naive fixed-character chunking break tables, code, and Q&A bots?**
   - It splits headers from rows, function signatures from bodies, and questions from answers. Fix with Markdown/AST-aware chunking, overlap, or Parent-Child retrieval.
5. **What is Reciprocal Rank Fusion (RRF) and why is it preferred over averaging BM25 and Cosine scores?**
   - BM25 scores are unbounded (`0..30+`) while cosine similarity is `[-1, 1]`. Normalizing them is fragile across queries. RRF depends only on **rank position** `1 / (60 + rank)`, making fusion scale-invariant and hyperparameter-light.
6. **How do you enforce document-level permissions (like SpiceDB in MyFloppy) inside a RAG pipeline?**
   - Never rely on the LLM to filter unauthorized docs! Filter at **retrieval time** (`tenant_id` / `allowed_groups` metadata filter in vector DB) AND run a fast batch `LookupResources` / `CheckPermission` check against SpiceDB on candidate `doc_id`s before injecting chunks into the prompt.
7. **A user asks *"What did we decide yesterday?"* in a RAG app. Why does vector similarity struggle, and how do you fix it?**
   - Semantic search ignores relative time! Parse temporal intent (`yesterday` -> `created_at >= 2026-12-03`) via query rewriting / tool calling and apply a hard metadata range filter + recency decay boost.
8. **How do you handle a streaming SSE response in Python/Node when the user clicks "Stop Generating" mid-stream?**
   - Detect client socket abort (`request.is_disconnected()` in FastAPI / `req.on('close')` in Node), cancel the upstream LLM `httpx`/SDK stream immediately to stop token billing, and persist partial response status cleanly.
9. **Why is Semantic Caching dangerous in personalized or authenticated apps?**
   - If User A asks *"What is my latest booking?"* and semantic cache returns that answer to User B (same embedding!), you have a **critical data leak**! Always scope cache keys by `(tenant_id, user_id_or_role_hash)` and NEVER semantically cache user-private/tool-dependent queries.
10. **What is PagedAttention in vLLM and why did it revolutionize LLM serving?**
    - Traditional serving pre-allocates contiguous GPU memory for `max_seq_len` per request, wasting 60–80% VRAM to internal fragmentation. PagedAttention splits KV cache into fixed-size virtual pages mapped via a block table (just like OS virtual memory!), enabling near-zero waste and copy-on-write prefix sharing!
11. **How do you prevent an autonomous AI agent from entering an infinite expensive loop or deleting production data?**
    - Hard `max_steps` cap, token/cost budget per trace, loop detection on repeated `(tool, args)`, Pydantic schema validation, RBAC scoped to the calling user, and mandatory Human-in-the-Loop approval before destructive writes.
12. **How do you protect against Indirect Prompt Injection?**
    - Isolate untrusted RAG/web text in tagged blocks, instruct system prompt to treat context purely as data, avoid giving the LLM raw SQL/shell/arbitrary HTTP fetch tools, and validate tool arguments strictly on the server.
13. **When should you fine-tune vs. use RAG?**
    - RAG for **facts/freshness/citations**; Fine-tuning (SFT/LoRA) for **style, domain jargon, latency reduction (distilling a 70B model down to 8B), or consistent tool-use behavior**.
14. **How do you evaluate an AI feature before deploying a prompt change to production?**
    - Run an automated CI eval suite against a versioned Golden Dataset (100+ real cases + adversarial cases) measuring retrieval recall, JSON schema pass rate, faithfulness, and latency/token cost regression.
15. **How do you design idempotency and retries for async AI jobs (like summarizing 10k uploaded PDFs)?**
    - Put jobs onto Kafka/SQS with `(doc_id, content_hash, pipeline_version)` idempotency key; store state machine (`QUEUED -> CHUNKING -> EMBEDDING -> READY | FAILED`) in Postgres; use exponential backoff + jitter on `429` rate limits and route poison pills to a DLQ.

---

## Part B: Two Full AI Backend System Design Prompts (HLD)

### HLD 1: Design a Multi-Tenant Enterprise RAG Platform (10M Docs, 5k QPS Peak)
- **Ingestion Pipeline**: Client uploads to S3 via Pre-signed URL -> S3 Event -> Kafka -> Async Worker Pool (PyMuPDF/OCR -> Semantic Chunker -> Batch Embedding API -> Upsert Vector DB + BM25 index + Postgres metadata + SpiceDB permissions).
- **Query Pipeline**: API Gateway -> Auth + SpiceDB accessible `doc_ids` / tenant namespace -> Query Rewriter (optional) -> Parallel Hybrid Search (Dense + BM25) -> RRF Fusion -> Cross-Encoder Reranker (top 50 -> top 6) -> Prompt Builder (budget-trimmed + XML isolation) -> LLM Gateway (Semantic Cache -> Model Router -> Primary/Fallback SSE Stream) -> Async Telemetry/Eval Logger.

### HLD 2: Design a Resilient LLM Gateway Service (Internal Platform for 50 Microservices)
- **Requirements**: Unified OpenAI-compatible API, per-team **RPM + TPM** rate limiting, automatic multi-provider failover, cost attribution, PII scrubbing, semantic caching, observability.
- **Core Components**:
  - **Proxy (FastAPI/Go)** with streaming pass-through.
  - **Redis Lua Dual Token Bucket** (`RPM` + estimated `TPM` reserve -> post-stream reconcile).
  - **Circuit Breaker** per `(provider, region, model)` tracking p99 TTFT and `429`/`5xx` error rates.
  - **PII Redactor** middleware + **Async Kafka Telemetry** -> ClickHouse/Postgres for per-team cost dashboards and eval sampling.
