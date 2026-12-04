# 5-YoE LeetCode Master Interview Sheet (85+ Curated Problems)

At 5 years of experience, companies (FAANG, Stripe, Uber, Airbnb, Databricks, Atlassian, fintech/product startups) select from the **Blind 75 + NeetCode 150 + Senior Design/Concurrency Extensions**.

Every submodule below includes:
1. **`guide.md`**: Pattern recognition cues, brute-force vs optimal intuition, time/space complexity, edge cases, and **5-YoE senior follow-up questions** (scaling, concurrency, memory limits).
2. **`solutions.py`**: Clean, idiomatic Python 3.12 solutions + comprehensive `unittest` suites covering happy paths, empty/boundary inputs, and negative cases.

---

## Master Tracker

| # | Submodule | Pattern Focus | Key LeetCode Problems |
| :--- | :--- | :--- | :--- |
| 01 | [Arrays, Hashing & Two Pointers](./01_arrays_hashing_two_pointers) | Hash maps, Prefix sums, Sorting + Two pointers | #1, #49, #128, #238, #347, #560, #15, #11, #42, #75 |
| 02 | [Sliding Window](./02_sliding_window) | Fixed & Variable windows, Monotonic deque | #121, #3, #424, #567, #76, #239 |
| 03 | [Stack, Monotonic & Linked List](./03_stack_monotonic_and_linked_list) | Stack, Monotonic stack, Fast/Slow, Pointer reversal, Cache | #20, #155, #150, #739, #84, #206, #21, #141, #143, #19, #23, #25, #146, #460 |
| 04 | [Binary Search & Intervals](./04_binary_search_and_intervals) | Rotated BS, BS on answer, Merge/Sweep Line | #704, #33, #153, #875, #4, #981, #56, #57, #253, #435 |
| 05 | [Trees, Tries & Heaps](./05_trees_tries_and_heaps) | DFS, BFS, BST, LCA, Serialize, Trie, Two Heaps, Scheduling | #104, #226, #102, #98, #230, #236, #124, #105, #297, #208, #211, #212, #703, #295, #621, #355 |
| 06 | [Graphs, Union-Find & Shortest Path](./06_graphs_union_find_shortest_path) | Grid BFS/DFS, Multi-source BFS, Topo Sort, DSU, Dijkstra, Bellman-Ford | #200, #133, #994, #417, #207, #210, #269, #684, #743, #787, #127 |
| 07 | [Backtracking & Dynamic Programming](./07_backtracking_and_dp) | Subsets, Permutations, Word Search, N-Queens, 1D/2D/Knapsack/Interval DP | #78, #39, #46, #79, #51, #70, #198, #213, #322, #139, #300, #1143, #72, #416, #312 |
| 08 | [Greedy, Bitwise & System Design Coding](./08_greedy_bit_math_and_design) | Kadane, Jump Game, Gas Station, Bitwise, RandomizedSet, In-Memory FS | #53, #55, #45, #134, #136, #191, #338, #371, #380, #588 |

---

## Run All LeetCode Tests

```bash
python3 ../run_all_tests.py
# or any single module:
python3 -m unittest 01_arrays_hashing_two_pointers/solutions.py -v
```
