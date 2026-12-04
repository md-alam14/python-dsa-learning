# 02. Complexity Budget & Python Execution Limits

At 5 YoE, interviewers ask you to justify **both** asymptotic complexity and practical runtime/memory in Python.

---

## 1. Python Operations Budget (~1–2 seconds wall time)

| Complexity | Max Safe `N` in Pure Python | Notes |
| :--- | :--- | :--- |
| $O(N)$ | $N \le 10^6$ (maybe $5 \cdot 10^6$ in tight C-backed loops) | Prefer `sum()`, `max()`, comprehensions |
| $O(N \log N)$ | $N \le 2 \cdot 10^5$ | `sorted()` is C Timsort (very fast); `heapq` is C-backed (`_heapq`) |
| $O(N^2)$ | $N \le 3000$ | Fails TLE at $N = 10^4$ in Python! |
| $O(N^3)$ | $N \le 200$ | Fails TLE at $N = 500$ in Python |
| $O(2^N)$ | $N \le 20$ | With pruning, maybe $N \le 25$ |
| $O(N!)$ | $N \le 10$ | Beyond 10, $11! \approx 4 \cdot 10^7$ |

---

## 2. Space Complexity Nuances in Python

1. **Recursion stack counts toward space!**
   - Tree DFS on a balanced tree: $O(\log N)$ space.
   - Tree DFS on a skewed tree or grid DFS: $O(N)$ or $O(R \cdot C)$ space!
2. **Slicing copies memory!**
   - Passing `nums[mid:]` recursively in Merge Sort or Binary Search creates copies and adds $O(N)$ time & space. **Always pass `(left, right)` index bounds instead!**
3. **String concatenation in loops**
   - `s += ch` can degrade; collect in `list[str]` and `"".join()`.
4. **Input mutation vs pure functions**
   - Always clarify with the interviewer: *"Am I allowed to mutate the input array/graph in place (e.g., marking visited cells `'#'` in Number of Islands), or should I treat input as read-only?"*

---

## 3. Top-Down DP (`@cache`) vs Bottom-Up Tabulation in Python

- **Top-Down (`@cache`)**:
  - Pros: Fastest to write in a 45-min interview, computes only reachable states.
  - Cons: Function call + hash-table lookup overhead (~5–10x slower than list indexing), risks `RecursionError` if depth > 1000, larger memory per cached tuple.
- **Bottom-Up (`dp` list)**:
  - Pros: No recursion limit, space-optimizable ($O(N^2) \to O(N)$ rolling row), fastest runtime.
  - Strategy: In an interview, verify recurrence with Top-Down, then mention or convert to Bottom-Up (especially for 1D/Knapsack) if $N$ is large!
