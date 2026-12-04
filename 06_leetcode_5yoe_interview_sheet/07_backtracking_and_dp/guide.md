# 07. Backtracking & Dynamic Programming

## Pattern Recognition Cues
- **Backtracking**: Return ALL valid configurations (`N <= 20`), subsets, permutations, board paths.
- **1D DP**: Linear decisions (`#70`, `#198`, `#213`), unbounded min-coins (`#322`), word segmentation (`#139`), LIS (`#300`).
- **2D / String DP**: Two sequences (`#1143` LCS, `#72` Edit Distance).
- **0/1 Knapsack**: Subset sum / partition (`#416` — iterate target **backwards** in 1D!).
- **Interval DP**: Choose last step inside `[l, r]` (`#312` Burst Balloons).

---

## Curated 5-YoE Problems

| LC # | Problem | Difficulty | Key Trick | Optimal Time / Space |
| :--- | :--- | :--- | :--- | :--- |
| 78 | Subsets | Medium | Choose / explore / unchoose from `start` | `O(N * 2^N)` |
| 39 | Combination Sum | Medium | Pass `i` (not `i+1`) to allow reuse | `O(2^T)` |
| 46 | Permutations | Medium | `used` boolean list | `O(N * N!)` |
| 79 | Word Search | Medium | In-place board mark + frequency pre-check | `O(R*C*3^L)` |
| 51 | N-Queens | Hard | Track `cols`, `diag1 (r-c)`, `diag2 (r+c)` sets | `O(N!)` |
| 70 | Climbing Stairs | Easy | Two rolling vars `a, b` | `O(N)` / `O(1)` |
| 198 | House Robber | Medium | `rob1, rob2 = rob2, max(rob2, rob1 + x)` | `O(N)` / `O(1)` |
| 213 | House Robber II | Medium | `max(rob(nums[:-1]), rob(nums[1:]))` | `O(N)` / `O(1)` |
| 322 | Coin Change | Medium | Bottom-up `dp[amt]` forward loop | `O(N * A)` / `O(A)` |
| 139 | Word Break | Medium | `dp[i]` true if any `dp[j]` and `s[j:i] in word_set` | `O(N^2)` / `O(N)` |
| 300 | Longest Increasing Subsequence | Medium | Patience sorting (`tails` + `bisect_left`) | `O(N log N)` / `O(N)` |
| 1143 | Longest Common Subsequence | Medium | Space-optimized 1D rolling row | `O(M*N)` / `O(min(M,N))` |
| 72 | Edit Distance | Hard | Insert / Delete / Replace 2D -> 1D DP | `O(M*N)` / `O(N)` |
| 416 | Partition Equal Subset Sum | Medium | Bitset (`bits |= bits << x`) or 1D backward DP! | `O(N * S)` / `O(S)` |
| 312 | Burst Balloons | Hard | Think of the **LAST** balloon `k` burst in `(l, r)` | `O(N^3)` / `O(N^2)` |

---

## Senior Follow-Up Questions
1. **#300 LIS**: *"Upgrade `O(N^2)` DP to `O(N log N)` and reconstruct the actual subsequence."*
   - Maintain `tails` + `parent` pointers per index so you backtrack from the final element of `tails`!
2. **#139 Word Break**: *"What if the dictionary has 100k words and `s` is 10k chars?"*
   - Cap inner loop at `max_word_len` (or store dictionary in a Trie and walk backward/forward) so each index checks at most `max_word_len` transitions.
