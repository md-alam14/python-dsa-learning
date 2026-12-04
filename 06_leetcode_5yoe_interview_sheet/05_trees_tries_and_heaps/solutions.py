"""LeetCode 5-YoE Module 05: Trees, Tries & Heaps."""  # _purpose: Module docstring covering binary trees, BSTs, Tries, and Heaps.

from collections import Counter, defaultdict, deque  # _purpose: `Counter` for task frequencies, `defaultdict` for Twitter users, `deque` for BFS.
import heapq  # _purpose: Min-heap operations for Kth Largest, Two-Heap Median, and K-way Twitter feed merge.
import math  # _purpose: Provides `math.inf` for BST validation and max path sum bounds.
import unittest  # _purpose: Standard unit testing framework.


class TreeNode:  # _purpose: Standard LeetCode binary tree node.
    def __init__(self, val: int = 0, left: "TreeNode | None" = None, right: "TreeNode | None" = None) -> None:  # _purpose: Store value and child pointers.
        self.val = val  # _purpose: Integer value of this node.
        self.left = left  # _purpose: Left child subtree (or `None`).
        self.right = right  # _purpose: Right child subtree (or `None`).


def max_depth(root: TreeNode | None) -> int:  # _purpose: LC #104 — Height (number of nodes on longest root-to-leaf path).
    if not root:  # _purpose: Base case: an empty subtree has depth 0.
        return 0  # _purpose: Return 0.
    return 1 + max(max_depth(root.left), max_depth(root.right))  # _purpose: Depth = 1 (current node) + taller child subtree depth.


def invert_tree(root: TreeNode | None) -> TreeNode | None:  # _purpose: LC #226 — Mirror a binary tree left-to-right.
    if not root:  # _purpose: Base case: nothing to swap on empty node.
        return None  # _purpose: Return `None`.
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)  # _purpose: Recursively invert both children and swap pointers simultaneously.
    return root  # _purpose: Return inverted root.


def level_order(root: TreeNode | None) -> list[list[int]]:  # _purpose: LC #102 — Breadth-First Search grouped by depth level.
    if not root:  # _purpose: Guard empty tree.
        return []  # _purpose: Return empty list of levels.
    res: list[list[int]] = []  # _purpose: Store one list of values per depth level.
    q = deque([root])  # _purpose: Initialize BFS queue with the root node.
    while q:  # _purpose: Process one full tree level per outer iteration.
        level: list[int] = []  # _purpose: Collect values at current depth.
        for _ in range(len(q)):  # _purpose: Snapshot `len(q)` BEFORE pushing children so we only pop current level!
            node = q.popleft()  # _purpose: Pop leftmost node in O(1).
            level.append(node.val)  # _purpose: Record its value.
            if node.left:  # _purpose: Enqueue left child for next level if present.
                q.append(node.left)  # _purpose: Append left child.
            if node.right:  # _purpose: Enqueue right child for next level if present.
                q.append(node.right)  # _purpose: Append right child.
        res.append(level)  # _purpose: Save completed level.
    return res  # _purpose: Return all levels top-to-bottom.


def is_valid_bst(root: TreeNode | None) -> bool:  # _purpose: LC #98 — Validate Binary Search Tree using top-down `(low, high)` bounds.
    def dfs(node: TreeNode | None, lo: float, hi: float) -> bool:  # _purpose: Every node in subtree must satisfy strict `lo < node.val < hi`.
        if not node:  # _purpose: Empty subtree is always a valid BST.
            return True  # _purpose: Base case valid.
        if not (lo < node.val < hi):  # _purpose: Node violates ancestor BST constraints.
            return False  # _purpose: Invalid BST.
        return dfs(node.left, lo, node.val) and dfs(node.right, node.val, hi)  # _purpose: Left child capped below `node.val`; right child bounded above `node.val`.

    return dfs(root, -math.inf, math.inf)  # _purpose: Root has unbounded `(-inf, +inf)` range.


def kth_smallest_bst(root: TreeNode | None, k: int) -> int:  # _purpose: LC #230 — Find `k`-th smallest node via iterative inorder traversal.
    stack: list[TreeNode] = []  # _purpose: Explicit stack simulating recursion so we can stop early at `k`!
    cur = root  # _purpose: Start at root.
    while cur or stack:  # _purpose: Continue while unvisited nodes remain.
        while cur:  # _purpose: Walk all the way down the left spine first (smallest values).
            stack.append(cur)  # _purpose: Remember parent to visit after its left subtree.
            cur = cur.left  # _purpose: Step left.
        cur = stack.pop()  # _purpose: Next smallest node in BST inorder sequence!
        k -= 1  # _purpose: Decrement remaining rank count.
        if k == 0:  # _purpose: Reached the exact `k`-th smallest node.
            return cur.val  # _purpose: Return immediately without traversing the rest of the tree!
        cur = cur.right  # _purpose: Now explore right subtree of `cur`.
    raise ValueError("k out of range")  # _purpose: Defensive error if `k > total_nodes`.


def lowest_common_ancestor(root: TreeNode | None, p: TreeNode, q: TreeNode) -> TreeNode | None:  # _purpose: LC #236 — LCA in general binary tree.
    if not root or root is p or root is q:  # _purpose: If `root` is null or matches either `p` or `q`, bubble `root` upward.
        return root  # _purpose: Found target or hit null leaf.
    left = lowest_common_ancestor(root.left, p, q)  # _purpose: Search left subtree for `p` or `q`.
    right = lowest_common_ancestor(root.right, p, q)  # _purpose: Search right subtree for `p` or `q`.
    if left and right:  # _purpose: `p` and `q` live on OPPOSITE sides -> `root` is their split point (LCA)!
        return root  # _purpose: Return LCA.
    return left or right  # _purpose: Otherwise both targets live inside whichever non-null side returned.


def max_path_sum(root: TreeNode | None) -> int:  # _purpose: LC #124 — Max sum of ANY path (not forced through root).
    best = -math.inf  # _purpose: Global maximum path sum across all turning-point nodes.

    def gain(node: TreeNode | None) -> int:  # _purpose: Return max single-branch downward gain starting at `node` (0 if negative).
        nonlocal best  # _purpose: Allow updating `best` from inside nested function.
        if not node:  # _purpose: Null node contributes 0 gain.
            return 0  # _purpose: Base case.
        left_g = max(gain(node.left), 0)  # _purpose: Ignore negative left branches by clamping to 0.
        right_g = max(gain(node.right), 0)  # _purpose: Ignore negative right branches by clamping to 0.
        best = max(best, node.val + left_g + right_g)  # _purpose: Consider path arching `left -> node -> right` with `node` as apex!
        return node.val + max(left_g, right_g)  # _purpose: A parent can only extend ONE side (left OR right) through `node`.

    gain(root)  # _purpose: Run bottom-up post-order traversal.
    return int(best)  # _purpose: Return global best path sum.


def build_tree(preorder: list[int], inorder: list[int]) -> TreeNode | None:  # _purpose: LC #105 — Reconstruct tree in O(N) without slicing!
    idx_map = {val: i for i, val in enumerate(inorder)}  # _purpose: Map `value -> inorder index` for O(1) root split lookup.
    pre_iter = iter(preorder)  # _purpose: Iterator yields roots sequentially in exact preorder visit order!

    def build(left: int, right: int) -> TreeNode | None:  # _purpose: Construct subtree for `inorder[left..right]`.
        if left > right:  # _purpose: Empty inorder range -> no subtree here.
            return None  # _purpose: Base case.
        val = next(pre_iter)  # _purpose: Next preorder value is always the root of this subtree.
        mid = idx_map[val]  # _purpose: Locate split point dividing left and right subtrees in `inorder`.
        return TreeNode(val, build(left, mid - 1), build(mid + 1, right))  # _purpose: Build left child first (matching preorder!), then right child.

    return build(0, len(inorder) - 1)  # _purpose: Build full tree spanning all of `inorder`.


class Codec:  # _purpose: LC #297 — Serialize and deserialize a binary tree to/from a compact string.
    def serialize(self, root: TreeNode | None) -> str:  # _purpose: Encode tree using preorder traversal with `"#"` for nulls.
        parts: list[str] = []  # _purpose: Collect string tokens in a list for O(N) join.

        def dfs(node: TreeNode | None) -> None:  # _purpose: Preorder helper emitting values and null markers.
            if not node:  # _purpose: Null child marker preserves exact tree structure uniquely.
                parts.append("#")  # _purpose: Emit sentinel `"#"`.
                return  # _purpose: Backtrack.
            parts.append(str(node.val))  # _purpose: Emit node value first.
            dfs(node.left)  # _purpose: Serialize left subtree.
            dfs(node.right)  # _purpose: Serialize right subtree.

        dfs(root)  # _purpose: Traverse from root.
        return ",".join(parts)  # _purpose: Join all tokens with commas in O(N).

    def deserialize(self, data: str) -> TreeNode | None:  # _purpose: Rebuild exact binary tree from serialized string.
        tokens = iter(data.split(","))  # _purpose: Stream tokens in O(1) per `next()` without popping from front of list.

        def dfs() -> TreeNode | None:  # _purpose: Consume next token and recursively rebuild left then right subtrees.
            tok = next(tokens)  # _purpose: Read next node token.
            if tok == "#":  # _purpose: Sentinel represents `None`.
                return None  # _purpose: Return empty child.
            return TreeNode(int(tok), dfs(), dfs())  # _purpose: Parse int value, build left subtree, then build right subtree.

        return dfs()  # _purpose: Rebuild root and return.


class _TrieNode:  # _purpose: Memory-efficient Prefix Tree (Trie) node using `__slots__`.
    __slots__ = ("children", "word")  # _purpose: Avoid `__dict__` overhead across thousands of Trie nodes.

    def __init__(self) -> None:  # _purpose: Initialize empty child map and terminal word marker.
        self.children: dict[str, _TrieNode] = {}  # _purpose: Map `char -> child _TrieNode`.
        self.word: str | None = None  # _purpose: Stores full word at terminal node (also serves as `is_end` flag!).


class Trie:  # _purpose: LC #208 & #211 — Prefix Tree supporting exact search, prefix check, and `.` wildcard search.
    def __init__(self) -> None:  # _purpose: Create empty root node.
        self.root = _TrieNode()  # _purpose: Sentinel root representing empty prefix `""`.

    def insert(self, word: str) -> None:  # _purpose: Insert `word` in O(len(word)) time.
        cur = self.root  # _purpose: Start at Trie root.
        for ch in word:  # _purpose: Walk or create one child node per character.
            cur = cur.children.setdefault(ch, _TrieNode())  # _purpose: Fetch existing child or insert new `_TrieNode`.
        cur.word = word  # _purpose: Mark end of word by storing `word` itself.

    def search(self, word: str) -> bool:  # _purpose: Return `True` iff exact `word` was inserted.
        cur = self.root  # _purpose: Start at root.
        for ch in word:  # _purpose: Follow characters one by one.
            if ch not in cur.children:  # _purpose: Missing edge means `word` is absent.
                return False  # _purpose: Not found.
            cur = cur.children[ch]  # _purpose: Step down to child.
        return cur.word is not None  # _purpose: True only if a full word ends here (not just a prefix!).

    def starts_with(self, prefix: str) -> bool:  # _purpose: Return `True` if any inserted word begins with `prefix`.
        cur = self.root  # _purpose: Start at root.
        for ch in prefix:  # _purpose: Walk prefix characters.
            if ch not in cur.children:  # _purpose: Missing edge means no word has this prefix.
                return False  # _purpose: No match.
            cur = cur.children[ch]  # _purpose: Step down.
        return True  # _purpose: Prefix path exists!

    def search_wildcard(self, pattern: str) -> bool:  # _purpose: LC #211 — Search pattern where `'.'` matches any single letter.
        def dfs(idx: int, node: _TrieNode) -> bool:  # _purpose: Recursively match `pattern[idx:]` starting from `node`.
            if idx == len(pattern):  # _purpose: Reached end of pattern -> check if a word terminates here.
                return node.word is not None  # _purpose: Terminal check.
            ch = pattern[idx]  # _purpose: Current pattern character.
            if ch == ".":  # _purpose: Wildcard branches over ALL existing children at this level.
                return any(dfs(idx + 1, child) for child in node.children.values())  # _purpose: True if any branch matches remainder.
            return ch in node.children and dfs(idx + 1, node.children[ch])  # _purpose: Exact char follows single matching child.

        return dfs(0, self.root)  # _purpose: Start matching from index 0 at root.


def find_words_ii(board: list[list[str]], words: list[str]) -> list[str]:  # _purpose: LC #212 — Find all dictionary words on a 2D board.
    trie = Trie()  # _purpose: Build ONE Trie of all words so we search the board in a single pass!
    for w in words:  # _purpose: Insert every candidate word.
        trie.insert(w)  # _purpose: Add word to Trie.
    rows, cols = len(board), len(board[0])  # _purpose: Grid dimensions.
    found: list[str] = []  # _purpose: Store matched words without duplicates.

    def dfs(r: int, c: int, parent: _TrieNode) -> None:  # _purpose: Explore board from `(r, c)` matching children of `parent`.
        ch = board[r][c]  # _purpose: Current grid letter.
        node = parent.children.get(ch)  # _purpose: Check if any word continues with `ch`.
        if not node:  # _purpose: Prune immediately if no dictionary prefix matches!
            return  # _purpose: Stop exploring dead path.
        if node.word is not None:  # _purpose: Reached a complete word in the Trie!
            found.append(node.word)  # _purpose: Record found word.
            node.word = None  # _purpose: Clear `node.word` so we never report the same word twice!
        board[r][c] = "#"  # _purpose: Mark cell visited in-place for this DFS path.
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):  # _purpose: Explore 4 orthogonal neighbors.
            nr, nc = r + dr, c + dc  # _purpose: Neighbor coordinates.
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":  # _purpose: Stay in bounds and don't revisit cells in current path.
                dfs(nr, nc, node)  # _purpose: Continue DFS deeper into Trie.
        board[r][c] = ch  # _purpose: Restore cell character during backtrack.
        if not node.children and node.word is None:  # _purpose: Optimization: prune completely exhausted leaf branches from Trie!
            del parent.children[ch]  # _purpose: Avoid revisiting dead Trie branches on later cells.

    for r in range(rows):  # _purpose: Try every grid cell as a starting letter.
        for c in range(cols):  # _purpose: Iterate columns.
            dfs(r, c, trie.root)  # _purpose: Launch Trie-guided DFS.
    return found  # _purpose: Return all matched words.


class KthLargest:  # _purpose: LC #703 — Maintain `k`-th largest element in a stream using a min-heap of size `k`.
    def __init__(self, k: int, nums: list[int]) -> None:  # _purpose: Heapify initial stream and trim down to top `k` largest elements.
        self.k = k  # _purpose: Target rank `k`.
        self.heap = nums[:]  # _purpose: Copy input list so caller's list isn't mutated.
        heapq.heapify(self.heap)  # _purpose: Build min-heap in O(N) time.
        while len(self.heap) > k:  # _purpose: Evict smallest elements until at most `k` largest remain!
            heapq.heappop(self.heap)  # _purpose: Discard element smaller than top `k`.

    def add(self, val: int) -> int:  # _purpose: Push `val`, keep heap size `<= k`, and return `k`-th largest (`heap[0]`).
        heapq.heappush(self.heap, val)  # _purpose: Insert `val` in O(log k).
        if len(self.heap) > self.k:  # _purpose: If heap grew to `k + 1`, evict the smallest one.
            heapq.heappop(self.heap)  # _purpose: Pop in O(log k).
        return self.heap[0]  # _purpose: Smallest of the `k` largest elements IS the `k`-th largest!


class MedianFinder:  # _purpose: LC #295 — Streaming median using Two Heaps (`lo` max-heap + `hi` min-heap).
    def __init__(self) -> None:  # _purpose: Keep `len(lo)` equal to `len(hi)` or `len(hi) + 1`.
        self.lo: list[int] = []  # _purpose: Max-heap (stored negated) for the smaller half of numbers.
        self.hi: list[int] = []  # _purpose: Min-heap for the larger half of numbers.

    def add_num(self, num: int) -> None:  # _purpose: Insert `num` and rebalance heaps in O(log N).
        heapq.heappush(self.lo, -num)  # _purpose: Always push into `lo` first (negated for max-heap).
        heapq.heappush(self.hi, -heapq.heappop(self.lo))  # _purpose: Move `lo`'s largest element to `hi` so every item in `lo` <= every item in `hi`.
        if len(self.hi) > len(self.lo):  # _purpose: Keep `lo` at least as large as `hi` for clean median lookup.
            heapq.heappush(self.lo, -heapq.heappop(self.hi))  # _purpose: Move `hi`'s smallest back to `lo`.

    def find_median(self) -> float:  # _purpose: Return current median in O(1) time.
        if len(self.lo) > len(self.hi):  # _purpose: Odd total count -> `lo` holds the extra middle element.
            return float(-self.lo[0])  # _purpose: Negate `lo[0]` back to positive value.
        return (-self.lo[0] + self.hi[0]) / 2.0  # _purpose: Even total count -> average of `lo`'s max and `hi`'s min.


def least_interval(tasks: list[str], n: int) -> int:  # _purpose: LC #621 — Minimum CPU intervals with cooldown `n` between identical tasks.
    counts = Counter(tasks)  # _purpose: Count occurrences of each task type.
    max_f = max(counts.values())  # _purpose: Most frequent task sets the frame of `(max_f - 1)` gaps of size `(n + 1)`.
    num_max = sum(1 for c in counts.values() if c == max_f)  # _purpose: Tasks tied at `max_f` occupy slots in the final partial frame.
    return max(len(tasks), (max_f - 1) * (n + 1) + num_max)  # _purpose: If plenty of tasks fill all idle gaps, answer is just `len(tasks)`.


class Twitter:  # _purpose: LC #355 — Design Twitter with O(1) post/follow and O(F log F) 10-tweet news feed merge.
    def __init__(self) -> None:  # _purpose: Initialize global monotonic timestamp, tweets per user, and follow graph.
        self._time = 0  # _purpose: Strictly increasing sequence number acting as logical timestamp.
        self._tweets: dict[int, list[tuple[int, int]]] = defaultdict(list)  # _purpose: `user_id -> [(time, tweet_id), ...]` newest at end.
        self._following: dict[int, set[int]] = defaultdict(set)  # _purpose: `follower_id -> set of followee_ids`.

    def post_tweet(self, user_id: int, tweet_id: int) -> None:  # _purpose: Append tweet with next global timestamp in O(1).
        self._time += 1  # _purpose: Advance logical clock.
        self._tweets[user_id].append((self._time, tweet_id))  # _purpose: Record tweet in chronological order.

    def follow(self, follower_id: int, followee_id: int) -> None:  # _purpose: Subscribe `follower_id` to `followee_id`.
        if follower_id != followee_id:  # _purpose: Prevent self-follow duplication (user's own tweets are always included).
            self._following[follower_id].add(followee_id)  # _purpose: Add followee in O(1).

    def unfollow(self, follower_id: int, followee_id: int) -> None:  # _purpose: Unsubscribe safely even if not currently following.
        self._following[follower_id].discard(followee_id)  # _purpose: `discard` is O(1) and doesn't raise `KeyError`.

    def get_news_feed(self, user_id: int) -> list[int]:  # _purpose: K-way merge newest 10 tweets from user + followees.
        users = self._following[user_id] | {user_id}  # _purpose: Union followees with `user_id` itself.
        heap: list[tuple[int, int, int, int]] = []  # _purpose: Max-heap via `-time`: `(-ts, tweet_id, uid, idx)`.
        for uid in users:  # _purpose: Seed heap with only the LATEST tweet of each user (K-way merge!).
            t_list = self._tweets.get(uid)  # _purpose: Fetch user's tweet list.
            if t_list:  # _purpose: Only push if user has posted at least one tweet.
                idx = len(t_list) - 1  # _purpose: Index of user's newest tweet.
                ts, tid = t_list[idx]  # _purpose: Unpack timestamp and tweet ID.
                heapq.heappush(heap, (-ts, tid, uid, idx))  # _purpose: Push negated timestamp so newest pops first.
        feed: list[int] = []  # _purpose: Collect up to 10 most recent tweet IDs.
        while heap and len(feed) < 10:  # _purpose: Pop newest tweet globally and advance that user's cursor backward.
            _, tid, uid, idx = heapq.heappop(heap)  # _purpose: Pop newest tweet.
            feed.append(tid)  # _purpose: Append tweet ID to feed.
            if idx > 0:  # _purpose: If this user has older tweets, push the next older one (`idx - 1`).
                ts, prev_tid = self._tweets[uid][idx - 1]  # _purpose: Fetch user's previous tweet.
                heapq.heappush(heap, (-ts, prev_tid, uid, idx - 1))  # _purpose: Push onto heap in O(log F).
        return feed  # _purpose: Return up to 10 newest tweet IDs.


class TestModule05(unittest.TestCase):  # _purpose: Unit tests verifying Trees, Tries, and Heaps.
    def test_tree_algorithms(self):  # _purpose: Test build_tree, max_depth, level_order, Codec, and max_path_sum.
        root = build_tree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])  # _purpose: Reconstruct `[3,9,20,null,null,15,7]`.
        self.assertEqual(max_depth(root), 3)  # _purpose: Tree has 3 levels.
        self.assertEqual(level_order(root), [[3], [9, 20], [15, 7]])  # _purpose: Verify BFS level lists.
        codec = Codec()  # _purpose: Instantiate tree serializer/deserializer.
        rebuilt = codec.deserialize(codec.serialize(root))  # _purpose: Round-trip serialize -> deserialize.
        self.assertEqual(level_order(rebuilt), [[3], [9, 20], [15, 7]])  # _purpose: Rebuilt tree matches original structure.
        self.assertEqual(max_path_sum(TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))), 42)  # _purpose: `15 + 20 + 7 = 42`.

    def test_bst_and_lca(self):  # _purpose: Test BST validation, kth smallest, and LCA.
        bst = TreeNode(5, TreeNode(3, TreeNode(2), TreeNode(4)), TreeNode(7))  # _purpose: Construct valid BST.
        self.assertTrue(is_valid_bst(bst))  # _purpose: Confirm valid BST.
        self.assertEqual(kth_smallest_bst(bst, 3), 4)  # _purpose: Inorder `[2,3,4,5,7]` -> 3rd smallest is `4`.
        p, q = bst.left.left, bst.left.right  # type: ignore[union-attr]  # _purpose: Nodes `2` and `4`.
        self.assertIs(lowest_common_ancestor(bst, p, q), bst.left)  # type: ignore[arg-type]  # _purpose: LCA of `2` and `4` is `3`.

    def test_trie_and_word_search_ii(self):  # _purpose: Test Trie prefix/wildcard search and Word Search II.
        t = Trie()  # _purpose: Create Trie.
        t.insert("apple")  # _purpose: Insert `"apple"`.
        self.assertTrue(t.search("apple"))  # _purpose: Exact word matches.
        self.assertFalse(t.search("app"))  # _purpose: `"app"` is only a prefix, not inserted as a word.
        self.assertTrue(t.starts_with("app"))  # _purpose: Prefix `"app"` matches.
        self.assertTrue(t.search_wildcard("a..le"))  # _purpose: Wildcards match `'p'`, `'p'`.

        board = [["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]]  # _purpose: 4x4 letter grid.
        self.assertEqual(set(find_words_ii(board, ["oath", "pea", "eat", "rain"])), {"oath", "eat"})  # _purpose: Only `"oath"` and `"eat"` exist on grid.

    def test_heaps_scheduler_twitter(self):  # _purpose: Test KthLargest, MedianFinder, Task Scheduler, and Twitter.
        kth = KthLargest(3, [4, 5, 8, 2])  # _purpose: Track 3rd largest.
        self.assertEqual(kth.add(3), 4)  # _purpose: Top 3 `[4,5,8]` -> 3rd largest is 4.
        self.assertEqual(kth.add(5), 5)  # _purpose: Top 3 `[5,5,8]` -> 3rd largest is 5.

        mf = MedianFinder()  # _purpose: Streaming median tracker.
        mf.add_num(1)  # _purpose: `[1]`.
        mf.add_num(2)  # _purpose: `[1,2]`.
        self.assertEqual(mf.find_median(), 1.5)  # _purpose: Average of 1 and 2.
        mf.add_num(3)  # _purpose: `[1,2,3]`.
        self.assertEqual(mf.find_median(), 2.0)  # _purpose: Middle element is 2.0.

        self.assertEqual(least_interval(["A", "A", "A", "B", "B", "B"], 2), 8)  # _purpose: `A B _ A B _ A B` takes 8 slots.

        tw = Twitter()  # _purpose: Create Twitter instance.
        tw.post_tweet(1, 5)  # _purpose: User 1 posts tweet 5.
        self.assertEqual(tw.get_news_feed(1), [5])  # _purpose: User 1 sees `[5]`.
        tw.follow(1, 2)  # _purpose: User 1 follows User 2.
        tw.post_tweet(2, 6)  # _purpose: User 2 posts newer tweet 6.
        self.assertEqual(tw.get_news_feed(1), [6, 5])  # _purpose: Feed orders newest first `[6, 5]`.
        tw.unfollow(1, 2)  # _purpose: User 1 unfollows User 2.
        self.assertEqual(tw.get_news_feed(1), [5])  # _purpose: Tweet 6 disappears from User 1's feed.


if __name__ == "__main__":  # _purpose: Direct script execution guard.
    unittest.main()  # _purpose: Run all Module 05 tests.
