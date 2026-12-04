# 01. Python Standard Library DSA Arsenal

One of Python's biggest interview superpowers is its standard library. Mastering these 6 modules eliminates hundreds of lines of boilerplate in 45-minute rounds.

---

## 1. `collections`

### `deque` (Double-Ended Queue / Monotonic Queue / BFS Queue)
- `append(x)`, `appendleft(x)`, `pop()`, `popleft()` are all **`O(1)`**.
- Never use `list.pop(0)` in BFS (`O(N)` per pop -> turns `O(V+E)` into `O(V^2)`!).
- `deque(maxlen=k)` creates a fixed-size sliding ring buffer in `O(1)`.

### `defaultdict`
- Eliminates `if k not in d: d[k] = []` boilerplate in graph adjacency lists (`defaultdict(list)`), frequency counters (`defaultdict(int)`), and Trie nodes (`defaultdict(TrieNode)`).
- **Trap**: Reading `d[missing_key]` *inserts* the default value into `d`! Use `d.get(k)` when you only want to query without mutating.

### `Counter`
- Subclass of `dict` mapping `element -> count`.
- `Counter(s)` builds in `O(N)`.
- `c.most_common(k)` uses `heapq.nlargest` internally -> `O(N log k)`.
- Supports multiset arithmetic (`c1 + c2`, `c1 - c2` drops non-positive counts, `c1 & c2` min, `c1 | c2` max) and **`c1 == c2` compares counts cleanly** (great for Anagram / Permutation in String!).
- **Missing keys return `0` without inserting** (`c["missing"] == 0`).

### `OrderedDict`
- Regular `dict` preserves insertion order since 3.7, **but `OrderedDict` still shines for LRU/LFU caches** because it gives **`move_to_end(key, last=True/False)`** and **`popitem(last=True/False)`** in `O(1)`!

---

## 2. `heapq` (Binary Min-Heap on a `list`)

Python has **only a min-heap** (`heap[0]` is always the smallest element).

| Operation | Code | Complexity |
| :--- | :--- | :--- |
| Build heap from list | `heapq.heapify(arr)` | **`O(N)`** (Floyd's bottom-up!) |
| Push | `heapq.heappush(h, item)` | `O(log N)` |
| Pop smallest | `heapq.heappop(h)` | `O(log N)` |
| Push then pop (faster!) | `heapq.heappushpop(h, item)` | `O(log N)` |
| Top K smallest / largest | `heapq.nsmallest(k, arr)` / `nlargest` | `O(N log k)` |

### 3 Essential `heapq` Patterns
1. **Max-Heap**: Negate numeric keys `heappush(h, -val)` and negate back on pop `-heappop(h)`. (For custom objects/strings, wrap in a tiny `@dataclass` or `__lt__` wrapper.)
2. **Tuple Tie-Breaker Trap**: When pushing `(priority, obj)` where `obj` (e.g., `ListNode` or `dict`) has no `<` comparison, include a monotonic tie-breaker index `(priority, idx, obj)` so Python never tries to compare `obj1 < obj2` on equal priorities!
3. **Lazy Deletion (e.g. Sliding Window Median / Dijkstra)**: Instead of `O(N)` removal from the middle of a heap, mark removed elements in a `deleted` counter/dict and `while heap and deleted[heap[0]] > 0:` pop stale roots lazily before reading `heap[0]`.

---

## 3. `bisect` (Binary Search on Sorted Lists)

- `bisect_left(arr, x)`: First index `i` where `arr[i] >= x` (lower bound).
- `bisect_right(arr, x)` (alias `bisect`): First index `i` where `arr[i] > x` (upper bound).
- `insort_left(arr, x)`: Binary search `O(log N)` + insert `O(N)`.
- Supports `key=` parameter in Python 3.10+ (`bisect_left(pairs, target, key=lambda p: p[0])`)!

---

## 4. `itertools`

- `accumulate(nums, initial=0)`: Prefix sums in 1 line!
- `groupby(sorted_items, key=...)`: Groups *consecutive* equal keys (must sort first if grouping globally).
- `permutations(arr, r)`, `combinations(arr, r)`, `combinations_with_replacement`, `product(a, b)`.
- `pairwise(arr)` (Python 3.10+): Iterates overlapping pairs `(a[0], a[1]), (a[1], a[2]), ...`.

---

## 5. `functools` & `math`

- `@functools.cache`: Top-down memoized DP in 1 decorator! Remember to call `fn.cache_clear()` if caching per test case with mutable external data, or define the `@cache` helper *inside* the method so each call gets a fresh cache!
- `functools.cmp_to_key(cmp)`: Custom comparator sorting (`Largest Number`).
- `math.inf`, `-math.inf` (or `float('inf')`).
- `math.gcd`, `math.lcm` (3.9+), `math.isqrt` (exact integer sqrt, avoids float precision loss!), `math.comb(n, k)`, `math.ceil`.
