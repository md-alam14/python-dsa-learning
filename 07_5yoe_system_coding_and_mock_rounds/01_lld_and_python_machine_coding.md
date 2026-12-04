# 01. 5-YoE Python Low-Level Design (LLD) & Machine Coding

At 5 YoE, many companies (Stripe, Atlassian, Razorpay, Uber, Databricks) pair LeetCode rounds with **practical Python Machine Coding / LLD**. They evaluate:
- Clean OOP / `Protocol` / `@dataclass` design (SOLID, dependency injection of `clock` for deterministic tests!)
- Edge cases, concurrency (`threading.Lock` / `RLock`), and memory cleanup (TTL expiration, bounded capacity)
- Testability (injectable `time_fn=time.monotonic` instead of hardcoding `time.time()`!)

---

## Top 4 Machine Coding Prompts at 5 YoE

### 1. Thread-Safe Rate Limiter (Token Bucket + Sliding Window Log)
- **Token Bucket**: `tokens = min(cap, tokens + elapsed * refill_rate)`. Handles bursts smoothly in `O(1)` time & `O(1)` memory per user!
- **Sliding Window Log**: `deque` of timestamps per user; evict `< now - window`. Exact, `O(N_requests)` memory.
- **5-YoE Tip**: Always inject `clock: Callable[[], float] = time.monotonic` (monotonic clock never jumps backward on NTP sync!) and protect per-key state with a lock.

### 2. Thread-Safe TTL + LRU Cache
- Combines `OrderedDict` (evict LRU when at capacity) + expiration timestamp (`expires_at = clock() + ttl`).
- Eviction strategy:
  - **Lazy expiration** on `get(key)` (delete & return miss if expired).
  - **Proactive cleanup / min-heap or periodic sweep** so expired cold keys don't leak RAM forever.

### 3. In-Memory Task Scheduler / Delayed Queue
- Min-heap `(run_at, seq, task)` + `threading.Condition` (or `asyncio` sleep) for worker wakeup.

### 4. In-Memory Pub/Sub Event Bus
- `WeakSet` or explicit unsubscribe handles so dead subscribers don't leak memory; exception isolation so one failing subscriber doesn't crash publishers or sibling subscribers.

See runnable, tested implementations in [`test_07_lld.py`](./test_07_lld.py).
