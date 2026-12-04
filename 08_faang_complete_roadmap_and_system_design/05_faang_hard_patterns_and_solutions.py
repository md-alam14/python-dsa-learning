"""FAANG Extra Advanced Algorithms (with line-by-line beginner explanations)."""  # _purpose: Covers advanced FAANG patterns (Fenwick Tree, Segment Tree, Kruskal MST, KMP, Quickselect, 2D Matrix DP).

import random  # _purpose: Randomized pivot selection ensures Quickselect runs in O(N) expected time even on sorted arrays.
import unittest  # _purpose: Standard unit testing framework to verify every algorithm.


class FenwickTree:  # _purpose: Binary Indexed Tree (LC #307) — Point Update + Prefix Sum in O(log N) time, O(N) space.
    """1-indexed Fenwick Tree supporting point updates and prefix/range sums."""  # _purpose: Explain 1-indexing (required so `i & -i` lowest-set-bit trick works).

    def __init__(self, nums: list[int]) -> None:  # _purpose: Build Fenwick Tree from initial array in O(N log N) (or O(N)).
        self.n = len(nums)  # _purpose: Number of elements.
        self.nums = [0] * self.n  # _purpose: Keep original array values so `update(index, new_val)` can compute `delta = new_val - old_val`.
        self.tree = [0] * (self.n + 1)  # _purpose: 1-indexed internal BIT array (`tree[0]` unused).
        for i, val in enumerate(nums):  # _purpose: Populate tree with initial values.
            self.update(i, val)  # _purpose: Add each initial value into responsible tree buckets.

    def update(self, index: int, val: int) -> None:  # _purpose: Set `nums[index] = val` and propagate difference upward in O(log N).
        delta = val - self.nums[index]  # _purpose: Compute how much the value changed.
        self.nums[index] = val  # _purpose: Store new value in `self.nums`.
        i = index + 1  # _purpose: Convert 0-based `index` to 1-based BIT index `i`.
        while i <= self.n:  # _purpose: Climb upward to all ancestor ranges covering `index`.
            self.tree[i] += delta  # _purpose: Update partial sum bucket.
            i += i & -i  # _purpose: `i & -i` isolates lowest set bit; adding it jumps to the next parent bucket!

    def prefix_sum(self, index: int) -> int:  # _purpose: Compute sum of `nums[0 .. index]` inclusive in O(log N).
        total = 0  # _purpose: Accumulator for prefix sum.
        i = index + 1  # _purpose: Convert 0-based `index` to 1-based BIT index.
        while i > 0:  # _purpose: Strip lowest set bit repeatedly to sum disjoint power-of-2 segments.
            total += self.tree[i]  # _purpose: Add current bucket's range sum.
            i -= i & -i  # _purpose: Drop lowest set bit to jump to previous non-overlapping segment.
        return total  # _purpose: Return total prefix sum.

    def sum_range(self, left: int, right: int) -> int:  # _purpose: Sum `nums[left .. right]` inclusive in O(log N).
        if left == 0:  # _purpose: No left prefix to subtract when starting at 0.
            return self.prefix_sum(right)  # _purpose: Directly return `prefix_sum(right)`.
        return self.prefix_sum(right) - self.prefix_sum(left - 1)  # _purpose: Inclusion-exclusion: `sum(0..right) - sum(0..left-1)`.


class SegmentTreeMax:  # _purpose: Iterative Segment Tree supporting Range Maximum Query & Point Update in O(log N).
    """Bottom-up iterative Segment Tree (2*N memory, zero recursion overhead)."""  # _purpose: Explain why bottom-up segment tree is clean & fast in Python.

    def __init__(self, nums: list[int]) -> None:  # _purpose: Store leaves in `tree[n..2n-1]` and internal max nodes in `tree[1..n-1]`.
        self.n = len(nums)  # _purpose: Input size.
        self.tree = [0] * (2 * self.n)  # _purpose: Allocate `2 * n` array (index 0 unused).
        for i, v in enumerate(nums):  # _purpose: Copy leaves into second half of `tree`.
            self.tree[self.n + i] = v  # _purpose: Leaf `i` sits at `n + i`.
        for i in range(self.n - 1, 0, -1):  # _purpose: Build internal parents bottom-up from `n - 1` down to `1`.
            self.tree[i] = max(self.tree[2 * i], self.tree[2 * i + 1])  # _purpose: Parent stores max of left (`2i`) and right (`2i+1`) children.

    def update(self, index: int, val: int) -> None:  # _purpose: Update `nums[index] = val` and refresh ancestors up to root `1`.
        pos = index + self.n  # _purpose: Locate leaf slot.
        self.tree[pos] = val  # _purpose: Write new leaf value.
        while pos > 1:  # _purpose: Walk upward until reaching root `1`.
            pos //= 2  # _purpose: Move to parent node.
            self.tree[pos] = max(self.tree[2 * pos], self.tree[2 * pos + 1])  # _purpose: Recompute parent's max from its two children.

    def query_max(self, left: int, right: int) -> int:  # _purpose: Return maximum over inclusive range `[left, right]` in O(log N).
        l = left + self.n  # _purpose: Left leaf pointer.
        r = right + self.n  # _purpose: Right leaf pointer.
        ans = float("-inf")  # _purpose: Identity value for `max`.
        while l <= r:  # _purpose: Shrink range inward while climbing tree levels.
            if l % 2 == 1:  # _purpose: If `l` is a RIGHT child (odd index), its parent covers outside `[l..r]`, so include `tree[l]` now and step right!
                ans = max(ans, self.tree[l])  # _purpose: Include boundary node.
                l += 1  # _purpose: Move `l` inward before climbing.
            if r % 2 == 0:  # _purpose: If `r` is a LEFT child (even index), its parent covers outside `[l..r]`, so include `tree[r]` now and step left!
                ans = max(ans, self.tree[r])  # _purpose: Include boundary node.
                r -= 1  # _purpose: Move `r` inward before climbing.
            l //= 2  # _purpose: Climb `l` to parent level.
            r //= 2  # _purpose: Climb `r` to parent level.
        return int(ans)  # _purpose: Return maximum value in `[left, right]`.


def min_cost_connect_points(points: list[list[int]]) -> int:  # _purpose: LC #1584 — Kruskal's Minimum Spanning Tree (MST) using Union-Find.
    n = len(points)  # _purpose: Number of 2D points.
    edges: list[tuple[int, int, int]] = []  # _purpose: Collect all `(manhattan_dist, i, j)` candidate edges.
    for i in range(n):  # _purpose: Pair every point `i` with every later point `j`.
        x1, y1 = points[i]  # _purpose: Coordinates of point `i`.
        for j in range(i + 1, n):  # _purpose: Avoid duplicate undirected edges by starting at `i + 1`.
            x2, y2 = points[j]  # _purpose: Coordinates of point `j`.
            edges.append((abs(x1 - x2) + abs(y1 - y2), i, j))  # _purpose: Manhattan distance is edge weight.
    edges.sort()  # _purpose: Kruskal's core idea: sort ALL edges from cheapest to most expensive!

    parent = list(range(n))  # _purpose: Union-Find parent array.
    rank = [0] * n  # _purpose: Union-by-rank array.

    def find(x: int) -> int:  # _purpose: Find root representative with path halving.
        while parent[x] != x:  # _purpose: Walk toward root.
            parent[x] = parent[parent[x]]  # _purpose: Path halving optimization.
            x = parent[x]  # _purpose: Step up.
        return x  # _purpose: Return root.

    def union(a: int, b: int) -> bool:  # _purpose: Connect components of `a` and `b`; return `False` if already connected (would form cycle!).
        ra, rb = find(a), find(b)  # _purpose: Locate roots.
        if ra == rb:  # _purpose: Adding this edge creates a cycle -> skip it in MST!
            return False  # _purpose: Reject cyclic edge.
        if rank[ra] < rank[rb]:  # _purpose: Union by rank.
            ra, rb = rb, ra  # _purpose: Keep taller tree as root.
        parent[rb] = ra  # _purpose: Merge `rb` into `ra`.
        if rank[ra] == rank[rb]:  # _purpose: Bump rank on tie.
            rank[ra] += 1  # _purpose: Increment height upper bound.
        return True  # _purpose: Edge accepted into MST.

    total_cost = 0  # _purpose: Sum of accepted MST edge weights.
    edges_used = 0  # _purpose: MST of `n` nodes always contains exactly `n - 1` edges!
    for cost, u, v in edges:  # _purpose: Greedily try cheapest remaining edge.
        if union(u, v):  # _purpose: Accept edge iff it connects two separate components.
            total_cost += cost  # _purpose: Add edge cost.
            edges_used += 1  # _purpose: Increment accepted edge count.
            if edges_used == n - 1:  # _purpose: Early stop as soon as all `n` points are connected!
                break  # _purpose: MST complete.
    return total_cost  # _purpose: Return minimum total Manhattan cost.


def kmp_search(haystack: str, needle: str) -> int:  # _purpose: LC #28 — KMP substring search in guaranteed O(N + M) worst-case time!
    if needle == "":  # _purpose: Empty pattern matches at index 0 by convention.
        return 0  # _purpose: Return 0.
    lps = [0] * len(needle)  # _purpose: Longest Proper Prefix which is also Suffix (`lps[i]`) for `needle[0..i]`.
    prev_lps = 0  # _purpose: Length of previous longest matching prefix-suffix.
    i = 1  # _purpose: Build `lps` starting from index 1 (`lps[0]` is always 0).
    while i < len(needle):  # _purpose: Precompute fallback jumps inside `needle` in O(M).
        if needle[i] == needle[prev_lps]:  # _purpose: Prefix extends by 1 character!
            prev_lps += 1  # _purpose: Increment matched prefix length.
            lps[i] = prev_lps  # _purpose: Record `lps[i]`.
            i += 1  # _purpose: Advance `i`.
        elif prev_lps == 0:  # _purpose: No shorter prefix to fall back to -> `lps[i] = 0`.
            lps[i] = 0  # _purpose: Zero prefix match here.
            i += 1  # _purpose: Advance `i`.
        else:  # _purpose: Mismatch after partial match -> fall back to `lps[prev_lps - 1]` WITHOUT moving `i`!
            prev_lps = lps[prev_lps - 1]  # _purpose: Jump back inside `needle`.

    hi = ni = 0  # _purpose: `hi` walks `haystack` (NEVER moves backward!); `ni` tracks matched index in `needle`.
    while hi < len(haystack):  # _purpose: Scan `haystack` in O(N).
        if haystack[hi] == needle[ni]:  # _purpose: Characters match -> advance both pointers.
            hi += 1  # _purpose: Next haystack char.
            ni += 1  # _purpose: Next needle char.
            if ni == len(needle):  # _purpose: Entire `needle` matched!
                return hi - len(needle)  # _purpose: Return starting index of match in `haystack`.
        elif ni == 0:  # _purpose: Mismatch at very start of `needle` -> advance `hi` by 1.
            hi += 1  # _purpose: Step haystack forward.
        else:  # _purpose: Partial match failed -> shift `needle` using `lps[ni - 1]` instead of restarting `hi`!
            ni = lps[ni - 1]  # _purpose: Reuse already-matched prefix!
    return -1  # _purpose: `needle` not found in `haystack`.


def find_kth_largest_quickselect(nums: list[int], k: int) -> int:  # _purpose: LC #215 — 3-way Quickselect in O(N) average time (handles duplicates!).
    target_idx = len(nums) - k  # _purpose: `k`-th largest in ascending sorted order sits at index `len(nums) - k`.

    def select(arr: list[int], idx: int) -> int:  # _purpose: 3-way partition avoids O(N^2) slowdown when many duplicate values exist!
        pivot = random.choice(arr)  # _purpose: Pick random pivot so sorted inputs cannot trigger worst case.
        less = [x for x in arr if x < pivot]  # _purpose: Elements strictly smaller than `pivot`.
        equal = [x for x in arr if x == pivot]  # _purpose: Elements equal to `pivot`.
        greater = [x for x in arr if x > pivot]  # _purpose: Elements strictly greater than `pivot`.
        if idx < len(less):  # _purpose: Target index falls inside `less` bucket.
            return select(less, idx)  # _purpose: Recurse into `less`.
        if idx < len(less) + len(equal):  # _purpose: Target index falls inside `equal` bucket -> answer IS `pivot`!
            return pivot  # _purpose: Found `k`-th largest!
        return select(greater, idx - len(less) - len(equal))  # _purpose: Adjust relative index and recurse into `greater`.

    return select(nums, target_idx)  # _purpose: Run Quickselect for `target_idx`.


def unique_paths(m: int, n: int) -> int:  # _purpose: LC #62 — Number of top-left to bottom-right grid paths in O(N) space.
    row = [1] * n  # _purpose: Top row has only 1 way to reach every cell (go right only).
    for _ in range(1, m):  # _purpose: Process remaining `m - 1` rows.
        for c in range(1, n):  # _purpose: Paths to `(r, c)` = paths from above (`row[c]`) + paths from left (`row[c-1]`).
            row[c] += row[c - 1]  # _purpose: Update in place so `row[c]` becomes new row's value!
    return row[-1]  # _purpose: Bottom-right cell holds total unique paths.


def longest_increasing_path_matrix(matrix: list[list[int]]) -> int:  # _purpose: LC #329 — DFS + Memoization on Grid DAG (`O(R * C)`).
    rows, cols = len(matrix), len(matrix[0])  # _purpose: Grid dimensions.
    memo = [[0] * cols for _ in range(rows)]  # _purpose: Cache longest increasing path starting at `(r, c)`; `0` = uncomputed.

    def dfs(r: int, c: int) -> int:  # _purpose: Strictly increasing values guarantee NO cycles, so no `visited` set is needed!
        if memo[r][c]:  # _purpose: Return cached result in O(1) if already computed.
            return memo[r][c]  # _purpose: Memo hit.
        best = 1  # _purpose: Every cell itself forms a path of length at least 1.
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):  # _purpose: Check 4 neighbors.
            nr, nc = r + dr, c + dc  # _purpose: Neighbor coords.
            if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:  # _purpose: Strictly greater neighbor is valid next step.
                best = max(best, 1 + dfs(nr, nc))  # _purpose: Take longest continuation.
        memo[r][c] = best  # _purpose: Save in memo table.
        return best  # _purpose: Return longest path from `(r, c)`.

    return max(dfs(r, c) for r in range(rows) for c in range(cols))  # _purpose: Try every cell as path start and return global max.


class TestFAANGExtra(unittest.TestCase):  # _purpose: Unit tests verifying all advanced FAANG algorithms.
    def test_fenwick_and_segment_tree(self):  # _purpose: Test Fenwick range sum & Segment Tree range max with updates.
        ft = FenwickTree([1, 3, 5])  # _purpose: Initial array `[1, 3, 5]`.
        self.assertEqual(ft.sum_range(0, 2), 9)  # _purpose: `1 + 3 + 5 = 9`.
        ft.update(1, 2)  # _purpose: Update index 1 from 3 -> 2 (`[1, 2, 5]`).
        self.assertEqual(ft.sum_range(0, 2), 8)  # _purpose: `1 + 2 + 5 = 8`.

        st = SegmentTreeMax([2, 5, 1, 4, 9, 3])  # _purpose: Initial max array.
        self.assertEqual(st.query_max(0, 3), 5)  # _purpose: Max of `[2, 5, 1, 4]` is `5`.
        self.assertEqual(st.query_max(2, 5), 9)  # _purpose: Max of `[1, 4, 9, 3]` is `9`.
        st.update(2, 12)  # _purpose: Update index 2 to `12`.
        self.assertEqual(st.query_max(0, 3), 12)  # _purpose: New max over `[0..3]` is `12`.

    def test_kruskal_mst(self):  # _purpose: Test LC #1584 Min Cost to Connect All Points.
        self.assertEqual(min_cost_connect_points([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]), 20)  # _purpose: Optimal MST weight is 20.

    def test_kmp_and_quickselect(self):  # _purpose: Test KMP substring match and Quickselect.
        self.assertEqual(kmp_search("ababcabcabababd", "ababd"), 10)  # _purpose: Pattern `"ababd"` starts at index 10.
        self.assertEqual(kmp_search("aaaaa", "bba"), -1)  # _purpose: Missing pattern returns `-1`.
        self.assertEqual(find_kth_largest_quickselect([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4)  # _purpose: 4th largest is `4`.

    def test_2d_matrix_dp(self):  # _purpose: Test Unique Paths and Longest Increasing Path in Matrix.
        self.assertEqual(unique_paths(3, 7), 28)  # _purpose: 3x7 grid has `C(8, 2) = 28` paths.
        self.assertEqual(longest_increasing_path_matrix([[9, 9, 4], [6, 6, 8], [2, 1, 1]]), 4)  # _purpose: `1 -> 2 -> 6 -> 9` has length 4.


if __name__ == "__main__":  # _purpose: Direct script execution guard.
    unittest.main()  # _purpose: Run all advanced FAANG tests.
