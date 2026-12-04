# 03. Stack, Monotonic Stack, Linked List & LRU/LFU Cache

## Pattern Recognition Cues
- **Stack**: Nested structures, matching pairs, expression evaluation (`#20`, `#150`, `#155`).
- **Monotonic Stack**: "Next greater/smaller element", "days until warmer", "largest rectangle" (`#739`, `#84`).
- **Linked List**: Dummy head node eliminates head-null edge cases; Fast/Slow finds midpoint or cycle (`#141`, `#143`, `#19`).
- **Cache Design**: `#146 LRU Cache` and `#460 LFU Cache` are top-5 most asked 5-YoE coding questions!

---

## Curated 5-YoE Problems

| LC # | Problem | Difficulty | Key Trick | Optimal Time / Space |
| :--- | :--- | :--- | :--- | :--- |
| 20 | Valid Parentheses | Easy | Stack + closing->opening dict | `O(N)` / `O(N)` |
| 155 | Min Stack | Medium | Store `(val, current_min)` tuples on stack | `O(1)` all ops |
| 150 | Evaluate Reverse Polish Notation | Medium | Truncate division toward zero via `int(a / b)`! | `O(N)` / `O(N)` |
| 739 | Daily Temperatures | Medium | Decreasing monotonic stack of indices | `O(N)` / `O(N)` |
| 84 | Largest Rectangle in Histogram | Hard | Increasing stack + sentinel `0` at end to flush | `O(N)` / `O(N)` |
| 206 | Reverse Linked List | Easy | Iterative `prev, cur` swap | `O(N)` / `O(1)` |
| 21 | Merge Two Sorted Lists | Easy | Dummy node tail pointer | `O(N+M)` / `O(1)` |
| 141 | Linked List Cycle | Easy | Floyd's tortoise & hare | `O(N)` / `O(1)` |
| 143 | Reorder List | Medium | Find mid + reverse 2nd half + zip-merge | `O(N)` / `O(1)` |
| 19 | Remove Nth Node From End | Medium | Dummy + `fast` ahead by `n + 1` steps | `O(N)` / `O(1)` |
| 23 | Merge K Sorted Lists | Hard | Min-heap with `(node.val, tie_idx, node)` | `O(N log K)` / `O(K)` |
| 25 | Reverse Nodes in k-Group | Hard | Check `k` nodes exist before reversing group | `O(N)` / `O(1)` |
| 146 | LRU Cache | Medium | Custom Doubly-Linked List + Dict (or `OrderedDict`) | `O(1)` get & put |
| 460 | LFU Cache | Hard | `key -> (val, freq)` + `freq -> OrderedDict` + `min_freq` | `O(1)` get & put |

---

## Senior Follow-Up Questions
1. **#146 LRU Cache**: *"Don't use `OrderedDict` — implement the doubly-linked list yourself, and explain how you'd make it thread-safe for a high-read web service."*
   - Both custom DLL and `OrderedDict` are shown in `solutions.py`! For concurrency: `RLock` for simplicity, or sharded buckets (e.g. 16 shards keyed by `hash(key) % 16`, each with its own lock) to cut contention 16x!
2. **#23 Merge K Sorted Lists**: *"What if the lists are too big for memory (external merge sort on disk)?"*
   - Stream chunks using Python generators + `heapq.merge(*iterators, key=...)`!
