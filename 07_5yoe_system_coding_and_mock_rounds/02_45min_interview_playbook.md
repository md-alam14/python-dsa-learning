# 02. 45-Minute Senior Interview Execution Playbook

Knowing the algorithm is only half the score. The other half is structured communication under a 45-minute clock.

---

## Minute-by-Minute Breakdown

### 1. Clarify & Negotiate Constraints (Minutes 0–4)
Never jump straight to coding! Ask 3–4 surgical questions:
- **Input size & bounds**: *"What's max `N`? Can numbers be negative/zero/duplicates? Is the graph directed or weighted?"*
- **Mutability & memory**: *"Can I mutate the input grid/array in place, or keep it read-only?"*
- **Edge cases**: *"Empty input, `k == 0`, disconnected graph, integer overflow (rare in Python, still ask for 32-bit semantics)?"*

### 2. Pattern Identification & Approach Proposal (Minutes 4–9)
- State the brute force in 15 seconds (*"Brute force is $O(N^2)$ by checking all pairs..."*).
- Name the exact pattern (*"Because the array is unsorted and we want exact subarray sums with negatives, Prefix Sum + Hash Map gets us to $O(N)$ time and $O(N)$ space."*).
- Walk through one small non-trivial example **before** typing code, and get the interviewer's nod!

### 3. Clean Implementation (Minutes 9–28)
- Use descriptive variable names (`left, right`, `indeg`, `adj`), type hints on the signature, and Python stdlib helpers (`deque`, `heapq`, `Counter`, `bisect`).
- Narrate *why* on tricky lines (*"I'm skipping stale heap entries where `d > dist[u]` so we don't re-relax already finalized nodes."*).

### 4. Dry Run & Edge-Case Verification (Minutes 28–36)
Trace line-by-line with:
1. Empty / single-element case
2. Normal case
3. Duplicate / negative / cycle / boundary case

State final **Time Complexity** and **Space Complexity** (explicitly mentioning recursion stack!).

### 5. Senior 5-YoE Follow-Ups (Minutes 36–45)
Be ready for:
- **Concurrency**: *"How would you make this cache/rate-limiter thread-safe?"* -> `RLock` vs sharded locks (`hash(key) % num_shards`) vs `asyncio.Lock`.
- **Scale beyond RAM**: *"What if input is 100 GB?"* -> External merge sort (`heapq.merge`), streaming generators, sharding/consistent hashing, Count-Min Sketch / Bloom filter.
- **Production hardening**: Monotonic clock (`time.monotonic`), avoiding unbounded `@lru_cache` on `self`, structured errors, metrics/observability.
