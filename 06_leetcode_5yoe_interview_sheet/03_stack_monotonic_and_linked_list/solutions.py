"""LeetCode 5-YoE Module 03: Stack, Monotonic Stack, Linked List & LRU/LFU Cache."""  # _purpose: Module docstring covering stacks, linked lists, and caches.

from collections import OrderedDict, defaultdict  # _purpose: `OrderedDict` powers O(1) LFU frequency buckets; `defaultdict` auto-creates buckets.
import heapq  # _purpose: Min-heap used to merge `k` sorted linked lists in O(N log K).
import unittest  # _purpose: Standard unit test runner.


class ListNode:  # _purpose: Standard singly-linked list node used in LeetCode linked list problems.
    def __init__(self, val: int = 0, next: "ListNode | None" = None):  # _purpose: Initialize node value and optional `next` pointer.
        self.val = val  # _purpose: Store integer payload.
        self.next = next  # _purpose: Reference to the next `ListNode` (or `None` at tail).


def to_list(head: ListNode | None) -> list[int]:  # _purpose: Test helper: convert linked list into a Python `list[int]` for easy assertions.
    out: list[int] = []  # _purpose: Collect node values sequentially.
    while head:  # _purpose: Traverse until `head` becomes `None`.
        out.append(head.val)  # _purpose: Append current node's value.
        head = head.next  # _purpose: Advance to next node.
    return out  # _purpose: Return Python list representation.


def from_list(vals: list[int]) -> ListNode | None:  # _purpose: Test helper: build a linked list from a Python `list[int]`.
    dummy = cur = ListNode()  # _purpose: Dummy sentinel node simplifies appending without special-casing empty head.
    for v in vals:  # _purpose: Create one node per value.
        cur.next = ListNode(v)  # _purpose: Link new node at tail.
        cur = cur.next  # _purpose: Advance tail pointer.
    return dummy.next  # _purpose: Skip sentinel and return real head (or `None` if `vals` was empty).


def is_valid_parentheses(s: str) -> bool:  # _purpose: LC #20 — Check if brackets `()[]{}` are properly matched and nested.
    pairs = {")": "(", "]": "[", "}": "{"}  # _purpose: Map each closing bracket to its required opening bracket.
    stack: list[str] = []  # _purpose: Stack of unmatched opening brackets waiting to be closed.
    for ch in s:  # _purpose: Scan brackets left to right.
        if ch in pairs:  # _purpose: `ch` is a closing bracket.
            if not stack or stack.pop() != pairs[ch]:  # _purpose: Fail if stack is empty OR top opening bracket doesn't match.
                return False  # _purpose: Invalid nesting/closing.
        else:  # _purpose: `ch` is an opening bracket.
            stack.append(ch)  # _purpose: Push onto stack to match later.
    return not stack  # _purpose: Valid only if every opened bracket was closed (stack empty).


class MinStack:  # _purpose: LC #155 — Stack supporting `push`, `pop`, `top`, and `get_min` all in O(1) time.
    def __init__(self) -> None:  # _purpose: Initialize empty internal stack.
        self._stack: list[tuple[int, int]] = []  # _purpose: Store `(value, min_at_or_below_this_level)` tuples.

    def push(self, val: int) -> None:  # _purpose: Push `val` while recording the running minimum at this stack depth.
        cur_min = val if not self._stack else min(val, self._stack[-1][1])  # _purpose: New min is `min(val, previous_min)`.
        self._stack.append((val, cur_min))  # _purpose: Push pair in O(1).

    def pop(self) -> None:  # _purpose: Remove top element (its snapshot min goes with it automatically!).
        self._stack.pop()  # _purpose: Pop top tuple in O(1).

    def top(self) -> int:  # _purpose: Peek top value without popping.
        return self._stack[-1][0]  # _purpose: Return first element of top tuple.

    def get_min(self) -> int:  # _purpose: Return minimum value currently in the stack in O(1).
        return self._stack[-1][1]  # _purpose: Return second element (running min) of top tuple.


def eval_rpn(tokens: list[str]) -> int:  # _purpose: LC #150 — Evaluate Reverse Polish Notation (postfix expression).
    stack: list[int] = []  # _purpose: Hold operands awaiting operators.
    for tok in tokens:  # _purpose: Process tokens left to right.
        if tok in {"+", "-", "*", "/"}:  # _purpose: Operator pops two operands: `b` (right) then `a` (left)!
            b, a = stack.pop(), stack.pop()  # _purpose: Order matters for `-` and `/`: `a` was pushed before `b`.
            if tok == "+":  # _purpose: Addition.
                stack.append(a + b)  # _purpose: Push sum.
            elif tok == "-":  # _purpose: Subtraction (`a - b`).
                stack.append(a - b)  # _purpose: Push difference.
            elif tok == "*":  # _purpose: Multiplication.
                stack.append(a * b)  # _purpose: Push product.
            else:  # _purpose: Division truncated toward zero!
                stack.append(int(a / b))  # _purpose: `int(a / b)` truncates toward 0 (unlike `//` which floors negative results!).
        else:  # _purpose: Number token.
            stack.append(int(tok))  # _purpose: Parse integer and push onto operand stack.
    return stack[-1]  # _purpose: Final remaining value on stack is the expression result.


def daily_temperatures(temperatures: list[int]) -> list[int]:  # _purpose: LC #739 — Days until a warmer temperature for each day.
    ans = [0] * len(temperatures)  # _purpose: Default 0 days if no warmer day comes later.
    stack: list[int] = []  # _purpose: Monotonic DECREASING stack storing indices of unresolved colder days.
    for i, t in enumerate(temperatures):  # _purpose: Check each day `i` with temperature `t`.
        while stack and temperatures[stack[-1]] < t:  # _purpose: Today `t` is warmer than `stack[-1]`, so resolve that earlier day!
            idx = stack.pop()  # _purpose: Pop resolved colder day's index.
            ans[idx] = i - idx  # _purpose: Days waited = `current_day - earlier_day`.
        stack.append(i)  # _purpose: Push today's index to wait for an even warmer future day.
    return ans  # _purpose: Return waiting days array.


def largest_rectangle_area(heights: list[int]) -> int:  # _purpose: LC #84 — Largest rectangle under histogram in O(N).
    stack: list[int] = []  # _purpose: Monotonic INCREASING stack of bar indices.
    best = 0  # _purpose: Track maximum rectangle area found.
    for i, h in enumerate(heights + [0]):  # _purpose: Append sentinel `0` at end to force-pop all remaining bars!
        while stack and heights[stack[-1]] > h:  # _purpose: Bar at `stack[-1]` cannot extend right past `i` because `h` is shorter.
            height = heights[stack.pop()]  # _purpose: Height of the rectangle being finalized.
            width = i if not stack else i - stack[-1] - 1  # _purpose: Left boundary is new `stack[-1]` (or `-1` if stack empty); right boundary is `i`.
            best = max(best, height * width)  # _purpose: Compute `height * width` and update `best`.
        stack.append(i)  # _purpose: Push current bar index.
    return best  # _purpose: Return largest area.


def reverse_list(head: ListNode | None) -> ListNode | None:  # _purpose: LC #206 — Reverse a singly-linked list in-place in O(N) time, O(1) space.
    prev, cur = None, head  # _purpose: `prev` tracks reversed prefix; `cur` tracks remaining unreversed suffix.
    while cur:  # _purpose: Flip each node's `.next` pointer one by one.
        nxt = cur.next  # _purpose: Save next node BEFORE overwriting `cur.next`.
        cur.next = prev  # _purpose: Reverse pointer to point backward at `prev`.
        prev, cur = cur, nxt  # _purpose: Shift both pointers one step forward.
    return prev  # _purpose: When `cur` is `None`, `prev` is the new head.


def merge_two_lists(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:  # _purpose: LC #21 — Merge two sorted linked lists.
    dummy = tail = ListNode()  # _purpose: Dummy node avoids special logic for selecting the first node.
    while l1 and l2:  # _purpose: While both lists still have nodes, pick the smaller head.
        if l1.val <= l2.val:  # _purpose: `l1` has smaller (or equal) value.
            tail.next, l1 = l1, l1.next  # _purpose: Attach `l1` to `tail` and advance `l1`.
        else:  # _purpose: `l2` is smaller.
            tail.next, l2 = l2, l2.next  # _purpose: Attach `l2` to `tail` and advance `l2`.
        tail = tail.next  # _purpose: Move merged `tail` forward.
    tail.next = l1 or l2  # _purpose: Attach whichever list still has leftover nodes in O(1).
    return dummy.next  # _purpose: Return merged list starting after dummy.


def has_cycle(head: ListNode | None) -> bool:  # _purpose: LC #141 — Floyd's Tortoise & Hare cycle detection in O(1) space.
    slow = fast = head  # _purpose: Start both pointers at `head`.
    while fast and fast.next:  # _purpose: Fast moves 2 steps, so check both `fast` and `fast.next`.
        slow = slow.next  # type: ignore[union-attr]  # _purpose: Tortoise advances 1 step.
        fast = fast.next.next  # _purpose: Hare advances 2 steps.
        if slow is fast:  # _purpose: If there is a cycle, fast MUST eventually lap slow at the exact same node!
            return True  # _purpose: Cycle detected.
    return False  # _purpose: Fast reached `None` -> no cycle.


def reorder_list(head: ListNode | None) -> None:  # _purpose: LC #143 — Fold `L0->L1->...->Ln` into `L0->Ln->L1->Ln-1...`.
    if not head or not head.next:  # _purpose: 0 or 1 nodes require no reordering.
        return  # _purpose: Nothing to do.
    slow, fast = head, head.next  # _purpose: Find midpoint so first half is >= second half in length.
    while fast and fast.next:  # _purpose: Move `slow` 1 step, `fast` 2 steps.
        slow = slow.next  # type: ignore[union-attr]  # _purpose: Advance slow.
        fast = fast.next.next  # _purpose: Advance fast.
    second = reverse_list(slow.next)  # type: ignore[union-attr]  # _purpose: Reverse the second half of the list.
    slow.next = None  # type: ignore[union-attr]  # _purpose: Cut link between first half and second half to prevent cycles!
    first = head  # _purpose: Start zipping `first` and reversed `second` together.
    while second:  # _purpose: Second half is always <= first half length.
        t1, t2 = first.next, second.next  # _purpose: Save next nodes of both halves before rewiring.
        first.next = second  # _purpose: Link `first` node -> `second` node.
        second.next = t1  # _purpose: Link `second` node -> saved next node of `first`.
        first, second = t1, t2  # type: ignore[assignment]  # _purpose: Advance both pointers to next pair.


def remove_nth_from_end(head: ListNode | None, n: int) -> ListNode | None:  # _purpose: LC #19 — Delete `n`-th node from the end in one pass.
    dummy = ListNode(0, head)  # _purpose: Dummy before `head` handles deleting the very first node cleanly.
    slow = fast = dummy  # _purpose: Start both pointers at dummy.
    for _ in range(n + 1):  # _purpose: Advance `fast` by `n + 1` steps so gap between `slow` and `fast` is `n + 1`.
        fast = fast.next  # type: ignore[assignment]  # _purpose: Move fast one step ahead.
    while fast:  # _purpose: Shift both at same speed until `fast` hits `None` (past tail).
        slow = slow.next  # type: ignore[assignment]  # _purpose: `slow` stops right BEFORE the target node to delete.
        fast = fast.next  # _purpose: Advance fast.
    slow.next = slow.next.next  # type: ignore[union-attr]  # _purpose: Unlink the target `n`-th-from-end node.
    return dummy.next  # _purpose: Return potentially updated head.


def merge_k_lists(lists: list[ListNode | None]) -> ListNode | None:  # _purpose: LC #23 — Merge `k` sorted lists in O(N log K) using a min-heap.
    heap: list[tuple[int, int, ListNode]] = []  # _purpose: Heap items `(val, tie_breaker_id, node)` so Python never compares `ListNode < ListNode`!
    for idx, node in enumerate(lists):  # _purpose: Push the head of every non-empty list into the heap.
        if node:  # _purpose: Skip `None` lists.
            heapq.heappush(heap, (node.val, idx, node))  # _purpose: `idx` guarantees unique tie-breaker.
    dummy = tail = ListNode()  # _purpose: Dummy sentinel for output list.
    counter = len(lists)  # _purpose: Monotonically increasing tie-breaker for newly pushed nodes.
    while heap:  # _purpose: Pop globally smallest available node each step.
        _, _, node = heapq.heappop(heap)  # _purpose: Extract minimum-value node in O(log K).
        tail.next = node  # _purpose: Append to merged list.
        tail = tail.next  # _purpose: Advance tail.
        if node.next:  # _purpose: If popped node's list has a next element, push it into the heap.
            counter += 1  # _purpose: Ensure tie-breaker remains strictly unique.
            heapq.heappush(heap, (node.next.val, counter, node.next))  # _purpose: Push replacement node in O(log K).
    return dummy.next  # _purpose: Return merged list head.


def reverse_k_group(head: ListNode | None, k: int) -> ListNode | None:  # _purpose: LC #25 — Reverse nodes in chunks of `k` (leave final <k chunk intact).
    dummy = ListNode(0, head)  # _purpose: Dummy node before first group.
    group_prev = dummy  # _purpose: Points to node immediately BEFORE current `k`-group.
    while True:  # _purpose: Process groups one by one until fewer than `k` nodes remain.
        kth = group_prev  # _purpose: Walk `k` steps ahead to locate the `k`-th node of this group.
        for _ in range(k):  # _purpose: Step `k` times.
            kth = kth.next  # type: ignore[assignment]  # _purpose: Advance `kth`.
            if not kth:  # _purpose: Fewer than `k` nodes remain -> stop without reversing trailing nodes.
                return dummy.next  # _purpose: Return final list.
        group_next = kth.next  # _purpose: First node AFTER current `k`-group.
        prev, cur = group_next, group_prev.next  # _purpose: Reverse `k` nodes so the old first node points straight to `group_next`!
        while cur is not group_next:  # _purpose: Standard in-place reversal within `[group_prev.next .. kth]`.
            nxt = cur.next  # type: ignore[union-attr]  # _purpose: Save next node.
            cur.next = prev  # type: ignore[union-attr]  # _purpose: Flip pointer backward.
            prev, cur = cur, nxt  # type: ignore[assignment]  # _purpose: Advance `prev` and `cur`.
        tmp = group_prev.next  # _purpose: `group_prev.next` WAS the old head of this group; after reversal it is the new TAIL!
        group_prev.next = kth  # _purpose: Connect previous group to `kth` (the new HEAD of this reversed group).
        group_prev = tmp  # type: ignore[assignment]  # _purpose: Move `group_prev` to the tail of this group for the next iteration.


class _DLLNode:  # _purpose: Internal doubly-linked list node for `LRUCache` (avoids `OrderedDict` when interviewer asks for custom DLL).
    __slots__ = ("key", "val", "prev", "next")  # _purpose: Eliminate per-node `__dict__` to save memory.

    def __init__(self, key: int = 0, val: int = 0) -> None:  # _purpose: Store both `key` and `val` (`key` needed to delete from dict on eviction!).
        self.key = key  # _purpose: Cache key.
        self.val = val  # _purpose: Cached value.
        self.prev: _DLLNode | None = None  # _purpose: Previous node toward LRU end.
        self.next: _DLLNode | None = None  # _purpose: Next node toward MRU end.


class LRUCache:  # _purpose: LC #146 — O(1) `get` & `put` using Hash Map + Doubly Linked List.
    """Explicit Doubly Linked List + Hash Map implementation (O(1) get & put)."""  # _purpose: Class docstring.

    def __init__(self, capacity: int) -> None:  # _purpose: Initialize bounded cache and sentinel `head`/`tail` DLL nodes.
        self.cap = capacity  # _purpose: Max number of entries.
        self.cache: dict[int, _DLLNode] = {}  # _purpose: Map `key -> _DLLNode` for O(1) node lookup.
        self.head = _DLLNode()  # _purpose: Left sentinel; `self.head.next` is always the Least Recently Used (LRU) node.
        self.tail = _DLLNode()  # _purpose: Right sentinel; `self.tail.prev` is always the Most Recently Used (MRU) node.
        self.head.next = self.tail  # _purpose: Link empty sentinels together.
        self.tail.prev = self.head  # _purpose: Link backward pointer.

    def _remove(self, node: _DLLNode) -> None:  # _purpose: Unlink `node` from its current DLL neighbors in O(1).
        prev_n, next_n = node.prev, node.next  # _purpose: Grab both neighbors.
        prev_n.next = next_n  # type: ignore[union-attr]  # _purpose: Bypass `node` going forward.
        next_n.prev = prev_n  # type: ignore[union-attr]  # _purpose: Bypass `node` going backward.

    def _insert_mru(self, node: _DLLNode) -> None:  # _purpose: Insert `node` right before `self.tail` (MRU position) in O(1).
        prev_n = self.tail.prev  # _purpose: Current MRU node (or `self.head` if empty).
        prev_n.next = node  # type: ignore[union-attr]  # _purpose: Point previous MRU forward to `node`.
        node.prev = prev_n  # _purpose: Point `node` backward to previous MRU.
        node.next = self.tail  # _purpose: Point `node` forward to `tail` sentinel.
        self.tail.prev = node  # _purpose: Point `tail` sentinel backward to `node`.

    def get(self, key: int) -> int:  # _purpose: Return value if present and promote node to MRU; else `-1`.
        if key not in self.cache:  # _purpose: Cache miss check in O(1).
            return -1  # _purpose: Standard LeetCode miss return value.
        node = self.cache[key]  # _purpose: Fetch node pointer in O(1).
        self._remove(node)  # _purpose: Detach from current rank.
        self._insert_mru(node)  # _purpose: Re-insert at MRU end.
        return node.val  # _purpose: Return stored value.

    def put(self, key: int, value: int) -> None:  # _purpose: Insert or update `key`, evicting LRU item if over capacity.
        if key in self.cache:  # _purpose: Existing key: update value and promote to MRU.
            self._remove(self.cache[key])  # _purpose: Remove from old position.
            self.cache[key].val = value  # _purpose: Update value in place.
            self._insert_mru(self.cache[key])  # _purpose: Move to MRU end.
            return  # _purpose: Done (capacity unchanged).
        if self.cap == 0:  # _purpose: Guard edge case `capacity == 0`.
            return  # _purpose: Cannot store anything.
        if len(self.cache) == self.cap:  # _purpose: Cache is full -> must evict LRU item (`self.head.next`).
            lru = self.head.next  # _purpose: Grab oldest item right after `head` sentinel.
            self._remove(lru)  # type: ignore[arg-type]  # _purpose: Unlink from DLL.
            del self.cache[lru.key]  # type: ignore[union-attr]  # _purpose: Delete from hash map using stored `lru.key`.
        node = _DLLNode(key, value)  # _purpose: Allocate new DLL node.
        self.cache[key] = node  # _purpose: Register in hash map.
        self._insert_mru(node)  # _purpose: Place at MRU end.


class LFUCache:  # _purpose: LC #460 — O(1) Least Frequently Used cache (ties broken by LRU).
    """O(1) LFU Cache using frequency-bucketed OrderedDicts."""  # _purpose: Class docstring.

    def __init__(self, capacity: int) -> None:  # _purpose: Initialize frequency buckets and `min_freq` tracker.
        self.cap = capacity  # _purpose: Max allowed entries.
        self.key_to_val_freq: dict[int, tuple[int, int]] = {}  # _purpose: Map `key -> (value, access_freq)`.
        self.freq_to_keys: dict[int, OrderedDict[int, None]] = defaultdict(OrderedDict)  # _purpose: Map `freq -> OrderedDict` preserving LRU order inside same freq!
        self.min_freq = 0  # _purpose: Lowest frequency currently present in the cache for O(1) eviction.

    def _touch(self, key: int, val: int, freq: int) -> None:  # _purpose: Promote `key` from `freq` to `freq + 1` in O(1).
        del self.freq_to_keys[freq][key]  # _purpose: Remove `key` from old frequency bucket.
        if not self.freq_to_keys[freq]:  # _purpose: Check if old frequency bucket became empty.
            del self.freq_to_keys[freq]  # _purpose: Clean up empty bucket to prevent memory leak.
            if self.min_freq == freq:  # _purpose: If `freq` was the global minimum, the new minimum is `freq + 1`!
                self.min_freq += 1  # _purpose: Increment `min_freq`.
        new_freq = freq + 1  # _purpose: Compute incremented frequency.
        self.freq_to_keys[new_freq][key] = None  # _purpose: Append `key` to MRU end of `new_freq` bucket.
        self.key_to_val_freq[key] = (val, new_freq)  # _purpose: Update stored `(val, new_freq)`.

    def get(self, key: int) -> int:  # _purpose: Fetch `key` and increment its frequency; return `-1` on miss.
        if key not in self.key_to_val_freq:  # _purpose: Cache miss check.
            return -1  # _purpose: Return `-1`.
        val, freq = self.key_to_val_freq[key]  # _purpose: Unpack current value and frequency.
        self._touch(key, val, freq)  # _purpose: Bump frequency in O(1).
        return val  # _purpose: Return value.

    def put(self, key: int, value: int) -> None:  # _purpose: Insert or update `key`, evicting LFU (then LRU) item when full.
        if self.cap <= 0:  # _purpose: Guard zero-capacity cache.
            return  # _purpose: No-op.
        if key in self.key_to_val_freq:  # _purpose: Existing key: update value and bump frequency.
            _, freq = self.key_to_val_freq[key]  # _purpose: Read current frequency.
            self._touch(key, value, freq)  # _purpose: Update value + bump frequency.
            return  # _purpose: Done.
        if len(self.key_to_val_freq) == self.cap:  # _purpose: Full -> evict oldest key from `self.min_freq` bucket.
            evict_key, _ = self.freq_to_keys[self.min_freq].popitem(last=False)  # _purpose: `last=False` pops LRU key among lowest-frequency keys!
            if not self.freq_to_keys[self.min_freq]:  # _purpose: Delete bucket if now empty.
                del self.freq_to_keys[self.min_freq]  # _purpose: Clean up empty OrderedDict.
            del self.key_to_val_freq[evict_key]  # _purpose: Remove evicted key from main lookup dict.
        self.key_to_val_freq[key] = (value, 1)  # _purpose: Brand-new keys always start at frequency `1`.
        self.freq_to_keys[1][key] = None  # _purpose: Add to MRU end of frequency-1 bucket.
        self.min_freq = 1  # _purpose: Since a new key has frequency 1, global `min_freq` resets to `1`.


class TestModule03(unittest.TestCase):  # _purpose: Unit tests verifying all Module 03 solutions.
    def test_valid_parentheses_and_min_stack(self):  # _purpose: Test bracket validation and O(1) MinStack.
        self.assertTrue(is_valid_parentheses("({[]})"))  # _purpose: Balanced nested brackets.
        self.assertFalse(is_valid_parentheses("([)]"))  # _purpose: Mismatched crossing brackets.
        ms = MinStack()  # _purpose: Create MinStack.
        ms.push(-2)  # _purpose: Stack: `[(-2, -2)]`.
        ms.push(0)  # _purpose: Stack: `[(-2, -2), (0, -2)]`.
        ms.push(-3)  # _purpose: Stack: `[..., (-3, -3)]`.
        self.assertEqual(ms.get_min(), -3)  # _purpose: Minimum is `-3`.
        ms.pop()  # _purpose: Pop `-3`; previous min `-2` is immediately exposed!
        self.assertEqual(ms.top(), 0)  # _purpose: Top value is `0`.
        self.assertEqual(ms.get_min(), -2)  # _purpose: Min is back to `-2`.

    def test_rpn_and_monotonic_stack(self):  # _purpose: Test RPN evaluation, Daily Temperatures, and Histogram.
        self.assertEqual(eval_rpn(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]), 22)  # _purpose: Verifies negative truncation toward zero (`6 / -132 -> 0`).
        self.assertEqual(daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]), [1, 1, 4, 2, 1, 1, 0, 0])  # _purpose: Monotonic stack days to warmer temp.
        self.assertEqual(largest_rectangle_area([2, 1, 5, 6, 2, 3]), 10)  # _purpose: Bars `5` and `6` form `5 * 2 = 10`.

    def test_linked_list_ops(self):  # _purpose: Test reverse, merge, reorder, remove nth, merge-k, and k-group.
        self.assertEqual(to_list(reverse_list(from_list([1, 2, 3]))), [3, 2, 1])  # _purpose: Reverse `[1,2,3]` -> `[3,2,1]`.
        merged = merge_two_lists(from_list([1, 2, 4]), from_list([1, 3, 4]))  # _purpose: Merge two sorted lists.
        self.assertEqual(to_list(merged), [1, 1, 2, 3, 4, 4])  # _purpose: Confirm sorted merged output.

        head = from_list([1, 2, 3, 4, 5])  # _purpose: Build 5-node list.
        reorder_list(head)  # _purpose: Reorder in place.
        self.assertEqual(to_list(head), [1, 5, 2, 4, 3])  # _purpose: Confirm folded order.
        self.assertEqual(to_list(remove_nth_from_end(from_list([1, 2, 3, 4, 5]), 2)), [1, 2, 3, 5])  # _purpose: 2nd from end (`4`) removed.

        k_merged = merge_k_lists([from_list([1, 4, 5]), from_list([1, 3, 4]), from_list([2, 6])])  # _purpose: Merge 3 sorted lists.
        self.assertEqual(to_list(k_merged), [1, 1, 2, 3, 4, 4, 5, 6])  # _purpose: Confirm global sorted merge.
        self.assertEqual(to_list(reverse_k_group(from_list([1, 2, 3, 4, 5]), 2)), [2, 1, 4, 3, 5])  # _purpose: Reverses `[1,2]` and `[3,4]`, leaves `[5]`.

    def test_cycle_detection(self):  # _purpose: Test Floyd's cycle detection on cyclic and acyclic lists.
        a, b, c = ListNode(1), ListNode(2), ListNode(3)  # _purpose: Allocate 3 nodes.
        a.next, b.next, c.next = b, c, b  # _purpose: Link `c -> b` creating a cycle.
        self.assertTrue(has_cycle(a))  # _purpose: Cycle detected.
        self.assertFalse(has_cycle(from_list([1, 2, 3])))  # _purpose: Acyclic list returns `False`.

    def test_lru_and_lfu_cache(self):  # _purpose: Test LRU and LFU eviction rules.
        lru = LRUCache(2)  # _purpose: Capacity-2 LRU cache.
        lru.put(1, 1)  # _purpose: Cache `[1]`.
        lru.put(2, 2)  # _purpose: Cache `[1, 2]` (1 is LRU).
        self.assertEqual(lru.get(1), 1)  # _purpose: Promotes 1 to MRU; now 2 is LRU.
        lru.put(3, 3)  # _purpose: Evicts 2.
        self.assertEqual(lru.get(2), -1)  # _purpose: Confirm 2 was evicted.

        lfu = LFUCache(2)  # _purpose: Capacity-2 LFU cache.
        lfu.put(1, 1)  # _purpose: `{1: freq=1}`.
        lfu.put(2, 2)  # _purpose: `{1: freq=1, 2: freq=1}`.
        self.assertEqual(lfu.get(1), 1)  # _purpose: `{1: freq=2, 2: freq=1}`.
        lfu.put(3, 3)  # _purpose: Evicts lowest freq (`2`), adds `3` at freq=1.
        self.assertEqual(lfu.get(2), -1)  # _purpose: Confirm 2 was evicted.
        self.assertEqual(lfu.get(3), 3)  # _purpose: Confirm 3 is present.


if __name__ == "__main__":  # _purpose: Direct script execution guard.
    unittest.main()  # _purpose: Run all Module 03 tests.
