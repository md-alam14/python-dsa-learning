# 05. Trees, Tries & Heaps

## Pattern Recognition Cues
- **Tree DFS (Bottom-Up vs Top-Down)**: Pass constraints downward (`low, high` for Validate BST `#98`), or return subtree metrics upward (`#104`, `#124` Max Path Sum, `#236` LCA).
- **Tree BFS**: Level-order traversal (`#102`), serialization (`#297`).
- **Trie**: Prefix search, wildcard `.` search (`#211`), grid word search pruning (`#212`).
- **Heap / Two Heaps**: Streaming Kth largest (`#703`), running median (`#295`), CPU task scheduling (`#621`), news feed K-way merge (`#355`).

---

## Curated 5-YoE Problems

| LC # | Problem | Difficulty | Key Trick | Optimal Time / Space |
| :--- | :--- | :--- | :--- | :--- |
| 104 | Maximum Depth of Binary Tree | Easy | `1 + max(dfs(l), dfs(r))` | `O(N)` / `O(H)` |
| 226 | Invert Binary Tree | Easy | Swap `left, right` recursively or BFS | `O(N)` / `O(H)` |
| 102 | Binary Tree Level Order | Medium | `deque` + `for _ in range(len(q))` | `O(N)` / `O(N)` |
| 98 | Validate Binary Search Tree | Medium | Pass `(low, high)` bounds down | `O(N)` / `O(H)` |
| 230 | Kth Smallest Element in a BST | Medium | Iterative inorder stopping at `k`-th pop | `O(H + k)` / `O(H)` |
| 236 | Lowest Common Ancestor | Medium | Return `root` if `root in (p, q)` or both sides non-null | `O(N)` / `O(H)` |
| 124 | Binary Tree Maximum Path Sum | Hard | Update `best = max(best, val + l_gain + r_gain)`, return `val + max(l_gain, r_gain)` | `O(N)` / `O(H)` |
| 105 | Construct Tree from Preorder & Inorder | Medium | `inorder_idx` map + preorder iterator (no list slicing!) | `O(N)` / `O(N)` |
| 297 | Serialize and Deserialize Binary Tree | Hard | Preorder DFS with `"#"` null markers + `iter()` | `O(N)` / `O(N)` |
| 208 | Implement Trie (Prefix Tree) | Medium | `__slots__` TrieNode with `children` dict | `O(L)` per op |
| 211 | Design Add and Search Words DS | Medium | Trie + DFS branching on `"."` | `O(L)` / `O(26^dots)` |
| 212 | Word Search II | Hard | Build Trie of words + DFS grid + **prune empty Trie branches** | `O(R*C*4^L)` pruned |
| 703 | Kth Largest Element in a Stream | Easy | Min-heap of size `k` (`heap[0]` is answer) | `O(log k)` per add |
| 295 | Find Median from Data Stream | Hard | Two Heaps (`lo` max-heap, `hi` min-heap) | `O(log N)` add, `O(1)` find |
| 621 | Task Scheduler | Medium | Math `(max_f - 1) * (n + 1) + count_max_f` OR max-heap + cooldown queue | `O(N)` / `O(1)` |
| 355 | Design Twitter | Medium | K-way merge of user + followees' latest tweets via heap | `O(F log F)` feed |

---

## Senior Follow-Up Questions
1. **#230 Kth Smallest in BST**: *"What if the BST is modified frequently (inserts/deletes) and `kthSmallest` is called frequently?"*
   - Augment each node with `subtree_size` so `kthSmallest` runs in `O(H)` without traversing `k` nodes!
2. **#295 Find Median**: *"What if 99% of numbers fall in `[0, 100]` and we receive billions of numbers?"*
   - Use a frequency array of size 101 + binary search / prefix count (`O(1)` memory, `O(101)` median)!
