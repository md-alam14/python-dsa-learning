"""LeetCode 5-YoE Module 02: Sliding Window."""  # _purpose: Module docstring for fixed/variable sliding window & monotonic deque problems.

from collections import Counter, defaultdict, deque  # _purpose: `Counter` for char freq, `defaultdict` for window counts, `deque` for O(1) monotonic queue.
import unittest  # _purpose: Standard unit test framework.


def max_profit_stock(prices: list[int]) -> int:  # _purpose: LC #121 — Buy once and sell later for maximum profit.
    min_price = float("inf")  # _purpose: Track lowest buying price seen on any earlier day.
    best = 0  # _purpose: Track best achievable profit so far (0 if prices only fall).
    for p in prices:  # _purpose: Scan daily prices from left to right.
        min_price = min(min_price, p)  # _purpose: Update cheapest historical buy price.
        best = max(best, p - min_price)  # _purpose: Check if selling today at `p` beats previous best profit.
    return int(best)  # _purpose: Cast back to `int` cleanly and return max profit.


def length_of_longest_substring(s: str) -> int:  # _purpose: LC #3 — Longest substring with all unique characters.
    last_seen: dict[str, int] = {}  # _purpose: Store `char -> most recent index` where `char` appeared.
    left = best = 0  # _purpose: `left` = window start; `best` = longest unique window seen.
    for right, ch in enumerate(s):  # _purpose: Expand window right boundary `right` one character at a time.
        if ch in last_seen and last_seen[ch] >= left:  # _purpose: Only a conflict if `ch`'s previous occurrence is INSIDE current `[left..right]` window!
            left = last_seen[ch] + 1  # _purpose: Jump `left` directly past the duplicate character.
        last_seen[ch] = right  # _purpose: Record newest index of `ch`.
        best = max(best, right - left + 1)  # _purpose: Update longest valid window length `right - left + 1`.
    return best  # _purpose: Return maximum length.


def character_replacement(s: str, k: int) -> int:  # _purpose: LC #424 — Longest substring made uniform by replacing at most `k` characters.
    counts: dict[str, int] = defaultdict(int)  # _purpose: Count frequency of each character in current window `[left..right]`.
    left = max_freq = best = 0  # _purpose: `max_freq` tracks highest single-character count seen in any window.
    for right, ch in enumerate(s):  # _purpose: Expand window right end.
        counts[ch] += 1  # _purpose: Include `ch` in current window counts.
        max_freq = max(max_freq, counts[ch])  # _purpose: Update dominant character frequency.
        while (right - left + 1) - max_freq > k:  # _purpose: Replacements needed = `window_len - max_freq`; shrink `left` if > `k`.
            counts[s[left]] -= 1  # _purpose: Remove outgoing left character from frequency map.
            left += 1  # _purpose: Shrink window from left.
        best = max(best, right - left + 1)  # _purpose: Record largest valid window size.
    return best  # _purpose: Return answer.


def check_inclusion(s1: str, s2: str) -> bool:  # _purpose: LC #567 — Check if `s2` contains any permutation (anagram) of `s1`.
    if len(s1) > len(s2):  # _purpose: Impossible if pattern `s1` is longer than text `s2`.
        return False  # _purpose: Early exit.
    need = Counter(s1)  # _purpose: Target character frequency table for `s1`.
    window = Counter(s2[: len(s1)])  # _purpose: Initial fixed-size window covering first `len(s1)` chars of `s2`.
    if window == need:  # _purpose: Check if initial window is already a permutation of `s1`.
        return True  # _purpose: Match found immediately.
    for i in range(len(s1), len(s2)):  # _purpose: Slide fixed window one char right per step.
        window[s2[i]] += 1  # _purpose: Add incoming character on the right.
        out_ch = s2[i - len(s1)]  # _purpose: Identify outgoing character leaving the left edge of the fixed window.
        window[out_ch] -= 1  # _purpose: Decrement outgoing character's count.
        if window[out_ch] == 0:  # _purpose: Remove zero-count keys so `Counter == Counter` stays clean and accurate.
            del window[out_ch]  # _purpose: Delete zero entry.
        if window == need:  # _purpose: Compare 26-char frequency tables (O(1) bounded alphabet).
            return True  # _purpose: Permutation found.
    return False  # _purpose: No window matched `need`.


def min_window_substring(s: str, t: str) -> str:  # _purpose: LC #76 — Shortest substring of `s` containing every character of `t` (with multiplicity).
    if not t or not s or len(t) > len(s):  # _purpose: Guard empty inputs or `t` longer than `s`.
        return ""  # _purpose: No valid substring possible.
    need = Counter(t)  # _purpose: Required count for each unique char in `t`.
    required = len(need)  # _purpose: Number of distinct characters whose required count must be satisfied.
    formed = 0  # _purpose: How many distinct characters currently meet `window[ch] >= need[ch]`.
    window: dict[str, int] = defaultdict(int)  # _purpose: Character counts inside current `[left..right]`.
    left = 0  # _purpose: Left boundary of sliding window.
    best_len = float("inf")  # _purpose: Length of shortest valid window found so far.
    best_span = (0, 0)  # _purpose: `(start, end_exclusive)` slice bounds of best window.

    for right, ch in enumerate(s):  # _purpose: Expand right boundary to include more characters.
        window[ch] += 1  # _purpose: Add `ch` to window.
        if ch in need and window[ch] == need[ch]:  # _purpose: Just hit exact required count for `ch` (only increment `formed` once!).
            formed += 1  # _purpose: One more distinct required character is satisfied.
        while formed == required:  # _purpose: While window is valid, greedily shrink `left` to minimize length!
            if right - left + 1 < best_len:  # _purpose: Check if this valid window is shorter than previous best.
                best_len = right - left + 1  # _purpose: Update shortest length.
                best_span = (left, right + 1)  # _purpose: Save slice indices.
            out_ch = s[left]  # _purpose: Character about to leave from the left.
            window[out_ch] -= 1  # _purpose: Decrement its count.
            if out_ch in need and window[out_ch] < need[out_ch]:  # _purpose: Dropping below required count breaks validity.
                formed -= 1  # _purpose: Decrement satisfied distinct char counter so `while` loop stops.
            left += 1  # _purpose: Advance left boundary.
    return "" if best_len == float("inf") else s[best_span[0] : best_span[1]]  # _purpose: Slice best substring once at the end.


def max_sliding_window(nums: list[int], k: int) -> list[int]:  # _purpose: LC #239 — Max of each size-`k` window in O(N) via monotonic deque.
    dq: deque[int] = deque()  # _purpose: Store INDICES whose values are strictly decreasing from front (`dq[0]`) to back (`dq[-1]`).
    res: list[int] = []  # _purpose: Store maximum for each full window.
    for i, x in enumerate(nums):  # _purpose: Process each index `i` and value `x`.
        while dq and nums[dq[-1]] <= x:  # _purpose: Elements smaller/equal to `x` on the left can NEVER be max while `x` is in the window.
            dq.pop()  # _purpose: Kick dominated smaller indices off the back.
        dq.append(i)  # _purpose: Append current index `i` at back.
        if dq[0] <= i - k:  # _purpose: If the front index fell out of `[i-k+1 .. i]`, remove it.
            dq.popleft()  # _purpose: O(1) removal from front.
        if i >= k - 1:  # _purpose: Once first window of size `k` is complete, record current maximum (`nums[dq[0]]`).
            res.append(nums[dq[0]])  # _purpose: Front of decreasing deque is always the window maximum!
    return res  # _purpose: Return all window maxima.


class TestModule02(unittest.TestCase):  # _purpose: Unit tests for Module 02 sliding window solutions.
    def test_max_profit(self):  # _purpose: Test profitable and strictly decreasing stock prices.
        self.assertEqual(max_profit_stock([7, 1, 5, 3, 6, 4]), 5)  # _purpose: Buy at 1, sell at 6 -> profit 5.
        self.assertEqual(max_profit_stock([7, 6, 4, 3, 1]), 0)  # _purpose: No profitable trade -> 0.

    def test_longest_unique_substring(self):  # _purpose: Test normal, all-same, and empty strings.
        self.assertEqual(length_of_longest_substring("abcabcbb"), 3)  # _purpose: `"abc"` has length 3.
        self.assertEqual(length_of_longest_substring("bbbbb"), 1)  # _purpose: `"b"` has length 1.
        self.assertEqual(length_of_longest_substring(""), 0)  # _purpose: Empty string has length 0.

    def test_character_replacement(self):  # _purpose: Test max uniform window with 1 replacement.
        self.assertEqual(character_replacement("AABABBA", 1), 4)  # _purpose: Replace one `'B'` in `"AABA"` or one `'A'` in `"ABBA"` -> 4.

    def test_check_inclusion(self):  # _purpose: Test permutation substring detection.
        self.assertTrue(check_inclusion("ab", "eidbaooo"))  # _purpose: `"ba"` is inside `"eidbaooo"`.
        self.assertFalse(check_inclusion("ab", "eidboaoo"))  # _purpose: `'a'` and `'b'` are not adjacent.

    def test_min_window(self):  # _purpose: Test Minimum Window Substring positive and impossible cases.
        self.assertEqual(min_window_substring("ADOBECODEBANC", "ABC"), "BANC")  # _purpose: Shortest substring with A, B, C is `"BANC"`.
        self.assertEqual(min_window_substring("a", "aa"), "")  # _purpose: Not enough `'a'`s -> empty string.

    def test_max_sliding_window(self):  # _purpose: Test O(N) monotonic deque sliding window max.
        self.assertEqual(max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3), [3, 3, 5, 5, 6, 7])  # _purpose: Compare against expected maxima.


if __name__ == "__main__":  # _purpose: Direct script execution guard.
    unittest.main()  # _purpose: Execute all Module 02 tests.
