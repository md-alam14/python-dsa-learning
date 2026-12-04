# 01. Master DSA Pattern Recognition Cheat Sheet

In an interview, the hardest step is **mapping an unfamiliar problem to the right pattern within 2 minutes**. Use this two-step filter: **Input Constraints -> Input Shape & Keywords**.

---

## Step 1: Identify Allowed Complexity from Constraints (`N`)

In Python (~$10^6$–$10^7$ simple operations/sec):

| Constraint `N` | Target Time Complexity | Likely Algorithms / Patterns |
| :--- | :--- | :--- |
| $N \le 12$ | $O(N!)$ or $O(2^N \cdot N)$ | Permutations, Backtracking, TSP bitmask |
| $N \le 20$ | $O(2^N)$ or $O(N \cdot 2^N)$ | Subsets, Backtracking, Bitmask DP, Meet-in-the-Middle ($N \le 40$) |
| $N \le 100$ | $O(N^3)$ | Floyd-Warshall, Interval DP (Burst Balloons), 3D DP |
| $N \le 1000$ | $O(N^2)$ | 2D DP (LCS, Edit Distance), All-pairs, $O(N^2)$ Two-Sum variants |
| $N \le 10^5$ | $O(N \log N)$ or $O(N)$ | Sorting + Two Pointers, Binary Search, Heap, Monotonic Stack, Sliding Window, Segment/Fenwick Tree, Union-Find, Dijkstra, 1D DP |
| $N \ge 10^7$ / $10^9$ | $O(\log N)$ or $O(1)$ | Binary Search on Answer, Math / Bitwise / Matrix Exponentiation, Greedy |

---

## Step 2: Input Shape & Signal Keywords -> Pattern

### 1. Array / String
- **"Contiguous subarray/substring" + positive numbers / "longest / shortest / at most K"** -> **Sliding Window**
- **"Subarray sum equals K" (with negative numbers!) or "divisible by K"** -> **Prefix Sum + Hash Map** (Sliding window fails with negatives!)
- **"Sorted array" + "pair / triplet / remove duplicates"** -> **Two Pointers** (converging or fast/slow)
- **"Next greater / smaller element", "histogram area", "temperatures", "trapping water"** -> **Monotonic Stack**
- **"Sorted" OR "monotonic feasibility predicate (`check(mid)` switches False->True)"** -> **Binary Search (on index or on answer)**
- **"In-place $O(1)$ space on `[1..N]` numbers"** -> **Cyclic Sort / Index-as-Hash (`nums[abs(x)-1] *= -1`)**

### 2. Intervals / Schedules
- **"Overlapping intervals / merge / insert / minimum meeting rooms / burst balloons"** -> **Sort by Start** (merge/rooms) or **Sort by End** (max non-overlapping intervals greedy) or **Sweep Line (+1/-1 events)**.

### 3. Linked List
- **"Middle node / cycle / cycle start / palindrome / $k$-th from end"** -> **Fast & Slow Pointers**
- **"Reverse sublist / k-group"** -> **Dummy Node + In-place Pointer Reversal**
- **"O(1) get & put with eviction"** -> **Hash Map + Doubly Linked List (`OrderedDict`)**

### 4. Tree
- **"Level by level / min depth / right side view / zigzag"** -> **BFS (`deque`)**
- **"Path sum / diameter / max path sum / validate BST / LCA"** -> **DFS (Post-order bottom-up return vs Pre-order top-down state)**
- **"Prefix matching / word dictionary / grid word search"** -> **Trie (Prefix Tree)**

### 5. Graph / Grid
- **"Shortest path in unweighted graph / grid / transformations (Word Ladder)"** -> **BFS (Multi-source BFS if multiple starts!)**
- **"Shortest path with non-negative weights"** -> **Dijkstra (Min-Heap)**
- **"Shortest path with negative weights OR at most K stops"** -> **Bellman-Ford / SPFA**
- **"Prerequisites / build order / cycle detection in DAG"** -> **Topological Sort (Kahn's BFS with in-degrees)**
- **"Dynamic connectivity / components / redundant edge / Kruskal MST"** -> **Union-Find (Disjoint Set Union)**
- **"Connected components / islands / flood fill"** -> **DFS / BFS / Union-Find**

### 6. Top-K / Streaming / Scheduling
- **"Kth largest/smallest / merge K sorted / K closest"** -> **Heap (size $K$ min-heap for $K$ largest!)**
- **"Running median"** -> **Two Heaps (Max-heap lower half + Min-heap upper half)**

### 7. Choices, Optimization & Counting
- **"All subsets / permutations / combinations / board placement"** -> **Backtracking**
- **"Number of ways / min cost / max profit / can we reach target" + overlapping subproblems** -> **Dynamic Programming**
  - Linear choice (`dp[i]`): House Robber, Coin Change, Word Break, LIS
  - Two strings (`dp[i][j]`): LCS, Edit Distance, Regex
  - Subset sum / weight capacity (`dp[w]`): 0/1 Knapsack (loop backwards!) vs Unbounded Knapsack (loop forwards!)
  - State machine (`hold / sold / rest`): Buy & Sell Stock with Cooldown/Fee
