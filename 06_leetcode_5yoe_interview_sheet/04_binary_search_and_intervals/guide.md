# 04. Binary Search & Intervals

## Pattern Recognition Cues
- **Binary Search**: Sorted array, rotated sorted array, or **monotonic feasibility predicate** (`minimax` / `koko eating bananas` / `capacity to ship packages`).
- **Intervals**: Overlapping ranges, merging, insertion, greedy room/meeting scheduling, sweep-line (`+1 / -1` timestamps).

---

## Curated 5-YoE Problems

| LC # | Problem | Difficulty | Key Trick | Optimal Time / Space |
| :--- | :--- | :--- | :--- | :--- |
| 704 | Binary Search | Easy | Standard inclusive `l <= r` | `O(log N)` / `O(1)` |
| 153 | Find Minimum in Rotated Sorted Array | Medium | Compare `nums[mid]` with `nums[r]` | `O(log N)` / `O(1)` |
| 33 | Search in Rotated Sorted Array | Medium | Identify which half `[l..mid]` or `[mid..r]` is sorted | `O(log N)` / `O(1)` |
| 875 | Koko Eating Bananas | Medium | Binary search on eating speed `[1, max(piles)]` | `O(N log M)` / `O(1)` |
| 4 | Median of Two Sorted Arrays | Hard | Binary search partition on smaller array | `O(log min(M,N))` / `O(1)` |
| 981 | Time Based Key-Value Store | Medium | `defaultdict(list)` + `bisect_right` on `(timestamp, value)` | `O(1)` set, `O(log N)` get |
| 56 | Merge Intervals | Medium | Sort by `start`; extend `merged[-1][1]` | `O(N log N)` / `O(N)` |
| 57 | Insert Interval | Medium | Collect before -> merge overlaps -> append rest (`O(N)`) | `O(N)` / `O(N)` |
| 253 | Meeting Rooms II | Medium | Separate sorted `starts` & `ends` two-pointer sweep (or min-heap) | `O(N log N)` / `O(N)` |
| 435 | Non-overlapping Intervals | Medium | **Sort by END time** (greedy earliest-finish keeps max room!) | `O(N log N)` / `O(1)` |

---

## Senior Follow-Up Questions
1. **#981 Time Based KV Store**: *"What if timestamps don't arrive strictly in order, or you get 1M writes/sec for one hot key?"*
   - Out-of-order timestamps -> balanced BST / skiplist (`sortedcontainers.SortedDict`) or LSM-tree memtable + SSTable compaction.
2. **#253 Meeting Rooms II**: *"Also return WHICH room each meeting is assigned to!"*
   - Instead of two separate arrays, use a min-heap of `(end_time, room_id)`. Pop if `heap[0][0] <= start` and reuse `room_id`, else allocate a new `room_id`.
