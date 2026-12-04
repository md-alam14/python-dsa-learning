"""Runnable exercises & tests for Module 04: Python Patterns for DSA."""  # _purpose: Module docstring for Python stdlib DSA tools & idioms.

import bisect  # _purpose: Binary search helpers (`bisect_left`, `bisect_right`) on sorted lists.
from collections import Counter, OrderedDict, defaultdict, deque  # _purpose: Core DSA containers: O(1) freq map, LRU dict, auto-init dict, O(1) double-ended queue.
from functools import cache, cmp_to_key  # _purpose: Memoization decorator for DP and custom comparator adapter for sorting.
import heapq  # _purpose: Binary min-heap operations (`heappush`, `heappop`, `heapify`).
import itertools  # _purpose: C-speed iterator utilities (`accumulate`, `pairwise`, etc.).
import unittest  # _purpose: Standard library unit testing framework.


def sliding_window_max_lazy_heap(nums: list[int], k: int) -> list[int]:  # _purpose: Find max of every size-`k` window using a max-heap + lazy deletion.
    """Demonstrates max-heap + lazy deletion pattern."""  # _purpose: Explain pattern used when removing arbitrary elements from a heap.
    if not nums or k == 0:  # _purpose: Edge case guard: empty array or zero window size returns empty result.
        return []  # _purpose: Nothing to slide over.
    heap: list[tuple[int, int]] = []  # _purpose: Store `(-val, index)` tuples so Python's min-heap behaves like a max-heap.
    res: list[int] = []  # _purpose: Collect maximum of each complete window.
    for i, val in enumerate(nums):  # _purpose: Walk right boundary `i` across `nums`.
        heapq.heappush(heap, (-val, i))  # _purpose: Push negated value + index onto heap in O(log N).
        if i >= k - 1:  # _purpose: Once we have seen at least `k` elements, the window `[i-k+1 .. i]` is full.
            while heap[0][1] <= i - k:  # _purpose: Lazy deletion: discard top elements whose indices already slid out of the window.
                heapq.heappop(heap)  # _purpose: Pop stale out-of-window maximum.
            res.append(-heap[0][0])  # _purpose: Negate back the valid heap root to recover the true window maximum.
    return res  # _purpose: Return all window maxima.


def add_32bit(a: int, b: int) -> int:  # _purpose: Add two signed 32-bit integers using bitwise logic only (`+` forbidden).
    """Bitwise addition handling Python arbitrary-precision negative ints."""  # _purpose: Explain why 0xFFFFFFFF masking is required in Python.
    mask = 0xFFFFFFFF  # _purpose: 32 one-bits (`2^32 - 1`) to simulate fixed 32-bit wrap-around in Python.
    max_int = 0x7FFFFFFF  # _purpose: Largest positive signed 32-bit integer (`2^31 - 1`); anything larger represents negative two's complement.
    while b != 0:  # _purpose: Repeat until there is no carry left to add.
        carry = ((a & b) << 1) & mask  # _purpose: Bits where both `a` and `b` are 1 generate a carry shifted left by 1, masked to 32 bits.
        a = (a ^ b) & mask  # _purpose: XOR computes sum without carries, masked to 32 bits.
        b = carry  # _purpose: Next iteration adds the carries into `a`.
    return a if a <= max_int else ~(a ^ mask)  # _purpose: If sign bit (bit 31) is set, convert 32-bit unsigned bits back into Python negative int.


def largest_number(nums: list[int]) -> str:  # _purpose: Arrange non-negative integers so their concatenation forms the largest number.
    strs = [str(n) for n in nums]  # _purpose: Convert every integer to string for concatenation comparisons.
    strs.sort(key=cmp_to_key(lambda a, b: -1 if a + b > b + a else (1 if a + b < b + a else 0)))  # _purpose: Put `a` before `b` if `"ab" > "ba"`.
    return "0" if strs[0] == "0" else "".join(strs)  # _purpose: Guard against `[0, 0]` returning `"00"` instead of `"0"`.


class TestPythonDSAPatterns(unittest.TestCase):  # _purpose: Verify every stdlib DSA pattern works as expected.
    def test_deque_and_counter(self):  # _purpose: Verify `deque` O(1) left ops and `Counter` frequency equality.
        q = deque([1, 2, 3])  # _purpose: Initialize deque with 3 elements.
        q.appendleft(0)  # _purpose: Prepend `0` at front in O(1) time.
        self.assertEqual(q.popleft(), 0)  # _purpose: Pop from front in O(1) time (unlike `list.pop(0)` which is O(N)).
        self.assertEqual(Counter("anagram"), Counter("nagaram"))  # _purpose: Two strings are anagrams iff their `Counter` maps are equal.

    def test_ordered_dict_lru_ops(self):  # _purpose: Show how `OrderedDict` powers O(1) LRU cache operations.
        od = OrderedDict([("a", 1), ("b", 2), ("c", 3)])  # _purpose: Insert keys in order: `a` (oldest) -> `b` -> `c` (newest).
        od.move_to_end("a")  # _purpose: Mark `"a"` as most recently used in O(1); now `"b"` is oldest!
        key, val = od.popitem(last=False)  # _purpose: Evict the least recently used item (`last=False` pops from front).
        self.assertEqual((key, val), ("b", 2))  # _purpose: Confirm `"b"` was evicted.

    def test_bisect_bounds(self):  # _purpose: Verify `bisect_left` (first `>= x`) and `bisect_right` (first `> x`).
        arr = [1, 2, 2, 2, 5]  # _purpose: Sorted array with duplicate `2`s at indices 1, 2, 3.
        self.assertEqual(bisect.bisect_left(arr, 2), 1)  # _purpose: Lower bound of `2` is index 1.
        self.assertEqual(bisect.bisect_right(arr, 2), 4)  # _purpose: Upper bound of `2` is index 4 (count of `2`s = `4 - 1 = 3`).

    def test_lazy_heap_sliding_max(self):  # _purpose: Test sliding window maximum with lazy heap.
        self.assertEqual(sliding_window_max_lazy_heap([1, 3, -1, -3, 5, 3, 6, 7], 3), [3, 3, 5, 5, 6, 7])  # _purpose: Compare against expected window maxima.

    def test_itertools_accumulate_and_pairwise(self):  # _purpose: Test prefix sums via `accumulate` and adjacent pairs via `pairwise`.
        self.assertEqual(list(itertools.accumulate([1, 2, 3], initial=0)), [0, 1, 3, 6])  # _purpose: `initial=0` builds standard `prefix[0]=0` array.
        self.assertEqual(list(itertools.pairwise([10, 20, 30])), [(10, 20), (20, 30)])  # _purpose: Cleanly iterate `(a[i], a[i+1])` pairs.

    def test_32bit_bitwise_add(self):  # _purpose: Test bitwise addition with negative numbers.
        self.assertEqual(add_32bit(5, -8), -3)  # _purpose: Positive + larger negative yields `-3`.
        self.assertEqual(add_32bit(-1, 1), 0)  # _purpose: Wrapping `0xFFFFFFFF + 1` yields `0`.

    def test_cmp_to_key_largest_number(self):  # _purpose: Test custom concatenation comparator.
        self.assertEqual(largest_number([3, 30, 34, 5, 9]), "9534330")  # _purpose: `"3"` comes before `"30"` because `"330" > "303"`.
        self.assertEqual(largest_number([0, 0]), "0")  # _purpose: All zeros collapse to `"0"`.

    def test_2d_grid_independent_rows(self):  # _purpose: Prove list comprehension builds independent rows (avoiding `[[0]*n]*m` bug).
        grid = [[0] * 3 for _ in range(2)]  # _purpose: Create 2 independent 3-element lists.
        grid[0][1] = 7  # _purpose: Modify row 0, col 1.
        self.assertEqual(grid[1][1], 0)  # _purpose: Confirm row 1, col 1 remained untouched (`0`).

    def test_local_cache_inside_function(self):  # _purpose: Show safe scoped `@cache` inside a wrapper function.
        def fib(n: int) -> int:  # _purpose: Outer function isolating the cache per call if needed.
            @cache  # _purpose: Memoize `dp(k)` in O(1) dict lookup so Fibonacci runs in O(n) instead of O(2^n).
            def dp(k: int) -> int:  # _purpose: Recursive relation.
                return k if k <= 1 else dp(k - 1) + dp(k - 2)  # _purpose: Base case `0, 1`; otherwise sum of two previous values.

            return dp(n)  # _purpose: Trigger top-down memoized evaluation.

        self.assertEqual(fib(10), 55)  # _purpose: 10th Fibonacci number is 55.


if __name__ == "__main__":  # _purpose: Direct script execution guard.
    unittest.main()  # _purpose: Run all tests in this module.
