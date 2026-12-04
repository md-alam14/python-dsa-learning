# 02. Beginner Step-by-Step DSA Logic & Mental Models

If you feel overwhelmed looking at optimal LeetCode code, **never start by reading the optimal code**. Every optimal solution is built in 3 plain-English stages:

> **Stage 1: Human Intuition** ("How would I solve this on paper with cards?")
> **Stage 2: Brute Force** ("Write the obvious nested loop first — this proves you understand the rules.")
> **Stage 3: Eliminate Repeated Work** ("What work am I doing over and over that a data structure can remember?")

---

## 1. How Hash Maps Eliminate Nested Loops (`O(N^2) -> O(N)`)
- **Paper analogy**: You have a stack of 1,000 numbered cards and need two cards adding to `10`.
- **Brute force**: Pick card 1, scan all 999 remaining cards. Pick card 2, scan 998 cards... (`N^2` comparisons).
- **Insight**: When you hold card `3`, you already know the ONLY card that helps you is `10 - 3 = 7`! Instead of scanning the remaining pile every time, keep a notebook (`seen = {}`) of cards you already looked at. Checking your notebook takes 1 step (`O(1)`).

---

## 2. How Sliding Window Works (`O(N^2) -> O(N)`)
- **Paper analogy**: Finding the longest row of books fitting under a weight limit.
- **Brute force**: Try every start `l` and keep adding books `r` until overweight. When you move `l` to `l + 1`, you throw away everything and recount from scratch!
- **Insight**: If books `[l .. r]` were under the limit, removing book `l` makes the shelf lighter — so you NEVER need to reset `r` back to `l + 1`! Both `l` and `r` only move **right**, visiting each book at most twice (`2N = O(N)`).

---

## 3. How Recursion & Backtracking Work Without Getting Lost
Never trace 5 levels of recursion in your head. Use the **"Trust the Recursive Leap of Faith"**:
1. **Base case**: What is the smallest input whose answer is obvious (`node is None -> return 0`)?
2. **One step + Trust**: Assume `dfs(child)` magically returns the right answer for the smaller problem. How do you combine `node.val` with `dfs(left)` and `dfs(right)`?
3. **Backtracking (`Choose -> Explore -> Unchoose`)**: Imagine walking a maze with a piece of chalk:
   - **Choose**: Draw a line onto the next tile (`path.append(x)`).
   - **Explore**: Try paths from there (`bt(...)`).
   - **Unchoose**: Erase your chalk mark (`path.pop()`) when stepping back so the next branch sees a clean maze!

---

## 4. How Dynamic Programming (DP) Works (No Magic!)
DP is just **Recursion + Caching** ("Don't solve the exact same subproblem twice").

Follow these **4 exact questions** on any DP problem:
1. **What is my state?** (What small info summarizes where I am? e.g. `dp[i]` = best loot using houses `0..i`).
2. **What is my choice at state `i`?** (e.g. Rob house `i` -> `nums[i] + dp[i-2]`, OR skip house `i` -> `dp[i-1]`).
3. **What is the recurrence?** (`dp[i] = max(dp[i-1], nums[i] + dp[i-2])`).
4. **What are the base cases?** (`dp[0] = nums[0]`, empty = `0`).

Start by writing Top-Down recursion + `@cache` (reads like plain English!). Once that works, notice which earlier rows/indices `dp[i]` reads from, and convert to a simple `for` loop if needed.

---

## 5. How Graphs & Trees Differ
- **Tree**: A connected graph with **no cycles** and **one root**. You never need a `visited` set because edges only go downward from parent to child.
- **Graph**: Can have **cycles** and **disconnected islands**. You **MUST** keep a `visited` set (marked **at the moment you push/enqueue**, not when you pop, to avoid duplicate queue entries!).
- **BFS vs DFS**:
  - **BFS (`deque`)**: Ripples outward layer by layer (like throwing a stone in water). Always finds the **shortest path** when all edges have cost `1`.
  - **DFS (recursion / stack)**: Walks one path as deep as possible before turning back. Great for exploring all connected cells, cycle detection, and backtracking.
