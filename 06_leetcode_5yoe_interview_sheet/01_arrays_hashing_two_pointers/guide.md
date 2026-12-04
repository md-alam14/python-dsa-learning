# 01. Arrays, Hashing, Prefix Sum & Two Pointers

## Pattern Recognition Cues
- **Hash Map / Set**: Unsorted array asking for complement, grouping, deduplication, or `O(1)` membership (`#1`, `#49`, `#128`).
- **Prefix Sum + Hash Map**: Contiguous subarray sum with **negative numbers** (`#560`).
- **Prefix/Suffix Products**: Product without division (`#238`).
- **Bucket Sort**: Top-K frequent elements in linear `O(N)` time (`#347`).
- **Two Pointers**: Sorted array (or sort first) for pair/triplet sums (`#15`), shrinking container (`#11`), 3-way partition (`#75`), or trapping water (`#42`).

---

## Curated 5-YoE Problems

| LC # | Problem | Difficulty | Key Trick | Optimal Time / Space |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Two Sum | Easy | Store `val -> idx` while scanning | `O(N)` / `O(N)` |
| 49 | Group Anagrams | Medium | Key by 26-element `tuple(count)` instead of sorting each string | `O(N * K)` / `O(N * K)` |
| 128 | Longest Consecutive Sequence | Medium | Put in `set`; only start counting when `x - 1 not in set` | `O(N)` / `O(N)` |
| 238 | Product of Array Except Self | Medium | Left prefix pass + right suffix scalar pass into output array | `O(N)` / `O(1)` extra |
| 347 | Top K Frequent Elements | Medium | Bucket array indexed by frequency `1..N` (beats `O(N log k)` heap!) | `O(N)` / `O(N)` |
| 560 | Subarray Sum Equals K | Medium | `prefix_counts[0] = 1`; add `prefix_counts[prefix - k]` | `O(N)` / `O(N)` |
| 15 | 3Sum | Medium | Sort + fix `i` (skip dups) + two pointers (skip dups) | `O(N^2)` / `O(1)` extra |
| 11 | Container With Most Water | Medium | Move the shorter wall inward (moving taller wall can only shrink area) | `O(N)` / `O(1)` |
| 42 | Trapping Rain Water | Hard | Two pointers tracking `left_max` and `right_max`; advance smaller side | `O(N)` / `O(1)` |
| 75 | Sort Colors | Medium | Dutch National Flag 3-way partition (`low, mid, high`) | `O(N)` / `O(1)` |

---

## Senior (5-YoE) Follow-Up Questions
1. **#347 Top K Frequent Elements**: *"What if the stream doesn't fit in memory (distributed logs across 50 servers)?"*
   - Count-Min Sketch for approximate heavy hitters, or MapReduce local `Counter` -> merge top-K via min-heap per shard.
2. **#128 Longest Consecutive Sequence**: *"Why is the nested `while x + length in num_set` still `O(N)`?"*
   - Because the `if x - 1 not in num_set` guard ensures each element is visited at most twice (once in the outer loop, once in a streak).
3. **#49 Group Anagrams**: *"What if strings contain arbitrary Unicode characters instead of lowercase ASCII?"*
   - Use `tuple(sorted(Counter(s).items()))` or `"".join(sorted(s))`.
