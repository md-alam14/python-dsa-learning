"""LeetCode 5-YoE Module 01: Arrays, Hashing, Prefix Sum & Two Pointers."""  # _purpose: Module docstring listing covered problem patterns.

from collections import Counter, defaultdict  # _purpose: `Counter` counts frequencies in O(N); `defaultdict(list)` auto-initializes missing keys.
import unittest  # _purpose: Built-in unit testing library to verify every solution.


def two_sum(nums: list[int], target: int) -> list[int]:  # _purpose: LC #1 — Find indices of two numbers adding up to `target` in O(N) time.
    seen: dict[int, int] = {}  # _purpose: Map each previously visited number `val -> its index`.
    for i, x in enumerate(nums):  # _purpose: Walk through array getting both index `i` and value `x`.
        comp = target - x  # _purpose: Compute the exact partner number needed so `comp + x == target`.
        if comp in seen:  # _purpose: Check in O(1) average time if we already saw that partner earlier.
            return [seen[comp], i]  # _purpose: Return the earlier partner's index and current index `i`.
        seen[x] = i  # _purpose: Store current number AFTER checking so we never pair an element with itself.
    return []  # _purpose: Fallback if no valid pair exists.


def group_anagrams(strs: list[str]) -> list[list[str]]:  # _purpose: LC #49 — Group words that have identical character frequencies.
    groups: dict[tuple[int, ...], list[str]] = defaultdict(list)  # _purpose: Map a 26-letter frequency signature tuple -> list of matching words.
    for s in strs:  # _purpose: Process each string in O(K) instead of O(K log K) sorting.
        counts = [0] * 26  # _purpose: Fixed array of 26 zeros representing letters `'a'` through `'z'`.
        for ch in s:  # _purpose: Count every character in the current string `s`.
            counts[ord(ch) - ord("a")] += 1  # _purpose: Convert `'a'..'z'` to index `0..25` and increment its frequency.
        groups[tuple(counts)].append(s)  # _purpose: Convert `counts` to an immutable `tuple` (lists aren't hashable!) and append `s`.
    return list(groups.values())  # _purpose: Return all grouped lists of anagrams.


def longest_consecutive(nums: list[int]) -> int:  # _purpose: LC #128 — Find longest consecutive integer sequence in O(N) time.
    num_set = set(nums)  # _purpose: Put all numbers into a hash set for O(1) membership lookups and automatic deduplication.
    best = 0  # _purpose: Track the maximum consecutive streak length found so far.
    for x in num_set:  # _purpose: Iterate over unique numbers only.
        if x - 1 not in num_set:  # _purpose: KEY INSIGHT: Only start counting if `x` is the BEGINNING of a streak (`x-1` missing).
            cur = x  # _purpose: Start walking forward from streak beginning `x`.
            while cur in num_set:  # _purpose: Extend streak `x, x+1, x+2, ...` while consecutive numbers exist.
                cur += 1  # _purpose: Move to next consecutive integer.
            best = max(best, cur - x)  # _purpose: `cur - x` is the streak length; update `best`.
    return best  # _purpose: Return longest consecutive sequence length.


def product_except_self(nums: list[int]) -> list[int]:  # _purpose: LC #238 — Product of all elements except `nums[i]`, without division.
    n = len(nums)  # _purpose: Store length of input array.
    res = [1] * n  # _purpose: Pre-allocate output array filled with 1s.
    prefix = 1  # _purpose: Running product of all elements strictly to the LEFT of index `i`.
    for i in range(n):  # _purpose: Left-to-right pass filling left prefix products.
        res[i] = prefix  # _purpose: `res[i]` now holds product of `nums[0 .. i-1]`.
        prefix *= nums[i]  # _purpose: Multiply `nums[i]` into `prefix` for index `i + 1`.
    suffix = 1  # _purpose: Running product of all elements strictly to the RIGHT of index `i`.
    for i in range(n - 1, -1, -1):  # _purpose: Right-to-left pass multiplying right suffix products into `res[i]`.
        res[i] *= suffix  # _purpose: `res[i]` becomes `(left product) * (right product)`.
        suffix *= nums[i]  # _purpose: Multiply `nums[i]` into `suffix` for index `i - 1`.
    return res  # _purpose: Return completed products array in O(N) time and O(1) extra space.


def top_k_frequent(nums: list[int], k: int) -> list[int]:  # _purpose: LC #347 — Return `k` most frequent elements in O(N) using Bucket Sort.
    freq = Counter(nums)  # _purpose: Count frequency of every number in O(N).
    buckets: list[list[int]] = [[] for _ in range(len(nums) + 1)]  # _purpose: `buckets[c]` holds numbers appearing exactly `c` times (max possible freq is `len(nums)`).
    for val, cnt in freq.items():  # _purpose: Place each unique number into the bucket matching its frequency.
        buckets[cnt].append(val)  # _purpose: Append `val` to frequency bucket `cnt`.
    res: list[int] = []  # _purpose: Collect top `k` elements from highest frequency down to 1.
    for cnt in range(len(buckets) - 1, 0, -1):  # _purpose: Scan buckets from highest possible frequency downward.
        for val in buckets[cnt]:  # _purpose: Grab each number with frequency `cnt`.
            res.append(val)  # _purpose: Add to answer list.
            if len(res) == k:  # _purpose: Stop immediately once we have collected `k` items.
                return res  # _purpose: Return top `k` frequent elements.
    return res  # _purpose: Fallback if fewer than `k` unique items existed.


def subarray_sum(nums: list[int], k: int) -> int:  # _purpose: LC #560 — Count contiguous subarrays summing to `k` (works with negatives!).
    counts = {0: 1}  # _purpose: Prefix sum `0` occurs once (empty prefix before index 0) so subarrays starting at index 0 are counted.
    prefix = ans = 0  # _purpose: `prefix` = running sum `nums[0..i]`; `ans` = total valid subarrays found.
    for x in nums:  # _purpose: Process each element left to right.
        prefix += x  # _purpose: Update cumulative sum up to current index.
        ans += counts.get(prefix - k, 0)  # _purpose: If `prefix - k` occurred `m` times earlier, `m` subarrays ending here sum to `k`!
        counts[prefix] = counts.get(prefix, 0) + 1  # _purpose: Record that we have now seen `prefix` one more time.
    return ans  # _purpose: Return total count of subarrays summing to `k`.


def three_sum(nums: list[int]) -> list[list[int]]:  # _purpose: LC #15 — Find all unique triplets `[a, b, c]` summing to 0.
    nums_sorted = sorted(nums)  # _purpose: Sort first in O(N log N) so we can use Two Pointers and skip duplicates cleanly.
    n = len(nums_sorted)  # _purpose: Store length of sorted array.
    res: list[list[int]] = []  # _purpose: Collect unique valid triplets.
    for i in range(n - 2):  # _purpose: Fix the first element `nums_sorted[i]`.
        if nums_sorted[i] > 0:  # _purpose: Optimization: since array is sorted, if smallest element > 0, no triplet can sum to 0.
            break  # _purpose: Stop early.
        if i > 0 and nums_sorted[i] == nums_sorted[i - 1]:  # _purpose: Skip duplicate starting values so we don't emit duplicate triplets.
            continue  # _purpose: Move to next distinct `i`.
        l, r = i + 1, n - 1  # _purpose: Initialize two pointers on the remaining subarray to the right of `i`.
        while l < r:  # _purpose: Converge pointers until they meet.
            s = nums_sorted[i] + nums_sorted[l] + nums_sorted[r]  # _purpose: Compute current triplet sum.
            if s < 0:  # _purpose: Sum too small -> need a larger number -> advance `l` right.
                l += 1  # _purpose: Increase sum.
            elif s > 0:  # _purpose: Sum too large -> need a smaller number -> move `r` left.
                r -= 1  # _purpose: Decrease sum.
            else:  # _purpose: Found valid triplet summing to 0!
                res.append([nums_sorted[i], nums_sorted[l], nums_sorted[r]])  # _purpose: Save triplet.
                l += 1  # _purpose: Move left pointer inward to search for more pairs with `i`.
                r -= 1  # _purpose: Move right pointer inward.
                while l < r and nums_sorted[l] == nums_sorted[l - 1]:  # _purpose: Skip duplicate values on left pointer.
                    l += 1  # _purpose: Advance past duplicate.
                while l < r and nums_sorted[r] == nums_sorted[r + 1]:  # _purpose: Skip duplicate values on right pointer.
                    r -= 1  # _purpose: Retreat past duplicate.
    return res  # _purpose: Return all unique triplets.


def max_area(height: list[int]) -> int:  # _purpose: LC #11 — Container With Most Water in O(N) using greedy two pointers.
    l, r = 0, len(height) - 1  # _purpose: Start with widest possible container (`0` and `n-1`).
    best = 0  # _purpose: Track maximum water area seen.
    while l < r:  # _purpose: Shrink width inward while keeping taller wall.
        best = max(best, min(height[l], height[r]) * (r - l))  # _purpose: Area = `shorter_wall * width`.
        if height[l] < height[r]:  # _purpose: Moving the taller wall inward can never beat current height, so discard the shorter left wall.
            l += 1  # _purpose: Try next left wall hoping it is taller.
        else:  # _purpose: Right wall is shorter or equal, so discard right wall.
            r -= 1  # _purpose: Try next right wall.
    return best  # _purpose: Return maximum area found.


def trap_rain_water(height: list[int]) -> int:  # _purpose: LC #42 — Trapping Rain Water in O(N) time and O(1) space.
    if not height:  # _purpose: Guard empty elevation array.
        return 0  # _purpose: Zero bars trap zero water.
    l, r = 0, len(height) - 1  # _purpose: Two pointers starting at both ends.
    left_max = right_max = water = 0  # _purpose: Track tallest wall seen so far from left and from right.
    while l < r:  # _purpose: Process whichever side has the smaller bar (its water level is guaranteed bounded by its own max!).
        if height[l] < height[r]:  # _purpose: Since `height[l] < height[r]`, `left_max <= right_max` effectively bounds bar `l`.
            left_max = max(left_max, height[l])  # _purpose: Update tallest wall seen from left.
            water += left_max - height[l]  # _purpose: Water trapped above bar `l` is `left_max - height[l]`.
            l += 1  # _purpose: Advance left pointer.
        else:  # _purpose: Right bar is smaller or equal, so `right_max` bounds bar `r`.
            right_max = max(right_max, height[r])  # _purpose: Update tallest wall seen from right.
            water += right_max - height[r]  # _purpose: Water trapped above bar `r` is `right_max - height[r]`.
            r -= 1  # _purpose: Move right pointer inward.
    return water  # _purpose: Return total trapped rainwater.


def sort_colors(nums: list[int]) -> None:  # _purpose: LC #75 — Dutch National Flag 3-way in-place partition of `0, 1, 2`.
    low = mid = 0  # _purpose: `[0..low-1]` = 0s, `[low..mid-1]` = 1s, `[mid..high]` = unknown.
    high = len(nums) - 1  # _purpose: `[high+1..n-1]` = 2s.
    while mid <= high:  # _purpose: Process unknown elements until `mid` crosses `high`.
        if nums[mid] == 0:  # _purpose: Found a `0`: swap it into the `0` zone at `low`.
            nums[low], nums[mid] = nums[mid], nums[low]  # _purpose: Place `0` at `low`; the element swapped from `low` is guaranteed `1` (or `mid==low`).
            low += 1  # _purpose: Expand `0` zone.
            mid += 1  # _purpose: Advance `mid` because swapped-in item is already processed.
        elif nums[mid] == 1:  # _purpose: Found a `1`: already belongs in the middle zone!
            mid += 1  # _purpose: Leave it in place and advance `mid`.
        else:  # _purpose: Found a `2`: swap it into the `2` zone at `high`.
            nums[mid], nums[high] = nums[high], nums[mid]  # _purpose: Place `2` at `high`.
            high -= 1  # _purpose: Shrink unknown zone from right; DO NOT increment `mid` because swapped-from-`high` item is uninspected!


class TestModule01(unittest.TestCase):  # _purpose: Unit tests verifying all 10 Module 01 solutions.
    def test_two_sum(self):  # _purpose: Test standard case and duplicate-element case for Two Sum.
        self.assertEqual(two_sum([2, 7, 11, 15], 9), [0, 1])  # _purpose: `2 + 7 = 9` at indices `[0, 1]`.
        self.assertEqual(two_sum([3, 3], 6), [0, 1])  # _purpose: Same value at two distinct indices `[0, 1]`.

    def test_group_anagrams(self):  # _purpose: Test grouping anagrams regardless of bucket order.
        grouped = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])  # _purpose: Run grouping.
        normalized = sorted(sorted(g) for g in grouped)  # _purpose: Sort inner lists and outer list for deterministic comparison.
        self.assertEqual(normalized, [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]])  # _purpose: Verify exact groups.

    def test_longest_consecutive(self):  # _purpose: Test normal and empty inputs for Longest Consecutive Sequence.
        self.assertEqual(longest_consecutive([100, 4, 200, 1, 3, 2]), 4)  # _purpose: Sequence `1, 2, 3, 4` has length 4.
        self.assertEqual(longest_consecutive([]), 0)  # _purpose: Empty array has length 0.

    def test_product_except_self(self):  # _purpose: Test normal and zero-containing arrays.
        self.assertEqual(product_except_self([1, 2, 3, 4]), [24, 12, 8, 6])  # _purpose: `[2*3*4, 1*3*4, 1*2*4, 1*2*3]`.
        self.assertEqual(product_except_self([-1, 1, 0, -3, 3]), [0, 0, 9, 0, 0])  # _purpose: Zero zeroes out all indices except index 2.

    def test_top_k_frequent(self):  # _purpose: Test top 2 frequent items.
        self.assertEqual(set(top_k_frequent([1, 1, 1, 2, 2, 3], 2)), {1, 2})  # _purpose: `1` (3x) and `2` (2x) are top 2.

    def test_subarray_sum(self):  # _purpose: Test prefix sum + hash map with negative and positive inputs.
        self.assertEqual(subarray_sum([1, -1, 1, 1], 2), 2)  # _purpose: `[1,-1,1,1]` and `[1,1]` both sum to 2.
        self.assertEqual(subarray_sum([1, 1, 1], 2), 2)  # _purpose: `[1,1]` at indices 0..1 and 1..2.
        self.assertEqual(subarray_sum([1, 2, 3], 3), 2)  # _purpose: `[1,2]` and `[3]`.

    def test_three_sum(self):  # _purpose: Test 3Sum deduplication.
        self.assertEqual(three_sum([-1, 0, 1, 2, -1, -4]), [[-1, -1, 2], [-1, 0, 1]])  # _purpose: Two unique triplets sum to 0.

    def test_max_area(self):  # _purpose: Test Container With Most Water.
        self.assertEqual(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]), 49)  # _purpose: Bars at index 1 (h=8) and index 8 (h=7) -> `7 * 7 = 49`.

    def test_trap_rain_water(self):  # _purpose: Test Trapping Rain Water.
        self.assertEqual(trap_rain_water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6)  # _purpose: Total trapped units = 6.

    def test_sort_colors(self):  # _purpose: Test in-place Dutch National Flag sorting.
        arr = [2, 0, 2, 1, 1, 0]  # _purpose: Input unsorted 0s, 1s, 2s.
        sort_colors(arr)  # _purpose: Sort in place.
        self.assertEqual(arr, [0, 0, 1, 1, 2, 2])  # _purpose: Confirm sorted order.


if __name__ == "__main__":  # _purpose: Direct script execution guard.
    unittest.main()  # _purpose: Run all unit tests.
