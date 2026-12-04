"""LeetCode 5-YoE Module 07: Backtracking & Dynamic Programming."""  # _purpose: Module docstring for Backtracking and 1D/2D/Knapsack/Interval DP.

import bisect  # _purpose: Binary search helper powering O(N log N) Longest Increasing Subsequence.
from functools import cache  # _purpose: Top-down memoization decorator for interval DP (`burst_balloons`).
import unittest  # _purpose: Standard unit testing framework.


def subsets(nums: list[int]) -> list[list[int]]:  # _purpose: LC #78 — Generate all `2^N` subsets via backtracking.
    res: list[list[int]] = []  # _purpose: Collect every generated subset.
    path: list[int] = []  # _purpose: Current partial subset being built.

    def bt(start: int) -> None:  # _purpose: Only consider elements at index `>= start` to avoid duplicate subsets in different orders.
        res.append(path[:])  # _purpose: CRITICAL: Append a shallow COPY `path[:]`, because `path` is mutated in-place!
        for i in range(start, len(nums)):  # _purpose: Try including each remaining number `nums[i]`.
            path.append(nums[i])  # _purpose: Choose `nums[i]`.
            bt(i + 1)  # _purpose: Explore subsets using elements strictly after `i`.
            path.pop()  # _purpose: Unchoose (backtrack) before trying next candidate.

    bt(0)  # _purpose: Start recursion from index 0.
    return res  # _purpose: Return all `2^N` subsets.


def combination_sum(candidates: list[int], target: int) -> list[list[int]]:  # _purpose: LC #39 — Combinations summing to `target` (reuse allowed).
    candidates = sorted(candidates)  # _purpose: Sort so we can prune early (`break`) whenever `candidates[i] > rem`.
    res: list[list[int]] = []  # _purpose: Collect valid combinations.
    path: list[int] = []  # _purpose: Current combination.

    def bt(start: int, rem: int) -> None:  # _purpose: `start` prevents permutations; `rem` tracks remaining sum needed.
        if rem == 0:  # _purpose: Exact sum hit!
            res.append(path[:])  # _purpose: Save copy of combination.
            return  # _purpose: Stop this branch (all candidates > 0).
        for i in range(start, len(candidates)):  # _purpose: Try candidates from `start` onward.
            if candidates[i] > rem:  # _purpose: Because `candidates` is sorted, all later elements are also too big!
                break  # _purpose: Prune entire remaining loop.
            path.append(candidates[i])  # _purpose: Choose `candidates[i]`.
            bt(i, rem - candidates[i])  # _purpose: Pass `i` (NOT `i + 1`) because unlimited reuse of `candidates[i]` is allowed!
            path.pop()  # _purpose: Unchoose on backtrack.

    bt(0, target)  # _purpose: Launch backtracking with full `target`.
    return res  # _purpose: Return all valid combinations.


def permute(nums: list[int]) -> list[list[int]]:  # _purpose: LC #46 — Generate all `N!` permutations of distinct integers.
    res: list[list[int]] = []  # _purpose: Collect complete permutations.
    path: list[int] = []  # _purpose: Current permutation prefix.
    used = [False] * len(nums)  # _purpose: O(1) lookup tracking which indices are already in `path`.

    def bt() -> None:  # _purpose: Fill next slot of permutation.
        if len(path) == len(nums):  # _purpose: Permutation reached full length `N`.
            res.append(path[:])  # _purpose: Save copy.
            return  # _purpose: Backtrack.
        for i, val in enumerate(nums):  # _purpose: Any unused index may be placed next.
            if not used[i]:  # _purpose: Skip numbers already placed earlier in `path`.
                used[i] = True  # _purpose: Mark index `i` used.
                path.append(val)  # _purpose: Choose `val`.
                bt()  # _purpose: Recurse to fill next position.
                path.pop()  # _purpose: Unchoose `val`.
                used[i] = False  # _purpose: Unmark index `i` so later branches can use it.

    bt()  # _purpose: Start permutation search.
    return res  # _purpose: Return all `N!` permutations.


def word_search_exist(board: list[list[str]], word: str) -> bool:  # _purpose: LC #79 — Check if `word` exists as adjacent path on 2D grid.
    rows, cols = len(board), len(board[0])  # _purpose: Grid bounds.

    def dfs(r: int, c: int, idx: int) -> bool:  # _purpose: Match `word[idx:]` starting at `(r, c)`.
        if idx == len(word):  # _purpose: All characters of `word` matched!
            return True  # _purpose: Success!
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[idx]:  # _purpose: Out of bounds, already visited (`'#'`), or wrong letter.
            return False  # _purpose: Prune branch.
        tmp = board[r][c]  # _purpose: Save original letter before marking cell visited.
        board[r][c] = "#"  # _purpose: Mark visited in-place so path doesn't reuse same cell.
        found = (  # _purpose: Explore all 4 neighbors for `word[idx + 1]`; short-circuits on first `True`!
            dfs(r + 1, c, idx + 1)  # _purpose: Down neighbor.
            or dfs(r - 1, c, idx + 1)  # _purpose: Up neighbor.
            or dfs(r, c + 1, idx + 1)  # _purpose: Right neighbor.
            or dfs(r, c - 1, idx + 1)  # _purpose: Left neighbor.
        )  # _purpose: End neighbor search.
        board[r][c] = tmp  # _purpose: Restore cell letter on backtrack!
        return found  # _purpose: Return whether any direction succeeded.

    return any(dfs(r, c, 0) for r in range(rows) for c in range(cols))  # _purpose: Try starting from every cell in the grid.


def solve_n_queens(n: int) -> list[list[str]]:  # _purpose: LC #51 — Place `N` non-attacking queens on an `N x N` board.
    res: list[list[str]] = []  # _purpose: Store all valid board configurations.
    cols: set[int] = set()  # _purpose: Columns already occupied by a queen.
    diag1: set[int] = set()  # _purpose: Main diagonals (`r - c` is constant along top-left to bottom-right!).
    diag2: set[int] = set()  # _purpose: Anti-diagonals (`r + c` is constant along top-right to bottom-left!).
    board = [["."] * n for _ in range(n)]  # _purpose: Mutable `N x N` board initialized to `'.'`.

    def bt(r: int) -> None:  # _purpose: Place exactly one queen in row `r`.
        if r == n:  # _purpose: Placed queens in all rows `0..n-1` -> valid solution!
            res.append(["".join(row) for row in board])  # _purpose: Convert row lists to strings and save snapshot.
            return  # _purpose: Backtrack to find other solutions.
        for c in range(n):  # _purpose: Try every column `c` in row `r`.
            if c in cols or (r - c) in diag1 or (r + c) in diag2:  # _purpose: O(1) attack check across column and both diagonals!
                continue  # _purpose: Attacked square -> skip.
            cols.add(c)  # _purpose: Reserve column `c`.
            diag1.add(r - c)  # _purpose: Reserve main diagonal.
            diag2.add(r + c)  # _purpose: Reserve anti-diagonal.
            board[r][c] = "Q"  # _purpose: Place queen on board.
            bt(r + 1)  # _purpose: Recurse to row `r + 1`.
            board[r][c] = "."  # _purpose: Remove queen on backtrack.
            cols.remove(c)  # _purpose: Free column `c`.
            diag1.remove(r - c)  # _purpose: Free main diagonal.
            diag2.remove(r + c)  # _purpose: Free anti-diagonal.

    bt(0)  # _purpose: Begin placing from row 0.
    return res  # _purpose: Return all valid N-Queens boards.


def climb_stairs(n: int) -> int:  # _purpose: LC #70 — Distinct ways to climb `n` steps (1 or 2 at a time) in O(1) space.
    a, b = 1, 1  # _purpose: `a` = ways for 0 steps, `b` = ways for 1 step.
    for _ in range(n - 1):  # _purpose: Advance Fibonacci recurrence `n - 1` times.
        a, b = b, a + b  # _purpose: Ways to reach step `i` = ways from `i-1` + ways from `i-2`.
    return b  # _purpose: `b` holds ways for `n` steps.


def rob_linear(nums: list[int]) -> int:  # _purpose: LC #198 — Max money from linear houses without robbing two adjacent houses.
    rob1 = rob2 = 0  # _purpose: `rob1` = best up to `i-2`; `rob2` = best up to `i-1`.
    for x in nums:  # _purpose: Decide at each house `x`: skip it (`rob2`) or rob it (`rob1 + x`).
        rob1, rob2 = rob2, max(rob2, rob1 + x)  # _purpose: Slide rolling DP variables forward in O(1) space.
    return rob2  # _purpose: Return maximum loot.


def rob_circular(nums: list[int]) -> int:  # _purpose: LC #213 — Houses in a circle (first and last cannot both be robbed).
    if len(nums) == 1:  # _purpose: Edge case: single house can be robbed directly (`nums[:-1]` would be empty!).
        return nums[0]  # _purpose: Return only house's value.
    return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))  # _purpose: Best of excluding last house OR excluding first house.


def coin_change(coins: list[int], amount: int) -> int:  # _purpose: LC #322 — Fewest coins needed to make `amount` (Unbounded Knapsack).
    dp = [amount + 1] * (amount + 1)  # _purpose: Initialize DP table to sentinel `amount + 1` (impossible max).
    dp[0] = 0  # _purpose: Base case: 0 coins needed to make amount 0.
    for a in range(1, amount + 1):  # _purpose: Compute min coins for every sub-amount `1..amount`.
        for c in coins:  # _purpose: Try taking each coin denomination `c` as the last coin.
            if c <= a:  # _purpose: Coin `c` can only be used if it doesn't exceed `a`.
                dp[a] = min(dp[a], dp[a - c] + 1)  # _purpose: Transition: `1 + min_coins(a - c)`.
    return -1 if dp[amount] > amount else dp[amount]  # _purpose: If sentinel untouched, `amount` cannot be formed.


def word_break(s: str, word_dict: list[str]) -> bool:  # _purpose: LC #139 — Check if `s` segments cleanly into dictionary words.
    word_set = set(word_dict)  # _purpose: O(1) word membership lookup.
    max_len = max((len(w) for w in word_set), default=0)  # _purpose: Optimization: never slice substrings longer than longest dict word!
    dp = [False] * (len(s) + 1)  # _purpose: `dp[i]` is `True` iff prefix `s[:i]` can be segmented.
    dp[0] = True  # _purpose: Empty prefix `""` is trivially valid.
    for i in range(1, len(s) + 1):  # _purpose: Check every prefix length `i` from 1 to `len(s)`.
        for j in range(max(0, i - max_len), i):  # _purpose: Try splitting at `j` within `max_len` characters back.
            if dp[j] and s[j:i] in word_set:  # _purpose: Valid if `s[:j]` is valid AND tail `s[j:i]` is a dict word.
                dp[i] = True  # _purpose: Mark prefix `s[:i]` segmentable.
                break  # _purpose: No need to test more split points for `i`.
    return dp[-1]  # _purpose: Return whether entire string `s[:len(s)]` is segmentable.


def length_of_lis(nums: list[int]) -> int:  # _purpose: LC #300 — Longest Strictly Increasing Subsequence in O(N log N).
    tails: list[int] = []  # _purpose: `tails[k]` = smallest possible tail value of an increasing subsequence of length `k + 1`.
    for x in nums:  # _purpose: Process numbers left to right (Patience Sorting).
        idx = bisect.bisect_left(tails, x)  # _purpose: Find first tail `>= x` via binary search in O(log N).
        if idx == len(tails):  # _purpose: `x` is strictly larger than all existing tails -> extends longest subsequence by 1!
            tails.append(x)  # _purpose: Append new longest tail.
        else:  # _purpose: Replace `tails[idx]` with smaller `x` to make future extensions easier!
            tails[idx] = x  # _purpose: Lower tail without changing subsequence length.
    return len(tails)  # _purpose: Length of `tails` equals LIS length!


def longest_common_subsequence(text1: str, text2: str) -> int:  # _purpose: LC #1143 — LCS length in O(M*N) time, O(min(M,N)) space.
    if len(text1) < len(text2):  # _purpose: Swap so `text2` is the shorter string (minimizes DP row memory).
        text1, text2 = text2, text1  # _purpose: Ensure `len(text2) <= len(text1)`.
    prev = [0] * (len(text2) + 1)  # _purpose: Previous DP row representing `text1[:i-1]`.
    for c1 in text1:  # _purpose: Iterate rows over characters of `text1`.
        cur = [0] * (len(text2) + 1)  # _purpose: Current DP row for `text1[:i]`.
        for j, c2 in enumerate(text2, 1):  # _purpose: 1-indexed columns over `text2`.
            cur[j] = prev[j - 1] + 1 if c1 == c2 else max(prev[j], cur[j - 1])  # _purpose: Match extends diagonal `prev[j-1]+1`; mismatch takes best skip.
        prev = cur  # _purpose: Roll current row to `prev` for next iteration.
    return prev[-1]  # _purpose: Bottom-right cell holds final LCS length.


def edit_distance(word1: str, word2: str) -> int:  # _purpose: LC #72 — Levenshtein minimum Insert/Delete/Replace ops in O(N) space.
    m, n = len(word1), len(word2)  # _purpose: Lengths of source and target strings.
    dp = list(range(n + 1))  # _purpose: Base row: transforming `""` into `word2[:j]` requires `j` insertions.
    for i in range(1, m + 1):  # _purpose: Iterate over characters of `word1`.
        prev_diag = dp[0]  # _purpose: Save `dp[i-1][0]` (diagonal value) before overwriting `dp[0]`.
        dp[0] = i  # _purpose: Transforming `word1[:i]` into `""` requires `i` deletions.
        for j in range(1, n + 1):  # _purpose: Iterate over characters of `word2`.
            temp = dp[j]  # _purpose: Save old `dp[j]` (which is `dp[i-1][j]`) before updating `dp[j]`.
            if word1[i - 1] == word2[j - 1]:  # _purpose: Characters already match -> zero extra cost beyond diagonal!
                dp[j] = prev_diag  # _purpose: Copy `dp[i-1][j-1]`.
            else:  # _purpose: Take cheapest of Delete (`dp[j]`), Insert (`dp[j-1]`), or Replace (`prev_diag`), plus 1 op.
                dp[j] = 1 + min(dp[j], dp[j - 1], prev_diag)  # _purpose: Update minimum edit cost.
            prev_diag = temp  # _purpose: Shift diagonal forward for next column `j + 1`.
    return dp[n]  # _purpose: Final minimum edit distance.


def can_partition(nums: list[int]) -> bool:  # _purpose: LC #416 — Partition into two equal-sum subsets using Python big-int bitset!
    total = sum(nums)  # _purpose: Total sum of all elements.
    if total % 2:  # _purpose: Odd total can never be split into two equal integer halves.
        return False  # _purpose: Early exit.
    target = total // 2  # _purpose: Target subset sum.
    bits = 1  # _purpose: Bit `s` of `bits` is `1` iff subset sum `s` is achievable (`bit 0 = 1` means sum 0 is achievable).
    for x in nums:  # _purpose: For each number `x`, every achievable sum `s` also makes `s + x` achievable!
        bits |= bits << x  # _purpose: Shift all set bits left by `x` and OR into `bits` in C-speed!
    return bool((bits >> target) & 1)  # _purpose: Check whether bit `target` is 1.


def burst_balloons(nums: list[int]) -> int:  # _purpose: LC #312 — Interval DP choosing the LAST balloon to burst in `(l, r)`.
    arr = [1] + [x for x in nums if x > 0] + [1]  # _purpose: Pad virtual `1` boundaries; skip `0` balloons since bursting 0 adds 0 coins.

    @cache  # _purpose: Memoize `dp(l, r)` so each of the `O(N^2)` intervals is computed once.
    def dp(l: int, r: int) -> int:  # _purpose: Max coins bursting all balloons strictly INSIDE open interval `(l, r)`.
        if r - l < 2:  # _purpose: No balloons exist strictly between `l` and `r`.
            return 0  # _purpose: Base case.
        best = 0  # _purpose: Best coins across every choice of LAST balloon `k` in `(l+1 .. r-1)`.
        for k in range(l + 1, r):  # _purpose: Because `k` bursts LAST, its neighbors are guaranteed to be `arr[l]` and `arr[r]`!
            best = max(best, arr[l] * arr[k] * arr[r] + dp(l, k) + dp(k, r))  # _purpose: Combine left subinterval, right subinterval, and final burst of `k`.
        return best  # _purpose: Return optimal coins for `(l, r)`.

    return dp(0, len(arr) - 1)  # _purpose: Solve full range `(0, len(arr) - 1)`.


class TestModule07(unittest.TestCase):  # _purpose: Unit tests verifying Backtracking & DP solutions.
    def test_backtracking(self):  # _purpose: Test Subsets, Combination Sum, Permutations, Word Search, and N-Queens.
        self.assertEqual(len(subsets([1, 2, 3])), 8)  # _purpose: `2^3 = 8` subsets.
        self.assertEqual(combination_sum([2, 3, 6, 7], 7), [[2, 2, 3], [7]])  # _purpose: Two combinations sum to 7.
        self.assertEqual(len(permute([1, 2, 3])), 6)  # _purpose: `3! = 6` permutations.
        self.assertTrue(word_search_exist([["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ABCCED"))  # _purpose: Path exists on board.
        self.assertEqual(len(solve_n_queens(4)), 2)  # _purpose: Classic 4-Queens has exactly 2 solutions.

    def test_dp(self):  # _purpose: Test all 10 DP solutions.
        self.assertEqual(climb_stairs(5), 8)  # _purpose: 5 stairs -> 8 ways.
        self.assertEqual(rob_linear([2, 7, 9, 3, 1]), 12)  # _purpose: Rob `2 + 9 + 1 = 12`.
        self.assertEqual(rob_circular([2, 3, 2]), 3)  # _purpose: Can only rob middle `3`.
        self.assertEqual(coin_change([1, 2, 5], 11), 3)  # _purpose: `5 + 5 + 1 = 11` (3 coins).
        self.assertEqual(coin_change([2], 3), -1)  # _purpose: Cannot make 3 with 2s.
        self.assertTrue(word_break("leetcode", ["leet", "code"]))  # _purpose: `"leet" + "code"`.
        self.assertEqual(length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]), 4)  # _purpose: `[2, 3, 7, 101]` has length 4.
        self.assertEqual(longest_common_subsequence("abcde", "ace"), 3)  # _purpose: `"ace"` has length 3.
        self.assertEqual(edit_distance("horse", "ros"), 3)  # _purpose: `horse -> rorse -> rose -> ros` = 3 ops.
        self.assertTrue(can_partition([1, 5, 11, 5]))  # _purpose: `{1,5,5}` and `{11}` both sum to 11.
        self.assertFalse(can_partition([1, 2, 3, 5]))  # _purpose: Odd sum `11` cannot split equally.
        self.assertEqual(burst_balloons([3, 1, 5, 8]), 167)  # _purpose: Optimal burst order yields 167 coins.


if __name__ == "__main__":  # _purpose: Direct script execution guard.
    unittest.main()  # _purpose: Run all Module 07 tests.
