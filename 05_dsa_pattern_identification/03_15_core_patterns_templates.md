# 03. 15 Core DSA Pattern Templates (Copy-Ready Python)

Internalize these 15 clean skeletons so you never waste brainpower on boilerplate during an interview.

---

### 1. Frequency / Prefix Sum + Hash Map
```python
def subarray_sum_k(nums: list[int], k: int) -> int:
    counts = {0: 1}
    prefix = ans = 0
    for x in nums:
        prefix += x
        ans += counts.get(prefix - k, 0)
        counts[prefix] = counts.get(prefix, 0) + 1
    return ans
```

### 2. Two Pointers (Converging)
```python
def two_pointers(arr: list[int], target: int):
    l, r = 0, len(arr) - 1
    while l < r:
        cur = arr[l] + arr[r]
        if cur == target:
            return (l, r)
        if cur < target:
            l += 1
        else:
            r -= 1
    return None
```

### 3. Variable Sliding Window (Longest Valid)
```python
def longest_valid_window(s: str, k: int) -> int:
    left = ans = 0
    window: dict[str, int] = {}
    for right, ch in enumerate(s):
        window[ch] = window.get(ch, 0) + 1
        while len(window) > k:  # invalid condition
            left_ch = s[left]
            window[left_ch] -= 1
            if window[left_ch] == 0:
                del window[left_ch]
            left += 1
        ans = max(ans, right - left + 1)
    return ans
```

### 4. Monotonic Stack (Next Greater Element)
```python
def next_greater(nums: list[int]) -> list[int]:
    ans = [-1] * len(nums)
    stack: list[int] = []  # stores indices in decreasing value order
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] < x:
            ans[stack.pop()] = x
        stack.append(i)
    return ans
```

### 5. Monotonic Deque (Sliding Window Maximum)
```python
from collections import deque

def max_sliding_window(nums: list[int], k: int) -> list[int]:
    dq: deque[int] = deque()  # decreasing values (stored as indices)
    res: list[int] = []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            res.append(nums[dq[0]])
    return res
```

### 6. Binary Search on Answer (First `True`)
```python
def first_feasible(lo: int, hi: int, feasible) -> int:
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if feasible(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
```

### 7. Fast & Slow Pointers + In-Place List Reversal
```python
def reverse_list(head):
    prev, cur = None, head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev, cur = cur, nxt
    return prev
```

### 8. Intervals Merge & Sweep Line
```python
def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0][:]]
    for s, e in intervals[1:]:
        if s <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])
    return merged
```

### 9. Tree BFS (Level Order)
```python
from collections import deque

def level_order(root) -> list[list[int]]:
    if not root:
        return []
    res, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left: q.append(node.left)
            if node.right: q.append(node.right)
        res.append(level)
    return res
```

### 10. Trie (Prefix Tree)
```python
class TrieNode:
    __slots__ = ("children", "is_end")
    def __init__(self):
        self.children: dict[str, TrieNode] = {}
        self.is_end = False
```

### 11. Two Heaps (Running Median)
```python
import heapq

class MedianFinder:
    def __init__(self):
        self.lo = []  # max-heap (negated)
        self.hi = []  # min-heap

    def add_num(self, num: int) -> None:
        heapq.heappush(self.lo, -num)
        heapq.heappush(self.hi, -heapq.heappop(self.lo))
        if len(self.hi) > len(self.lo):
            heapq.heappush(self.lo, -heapq.heappop(self.hi))
```

### 12. Grid BFS (Multi-Source Shortest Path)
```python
from collections import deque

def grid_bfs(grid, starts):
    rows, cols = len(grid), len(grid[0])
    q = deque(starts)
    visited = set(starts)
    dist = 0
    while q:
        for _ in range(len(q)):
            r, c = q.popleft()
            for dr, dc in ((1,0), (-1,0), (0,1), (0,-1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    q.append((nr, nc))
        dist += 1
```

### 13. Union-Find (Path Compression + Union by Rank)
```python
class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # path halving
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        self.components -= 1
        return True
```

### 14. Kahn's Topological Sort + Dijkstra
```python
import heapq
from collections import deque

def dijkstra(n: int, adj: list[list[tuple[int, int]]], src: int) -> list[float]:
    dist = [float("inf")] * n
    dist[src] = 0
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue  # stale entry!
        for v, w in adj[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(pq, (d + w, v))
    return dist
```

### 15. Backtracking (Choose -> Explore -> Unchoose)
```python
def backtrack(start: int, path: list[int], nums: list[int], res: list[list[int]]):
    res.append(path[:])
    for i in range(start, len(nums)):
        if i > start and nums[i] == nums[i - 1]:
            continue  # dedup on sorted input
        path.append(nums[i])
        backtrack(i + 1, path, nums, res)
        path.pop()
```
