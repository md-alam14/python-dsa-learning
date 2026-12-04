"""Runnable 5-YoE LLD Implementations & Tests: Rate Limiter, TTL LRU Cache, Event Bus."""  # _purpose: Module docstring for practical Low-Level Design (LLD) classes.

from collections import OrderedDict, defaultdict  # _purpose: `OrderedDict` gives O(1) LRU order; `defaultdict(list)` simplifies topic->subscribers.
import threading  # _purpose: Provides `Lock` and `RLock` to make shared state safe across concurrent threads.
import time  # _purpose: Provides `time.monotonic`, a clock that never jumps backward during NTP updates.
from typing import Callable  # _purpose: Type hint for injected clock and subscriber callback functions.
import unittest  # _purpose: Standard library test runner.


class TokenBucketRateLimiter:  # _purpose: Classic O(1)-time/space rate limiter allowing smooth bursts up to `capacity`.
    """Thread-safe per-key Token Bucket rate limiter with injectable monotonic clock."""  # _purpose: Explain concurrency & testability design.

    def __init__(  # _purpose: Configure bucket size, refill speed, and optional fake clock for tests.
        self,  # _purpose: Instance reference.
        capacity: float,  # _purpose: Maximum burst tokens any single key (e.g. user/IP) can accumulate.
        refill_per_sec: float,  # _purpose: Steady-state rate at which tokens regenerate per second.
        clock: Callable[[], float] = time.monotonic,  # _purpose: Dependency-injected clock (defaults to `time.monotonic`).
    ) -> None:  # _purpose: Constructor returns `None`.
        if capacity <= 0 or refill_per_sec <= 0:  # _purpose: Validate configuration at startup to fail fast on invalid limits.
            raise ValueError("capacity and refill_per_sec must be positive")  # _purpose: Explicit error instead of silently misbehaving.
        self.capacity = float(capacity)  # _purpose: Store max token cap as float.
        self.refill_per_sec = float(refill_per_sec)  # _purpose: Store refill rate as float.
        self._clock = clock  # _purpose: Save clock function so `allow()` works deterministically in tests.
        self._buckets: dict[str, tuple[float, float]] = {}  # _purpose: Map `key -> (tokens_remaining, last_updated_ts)`.
        self._lock = threading.Lock()  # _purpose: Protect `_buckets` from race conditions when multiple threads call `allow()`.

    def allow(self, key: str, cost: float = 1.0) -> bool:  # _purpose: Return `True` and consume `cost` tokens if allowed, else `False`.
        if cost <= 0:  # _purpose: Reject invalid zero/negative request costs.
            raise ValueError("cost must be positive")  # _purpose: Raise clear validation error.
        now = self._clock()  # _purpose: Read current timestamp once before acquiring lock.
        with self._lock:  # _purpose: Lock critical section so token read + refill + deduction is atomic.
            tokens, last_ts = self._buckets.get(key, (self.capacity, now))  # _purpose: New keys start with a full bucket (`self.capacity`).
            elapsed = max(0.0, now - last_ts)  # _purpose: Compute seconds elapsed since last check (clamped >= 0 for safety).
            tokens = min(self.capacity, tokens + elapsed * self.refill_per_sec)  # _purpose: Refill proportionally without exceeding `capacity`.
            if tokens >= cost:  # _purpose: Check whether enough tokens are available for this request.
                self._buckets[key] = (tokens - cost, now)  # _purpose: Deduct `cost` and save updated state.
                return True  # _purpose: Request permitted.
            self._buckets[key] = (tokens, now)  # _purpose: Save refilled balance even on rejection so elapsed time isn't double-counted.
            return False  # _purpose: Rate limit exceeded -> reject request.


class TTLLRUCache:  # _purpose: Thread-safe bounded cache evicting both expired (TTL) and least-recently-used (LRU) keys.
    """Thread-safe bounded LRU Cache with per-entry TTL expiration."""  # _purpose: Class summary docstring.

    def __init__(  # _purpose: Initialize capacity, default expiration window, and clock.
        self,  # _purpose: Instance reference.
        capacity: int,  # _purpose: Max number of entries held in RAM at once.
        default_ttl: float,  # _purpose: Default lifetime in seconds before an entry expires.
        clock: Callable[[], float] = time.monotonic,  # _purpose: Injectable monotonic clock for deterministic tests.
    ) -> None:  # _purpose: Returns `None`.
        if capacity <= 0:  # _purpose: Cache must hold at least 1 item.
            raise ValueError("capacity must be positive")  # _purpose: Fail fast on invalid config.
        self.capacity = capacity  # _purpose: Store max entry limit.
        self.default_ttl = default_ttl  # _purpose: Store fallback TTL when caller omits `ttl`.
        self._clock = clock  # _purpose: Save clock function.
        self._store: OrderedDict[str, tuple[object, float]] = OrderedDict()  # _purpose: Map `key -> (value, expires_at)` in LRU order.
        self._lock = threading.RLock()  # _purpose: Reentrant lock allows nested calls within same thread safely.

    def get(self, key: str) -> object | None:  # _purpose: Fetch cached value if present and not expired; else `None`.
        now = self._clock()  # _purpose: Snapshot current time.
        with self._lock:  # _purpose: Synchronize read, expiry check, and LRU promotion.
            entry = self._store.get(key)  # _purpose: Look up `(value, expires_at)` in O(1).
            if entry is None:  # _purpose: Cache miss if key doesn't exist.
                return None  # _purpose: Indicate cache miss.
            val, expires_at = entry  # _purpose: Unpack cached value and its deadline timestamp.
            if now >= expires_at:  # _purpose: Lazy expiration: check if entry has passed its TTL.
                del self._store[key]  # _purpose: Evict expired key immediately to free space.
                return None  # _purpose: Expired entries behave like cache misses.
            self._store.move_to_end(key)  # _purpose: Promote valid hit to Most Recently Used (end of OrderedDict).
            return val  # _purpose: Return cached value.

    def put(self, key: str, value: object, ttl: float | None = None) -> None:  # _purpose: Insert or update `key` with optional custom `ttl`.
        now = self._clock()  # _purpose: Snapshot current time.
        ttl_val = self.default_ttl if ttl is None else ttl  # _purpose: Choose custom TTL if provided, else `default_ttl`.
        expires_at = now + ttl_val  # _purpose: Compute absolute monotonic expiration timestamp.
        with self._lock:  # _purpose: Synchronize write and potential LRU eviction.
            if key in self._store:  # _purpose: If key already exists, mark it most recently used before overwriting.
                self._store.move_to_end(key)  # _purpose: Move existing key to MRU position.
            self._store[key] = (value, expires_at)  # _purpose: Store `(value, expires_at)` at MRU end.
            while len(self._store) > self.capacity:  # _purpose: Enforce bounded capacity by evicting oldest entries.
                self._store.popitem(last=False)  # _purpose: Remove Least Recently Used entry (`last=False`) in O(1).


class EventBus:  # _purpose: In-memory Pub/Sub bus that prevents one buggy subscriber from breaking others.
    """Simple thread-safe Pub/Sub isolating subscriber failures."""  # _purpose: Class summary docstring.

    def __init__(self) -> None:  # _purpose: Initialize topic map and reentrant lock.
        self._subs: dict[str, list[Callable[[object], None]]] = defaultdict(list)  # _purpose: Map `topic -> list of handler callbacks`.
        self._lock = threading.RLock()  # _purpose: Protect subscription list mutations across threads.

    def subscribe(self, topic: str, handler: Callable[[object], None]) -> Callable[[], None]:  # _purpose: Register `handler` and return an `unsubscribe()` closure.
        with self._lock:  # _purpose: Lock while appending to topic's handler list.
            self._subs[topic].append(handler)  # _purpose: Add subscriber callback to `topic`.

        def unsubscribe() -> None:  # _purpose: Returned handle lets caller cleanly detach without knowing internals.
            with self._lock:  # _purpose: Lock while removing handler.
                handlers = self._subs.get(topic)  # _purpose: Fetch list for this topic if it exists.
                if handlers and handler in handlers:  # _purpose: Guard against double-unsubscribe calls.
                    handlers.remove(handler)  # _purpose: Remove callback so it stops receiving future events.

        return unsubscribe  # _purpose: Return the unsubscribe function to the caller.

    def publish(self, topic: str, payload: object) -> list[Exception]:  # _purpose: Broadcast `payload` to all current subscribers of `topic`.
        with self._lock:  # _purpose: Copy subscriber list inside lock, then release lock BEFORE invoking callbacks (prevents deadlocks!).
            handlers = list(self._subs.get(topic, ()))  # _purpose: Shallow snapshot so handlers can subscribe/unsubscribe safely during callbacks.
        errors: list[Exception] = []  # _purpose: Collect exceptions instead of aborting delivery to remaining subscribers.
        for fn in handlers:  # _purpose: Invoke each subscriber callback.
            try:  # _purpose: Isolate failures per subscriber.
                fn(payload)  # _purpose: Deliver event payload synchronously.
            except Exception as exc:  # _purpose: Catch any handler crash so healthy subscribers still receive the event.
                errors.append(exc)  # _purpose: Record exception for logging/metrics by caller.
        return errors  # _purpose: Return list of subscriber errors (empty if all succeeded).


class FakeClock:  # _purpose: Deterministic clock helper for testing time-based systems without `time.sleep()`.
    def __init__(self, start: float = 100.0) -> None:  # _purpose: Start fake time at an arbitrary positive number.
        self.now = start  # _purpose: Current simulated timestamp.

    def __call__(self) -> float:  # _purpose: Make `FakeClock()` callable so it matches `Callable[[], float]`.
        return self.now  # _purpose: Return simulated current time.

    def advance(self, seconds: float) -> None:  # _purpose: Fast-forward simulated time instantaneously.
        self.now += seconds  # _purpose: Shift clock forward by `seconds`.


class TestLLD(unittest.TestCase):  # _purpose: Unit tests verifying rate limiting, TTL+LRU eviction, and Pub/Sub isolation.
    def test_token_bucket_rate_limiter(self):  # _purpose: Test burst capacity, rejection, per-key isolation, and refill.
        clock = FakeClock()  # _purpose: Use deterministic fake clock.
        rl = TokenBucketRateLimiter(capacity=2, refill_per_sec=1, clock=clock)  # _purpose: Allow burst of 2, refilling 1 token/sec.
        self.assertTrue(rl.allow("u1"))  # _purpose: 1st request for `u1` succeeds (1 token left).
        self.assertTrue(rl.allow("u1"))  # _purpose: 2nd request for `u1` succeeds (0 tokens left).
        self.assertFalse(rl.allow("u1"))  # _purpose: 3rd immediate request is rate-limited.
        self.assertTrue(rl.allow("u2"))  # _purpose: Different user `u2` has its own full bucket.
        clock.advance(1.0)  # _purpose: Simulate 1 second passing -> `u1` regenerates 1 token.
        self.assertTrue(rl.allow("u1"))  # _purpose: `u1` is allowed again.
        self.assertFalse(rl.allow("u1"))  # _purpose: Bucket is empty again.

    def test_ttl_lru_cache(self):  # _purpose: Test LRU eviction order and TTL expiration.
        clock = FakeClock()  # _purpose: Use deterministic fake clock.
        cache = TTLLRUCache(capacity=2, default_ttl=5.0, clock=clock)  # _purpose: Max 2 keys, 5-second TTL.
        cache.put("a", 1)  # _purpose: Insert `"a"` (LRU).
        cache.put("b", 2)  # _purpose: Insert `"b"` (MRU).
        self.assertEqual(cache.get("a"), 1)  # _purpose: Reading `"a"` promotes `"a"` to MRU, making `"b"` LRU!
        cache.put("c", 3)  # _purpose: Exceeding capacity=2 evicts LRU `"b"`.
        self.assertIsNone(cache.get("b"))  # _purpose: Confirm `"b"` was evicted.
        self.assertEqual(cache.get("a"), 1)  # _purpose: Confirm `"a"` is still cached.
        clock.advance(5.0)  # _purpose: Advance time by 5 seconds so `"a"` reaches its expiration deadline.
        self.assertIsNone(cache.get("a"))  # _purpose: Expired `"a"` returns `None`.

    def test_event_bus_isolation_and_unsubscribe(self):  # _purpose: Test subscriber error isolation and unsubscribing.
        bus = EventBus()  # _purpose: Create event bus instance.
        received: list[object] = []  # _purpose: Record events delivered to healthy subscriber.

        def broken(_payload):  # _purpose: Define a crashing subscriber callback.
            raise RuntimeError("subscriber crashed")  # _purpose: Simulate unexpected bug in one listener.

        unsub = bus.subscribe("orders", lambda p: received.append(p))  # _purpose: Register healthy listener and keep its unsubscribe handle.
        bus.subscribe("orders", broken)  # _purpose: Register crashing listener on the same topic.

        errors = bus.publish("orders", {"id": 101})  # _purpose: Publish event #101.
        self.assertEqual(received, [{"id": 101}])  # _purpose: Healthy listener still got event #101 despite `broken`!
        self.assertEqual(len(errors), 1)  # _purpose: One error was captured and returned.

        unsub()  # _purpose: Detach the healthy listener.
        bus.publish("orders", {"id": 102})  # _purpose: Publish event #102.
        self.assertEqual(received, [{"id": 101}])  # _purpose: Detached listener no longer receives new events.


if __name__ == "__main__":  # _purpose: Direct script execution guard.
    unittest.main()  # _purpose: Execute all LLD tests.
