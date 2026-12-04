# 02. Sliding Window

## Pattern Recognition Cues
- **Contiguous** subarray or substring optimization (`longest`, `shortest`, `count`, `maximum`).
- Monotonicity property: expanding `right` grows/adds elements; shrinking `left` restores validity.
- **Warning**: If array has negative numbers and condition is exact sum (`== k`), Sliding Window FAILS -> use Prefix Sum + Hash Map!

---

## Curated 5-YoE Problems

| LC # | Problem | Difficulty | Key Trick | Optimal Time / Space |
| :--- | :--- | :--- | :--- | :--- |
| 121 | Best Time to Buy and Sell Stock | Easy | Track running `min_price` and `max_profit` | `O(N)` / `O(1)` |
| 3 | Longest Substring Without Repeating Chars | Medium | Store `last_index[ch]`; jump `left = max(left, last_index[ch] + 1)` | `O(N)` / `O(min(N, A))` |
| 424 | Longest Repeating Character Replacement | Medium | Window valid when `(r - l + 1) - max_freq <= k`; `max_freq` never needs to shrink! | `O(N)` / `O(1)` (26 chars) |
| 567 | Permutation in String | Medium | Fixed window of size `len(s1)` tracking `matches == 26` | `O(N)` / `O(1)` |
| 76 | Minimum Window Substring | Hard | Track `need` counts and `formed == required` before shrinking `left` | `O(N + M)` / `O(M)` |
| 239 | Sliding Window Maximum | Hard | Decreasing monotonic `deque` of indices; pop expired `dq[0] <= i - k` | `O(N)` / `O(k)` |

---

## Senior Follow-Up Questions
1. **#424 Character Replacement**: *"Why don't we decrement `max_freq` when shrinking `left`?"*
   - We only care about finding a window **larger** than the best found so far. A larger valid window requires a strictly larger `max_freq`, so keeping `max_freq` monotonic preserves optimality in `O(N)`.
2. **#239 Sliding Window Maximum**: *"What if `k` changes dynamically per element (variable window) or data arrives out of order?"*
   - Out-of-order / arbitrary range max -> Segment Tree or Sparse Table; online FIFO with max -> Monotonic deque / two-stack queue.
