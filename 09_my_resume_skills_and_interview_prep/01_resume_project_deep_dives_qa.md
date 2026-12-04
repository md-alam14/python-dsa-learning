# 01. Resume Project Deep-Dives — 20-Year Interviewer Grilling & Answers

> **Interviewer Persona:** I have 20 years of architecture and hiring experience at FAANG/Tier-1 companies. Every bullet on your resume is an invitation for me to dig until I see whether you truly built and understood it, or just wrote boilerplate. Here are the exact questions I will ask you — and how you should answer them cleanly.

---

## Project 1: Sarvdevsthanam — Temple Management Platform (`Madgical Techdom`)

### Q1. "You wrote you improved API response times by 30% via optimized PostgreSQL indexing and schema design. Walk me through ONE concrete slow query — how did you find it, diagnose it, and prove the 30% gain?"
**Model Answer:**
- **Detection**: Measured p95 latency on key booking/temple-listing endpoints via API logging / APM / `pg_stat_statements`.
- **Diagnosis**: Ran `EXPLAIN (ANALYZE, BUFFERS)` on the generated Prisma SQL queries and spotted two common bottlenecks:
  1. **Sequential Scans (`Seq Scan`)** on filtered columns like `(temple_id, booking_date, status)` and foreign keys (note: PostgreSQL does **not** automatically index foreign key columns!).
  2. **N+1 Queries / Over-fetching** when loading bookings with priest/devotee relations.
- **Fix**: Added composite B-Tree indexes matching filter + sort order (`(temple_id, status, booking_date)`), replaced multi-roundtrip relation fetches with selective `include`/`select` projection, and added cursor/offset pagination.
- **Verification**: Re-ran `EXPLAIN ANALYZE` confirming `Index Scan` replaced `Seq Scan`, and verified ~30% drop in p95 endpoint response time under load/staging benchmarks.

### Q2. "How did you make Razorpay payments reliable and cut transaction errors by 15%? What happens if the user's internet drops right after paying?"
**Model Answer:**
- **Root causes of payment errors**: Client-side tampering, race conditions between frontend callback and Razorpay server webhook, and duplicate retries creating double orders/donations.
- **Architecture implemented**:
  1. **Server-side Order Creation**: Backend calls Razorpay Orders API with exact amount/currency in paise (`amount * 100`) and stores a local `PENDING` payment record with an idempotency reference.
  2. **Signature Verification**: Verify `HMAC-SHA256(razorpay_order_id + "|" + razorpay_payment_id, secret)` on the server using constant-time comparison (`crypto.timingSafeEqual`) before marking `PAID`.
  3. **Webhook Reconciliation (Handles Dropped Client Network!)**: Even if the user closes the mobile app immediately after UPI/card approval, Razorpay sends `payment.captured` / `order.paid` webhook with `X-Razorpay-Signature`. Our webhook endpoint verifies the signature, checks if the transaction is already finalized (**idempotent state machine**: `PENDING -> PAID | FAILED`), and updates booking/donation status safely inside a DB transaction.
- **20-Yr Follow-up ("What if webhook arrives BEFORE client verify endpoint, concurrently?")**: Wrap the status transition in a DB transaction using row-level lock (`SELECT ... FOR UPDATE`) or conditional update `UPDATE payments SET status = 'PAID' WHERE id = $1 AND status = 'PENDING'` so only one request transitions the state and triggers confirmation notifications.

### Q3. "Explain your WebRTC live pooja integration with Ant Media Server. Why did you need Ant Media instead of peer-to-peer WebRTC?"
**Model Answer:**
- **Why not pure P2P WebRTC?** Pure P2P mesh requires the priest's mobile phone to upload $N$ separate video streams to $N$ devotees — bandwidth collapses beyond 3–4 viewers.
- **Role of Ant Media Server (SFU / Media Server)**: Priest publishes **1** upstream WebRTC stream (`publish` token) to Ant Media; Ant Media fans it out to hundreds of devotees via WebRTC (ultra-low sub-second latency) or HLS fallback for poor networks.
- **Backend responsibilities**: Token generation / stream room authorization in NestJS, stream lifecycle webhooks (`liveStreamStarted` / `liveStreamEnded`) to update active ritual state in PostgreSQL, and STUN/TURN server config for users behind symmetric NATs/firewalls.

### Q4. "Why did you use PostgreSQL for bookings/donations and DynamoDB for the AI spiritual chatbots?"
**Model Answer:**
- **PostgreSQL** for Sarvdevsthanam core: Highly relational entities (Temples, Priests, Slots, Bookings, Donations, Ledger) needing **ACID transactions**, foreign key integrity, and complex filtering/reporting.
- **DynamoDB** for Chatbots (SwiftChat): High-volume, append-heavy conversation logs keyed by `(user_id, timestamp)` where access patterns are simple key-value / recent-history range queries, needing single-digit millisecond latency and automatic scaling without schema rigidity.

---

## Project 2: MyFloppy — Decentralized Storage Platform

### Q5. "How did MyFloppy combine STORJ, PostgreSQL, MongoDB, and SpiceDB? Why have 3 data systems?!"
**Model Answer (Be honest & crisp about trade-offs!):**
- **STORJ (Blob/Object Storage)**: Encrypted, decentralized object chunks/files (storing binary files in DBs bloats backups and kills RAM). Backend issues signed/scoped upload/download flows and stores object keys/CIDs.
- **PostgreSQL**: Structured relational metadata (users, workspaces, billing/quotas, folder hierarchy / audit logs).
- **MongoDB**: Flexible unstructured file metadata/tags/custom attributes or activity feeds. *(20-Yr Interviewer Note: If asked "Would you consolidate MongoDB + PostgreSQL today?", say YES — PostgreSQL `JSONB` with GIN indexes could handle flexible metadata today to reduce operational complexity! Senior engineers earn huge points for acknowledging simplification trade-offs.)*
- **SpiceDB (Authorization)**: Google Zanzibar-style **ReBAC (Relationship-Based Access Control)** graph!

### Q6. "Why SpiceDB instead of a simple `role` column (`viewer/editor/commenter`) in SQL?"
**Model Answer:**
- In a file system (Google Drive / MyFloppy), permissions are **hierarchical and inherited**: if User A is `editor` on Folder `X`, and Folder `X` contains Folder `Y` which contains File `Z`, User A automatically inherits `editor` on `Z` — plus group memberships and direct file shares!
- Checking nested folder inheritance in SQL requires expensive recursive CTEs on every API call.
- **SpiceDB** models relationships as tuples (`folder:X#parent@folder:Y`, `document:Z#viewer@user:A`) and evaluates graph reachability (`CheckPermission`) in milliseconds with Zookie consistency tokens to prevent the **"new enemy" stale-permission bug**.

### Q7. "How did you boost MyFloppy API throughput by 40%?"
**Model Answer:**
- Combined three layers:
  1. **Caching hot metadata / SpiceDB permission checks** (Redis / in-memory TTL cache for frequently accessed folder metadata).
  2. **DB query tuning**: Eliminated redundant sequential queries, added targeted indexes, and used connection pooling.
  3. **Non-blocking I/O & Streaming**: Avoided buffering large STORJ file streams in Node.js memory (streamed directly / pre-signed URLs) + automated Docker CI/CD builds with lean production images.

---

## Project 3: BGBot — Multilingual Generative AI RAG Chatbot (`Python / FastAPI / LlamaIndex / Weaviate / PyTorch`)

### Q8. "Walk me through your BGBot architecture end-to-end. Why did you have BOTH LlamaIndex + Azure OpenAI AND custom PyTorch `multilingual-e5-large` + Weaviate?"
**Model Answer:**
- **API & Observability Layer**: Built with **FastAPI + Uvicorn + Pydantic** (`SearchDataPayload`) and instrumented with **New Relic APM** (`ASGIApplicationWrapper`, `@function_trace()`) to trace endpoint latency.
- **Two-Stage Cost & Latency Optimization (Weaviate Semantic Cache)**:
  - Before invoking Azure OpenAI, `searchData()` embeds the incoming question using **PyTorch + HuggingFace `intfloat/multilingual-e5-large`** (custom masked `average_pool` + `F.normalize` L2 normalization) and queries a language-scoped Weaviate cache class (`{bot_name}_cache_{language}`) via `with_near_vector` at a `0.9` cosine similarity cutoff (`1 - distance >= 0.9`).
  - Cache hits return instantly without LLM token cost!
- **Conversational Condensation + Grounded RAG**:
  - On cache miss, chat history is condensed into a standalone English question, then **LlamaIndex** (`VectorStoreIndex` backed by `WeaviateVectorStore`, `AzureOpenAI`, `AzureOpenAIEmbedding`, `tree_summarize`) retrieves grounded Bhagavad Gita context and synthesizes an answer strictly scoped to Gita teachings in the requested language (including Hindi Devanagari).
  - On valid cache miss answers, `updateDataToWeaviate()` writes back to the semantic cache.

### Q9. "Act as a 20-Yr Reviewer: If you upgraded BGBot for 100x scale tomorrow, what 3 production fixes would you make first?"
*(Interviewers LOVE honest self-critique of your own real code!)*
1. **Replace bare `except:` and blocking sync calls inside `async def`**: Currently `searchData()` / `get_chat_response()` run synchronously inside `async def search_data` — offload blocking calls via `asyncio.to_thread()` or native async clients so Uvicorn never stalls under load, and log structured errors instead of returning `None`.
2. **Add Hybrid Search (BM25 + Dense Vector + Reranker)**: Pure `near_vector` misses exact Sanskrit verse numbers/names (`Chapter 2 Verse 47`); combining Weaviate `bm25` + dense (`hybrid`) or `pgvector` + RRF improves exact citation recall.
3. **Add Automated RAG Triad Evals & Streaming**: Stream responses via SSE (`StreamingResponse`) to cut perceived TTFT, and evaluate retrieval precision & groundedness before prompt updates.

---

## Project 4: MilestoneOS & Cal.com Open-Source

### Q10. "Tell me about contributing to Cal.com open-source and working at MilestoneOS."
**Model Answer:**
- **Cal.com** (massive Next.js + tRPC + Prisma + TypeScript monorepo): Emphasize navigating a large production codebase, understanding existing schemas/conventions, writing clean TypeScript types, testing locally, and addressing PR review feedback.
- **MilestoneOS**: Emphasize your growth from full-stack trainee to shipping production React + NestJS features, debugging Webpack build/bundle issues, and delivering predictably in Agile sprints.
