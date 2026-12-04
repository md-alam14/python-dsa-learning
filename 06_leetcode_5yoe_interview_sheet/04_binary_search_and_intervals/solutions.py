"""LeetCode 5-YoE Module 04: Binary Search & Intervals."""  # _purpose: Module docstring for binary search variants & interval algorithms.

import bisect  # _purpose: Standard library binary search supporting `key=` in Python 3.10+.
from collections import defaultdict  # _purpose: Auto-creates empty lists for each key in `TimeMap`.
import heapq  # _purpose: Min-heap tracking earliest-ending meeting room.
import math  # _purpose: Provides `math.inf` for median boundary sentinels.
import unittest  # _purpose: Standard unit test runner.


def binary_search(nums: list[int], target: int) -> int:  # _purpose: LC #704 — Standard exact binary search in sorted `nums`.
    l, r = 0, len(nums) - 1  # _purpose: Inclusive search range `[l, r]`.
    while l <= r:  # _purpose: Loop while range is non-empty (`l == r` is still valid!).
        mid = l + (r - l) // 2  # _purpose: Midpoint index avoiding overflow (good habit from C++/Java).
        if nums[mid] == target:  # _purpose: Exact match found.
            return mid  # _purpose: Return index immediately.
        if nums[mid] < target:  # _purpose: Target must lie strictly to the right of `mid`.
            l = mid + 1  # _purpose: Discard left half including `mid`.
        else:  # _purpose: Target must lie strictly to the left of `mid`.
            r = mid - 1  # _purpose: Discard right half including `mid`.
    return -1  # _purpose: Target not found in `nums`.


def find_min_rotated(nums: list[int]) -> int:  # _purpose: LC #153 — Find minimum in rotated sorted array (distinct values).
    l, r = 0, len(nums) - 1  # _purpose: Search range `[l, r]`.
    while l < r:  # _purpose: Converge `l == r` onto the single minimum element.
        mid = l + (r - l) // 2  # _purpose: Check middle element against rightmost element `nums[r]`.
        if nums[mid] > nums[r]:  # _purpose: Rotation pivot (and minimum) MUST lie strictly to the right of `mid`.
            l = mid + 1  # _purpose: Move `l` past `mid`.
        else:  # _purpose: `nums[mid] <= nums[r]`, so right half `[mid..r]` is sorted and `mid` itself could be the min!
            r = mid  # _purpose: Keep `mid` inside `[l, r]`.
    return nums[l]  # _purpose: `l == r` points to the minimum value.


def search_rotated(nums: list[int], target: int) -> int:  # _purpose: LC #33 — Search `target` in rotated sorted array.
    l, r = 0, len(nums) - 1  # _purpose: Inclusive search bounds.
    while l <= r:  # _purpose: Standard binary search loop.
        mid = l + (r - l) // 2  # _purpose: Compute midpoint.
        if nums[mid] == target:  # _purpose: Found target at `mid`.
            return mid  # _purpose: Return index.
        if nums[l] <= nums[mid]:  # _purpose: Left half `[l..mid]` is guaranteed normally sorted (no pivot inside it).
            if nums[l] <= target < nums[mid]:  # _purpose: Check if `target` lies inside that sorted left range.
                r = mid - 1  # _purpose: Search left half.
            else:  # _purpose: Otherwise `target` must be in the right half.
                l = mid + 1  # _purpose: Search right half.
        else:  # _purpose: Right half `[mid..r]` is guaranteed normally sorted.
            if nums[mid] < target <= nums[r]:  # _purpose: Check if `target` lies inside that sorted right range.
                l = mid + 1  # _purpose: Search right half.
            else:  # _purpose: Otherwise `target` must be in the left half.
                r = mid - 1  # _purpose: Search left half.
    return -1  # _purpose: Target absent.


def min_eating_speed(piles: list[int], h: int) -> int:  # _purpose: LC #875 — Binary Search on Answer (`k` bananas/hour).
    lo, hi = 1, max(piles)  # _purpose: Minimum possible speed is 1; `max(piles)` finishes each pile in 1 hr (fastest needed).
    while lo < hi:  # _purpose: Find smallest `k` where `hours_needed(k) <= h`.
        mid = lo + (hi - lo) // 2  # _purpose: Candidate eating speed `mid`.
        hours = sum((p + mid - 1) // mid for p in piles)  # _purpose: Integer ceiling `ceil(p / mid)` without floats!
        if hours <= h:  # _purpose: Speed `mid` is fast enough -> try smaller speeds (keeping `mid`).
            hi = mid  # _purpose: Narrow upper bound to `mid`.
        else:  # _purpose: Too slow -> must eat strictly faster than `mid`.
            lo = mid + 1  # _purpose: Raise lower bound to `mid + 1`.
    return lo  # _purpose: `lo == hi` is the minimum feasible eating speed.


def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:  # _purpose: LC #4 — Median of two sorted arrays in O(log min(M,N)).
    a, b = nums1, nums2  # _purpose: Alias input arrays.
    if len(a) > len(b):  # _purpose: Always binary-search on the SHORTER array `a` to guarantee valid partition indices in `b`.
        a, b = b, a  # _purpose: Swap so `len(a) <= len(b)`.
    total = len(a) + len(b)  # _purpose: Combined length.
    half = total // 2  # _purpose: Number of elements that belong in the combined left partition.
    l, r = 0, len(a) - 1  # _purpose: Binary search cut index `i` in `a` (can go to `-1` meaning 0 elements from `a`).
    while True:  # _purpose: A valid partition is mathematically guaranteed to exist.
        i = (l + r) // 2  # _purpose: Last index taken from `a` into left half (`i + 1` elements from `a`).
        j = half - i - 2  # _purpose: Last index taken from `b` so `(i + 1) + (j + 1) == half`.
        a_left = a[i] if i >= 0 else -math.inf  # _purpose: Left boundary of `a` (use `-inf` if empty).
        a_right = a[i + 1] if i + 1 < len(a) else math.inf  # _purpose: Right boundary of `a` (use `+inf` if exhausted).
        b_left = b[j] if j >= 0 else -math.inf  # _purpose: Left boundary of `b`.
        b_right = b[j + 1] if j + 1 < len(b) else math.inf  # _purpose: Right boundary of `b`.

        if a_left <= b_right and b_left <= a_right:  # _purpose: Partition is valid when every left element <= every right element!
            if total % 2:  # _purpose: Odd total length -> median is the first element of the right half.
                return float(min(a_right, b_right))  # _purpose: Return smallest element on right side.
            return (max(a_left, b_left) + min(a_right, b_right)) / 2.0  # _purpose: Even total length -> average of middle two.
        if a_left > b_right:  # _purpose: Took too many elements from `a` -> move `a` cut left.
            r = i - 1  # _purpose: Shrink `r`.
        else:  # _purpose: Took too few elements from `a` -> move `a` cut right.
            l = i + 1  # _purpose: Advance `l`.


class TimeMap:  # _purpose: LC #981 — Versioned key-value store supporting `get(key, timestamp)` at `<= timestamp`.
    def __init__(self) -> None:  # _purpose: Store per-key chronologically appended `(timestamp, value)` pairs.
        self._store: dict[str, list[tuple[int, str]]] = defaultdict(list)  # _purpose: `key -> sorted list of (ts, val)`.

    def set(self, key: str, value: str, timestamp: int) -> None:  # _purpose: Append new timestamped value in O(1) (timestamps strictly increase).
        self._store[key].append((timestamp, value))  # _purpose: Keep list sorted naturally without re-sorting.

    def get(self, key: str, timestamp: int) -> str:  # _purpose: Binary search largest `ts <= timestamp` in O(log N).
        entries = self._store.get(key)  # _purpose: Look up key's history list without mutating `self._store`.
        if not entries:  # _purpose: Unknown key returns empty string.
            return ""  # _purpose: Miss return value.
        idx = bisect.bisect_right(entries, timestamp, key=lambda item: item[0])  # _purpose: First index where `entry.ts > timestamp`.
        return entries[idx - 1][1] if idx > 0 else ""  # _purpose: `idx - 1` is the latest entry with `ts <= timestamp` (if `idx > 0`).


def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:  # _purpose: LC #56 — Merge all overlapping intervals.
    if not intervals:  # _purpose: Guard empty input.
        return []  # _purpose: Nothing to merge.
    intervals = sorted(intervals, key=lambda x: x[0])  # _purpose: Sort by interval start time in O(N log N).
    merged = [intervals[0][:]]  # _purpose: Copy first interval so we don't mutate caller's input list!
    for s, e in intervals[1:]:  # _purpose: Scan remaining intervals in start-time order.
        if s <= merged[-1][1]:  # _purpose: Overlaps with last merged interval (`start <= prev_end`).
            merged[-1][1] = max(merged[-1][1], e)  # _purpose: Extend end time to cover both intervals.
        else:  # _purpose: Disjoint interval.
            merged.append([s, e])  # _purpose: Start a new merged interval.
    return merged  # _purpose: Return merged intervals.


def insert_interval(intervals: list[list[int]], new_interval: list[int]) -> list[list[int]]:  # _purpose: LC #57 — Insert into sorted disjoint intervals in O(N).
    res: list[list[int]] = []  # _purpose: Output list of disjoint sorted intervals.
    i, n = 0, len(intervals)  # _purpose: Cursor `i` and total count `n`.
    ns, ne = new_interval  # _purpose: Unpack start and end of `new_interval`.
    while i < n and intervals[i][1] < ns:  # _purpose: Phase 1: append all intervals ending strictly BEFORE `new_interval` starts.
        res.append(intervals[i])  # _purpose: No overlap possible.
        i += 1  # _purpose: Advance cursor.
    while i < n and intervals[i][0] <= ne:  # _purpose: Phase 2: merge all intervals overlapping `[ns, ne]`.
        ns = min(ns, intervals[i][0])  # _purpose: Expand merged start earlier if needed.
        ne = max(ne, intervals[i][1])  # _purpose: Expand merged end later if needed.
        i += 1  # _purpose: Consume overlapped interval.
    res.append([ns, ne])  # _purpose: Emit the single merged interval.
    res.extend(intervals[i:])  # _purpose: Phase 3: append remaining intervals starting strictly AFTER `ne`.
    return res  # _purpose: Return result.


def min_meeting_rooms(intervals: list[list[int]]) -> int:  # _purpose: LC #253 — Minimum simultaneous conference rooms required.
    if not intervals:  # _purpose: Zero meetings need zero rooms.
        return 0  # _purpose: Return 0.
    intervals = sorted(intervals, key=lambda x: x[0])  # _purpose: Process meetings in chronological start-time order.
    end_heap: list[int] = []  # _purpose: Min-heap storing end times of currently occupied rooms.
    for s, e in intervals:  # _purpose: Check each meeting `[s, e]`.
        if end_heap and end_heap[0] <= s:  # _purpose: If the earliest-finishing room freed up at or before `s`, reuse it!
            heapq.heappop(end_heap)  # _purpose: Free that room.
        heapq.heappush(end_heap, e)  # _purpose: Occupy a room until end time `e`.
    return len(end_heap)  # _purpose: Peak simultaneous rooms == final heap size.


def erase_overlap_intervals(intervals: list[list[int]]) -> int:  # _purpose: LC #435 — Min removals to make intervals non-overlapping.
    if not intervals:  # _purpose: Empty input needs 0 removals.
        return 0  # _purpose: Return 0.
    intervals = sorted(intervals, key=lambda x: x[1])  # _purpose: GREEDY KEY: Sort by END time so kept intervals leave max space for later ones!
    removals = 0  # _purpose: Count overlapping intervals we discard.
    prev_end = intervals[0][1]  # _purpose: End time of the last kept interval.
    for s, e in intervals[1:]:  # _purpose: Check each subsequent interval.
        if s < prev_end:  # _purpose: Starts before previous ended -> overlap! Discard this one (since its end `e >= prev_end`).
            removals += 1  # _purpose: Increment removal counter.
        else:  # _purpose: Non-overlapping -> keep it and update `prev_end`.
            prev_end = e  # _purpose: Advance end marker.
    return removals  # _purpose: Return minimum removals needed.


class TestModule04(unittest.TestCase):  # _purpose: Unit tests for Module 04 binary search & intervals.
    def test_binary_search_variants(self):  # _purpose: Verify exact, rotated, BS-on-answer, and median of two sorted arrays.
        self.assertEqual(binary_search([-1, 0, 3, 5, 9, 12], 9), 4)  # _purpose: `9` is at index 4.
        self.assertEqual(find_min_rotated([3, 4, 5, 1, 2]), 1)  # _purpose: Minimum rotated value is `1`.
        self.assertEqual(search_rotated([4, 5, 6, 7, 0, 1, 2], 0), 4)  # _purpose: `0` is at index 4.
        self.assertEqual(search_rotated([4, 5, 6, 7, 0, 1, 2], 3), -1)  # _purpose: `3` is absent.
        self.assertEqual(min_eating_speed([3, 6, 7, 11], 8), 4)  # _purpose: Speed 4 eats `[3,6,7,11]` in `1+2+2+3 = 8` hours.
        self.assertEqual(find_median_sorted_arrays([1, 3], [2]), 2.0)  # _purpose: Combined `[1,2,3]` median is 2.0.
        self.assertEqual(find_median_sorted_arrays([1, 2], [3, 4]), 2.5)  # _purpose: Combined `[1,2,3,4]` median is 2.5.

    def test_time_map(self):  # _purpose: Verify TimeMap exact, earlier-ts, and missing-ts lookups.
        tm = TimeMap()  # _purpose: Create TimeMap instance.
        tm.set("foo", "bar", 1)  # _purpose: Set `foo="bar"` at `t=1`.
        self.assertEqual(tm.get("foo", 1), "bar")  # _purpose: Exact timestamp `t=1` returns `"bar"`.
        self.assertEqual(tm.get("foo", 3), "bar")  # _purpose: `t=3` falls back to latest `t <= 3` (`t=1`).
        tm.set("foo", "bar2", 4)  # _purpose: Set `foo="bar2"` at `t=4`.
        self.assertEqual(tm.get("foo", 4), "bar2")  # _purpose: `t=4` returns `"bar2"`.
        self.assertEqual(tm.get("foo", 0), "")  # _purpose: `t=0` has no earlier entry -> `""`.

    def test_intervals(self):  # _purpose: Verify interval merge, insert, meeting rooms, and overlap removal.
        self.assertEqual(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]), [[1, 6], [8, 10], [15, 18]])  # _purpose: `[1,3]` and `[2,6]` merge.
        self.assertEqual(insert_interval([[1, 3], [6, 9]], [2, 5]), [[1, 5], [6, 9]])  # _purpose: `[2,5]` merges into `[1,3]`.
        self.assertEqual(min_meeting_rooms([[0, 30], [5, 10], [15, 20]]), 2)  # _purpose: `[0,30]` overlaps both `[5,10]` and `[15,20]`, needing 2 rooms.
        self.assertEqual(erase_overlap_intervals([[1, 2], [2, 3], [3, 4], [1, 3]]), 1)  # _purpose: Removing `[1,3]` leaves 3 disjoint intervals.


if __name__ == "__main__":  # _purpose: Direct script execution guard.
    unittest.main()  # _purpose: Run all Module 04 tests.
