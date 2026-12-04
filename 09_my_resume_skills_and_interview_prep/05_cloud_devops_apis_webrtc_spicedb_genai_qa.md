# 05. AWS, GCP, Docker, CI/CD, WebRTC, SpiceDB, STORJ, Payment/Chat APIs & GenAI — 20-Yr Interviewer Q&A

---

## 1. AWS, GCP, Docker & CI/CD

### Q1. "How do you shrink a Node.js/Python Docker image from 1 GB to ~100 MB and secure it?"
- **Multi-stage builds**: Stage 1 (`builder`) installs devDependencies/compiles TypeScript (`npm run build`); Stage 2 (`runner`) copies ONLY `dist/` and production deps onto `node:20-alpine` or `python:3.12-slim` / `distroless`.
- **Order `Dockerfile` layers** for cache hits: copy `package*.json` / `requirements.txt` and install BEFORE `COPY . .` so source edits don't bust the dependency cache!
- **Security**: Run as non-root `USER node`, never bake `.env`/AWS keys into image layers (pass via AWS Secrets Manager / IAM Role / runtime env), scan with Trivy.

### Q2. "In AWS, explain VPC Public vs Private Subnets, Security Groups vs NACLs, and RDS + S3 best practices."
- Put **ALB (Load Balancer)** in Public Subnets; put **ECS/EC2 API servers** and **RDS PostgreSQL** in **Private Subnets** (no public IP!).
- **Security Groups** = stateful instance/ENI firewall (allow return traffic automatically); **NACLs** = stateless subnet firewall.
- **S3 / STORJ uploads**: Never stream user uploads through your NestJS server if avoidable — generate a short-lived **Pre-signed URL** (`PUT` directly from client to S3/STORJ), validate content-type/size limit, and trigger post-upload metadata processing via S3 Event -> SQS/Lambda!

### Q3. "How do you design a zero-downtime CI/CD pipeline (GitHub Actions) with Prisma DB migrations?"
- **Backward-compatible (Expand-and-Contract) migrations**:
  1. **Expand**: Add nullable new column / new table BEFORE deploying new app code (old running pods don't crash!).
  2. **Deploy**: Blue-Green or Rolling deployment with `/health` readiness probes + automated smoke tests (`Playwright @smoke`, `Jest`).
  3. **Backfill & Contract**: Backfill data, deploy code using new column, then drop old column in a later release.

---

## 2. Specialized APIs from Your CV (WebRTC, SpiceDB, Razorpay, WhatsApp/SwiftChat, Google Apps Script)

### Q4. "Walk me through a WebRTC call handshake (SDP, ICE, STUN, TURN)."
1. Peers exchange **SDP (Session Description Protocol)** Offer & Answer (codecs, media tracks) over a **Signaling server** (WebSockets / Ant Media API).
2. **ICE (Interactive Connectivity Establishment)** gathers candidate IP/port pairs:
   - **Host** (local LAN IP)
   - **STUN** (discovers public IP behind normal NAT)
   - **TURN** (relays encrypted media packets through a cloud server when strict corporate/symmetric NATs block direct P2P — essential in production mobile networks!).

### Q5. "How does SpiceDB (Google Zanzibar) prevent stale permission checks after revoking a user's access?"
- Every write (`WriteRelationships`) returns an opaque consistency token (**ZedToken / Zookie**).
- Passing that ZedToken in subsequent `CheckPermission` calls forces SpiceDB to evaluate at least at that snapshot (**`at_least_as_fresh`**), preventing the "New Enemy" problem while allowing older read-only checks to hit fast cached snapshots!

### Q6. "WhatsApp Business API & SwiftChat Webhook Architecture?"
- Meta/SwiftChat push incoming user messages to your webhook URL.
- **Golden Rule**: Acknowledge HTTP `200 OK` within **1–2 seconds** (enqueue payload to SQS/Redis queue/worker) and process LLM/DB lookup asynchronously — otherwise Meta marks the webhook failing and retries repeatedly, causing duplicate replies! Store `message_id` in Redis/DynamoDB for **idempotent deduplication**.

### Q7. "Where does Google Apps Script fit, and what are its limits?"
- Great lightweight serverless automation inside Google Workspace (Sheets/Drive/Gmail triggers, quick internal ops/reports).
- **Hard limits to know**: **6-minute max execution timeout** per run, daily URLFetch/email quotas, single-threaded V8 runtime — migrate to AWS Lambda / Cloud Functions / Python cron once data volume or latency matters.

---

## 3. Generative AI & LLMs (Your Certifications + Chatbot Experience)

### Q8. "How do you build a reliable domain-specific AI chatbot (like your Gita/Ramayana bot) without hallucinations?"
- **RAG (Retrieval-Augmented Generation)**:
  1. Chunk sacred texts/docs with metadata (chapter, verse) -> embed into a **Vector DB** (pgvector / Pinecone / Qdrant).
  2. Retrieve top-K relevant passages (often **Hybrid Search**: BM25 keyword + vector semantic similarity + reranker).
  3. Inject retrieved verses into system prompt with strict grounding instructions (*"Cite only provided context; say 'I don't know' if absent"*).
- **Guardrails & Cost**: Stream tokens via SSE/WebSockets for fast perceived latency, cache frequent FAQ embeddings/answers in Redis, validate structured JSON outputs, and log prompt/completion tokens for cost & latency observability.
