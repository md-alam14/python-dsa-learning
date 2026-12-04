# 06. Graphs, Topological Sort, Union-Find & Shortest Path

## Pattern Recognition Cues
- **Connected Components / Islands**: Grid DFS/BFS (`#200`) or Union-Find (`#684`).
- **Multi-Source Shortest Unweighted Distance**: Rotting Oranges (`#994`), Pacific Atlantic reverse flow from oceans (`#417`), Word Ladder (`#127`).
- **Dependencies / Ordering / DAG Cycle Detection**: Kahn's Topological Sort (`#207`, `#210`, `#269` Alien Dictionary).
- **Weighted Shortest Path**: Dijkstra with stale-entry skip (`#743`) vs Bellman-Ford for `<= k` stops (`#787`).

---

## Curated 5-YoE Problems

| LC # | Problem | Difficulty | Key Trick | Optimal Time / Space |
| :--- | :--- | :--- | :--- | :--- |
| 200 | Number of Islands | Medium | Flood-fill BFS/DFS (`deque`) | `O(R*C)` / `O(R*C)` |
| 133 | Clone Graph | Medium | `old_to_new` dict + DFS/BFS | `O(V+E)` / `O(V)` |
| 994 | Rotting Oranges | Medium | Enqueue all initial `2`s at `t=0` (Multi-source BFS) | `O(R*C)` / `O(R*C)` |
| 417 | Pacific Atlantic Water Flow | Medium | Reverse BFS/DFS uphill from ocean borders, intersect sets | `O(R*C)` / `O(R*C)` |
| 207 | Course Schedule | Medium | Kahn's BFS (`indegree == 0`) or 3-color DFS | `O(V+E)` / `O(V+E)` |
| 210 | Course Schedule II | Medium | Return Kahn's topological order if `len == n` | `O(V+E)` / `O(V+E)` |
| 269 | Alien Dictionary | Hard | Compare adjacent words' first differing char; check `len(w1) > len(w2)` prefix trap! | `O(C)` / `O(U + min(U^2, N))` |
| 684 | Redundant Connection | Medium | Union-Find: first edge where `union(u, v)` returns `False` | `O(N * alpha(N))` |
| 743 | Network Delay Time | Medium | Dijkstra min-heap `(dist, node)` | `O(E log V)` |
| 787 | Cheapest Flights Within K Stops | Medium | Bellman-Ford `k+1` iterations copying `prices` snapshot! | `O(K * E)` / `O(V)` |
| 127 | Word Ladder | Hard | BFS with wildcard pattern buckets `h*t -> [hot, hit]` | `O(N * L^2)` |

---

## Senior Follow-Up Questions
1. **#200 Number of Islands**: *"The grid is 100,000 x 100,000 and doesn't fit in one machine's memory."*
   - Stream row-by-row using **Union-Find** on active row + previous row, merging boundary components!
2. **#127 Word Ladder**: *"How do you cut the search space dramatically on large dictionaries?"*
   - **Bidirectional BFS** from `beginWord` and `endWord`, always expanding the smaller frontier!
