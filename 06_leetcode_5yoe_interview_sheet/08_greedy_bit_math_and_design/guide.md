# 08. Greedy, Bitwise Manipulation & Senior Design Coding

## Pattern Recognition Cues
- **Greedy**: Local optimal choice provably leads to global optimum (`#53` Kadane, `#55`/`#45` Jump Game, `#134` Gas Station).
- **Bitwise**: `x ^ x = 0`, `x & (x - 1)` clears lowest set bit (`#136`, `#191`, `#338`), 32-bit masked carry addition (`#371`).
- **O(1) Data Structure & In-Memory Systems**: `#380 Insert Delete GetRandom O(1)` and `#588 Design In-Memory File System` — heavily asked in 5-YoE product/backend rounds!

---

## Curated 5-YoE Problems

| LC # | Problem | Difficulty | Key Trick | Optimal Time / Space |
| :--- | :--- | :--- | :--- | :--- |
| 53 | Maximum Subarray | Medium | Kadane: `cur = max(x, cur + x)` | `O(N)` / `O(1)` |
| 55 | Jump Game | Medium | Track `farthest = max(farthest, i + jump)` | `O(N)` / `O(1)` |
| 45 | Jump Game II | Medium | Greedy BFS levels (`cur_end`, `farthest`) | `O(N)` / `O(1)` |
| 134 | Gas Station | Medium | If `sum(gas) >= sum(cost)`, reset `start = i + 1` whenever tank `< 0` | `O(N)` / `O(1)` |
| 136 | Single Number | Easy | XOR fold | `O(N)` / `O(1)` |
| 191 | Number of 1 Bits | Easy | Kernighan's `n &= n - 1` | `O(popcount)` / `O(1)` |
| 338 | Counting Bits | Easy | `dp[i] = dp[i >> 1] + (i & 1)` | `O(N)` / `O(N)` |
| 371 | Sum of Two Integers | Medium | Python `0xFFFFFFFF` mask bitwise adder | `O(1)` |
| 380 | Insert Delete GetRandom O(1) | Medium | `list` + `dict[val -> idx]`; swap removed element with last! | `O(1)` avg all ops |
| 588 | Design In-Memory File System | Hard | Directory Trie node (`dirs` / `files` or unified `_FSNode`) | `O(path_len)` |

---

## Senior Follow-Up Questions
1. **#380 RandomizedSet**: *"What if duplicates are allowed (#381)?"*
   - Store `dict[val -> set[int]]` of indices; pop an arbitrary index from the set, swap with `arr[-1]`, and update `arr[-1]`'s index set carefully (handling the edge case where the popped index IS `len(arr) - 1`!).
2. **#588 In-Memory File System**: *"How would you support permissions, symlinks, or concurrent readers/writers?"*
   - Reader-writer lock per directory inode or path-ordered lock acquisition to prevent deadlocks on `mv`!
