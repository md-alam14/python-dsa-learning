"""LeetCode 5-YoE Module 08: Greedy, Bitwise & Senior Design Coding."""  # _purpose: Module docstring for Greedy, Bitwise, and Design problems.

from dataclasses import dataclass, field  # _purpose: Clean node structure for In-Memory File System.
import random  # _purpose: Uniform O(1) random element selection for `RandomizedSet`.
import unittest  # _purpose: Standard unit test runner.


def max_subarray(nums: list[int]) -> int:  # _purpose: LC #53 — Kadane's Algorithm for maximum contiguous subarray sum.
    cur = best = nums[0]  # _purpose: Initialize both current subarray and global best to first element (handles all-negative arrays!).
    for x in nums[1:]:  # _purpose: Decide for each `x`: start fresh at `x`, or extend previous subarray `cur + x`.
        cur = max(x, cur + x)  # _purpose: Drop negative prefix whenever `cur < 0`.
        best = max(best, cur)  # _purpose: Update global maximum subarray sum.
    return best  # _purpose: Return largest subarray sum.


def can_jump(nums: list[int]) -> bool:  # _purpose: LC #55 — Check if last index is reachable via greedy farthest reach.
    farthest = 0  # _purpose: Highest index reachable from `0..i-1`.
    for i, step in enumerate(nums):  # _purpose: Walk indices left to right.
        if i > farthest:  # _purpose: Reached an index that no earlier jump could reach -> stuck!
            return False  # _purpose: Cannot reach end.
        farthest = max(farthest, i + step)  # _purpose: Extend farthest reachable index.
    return True  # _purpose: Completed loop without getting stuck -> end is reachable.


def jump_game_ii(nums: list[int]) -> int:  # _purpose: LC #45 — Minimum jumps to reach end (implicit greedy BFS levels).
    jumps = cur_end = farthest = 0  # _purpose: `cur_end` = end of current jump level; `farthest` = reach of next jump level.
    for i in range(len(nums) - 1):  # _purpose: Stop at `len(nums) - 2` because once we reach `n - 1` no more jump is needed!
        farthest = max(farthest, i + nums[i])  # _purpose: Track best next-jump reach seen across current level.
        if i == cur_end:  # _purpose: Exhausted current jump's window -> MUST take 1 jump to enter next farthest window.
            jumps += 1  # _purpose: Increment jump count.
            cur_end = farthest  # _purpose: Next level extends up to `farthest`.
    return jumps  # _purpose: Return minimum jumps.


def can_complete_circuit(gas: list[int], cost: list[int]) -> int:  # _purpose: LC #134 — Unique starting gas station for circular trip.
    if sum(gas) < sum(cost):  # _purpose: Global check: impossible if total fuel < total cost.
        return -1  # _purpose: No valid start exists.
    tank = start = 0  # _purpose: Otherwise a unique valid start is guaranteed; greedily reset whenever `tank < 0`.
    for i, (g, c) in enumerate(zip(gas, cost)):  # _purpose: Simulate net fuel change at station `i`.
        tank += g - c  # _purpose: Add gas gained minus cost to next station.
        if tank < 0:  # _purpose: Ran out of fuel before reaching `i + 1` -> NONE of `[start..i]` can be the answer!
            tank = 0  # _purpose: Reset tank to 0.
            start = i + 1  # _purpose: Try `i + 1` as new candidate start.
    return start  # _purpose: Return valid start station index.


def single_number(nums: list[int]) -> int:  # _purpose: LC #136 — Find single unpaired number using XOR (`a ^ a = 0`, `a ^ 0 = a`).
    ans = 0  # _purpose: XOR identity element is 0.
    for x in nums:  # _purpose: Duplicate numbers cancel out pairwise.
        ans ^= x  # _purpose: Accumulate XOR.
    return ans  # _purpose: Only the single unique number survives.


def hamming_weight(n: int) -> int:  # _purpose: LC #191 — Count set (`1`) bits using Brian Kernighan's trick.
    count = 0  # _purpose: Set-bit counter.
    while n:  # _purpose: Loops ONLY as many times as there are `1` bits!
        n &= n - 1  # _purpose: Clears the rightmost `1` bit in `n` in one instruction!
        count += 1  # _purpose: Increment popcount.
    return count  # _purpose: Return total number of `1` bits.


def count_bits(n: int) -> list[int]:  # _purpose: LC #338 — Bit counts for `0..n` in O(N) using DP.
    dp = [0] * (n + 1)  # _purpose: `dp[i]` stores number of `1` bits in binary `i`.
    for i in range(1, n + 1):  # _purpose: Reuse `dp[i >> 1]` (all bits except lowest) + `(i & 1)` (lowest bit).
        dp[i] = dp[i >> 1] + (i & 1)  # _purpose: O(1) transition per integer.
    return dp  # _purpose: Return bit-count array.


def get_sum_32bit(a: int, b: int) -> int:  # _purpose: LC #371 — Add two ints without `+` or `-`, handling Python's infinite sign bits.
    mask = 0xFFFFFFFF  # _purpose: 32-bit mask simulating fixed-width unsigned arithmetic.
    max_int = 0x7FFFFFFF  # _purpose: Signed 32-bit max (`2^31 - 1`).
    while b != 0:  # _purpose: Repeat until carry becomes 0.
        carry = ((a & b) << 1) & mask  # _purpose: Calculate carry bits shifted left, masked to 32 bits.
        a = (a ^ b) & mask  # _purpose: Sum without carry, masked to 32 bits.
        b = carry  # _purpose: Loop to add carry.
    return a if a <= max_int else ~(a ^ mask)  # _purpose: Convert negative 32-bit two's complement back to Python negative int.


class RandomizedSet:  # _purpose: LC #380 — O(1) average `insert`, `remove`, and uniform `get_random`.
    def __init__(self) -> None:  # _purpose: Pair a contiguous list (for O(1) random index) with a dict (for O(1) index lookup).
        self._arr: list[int] = []  # _purpose: Dense array of values enabling `random.choice(self._arr)` in O(1).
        self._pos: dict[int, int] = {}  # _purpose: Map `val -> index in self._arr` for O(1) membership & removal.

    def insert(self, val: int) -> bool:  # _purpose: Insert `val` if absent; return `True` if newly inserted.
        if val in self._pos:  # _purpose: Duplicate check in O(1).
            return False  # _purpose: Already present.
        self._pos[val] = len(self._arr)  # _purpose: Record index where `val` will sit.
        self._arr.append(val)  # _purpose: Append at end in O(1) amortized.
        return True  # _purpose: Inserted.

    def remove(self, val: int) -> bool:  # _purpose: Swap-with-last trick removes from middle of array in O(1)!
        if val not in self._pos:  # _purpose: Absent check in O(1).
            return False  # _purpose: Nothing to remove.
        idx = self._pos[val]  # _purpose: Current index of `val` to overwrite.
        last = self._arr[-1]  # _purpose: Value currently at the end of array.
        self._arr[idx] = last  # _purpose: Move `last` into slot `idx` (even if `idx == len-1`, this is harmless!).
        self._pos[last] = idx  # _purpose: Update `last`'s recorded index BEFORE deleting `val`!
        self._arr.pop()  # _purpose: Pop duplicate tail in O(1).
        del self._pos[val]  # _purpose: Delete `val` from dict in O(1) (safe even when `val == last`).
        return True  # _purpose: Removed.

    def get_random(self) -> int:  # _purpose: Return uniformly random existing element in O(1).
        return random.choice(self._arr)  # _purpose: Pick random index from dense array.


@dataclass  # _purpose: Represent either a directory or a file node in an In-Memory File System.
class _FSNode:  # _purpose: Tree node inside `FileSystem`.
    is_file: bool = False  # _purpose: Distinguish file leaf from directory node.
    content: list[str] = field(default_factory=list)  # _purpose: Store file chunks in a list so appends are O(1) and reads join once!
    children: dict[str, "_FSNode"] = field(default_factory=dict)  # _purpose: Subdirectories/files keyed by entry name.


class FileSystem:  # _purpose: LC #588 — Design In-Memory File System (`ls`, `mkdir`, `addContentToFile`, `readContentFromFile`).
    def __init__(self) -> None:  # _purpose: Initialize root directory `"/"`.
        self.root = _FSNode()  # _purpose: Root directory node.

    def _traverse(self, path: str, create: bool = False) -> _FSNode:  # _purpose: Shared helper walking `/a/b/c` components, optionally creating missing dirs.
        cur = self.root  # _purpose: Start from `"/"`.
        if path == "/":  # _purpose: Root path returns root immediately.
            return cur  # _purpose: Return root node.
        for part in path.strip("/").split("/"):  # _purpose: Split path into clean segment names.
            if part not in cur.children:  # _purpose: Segment does not exist yet.
                if not create:  # _purpose: Read-only traversal fails cleanly if path missing.
                    raise FileNotFoundError(path)  # _purpose: Explicit missing-path error.
                cur.children[part] = _FSNode()  # _purpose: Auto-create intermediate directory/file node (`mkdir -p` behavior).
            cur = cur.children[part]  # _purpose: Step into child node.
        return cur  # _purpose: Return target `_FSNode`.

    def ls(self, path: str) -> list[str]:  # _purpose: Return `[filename]` for file paths or sorted child names for directories.
        node = self._traverse(path)  # _purpose: Locate node at `path`.
        if node.is_file:  # _purpose: File path returns just its own basename.
            return [path.rsplit("/", 1)[-1]]  # _purpose: Extract filename after last `'/'`.
        return sorted(node.children.keys())  # _purpose: Directory returns lexicographically sorted entry names.

    def mkdir(self, path: str) -> None:  # _purpose: Create directory path recursively.
        self._traverse(path, create=True)  # _purpose: Traverse with `create=True`.

    def add_content_to_file(self, file_path: str, content: str) -> None:  # _purpose: Create file if missing and append `content`.
        node = self._traverse(file_path, create=True)  # _purpose: Locate or create file node.
        node.is_file = True  # _purpose: Mark node as a file.
        node.content.append(content)  # _purpose: Append string chunk in O(1).

    def read_content_from_file(self, file_path: str) -> str:  # _purpose: Read full concatenated content of file.
        node = self._traverse(file_path)  # _purpose: Locate existing file node.
        return "".join(node.content)  # _purpose: Join chunks in O(total_length).


class TestModule08(unittest.TestCase):  # _purpose: Unit tests for Greedy, Bitwise, and Design problems.
    def test_greedy_and_bits(self):  # _purpose: Test Kadane, Jump Game I/II, Gas Station, and Bitwise ops.
        self.assertEqual(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6)  # _purpose: `[4,-1,2,1]` sums to 6.
        self.assertTrue(can_jump([2, 3, 1, 1, 4]))  # _purpose: Can reach end.
        self.assertFalse(can_jump([3, 2, 1, 0, 4]))  # _purpose: Trapped at index 3 (`0`).
        self.assertEqual(jump_game_ii([2, 3, 1, 1, 4]), 2)  # _purpose: `0 -> 1 -> 4` takes 2 jumps.
        self.assertEqual(can_complete_circuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), 3)  # _purpose: Starting at station 3 completes circle.
        self.assertEqual(single_number([4, 1, 2, 1, 2]), 4)  # _purpose: `4` appears once.
        self.assertEqual(hamming_weight(11), 3)  # _purpose: Binary `1011` has 3 set bits.
        self.assertEqual(count_bits(5), [0, 1, 1, 2, 1, 2])  # _purpose: Bit counts for `0..5`.
        self.assertEqual(get_sum_32bit(-12, 5), -7)  # _purpose: `-12 + 5 = -7`.

    def test_randomized_set(self):  # _purpose: Test O(1) insert, remove, and random lookup.
        rs = RandomizedSet()  # _purpose: Create RandomizedSet.
        self.assertTrue(rs.insert(1))  # _purpose: Insert 1 succeeds.
        self.assertFalse(rs.remove(2))  # _purpose: Removing absent 2 returns `False`.
        self.assertTrue(rs.insert(2))  # _purpose: Insert 2 succeeds.
        self.assertIn(rs.get_random(), {1, 2})  # _purpose: Random returns either 1 or 2.
        self.assertTrue(rs.remove(1))  # _purpose: Swap-with-last removes 1.
        self.assertEqual(rs.get_random(), 2)  # _purpose: Only 2 remains.

    def test_in_memory_filesystem(self):  # _purpose: Test directory creation, ls, file write/append, and read.
        fs = FileSystem()  # _purpose: Create empty filesystem.
        self.assertEqual(fs.ls("/"), [])  # _purpose: Root starts empty.
        fs.mkdir("/a/b/c")  # _purpose: Recursively create `/a/b/c`.
        fs.add_content_to_file("/a/b/c/d", "hello")  # _purpose: Create file `d` with `"hello"`.
        self.assertEqual(fs.ls("/"), ["a"])  # _purpose: Root contains `["a"]`.
        self.assertEqual(fs.ls("/a/b/c/d"), ["d"])  # _purpose: `ls` on file returns `[filename]`.
        self.assertEqual(fs.read_content_from_file("/a/b/c/d"), "hello")  # _purpose: Read `"hello"`.
        fs.add_content_to_file("/a/b/c/d", " world")  # _purpose: Append `" world"`.
        self.assertEqual(fs.read_content_from_file("/a/b/c/d"), "hello world")  # _purpose: Confirm appended content.


if __name__ == "__main__":  # _purpose: Direct script execution guard.
    unittest.main()  # _purpose: Run all Module 08 tests.
