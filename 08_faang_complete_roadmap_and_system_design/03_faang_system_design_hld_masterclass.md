# 03. FAANG System Design (HLD) Masterclass

At 3–5 YoE (L4/SDE-2), you will face 1–2 High-Level Design rounds. You are NOT expected to draw AWS logos — you ARE expected to show **structured trade-offs, scale math, and failure-mode thinking**.

---

## 1. The 4-Step 45-Minute HLD Framework

1. **Clarify Requirements & Scope (5 min)**
   - **Functional**: Core 3–4 user actions (don't design every feature!).
   - **Non-Functional**: Scale (DAU, QPS), Latency SLA (< 100ms), Consistency vs Availability (CAP), Read-heavy vs Write-heavy.
   - **Back-of-the-Envelope Math**:
     - `1M DAU * 10 req/day = 10M req/day ≈ 115 QPS` (peak ~3–5x = `~500 QPS`).
     - `86,400 sec/day ≈ 10^5 sec` (use $10^5$ for quick mental math!).
     - Storage: `1 KB/msg * 10M/day = 10 GB/day ≈ 3.65 TB/year`.
2. **Core APIs & Data Model (7 min)**
   - REST/gRPC/WebSocket endpoints + exact DB tables/collections + partition keys & indexes.
3. **High-Level Architecture Diagram (13 min)**
   - `Client -> CDN / DNS -> API Gateway / Load Balancer -> Stateless Services -> Cache (Redis) -> Primary/Replica DB + Object Store (S3) + Async Queue (Kafka/SQS) -> Workers`.
4. **Deep Dives, Bottlenecks & Trade-offs (20 min)**
   - Single points of failure, DB sharding, hot keys, cache stampede, idempotency, backpressure, monitoring.

---

## 2. Core Distributed Systems Building Blocks

| Concept | Plain-English Explanation | When to Mention in FAANG |
| :--- | :--- | :--- |
| **Load Balancer (L4 vs L7)** | Distributes traffic across stateless servers; L7 inspects HTTP path/headers, L4 routes TCP packets faster. | Every design front door + health checks |
| **Consistent Hashing** | Places servers and keys on a hash ring ($0..2^{32}-1$) using virtual nodes so adding/removing a shard only moves `1/N` keys (instead of rehashing everything). | Distributed caches (Redis cluster), DB sharding |
| **SQL vs NoSQL** | SQL (Postgres) gives ACID transactions & joins; NoSQL (DynamoDB/Cassandra) gives horizontal write scale on known access patterns. | Booking/payments = SQL; Chat messages/logs/feeds = NoSQL |
| **Replication (Leader-Follower)** | Writes go to Primary; reads scale out across Read Replicas. Risk: replication lag (read-your-own-writes issue!). | Read-heavy systems (URL shortener, feeds) |
| **Caching Patterns** | **Cache-Aside** (app checks Redis, on miss reads DB & sets Redis); **Write-Through**; **Write-Back** (fast writes, risk of loss). Watch **Cache Stampede** (use singleflight/mutex + jittered TTL). | Hot profiles, rate limiters, read-heavy feeds |
| **Message Queues (Kafka / SQS)** | Decouples slow/bursty tasks (emails, notifications, video transcoding) from synchronous API latency; enables retries + Dead Letter Queues (DLQ). | Payment webhooks, notifications, async pipelines |
| **Idempotency Keys** | Client sends unique UUID `Idempotency-Key`; server stores result in Redis/DB so network retries never charge a card twice! | Payments (Razorpay/Stripe), bookings, orders |

---

## 3. Top 5 FAANG HLD Prompts Mapped to Your Background

1. **Design a URL Shortener (TinyURL)**
   - **Key idea**: `100:1` read-heavy. Generate 7-char Base62 IDs (`62^7 ≈ 3.5T` URLs) using a **distributed ID generator / ZooKeeper key-range allocator** (no DB auto-increment bottleneck!). Cache hot URLs in Redis (`LRU`), `301` (browser caches, no analytics) vs `302` (hits your server for click tracking).
2. **Design a Distributed Rate Limiter**
   - **Key idea**: API Gateway middleware backed by **Redis + Lua script** (atomic `INCR` + `EXPIRE` or Token Bucket script) to prevent race conditions across multiple Redis commands. Fail-open vs fail-closed trade-off if Redis goes down.
3. **Design WhatsApp / Real-Time Chat** *(Direct tie to your Chatbot / WebRTC work!)*
   - **Key idea**: Stateful **WebSocket Gateway** servers holding persistent connections; Redis mapping `user_id -> gateway_server_id` for routing; **Cassandra / DynamoDB** partitioned by `(conversation_id, message_id)` for fast range queries; Offline push notifications via APNs/FCM + Kafka.
4. **Design Dropbox / Decentralized File Storage** *(Direct tie to your **MyFloppy + STORJ** project!)*
   - **Key idea**: Split large files into **4 MB content-addressed chunks** (SHA-256 hash) -> upload chunks directly from client to S3/STORJ via **Pre-signed URLs** (don't proxy GBs through your API server!); store metadata/versions in PostgreSQL; deduplicate identical chunks globally; WebSocket/long-polling for sync notifications.
5. **Design a Payment / Booking System** *(Direct tie to your **Sarvdevsthanam + Razorpay** project!)*
   - **Key idea**: ACID DB transactions + `SELECT ... FOR UPDATE` or optimistic locking (`version` column) to prevent double-booking; **Idempotency-Key** on payment initiation; **Outbox Pattern** or webhook verification with HMAC signature + state machine (`CREATED -> PENDING -> PAID / FAILED`) to reconcile async payment callbacks safely.
