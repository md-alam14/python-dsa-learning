"""12 Missing FAANG Classic Problems (Matrix, Palindromes, Regex DP, Binary Search, Union-Find, Dijkstra Grid)."""  # _purpose: Completes FAANG coding coverage with line-by-line beginner explanations.

from collections import defaultdict  # _purpose: Maps email -> list of account indices in Accounts Merge (#721).
import heapq  # _purpose: Min-heap for Swim in Rising Water (#778).
import unittest  # _purpose: Built-in unit testing framework.


class TreeNode:  # _purpose: Binary tree node used for LC #543 Diameter of Binary Tree.
    def __init__(self, val: int = 0, left: "TreeNode | None" = None, right: "TreeNode | None" = None) -> None:  # _purpose: Initialize node value and child links.
        self.val = val  # _purpose: Node payload.
        self.left = left  # _purpose: Left child pointer.
        self.right = right  # _purpose: Right child pointer.


def rotate_image(matrix: list[list[int]]) -> None:  # _purpose: LC #48 — Rotate `N x N` matrix 90° clockwise in-place.
    n = len(matrix)  # _purpose: Square matrix dimension.
    for r in range(n):  # _purpose: Step 1: Transpose across main diagonal (`(r, c) <-> (c, r)`).
        for c in range(r + 1, n):  # _purpose: Start at `r + 1` so we swap each upper-triangle pair exactly once!
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]  # _purpose: Swap across diagonal.
    for row in matrix:  # _purpose: Step 2: Reverse each row -> Transpose + Reverse Rows == 90° Clockwise rotation!
        row.reverse()  # _purpose: Reverse row in-place in O(N).


def spiral_order(matrix: list[list[int]]) -> list[int]:  # _purpose: LC #54 — Traverse matrix in clockwise spiral order.
    top, bottom = 0, len(matrix) - 1  # _purpose: Active top and bottom row boundaries.
    left, right = 0, len(matrix[0]) - 1  # _purpose: Active left and right column boundaries.
    res: list[int] = []  # _purpose: Output elements in spiral visit order.
    while top <= bottom and left <= right:  # _purpose: Shrink boundaries inward until empty.
        for c in range(left, right + 1):  # _purpose: Walk top row left -> right.
            res.append(matrix[top][c])  # _purpose: Collect element.
        top += 1  # _purpose: Top row done -> move `top` down.
        for r in range(top, bottom + 1):  # _purpose: Walk right column top -> bottom.
            res.append(matrix[r][right])  # _purpose: Collect element.
        right -= 1  # _purpose: Right column done -> move `right` left.
        if top <= bottom:  # _purpose: Guard: avoid re-reading single remaining row!
            for c in range(right, left - 1, -1):  # _purpose: Walk bottom row right -> left.
                res.append(matrix[bottom][c])  # _purpose: Collect element.
            bottom -= 1  # _purpose: Bottom row done -> move `bottom` up.
        if left <= right:  # _purpose: Guard: avoid re-reading single remaining column!
            for r in range(bottom, top - 1, -1):  # _purpose: Walk left column bottom -> top.
                res.append(matrix[r][left])  # _purpose: Collect element.
            left += 1  # _purpose: Left column done -> move `left` right.
    return res  # _purpose: Return spiral traversal.


def set_zeroes(matrix: list[list[int]]) -> None:  # _purpose: LC #73 — Zero out rows/cols in O(1) extra space using row 0 & col 0 as markers.
    rows, cols = len(matrix), len(matrix[0])  # _purpose: Matrix dimensions.
    first_row_zero = any(matrix[0][c] == 0 for c in range(cols))  # _purpose: Record separately whether row 0 itself originally had a 0.
    first_col_zero = any(matrix[r][0] == 0 for r in range(rows))  # _purpose: Record separately whether col 0 itself originally had a 0.
    for r in range(1, rows):  # _purpose: Scan interior cells `(1..rows-1, 1..cols-1)` and mark row/col headers!
        for c in range(1, cols):  # _purpose: Column loop.
            if matrix[r][c] == 0:  # _purpose: Found a zero -> mark its row header `matrix[r][0]` and col header `matrix[0][c]`.
                matrix[r][0] = 0  # _purpose: Mark row `r` for zeroing.
                matrix[0][c] = 0  # _purpose: Mark col `c` for zeroing.
    for r in range(1, rows):  # _purpose: Apply markers to interior cells.
        for c in range(1, cols):  # _purpose: Column loop.
            if matrix[r][0] == 0 or matrix[0][c] == 0:  # _purpose: Either row header or col header was marked 0.
                matrix[r][c] = 0  # _purpose: Zero out interior cell.
    if first_row_zero:  # _purpose: Finally zero row 0 if it originally contained a zero.
        for c in range(cols):  # _purpose: Iterate columns of row 0.
            matrix[0][c] = 0  # _purpose: Set to 0.
    if first_col_zero:  # _purpose: Finally zero col 0 if it originally contained a zero.
        for r in range(rows):  # _purpose: Iterate rows of col 0.
            matrix[r][0] = 0  # _purpose: Set to 0.


def my_pow(x: float, n: int) -> float:  # _purpose: LC #50 — Binary Exponentiation (`x^n`) in O(log |n|) time.
    if n < 0:  # _purpose: Negative exponent `x^(-k)` equals `(1/x)^k`.
        x = 1.0 / x  # _purpose: Invert base.
        n = -n  # _purpose: Make exponent positive.
    ans = 1.0  # _purpose: Multiplicative identity.
    while n > 0:  # _purpose: Square base and halve exponent each step!
        if n & 1:  # _purpose: When current lowest bit of `n` is 1, multiply current power `x` into `ans`.
            ans *= x  # _purpose: Accumulate factor.
        x *= x  # _purpose: Square base: `x -> x^2 -> x^4 -> x^8 ...`.
        n >>= 1  # _purpose: Divide exponent by 2.
    return ans  # _purpose: Return `x^n`.


def longest_palindrome_substring(s: str) -> str:  # _purpose: LC #5 — Expand around every center (odd & even) in O(N^2) time, O(1) space.
    best_l = best_r = 0  # _purpose: Inclusive bounds of longest palindrome found so far.

    def expand(l: int, r: int) -> None:  # _purpose: Expand outward while `s[l] == s[r]`.
        nonlocal best_l, best_r  # _purpose: Update global best bounds.
        while l >= 0 and r < len(s) and s[l] == s[r]:  # _purpose: Stay in bounds and matching.
            if r - l > best_r - best_l:  # _purpose: Found strictly longer palindrome.
                best_l, best_r = l, r  # _purpose: Save new bounds.
            l -= 1  # _purpose: Expand left.
            r += 1  # _purpose: Expand right.

    for i in range(len(s)):  # _purpose: Try every index `i` as both odd center `(i, i)` and even center `(i, i+1)`.
        expand(i, i)  # _purpose: Odd-length palindrome centered at `s[i]`.
        expand(i, i + 1)  # _purpose: Even-length palindrome centered between `s[i]` and `s[i+1]`.
    return s[best_l : best_r + 1] if s else ""  # _purpose: Slice winning palindrome once at the end.


def count_palindromic_substrings(s: str) -> int:  # _purpose: LC #647 — Count total palindromic substrings via center expansion.
    total = 0  # _purpose: Count all valid palindromic centers.

    def expand(l: int, r: int) -> int:  # _purpose: Return how many palindromes expand from `(l, r)`.
        cnt = 0  # _purpose: Local palindrome count for this center.
        while l >= 0 and r < len(s) and s[l] == s[r]:  # _purpose: Each matching expansion yields one more palindrome!
            cnt += 1  # _purpose: Count `s[l..r]`.
            l -= 1  # _purpose: Step left.
            r += 1  # _purpose: Step right.
        return cnt  # _purpose: Return count from this center.

    for i in range(len(s)):  # _purpose: Sum odd and even centers across all indices.
        total += expand(i, i) + expand(i, i + 1)  # _purpose: Add both center types.
    return total  # _purpose: Return total palindromic substrings.


def is_regex_match(s: str, p: str) -> bool:  # _purpose: LC #10 — Regex matching with `'.'` (any char) and `'*'` (0+ of preceding char).
    m, n = len(s), len(p)  # _purpose: Lengths of text `s` and pattern `p`.
    dp = [[False] * (n + 1) for _ in range(m + 1)]  # _purpose: `dp[i][j]` = does `s[:i]` match `p[:j]`?
    dp[0][0] = True  # _purpose: Empty string matches empty pattern.
    for j in range(2, n + 1):  # _purpose: Empty string `s=""` can match `"a*b*..."` if `p[j-1] == '*'` skips the preceding char!
        if p[j - 1] == "*":  # _purpose: `'*'` cancels out `p[j-2]` (zero occurrences).
            dp[0][j] = dp[0][j - 2]  # _purpose: Inherit match from 2 pattern chars earlier.
    for i in range(1, m + 1):  # _purpose: Fill table row by row over characters of `s`.
        for j in range(1, n + 1):  # _purpose: Columns over characters of `p`.
            if p[j - 1] == "." or p[j - 1] == s[i - 1]:  # _purpose: Direct single-char match.
                dp[i][j] = dp[i - 1][j - 1]  # _purpose: Advance both `s` and `p`.
            elif p[j - 1] == "*":  # _purpose: `'*'` offers two choices: 0 uses (`dp[i][j-2]`) OR 1+ uses if `p[j-2]` matches `s[i-1]`.
                dp[i][j] = dp[i][j - 2]  # _purpose: Zero occurrences of preceding char `p[j-2]`.
                if p[j - 2] == "." or p[j - 2] == s[i - 1]:  # _purpose: If preceding char matches `s[i-1]`, consume `s[i-1]` keeping `*`!
                    dp[i][j] = dp[i][j] or dp[i - 1][j]  # _purpose: Combine 0-use OR >=1-use match.
    return dp[m][n]  # _purpose: Full-string match result.


def diameter_of_binary_tree(root: TreeNode | None) -> int:  # _purpose: LC #543 — Longest path (edge count) between any two tree nodes.
    best = 0  # _purpose: Maximum diameter (in edges) across all nodes as apex.

    def height(node: TreeNode | None) -> int:  # _purpose: Return node height while updating `best` with `left_h + right_h`.
        nonlocal best  # _purpose: Allow updating outer `best`.
        if not node:  # _purpose: Empty subtree has height 0.
            return 0  # _purpose: Base case.
        lh = height(node.left)  # _purpose: Height of left subtree.
        rh = height(node.right)  # _purpose: Height of right subtree.
        best = max(best, lh + rh)  # _purpose: Longest path passing through `node` uses `lh + rh` edges!
        return 1 + max(lh, rh)  # _purpose: Return height upward to parent.

    height(root)  # _purpose: Run post-order DFS.
    return best  # _purpose: Return max edge diameter.


def find_peak_element(nums: list[int]) -> int:  # _purpose: LC #162 — Find ANY local peak in O(log N) using slope direction.
    l, r = 0, len(nums) - 1  # _purpose: Search range `[l, r]`.
    while l < r:  # _purpose: Converge onto a guaranteed peak (`nums[-1] = nums[n] = -inf`).
        mid = l + (r - l) // 2  # _purpose: Compare `nums[mid]` with its right neighbor `nums[mid + 1]`.
        if nums[mid] < nums[mid + 1]:  # _purpose: Rising slope -> a peak MUST exist somewhere on the right (`[mid+1..r]`)!
            l = mid + 1  # _purpose: Move right.
        else:  # _purpose: Falling slope -> `mid` itself or something left of `mid` is a peak!
            r = mid  # _purpose: Keep `mid` in range.
    return l  # _purpose: `l == r` is a valid peak index.


def search_range(nums: list[int], target: int) -> list[int]:  # _purpose: LC #34 — First and last index of `target` in sorted array in O(log N).
    def find_bound(is_first: bool) -> int:  # _purpose: Reusable binary search finding either leftmost or rightmost `target`.
        l, r, ans = 0, len(nums) - 1, -1  # _purpose: Initialize bounds and `-1` not-found sentinel.
        while l <= r:  # _purpose: Standard binary search loop.
            mid = l + (r - l) // 2  # _purpose: Midpoint.
            if nums[mid] == target:  # _purpose: Found `target` — record it, then keep pushing left (for first) or right (for last)!
                ans = mid  # _purpose: Candidate bound found.
                if is_first:  # _purpose: Look even earlier on the left.
                    r = mid - 1  # _purpose: Shrink right bound.
                else:  # _purpose: Look even later on the right.
                    l = mid + 1  # _purpose: Advance left bound.
            elif nums[mid] < target:  # _purpose: Too small -> go right.
                l = mid + 1  # _purpose: Advance `l`.
            else:  # _purpose: Too big -> go left.
                r = mid - 1  # _purpose: Retreat `r`.
        return ans  # _purpose: Return bound index or `-1`.

    return [find_bound(True), find_bound(False)]  # _purpose: Compute `[first, last]` using one shared helper.


def accounts_merge(accounts: list[list[str]]) -> list[list[str]]:  # _purpose: LC #721 — Merge accounts sharing any email via Union-Find.
    n = len(accounts)  # _purpose: Number of raw account records.
    parent = list(range(n))  # _purpose: Union-Find parent array over account indices `0..n-1`.

    def find(x: int) -> int:  # _purpose: Path-halving root finder.
        while parent[x] != x:  # _purpose: Walk up to root.
            parent[x] = parent[parent[x]]  # _purpose: Compress path.
            x = parent[x]  # _purpose: Step up.
        return x  # _purpose: Return root account index.

    email_to_acc: dict[str, int] = {}  # _purpose: Map `email -> first_account_index_owning_it`.
    for i, acc in enumerate(accounts):  # _purpose: Iterate over every account.
        for email in acc[1:]:  # _purpose: Skip `acc[0]` (owner name) and process all emails.
            if email in email_to_acc:  # _purpose: Seen this email before -> merge account `i` with previous owner!
                ri, rj = find(i), find(email_to_acc[email])  # _purpose: Locate both roots.
                if ri != rj:  # _purpose: Unite distinct account groups.
                    parent[ri] = rj  # _purpose: Link `ri` under `rj`.
            else:  # _purpose: First time seeing `email`.
                email_to_acc[email] = i  # _purpose: Record account `i` as owner.

    grouped: dict[int, list[str]] = defaultdict(list)  # _purpose: Collect all emails belonging to each merged root account.
    for email, acc_idx in email_to_acc.items():  # _purpose: Group unique emails by root representative.
        grouped[find(acc_idx)].append(email)  # _purpose: Append email to its root bucket.

    return [[accounts[root][0]] + sorted(emails) for root, emails in grouped.items()]  # _purpose: Prepend owner name and sort emails lexicographically.


def swim_in_water(grid: list[list[int]]) -> int:  # _purpose: LC #778 — Minimum max-elevation path from `(0,0)` to `(n-1,n-1)` (Modified Dijkstra).
    n = len(grid)  # _purpose: Square grid dimension.
    pq = [(grid[0][0], 0, 0)]  # _purpose: Min-heap of `(max_elevation_so_far, r, c)`.
    visited = {(0, 0)}  # _purpose: Once a cell is popped/pushed via min-elevation frontier, we never need a higher path to it.
    while pq:  # _purpose: Always expand the lowest-elevation reachable boundary cell next.
        t, r, c = heapq.heappop(pq)  # _purpose: Pop cell with minimum bottleneck elevation `t`.
        if r == n - 1 and c == n - 1:  # _purpose: Reached bottom-right destination!
            return t  # _purpose: First time reaching `(n-1, n-1)` gives the minimum possible time `t`.
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):  # _purpose: Check 4 cardinal neighbors.
            nr, nc = r + dr, c + dc  # _purpose: Neighbor coordinates.
            if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in visited:  # _purpose: In bounds and unvisited.
                visited.add((nr, nc))  # _purpose: Mark visited on enqueue.
                heapq.heappush(pq, (max(t, grid[nr][nc]), nr, nc))  # _purpose: Path bottleneck updates to `max(t, grid[nr][nc])`.
    return -1  # _purpose: Unreachable fallback.


class TestFAANGMissingClassics(unittest.TestCase):  # _purpose: Unit tests verifying all 12 FAANG classic solutions.
    def test_matrix_and_math(self):  # _purpose: Test Rotate Image, Spiral Matrix, Set Matrix Zeroes, and Pow(x, n).
        m1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]  # _purpose: 3x3 matrix.
        rotate_image(m1)  # _purpose: Rotate 90° clockwise.
        self.assertEqual(m1, [[7, 4, 1], [8, 5, 2], [9, 6, 3]])  # _purpose: Verify rotated matrix.
        self.assertEqual(spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), [1, 2, 3, 6, 9, 8, 7, 4, 5])  # _purpose: Verify spiral order.
        m2 = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]  # _purpose: Matrix with center 0.
        set_zeroes(m2)  # _purpose: Zero center row and col.
        self.assertEqual(m2, [[1, 0, 1], [0, 0, 0], [1, 0, 1]])  # _purpose: Verify zeroed cross.
        self.assertAlmostEqual(my_pow(2.0, -2), 0.25)  # _purpose: `2^-2 = 0.25`.

    def test_palindromes_and_regex(self):  # _purpose: Test LC #5, #647, and #10.
        self.assertIn(longest_palindrome_substring("babad"), {"bab", "aba"})  # _purpose: Either length-3 palindrome is valid.
        self.assertEqual(count_palindromic_substrings("aaa"), 6)  # _purpose: `"a"`, `"a"`, `"a"`, `"aa"`, `"aa"`, `"aaa"`.
        self.assertTrue(is_regex_match("aab", "c*a*b"))  # _purpose: `c*` matches 0 `'c'`s, `a*` matches `"aa"`, `b` matches `"b"`.
        self.assertFalse(is_regex_match("mississippi", "mis*is*p*."))  # _purpose: Missing extra `'p'`.

    def test_tree_bs_graph_classics(self):  # _purpose: Test Diameter, Peak Element, Search Range, Accounts Merge, and Swim in Water.
        tree = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))  # _purpose: Diameter `4 -> 2 -> 1 -> 3` = 3 edges.
        self.assertEqual(diameter_of_binary_tree(tree), 3)  # _purpose: Expect 3 edges.
        self.assertIn(find_peak_element([1, 2, 1, 3, 5, 6, 4]), {1, 5})  # _purpose: Either peak index 1 or 5 is valid.
        self.assertEqual(search_range([5, 7, 7, 8, 8, 10], 8), [3, 4])  # _purpose: `8` spans indices `[3, 4]`.
        self.assertEqual(search_range([5, 7, 7, 8, 8, 10], 6), [-1, -1])  # _purpose: Missing target returns `[-1, -1]`.

        merged = accounts_merge([["John", "johnsmith@mail.com", "john_newyork@mail.com"], ["John", "johnsmith@mail.com", "john00@mail.com"], ["Mary", "mary@mail.com"]])  # _purpose: First two John accounts merge via `johnsmith@mail.com`.
        self.assertEqual(sorted(merged), [["John", "john00@mail.com", "john_newyork@mail.com", "johnsmith@mail.com"], ["Mary", "mary@mail.com"]])  # _purpose: Verify merged sorted emails.
        self.assertEqual(swim_in_water([[0, 2], [1, 3]]), 3)  # _purpose: Must pass through elevation 3.


if __name__ == "__main__":  # _purpose: Direct script execution guard.
    unittest.main()  # _purpose: Run all 12 classic tests.
