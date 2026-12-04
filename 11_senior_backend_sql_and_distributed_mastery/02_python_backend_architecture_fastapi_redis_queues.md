# 02. Senior Python Backend Architecture & Distributed Reliability Patterns

---

## 1. Clean 3-Layer Backend Architecture (`Controller -> Service -> Repository`)

Never leak database ORM models or SQL logic into HTTP route handlers, and never put business rules inside repositories:

1. **Controller / Router Layer (Thin)**:
   - Parses HTTP path/query/body via DTOs (`Pydantic v2` BaseModel in FastAPI / `class-validator` in NestJS).
   - Verifies auth/permissions guard, calls ONE Service method, returns versioned response (`/api/v1/bookings`) with proper HTTP code (`200`, `201`, `400`, `401`, `403`, `404`, `409`, `422`, `500`).
2. **Service Layer (Business Rules Only)**:
   - Orchestrates validation rules, Redis caching, queue publishing, and transaction boundaries.
   - Raises typed domain errors mapped globally to:
     ```json
     { "statusCode": 409, "message": "Slot already booked", "errorCode": "SLOT_ALREADY_BOOKED" }
     ```
3. **Repository Layer (Data Access Only)**:
   - Encapsulates SQL/Prisma/SQLAlchemy/DynamoDB queries behind clean interfaces (`Protocol`), making unit tests fast and mock-friendly!

---

## 2. Caching Strategies & Failure Modes (Redis)

- **Cache-Aside (Lazy Loading)**: App checks Redis -> on miss, queries DB, writes Redis with **TTL + Random Jitter** (`ttl + random.randint(0, 60)`), returns data.
  - **Why jitter?** Prevents **Cache Avalanche** (10,000 keys expiring at the exact same second and slamming Postgres!).
- **Cache Stampede (Thundering Herd) Prevention**: When 1 hot key expires under 5,000 QPS, use **singleflight / per-key mutex** (only 1 worker queries DB while others wait or serve stale-while-revalidate).
- **Cache Penetration Protection**: Queries for non-existent IDs (`user_id = -999`) bypass cache and hit DB every time -> cache a short-TTL `"__NULL__"` sentinel (or check a Bloom Filter first!).
- **Invalidation**: On DB update/delete, **update DB first, then delete cache key** (safer than updating cache directly under concurrent writes).

---

## 3. Distributed Reliability Patterns (Must Know at 5 YoE)

### 1. Transactional Outbox Pattern (Fixes Dual-Write Bug!)
- **Bug**: `await db.save(order)` succeeds, then `await kafka.publish(order)` crashes (or vice versa) -> inconsistent state!
- **Fix**: Inside the **same ACID DB transaction**, insert the `order` row AND insert an `outbox_events` row. A separate CDC (Debezium) or polling worker (`FOR UPDATE SKIP LOCKED`) reliably publishes `outbox_events` to Kafka/SQS and marks them `SENT`. Consumers deduplicate via `event_id` (**Idempotent Consumer**).

### 2. Saga Pattern (Distributed Transactions Across Microservices)
- No 2PC across microservices! Break into local transactions `T1 -> T2 -> T3` with **Compensating Actions** `C2 -> C1` on failure (e.g. `ReserveSlot -> ChargeRazorpay -> IssuePass`; if `ChargeRazorpay` fails -> `ReleaseSlot`).
- **Choreography** (event-driven pub/sub, simple for 2–3 steps) vs **Orchestration** (central state machine/Temporal, clearer for complex workflows + retries).

### 3. Circuit Breaker (`CLOSED -> OPEN -> HALF_OPEN`)
- **CLOSED**: Requests flow normally; count failures.
- **OPEN**: Failure rate crosses threshold -> **fail fast immediately** for `cooldown_sec` (protects downstream DB/LLM/Razorpay from cascading collapse!).
- **HALF_OPEN**: Allow 1–3 probe requests; if they succeed -> reset to `CLOSED`, else return to `OPEN`.

### 4. Exponential Backoff with Full Jitter
- Retrying failed HTTP calls at fixed `1s, 1s, 1s` causes synchronized retry storms.
- Use `sleep = random.uniform(0, min(cap, base * 2 ** attempt))` (**Full Jitter**), and ONLY retry **idempotent** operations or `429`/`503`/network timeouts (never retry `400`/`401`/`403`!).
