"""LeetCode 5-YoE Module 06: Graphs, Topological Sort, Union-Find & Shortest Path."""  # _purpose: Module docstring for Graph algorithms.

from collections import defaultdict, deque  # _purpose: `defaultdict` for Word Ladder pattern buckets; `deque` for O(1) BFS.
import heapq  # _purpose: Priority queue for Dijkstra's shortest path algorithm.
import math  # _purpose: Provides `math.inf` for unreachable distances.
import unittest  # _purpose: Standard unit test runner.


def num_islands(grid: list[list[str]]) -> int:  # _purpose: LC #200 — Count connected components of `'1'`s without mutating input.
    if not grid:  # _purpose: Guard empty grid.
        return 0  # _purpose: Zero islands.
    rows, cols = len(grid), len(grid[0])  # _purpose: Grid dimensions.
    seen: set[tuple[int, int]] = set()  # _purpose: Track visited land cells cleanly without mutating caller's grid.
    islands = 0  # _purpose: Island counter.

    for r in range(rows):  # _purpose: Scan every row.
        for c in range(cols):  # _purpose: Scan every column.
            if grid[r][c] == "1" and (r, c) not in seen:  # _purpose: Found an unvisited land cell -> new island!
                islands += 1  # _purpose: Increment component count.
                seen.add((r, c))  # _purpose: Mark starting cell visited BEFORE enqueueing to avoid duplicate pushes!
                q = deque([(r, c)])  # _purpose: Start BFS flood-fill for this island.
                while q:  # _purpose: Expand to all 4-directionally connected `'1'` cells.
                    cr, cc = q.popleft()  # _purpose: Pop next land cell.
                    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):  # _purpose: Check 4 cardinal neighbors.
                        nr, nc = cr + dr, cc + dc  # _purpose: Neighbor coordinates.
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1" and (nr, nc) not in seen:  # _purpose: Valid unvisited land neighbor.
                            seen.add((nr, nc))  # _purpose: Mark visited immediately when pushing!
                            q.append((nr, nc))  # _purpose: Enqueue neighbor.
    return islands  # _purpose: Return total connected land components.


class GraphNode:  # _purpose: Adjacency-list undirected graph node for LC #133.
    def __init__(self, val: int = 0, neighbors: list["GraphNode"] | None = None) -> None:  # _purpose: Initialize node value and neighbor list.
        self.val = val  # _purpose: Node identifier/value.
        self.neighbors = neighbors if neighbors is not None else []  # _purpose: Avoid mutable default list `[]`!


def clone_graph(node: GraphNode | None) -> GraphNode | None:  # _purpose: LC #133 — Deep-copy a cyclic graph using DFS + memo dict.
    if not node:  # _purpose: Guard null graph.
        return None  # _purpose: Return `None`.
    clones: dict[GraphNode, GraphNode] = {}  # _purpose: Map `original_node -> cloned_node` to break cycles and share cloned objects.

    def dfs(cur: GraphNode) -> GraphNode:  # _purpose: Clone `cur` and recursively wire all cloned neighbors.
        if cur in clones:  # _purpose: Already cloned -> return existing clone immediately (stops cycles!).
            return clones[cur]  # _purpose: Reuse existing clone.
        copy_node = GraphNode(cur.val)  # _purpose: Allocate new node copy.
        clones[cur] = copy_node  # _purpose: Register in `clones` BEFORE recursing into neighbors so cycles find it!
        for nei in cur.neighbors:  # _purpose: Clone and attach every neighbor.
            copy_node.neighbors.append(dfs(nei))  # _purpose: Append cloned neighbor.
        return copy_node  # _purpose: Return completed clone.

    return dfs(node)  # _purpose: Start DFS cloning from `node`.


def oranges_rotting(grid: list[list[int]]) -> int:  # _purpose: LC #994 — Multi-source BFS for minimum minutes to rot all fresh oranges.
    rows, cols = len(grid), len(grid[0])  # _purpose: Grid size.
    q: deque[tuple[int, int]] = deque()  # _purpose: Queue initialized with ALL initially rotten oranges (`t = 0`).
    fresh = 0  # _purpose: Count remaining fresh (`1`) oranges.
    for r in range(rows):  # _purpose: Scan grid once to seed queue and count fresh oranges.
        for c in range(cols):  # _purpose: Column loop.
            if grid[r][c] == 2:  # _purpose: Initially rotten orange acts as a simultaneous BFS source.
                q.append((r, c))  # _purpose: Enqueue source.
            elif grid[r][c] == 1:  # _purpose: Fresh orange waiting to rot.
                fresh += 1  # _purpose: Increment fresh count.
    rotten_set = set(q)  # _purpose: Track rotted coordinates without mutating input grid.
    minutes = 0  # _purpose: Elapsed minutes (BFS depth).
    while q and fresh > 0:  # _purpose: Stop early as soon as `fresh == 0` so we don't add an extra idle minute!
        for _ in range(len(q)):  # _purpose: Process one 1-minute wave simultaneously.
            r, c = q.popleft()  # _purpose: Pop rotten orange.
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):  # _purpose: Infect 4 adjacent fresh oranges.
                nr, nc = r + dr, c + dc  # _purpose: Neighbor cell.
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1 and (nr, nc) not in rotten_set:  # _purpose: Unrotted fresh orange.
                    rotten_set.add((nr, nc))  # _purpose: Mark rotten.
                    fresh -= 1  # _purpose: Decrement remaining fresh count.
                    q.append((nr, nc))  # _purpose: Newly rotten orange infects neighbors next minute.
        minutes += 1  # _purpose: One minute elapsed after completing this BFS wave.
    return minutes if fresh == 0 else -1  # _purpose: Return `-1` if any isolated fresh orange remained unreachable.


def pacific_atlantic(heights: list[list[int]]) -> list[list[int]]:  # _purpose: LC #417 — Reverse BFS uphill from both ocean borders.
    rows, cols = len(heights), len(heights[0])  # _purpose: Grid dimensions.

    def bfs(starts: list[tuple[int, int]]) -> set[tuple[int, int]]:  # _purpose: Find all cells reachable by flowing UPHILL from `starts`.
        vis = set(starts)  # _purpose: All border cells already reach their ocean.
        q = deque(starts)  # _purpose: Multi-source BFS from ocean edge.
        while q:  # _purpose: Expand inward to equal-or-higher elevations.
            r, c = q.popleft()  # _purpose: Current cell.
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):  # _purpose: Check 4 neighbors.
                nr, nc = r + dr, c + dc  # _purpose: Neighbor coords.
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in vis and heights[nr][nc] >= heights[r][c]:  # _purpose: Water flows from neighbor `>= cur` down to `cur`!
                    vis.add((nr, nc))  # _purpose: Mark reachable.
                    q.append((nr, nc))  # _purpose: Enqueue neighbor.
        return vis  # _purpose: Return set of cells able to drain into this ocean.

    pac = [(0, c) for c in range(cols)] + [(r, 0) for r in range(rows)]  # _purpose: Pacific borders top row and left col.
    atl = [(rows - 1, c) for c in range(cols)] + [(r, cols - 1) for r in range(rows)]  # _purpose: Atlantic borders bottom row and right col.
    both = bfs(pac) & bfs(atl)  # _purpose: Set intersection gives cells draining to BOTH oceans!
    return sorted([r, c] for r, c in both)  # _purpose: Return sorted coordinates.


def find_order(num_courses: int, prerequisites: list[list[int]]) -> list[int]:  # _purpose: LC #210 — Kahn's Topological Sort (BFS with in-degrees).
    adj: list[list[int]] = [[] for _ in range(num_courses)]  # _purpose: Directed edges `prereq -> dependent_course`.
    indeg = [0] * num_courses  # _purpose: Count how many unmet prerequisites each course has.
    for course, pre in prerequisites:  # _purpose: Build graph and in-degrees.
        adj[pre].append(course)  # _purpose: Completing `pre` unlocks `course`.
        indeg[course] += 1  # _purpose: `course` needs one more prerequisite.
    q = deque(i for i, d in enumerate(indeg) if d == 0)  # _purpose: Start with courses having ZERO prerequisites (`indeg == 0`).
    order: list[int] = []  # _purpose: Valid topological ordering.
    while q:  # _purpose: Take available courses and unlock dependents.
        u = q.popleft()  # _purpose: Take course `u`.
        order.append(u)  # _purpose: Append to schedule.
        for v in adj[u]:  # _purpose: Relax every course `v` that depended on `u`.
            indeg[v] -= 1  # _purpose: One fewer prerequisite remaining for `v`.
            if indeg[v] == 0:  # _purpose: All prerequisites met -> `v` is ready!
                q.append(v)  # _purpose: Enqueue `v`.
    return order if len(order) == num_courses else []  # _purpose: If `len(order) < num_courses`, a cycle blocked remaining courses!


def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:  # _purpose: LC #207 — True iff course dependency graph is a DAG.
    return len(find_order(num_courses, prerequisites)) == num_courses  # _purpose: All courses can finish iff a full topological order exists.


def alien_order(words: list[str]) -> str:  # _purpose: LC #269 — Infer character precedence order from sorted alien dictionary.
    adj: dict[str, set[str]] = {ch: set() for w in words for ch in w}  # _purpose: Graph node for every distinct character seen.
    indeg: dict[str, int] = {ch: 0 for ch in adj}  # _purpose: Track incoming edge count per character.

    for i in range(len(words) - 1):  # _purpose: Compare each adjacent pair `(w1, w2)` in sorted word list.
        w1, w2 = words[i], words[i + 1]  # _purpose: Two consecutive words.
        min_len = min(len(w1), len(w2))  # _purpose: Compare up to shorter word length.
        if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]:  # _purpose: INVALID PREFIX TRAP: `"abc"` before `"ab"` is impossible in any alphabet!
            return ""  # _purpose: Return `""` for invalid ordering.
        for a, b in zip(w1, w2):  # _purpose: Find the VERY FIRST position where `w1` and `w2` differ.
            if a != b:  # _purpose: First mismatch establishes `a -> b` (`a` precedes `b`).
                if b not in adj[a]:  # _purpose: Avoid adding duplicate edges (which would inflate `indeg[b]`)!
                    adj[a].add(b)  # _purpose: Add directed precedence edge `a -> b`.
                    indeg[b] += 1  # _purpose: Increment `b`'s in-degree once.
                break  # _purpose: Later characters don't constrain order once first difference is found!

    q = deque(ch for ch, d in indeg.items() if d == 0)  # _purpose: Kahn's BFS starting from characters with no predecessors.
    out: list[str] = []  # _purpose: Collect topological character order.
    while q:  # _purpose: Standard Kahn's loop.
        u = q.popleft()  # _purpose: Pop next character.
        out.append(u)  # _purpose: Append to result.
        for v in adj[u]:  # _purpose: Relax outgoing edges.
            indeg[v] -= 1  # _purpose: Decrement dependent in-degree.
            if indeg[v] == 0:  # _purpose: Ready when all predecessors emitted.
                q.append(v)  # _purpose: Enqueue `v`.
    return "".join(out) if len(out) == len(indeg) else ""  # _purpose: Cycle exists if fewer than all unique characters were emitted.


def find_redundant_connection(edges: list[list[int]]) -> list[int]:  # _purpose: LC #684 — Detect edge closing a cycle using Union-Find.
    parent = list(range(len(edges) + 1))  # _purpose: 1-indexed nodes `1..N`, each initially its own parent/root.
    rank = [0] * (len(edges) + 1)  # _purpose: Tree height upper-bound for union-by-rank balancing.

    def find(x: int) -> int:  # _purpose: Find root representative with iterative path halving.
        while parent[x] != x:  # _purpose: Walk up toward root.
            parent[x] = parent[parent[x]]  # _purpose: Path halving flattens tree toward O(alpha(N)) ~ O(1).
            x = parent[x]  # _purpose: Step up.
        return x  # _purpose: Return root representative.

    def union(a: int, b: int) -> bool:  # _purpose: Merge sets containing `a` and `b`; return `False` if already connected!
        ra, rb = find(a), find(b)  # _purpose: Find roots of both endpoints.
        if ra == rb:  # _purpose: Same root -> adding edge `(a, b)` creates a cycle!
            return False  # _purpose: Redundant edge detected.
        if rank[ra] < rank[rb]:  # _purpose: Attach shorter tree under taller tree.
            ra, rb = rb, ra  # _purpose: Ensure `ra` has >= rank.
        parent[rb] = ra  # _purpose: Merge `rb` under `ra`.
        if rank[ra] == rank[rb]:  # _purpose: Equal ranks increase merged tree's rank by 1.
            rank[ra] += 1  # _purpose: Bump rank.
        return True  # _purpose: Successfully merged two distinct components.

    for u, v in edges:  # _purpose: Process edges in order; first cyclic edge is the answer.
        if not union(u, v):  # _purpose: `u` and `v` were already connected.
            return [u, v]  # _purpose: Return redundant edge.
    return []  # _purpose: Fallback if graph is a tree.


def network_delay_time(times: list[list[int]], n: int, k: int) -> int:  # _purpose: LC #743 — Single-source shortest paths via Dijkstra.
    adj: list[list[tuple[int, int]]] = [[] for _ in range(n + 1)]  # _purpose: 1-indexed adjacency list storing `(neighbor, weight)`.
    for u, v, w in times:  # _purpose: Populate directed weighted edges.
        adj[u].append((v, w))  # _purpose: Directed edge `u -> v` of cost `w`.
    dist = [math.inf] * (n + 1)  # _purpose: Shortest known distance from `k` to every node.
    dist[k] = 0  # _purpose: Distance to starting node `k` is 0.
    pq = [(0, k)]  # _purpose: Min-heap storing `(distance_so_far, node)`.
    while pq:  # _purpose: Always pop the unfinalized node with smallest distance.
        d, u = heapq.heappop(pq)  # _purpose: Pop candidate `(d, u)`.
        if d > dist[u]:  # _purpose: STALE ENTRY CHECK: we already found a strictly shorter path to `u`, so skip!
            continue  # _purpose: Ignore outdated heap entry.
        for v, w in adj[u]:  # _purpose: Relax all outgoing edges from `u`.
            if d + w < dist[v]:  # _purpose: Found shorter path to `v` through `u`!
                dist[v] = d + w  # _purpose: Update best known distance to `v`.
                heapq.heappush(pq, (d + w, v))  # _purpose: Push improved distance candidate onto heap.
    ans = max(dist[1:])  # _purpose: Time for signal to reach ALL `1..n` nodes is the slowest node's distance.
    return -1 if ans == math.inf else int(ans)  # _purpose: Return `-1` if any node was unreachable.


def find_cheapest_price(n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:  # _purpose: LC #787 — Bellman-Ford limited to `k` stops (`k+1` edges).
    prices = [math.inf] * n  # _purpose: Minimum cost to reach each city using at most `step` flights.
    prices[src] = 0  # _purpose: Starting city costs 0.
    for _ in range(k + 1):  # _purpose: `k` intermediate stops == at most `k + 1` flight edges!
        nxt = prices[:]  # _purpose: CRITICAL: Copy `prices` snapshot so relaxing one edge doesn't cascade multiple hops in the SAME round!
        for u, v, w in flights:  # _purpose: Try relaxing every flight edge `u -> v` of cost `w`.
            if prices[u] != math.inf and prices[u] + w < nxt[v]:  # _purpose: Use `prices[u]` from PREVIOUS round, write to `nxt[v]`!
                nxt[v] = prices[u] + w  # _purpose: Record cheaper flight path to `v`.
        prices = nxt  # _purpose: Commit this round's updated costs.
    return -1 if prices[dst] == math.inf else int(prices[dst])  # _purpose: Return `-1` if `dst` unreachable within `k` stops.


def ladder_length(begin_word: str, end_word: str, word_list: list[str]) -> int:  # _purpose: LC #127 — Shortest transformation sequence via wildcard BFS.
    word_set = set(word_list)  # _purpose: Convert list to set for fast deduplication.
    if end_word not in word_set:  # _purpose: Impossible if `end_word` isn't in dictionary.
        return 0  # _purpose: Early exit.
    buckets: dict[str, list[str]] = defaultdict(list)  # _purpose: Group words differing by 1 wildcard letter, e.g. `"h*t" -> ["hot", "hit"]`.
    for w in word_set | {begin_word}:  # _purpose: Index every dictionary word plus `begin_word`.
        for i in range(len(w)):  # _purpose: Mask each character position `i` with `'*'`.
            buckets[w[:i] + "*" + w[i + 1 :]].append(w)  # _purpose: Map pattern -> matching words.
    q = deque([(begin_word, 1)])  # _purpose: BFS queue holding `(current_word, sequence_length)`.
    visited = {begin_word}  # _purpose: Never revisit a word (shortest path already reached it).
    while q:  # _purpose: Standard unweighted shortest-path BFS.
        word, steps = q.popleft()  # _purpose: Pop next word and step count.
        if word == end_word:  # _purpose: First time reaching `end_word` is guaranteed shortest!
            return steps  # _purpose: Return transformation length.
        for i in range(len(word)):  # _purpose: Generate all 1-char wildcard neighbors of `word`.
            pat = word[:i] + "*" + word[i + 1 :]  # _purpose: Wildcard pattern at position `i`.
            for nei in buckets[pat]:  # _purpose: Visit all unvisited words matching `pat`.
                if nei not in visited:  # _purpose: Avoid cycles and redundant pushes.
                    visited.add(nei)  # _purpose: Mark visited on enqueue.
                    q.append((nei, steps + 1))  # _purpose: Enqueue neighbor at `steps + 1`.
    return 0  # _purpose: `end_word` unreachable from `begin_word`.


class TestModule06(unittest.TestCase):  # _purpose: Unit tests verifying all Graph algorithms.
    def test_islands_and_oranges(self):  # _purpose: Test Number of Islands and Rotting Oranges.
        grid = [  # _purpose: 4x5 grid containing 3 distinct islands.
            ["1", "1", "0", "0", "0"],  # _purpose: Top-left 2x2 island.
            ["1", "1", "0", "0", "0"],  # _purpose: Continuation of top-left island.
            ["0", "0", "1", "0", "0"],  # _purpose: Middle single-cell island.
            ["0", "0", "0", "1", "1"],  # _purpose: Bottom-right 1x2 island.
        ]  # _purpose: End of grid literal.
        self.assertEqual(num_islands(grid), 3)  # _purpose: Expect 3 islands.
        self.assertEqual(oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]), 4)  # _purpose: All oranges rot in 4 minutes.
        self.assertEqual(oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]), -1)  # _purpose: Bottom-left fresh orange is isolated -> `-1`.

    def test_clone_and_pacific_atlantic(self):  # _purpose: Test Clone Graph and Pacific Atlantic reverse BFS.
        n1, n2 = GraphNode(1), GraphNode(2)  # _purpose: Create 2-node cyclic undirected graph.
        n1.neighbors.append(n2)  # _purpose: Link 1 -> 2.
        n2.neighbors.append(n1)  # _purpose: Link 2 -> 1.
        c1 = clone_graph(n1)  # _purpose: Deep-clone graph.
        self.assertIsNotNone(c1)  # _purpose: Clone exists.
        self.assertIsNot(c1, n1)  # _purpose: Clone is a distinct object from original.
        self.assertEqual(c1.neighbors[0].val, 2)  # type: ignore[union-attr]  # _purpose: Neighbor relationship preserved.

        heights = [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]  # _purpose: 5x5 elevation grid.
        self.assertEqual(pacific_atlantic(heights), [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]])  # _purpose: Cells draining to both oceans.

    def test_topo_alien_and_union_find(self):  # _purpose: Test Course Schedule, Alien Dictionary, and Redundant Connection.
        self.assertTrue(can_finish(2, [[1, 0]]))  # _purpose: `0 -> 1` is acyclic.
        self.assertFalse(can_finish(2, [[1, 0], [0, 1]]))  # _purpose: `0 <-> 1` cycle cannot finish.
        self.assertEqual(find_order(4, [[1, 0], [2, 0], [3, 1], [3, 2]]), [0, 1, 2, 3])  # _purpose: Valid topological order.
        self.assertEqual(alien_order(["wrt", "wrf", "er", "ett", "rftt"]), "wertf")  # _purpose: Inferred alphabet order.
        self.assertEqual(alien_order(["abc", "ab"]), "")  # _purpose: Invalid prefix order returns `""`.
        self.assertEqual(find_redundant_connection([[1, 2], [1, 3], [2, 3]]), [2, 3])  # _purpose: Edge `[2, 3]` closes triangle cycle.

    def test_shortest_paths(self):  # _purpose: Test Dijkstra, Bellman-Ford K-stops, and Word Ladder.
        self.assertEqual(network_delay_time([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2), 2)  # _purpose: Max delay from node 2 is 2 (`2->3->4`).
        self.assertEqual(find_cheapest_price(4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1), 700)  # _purpose: With <=1 stop, must take `0->1->3` (700) instead of `0->1->2->3` (400).
        self.assertEqual(ladder_length("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]), 5)  # _purpose: `hit->hot->dot->dog->cog` = 5 words.


if __name__ == "__main__":  # _purpose: Direct script execution guard.
    unittest.main()  # _purpose: Run all Module 06 tests.
