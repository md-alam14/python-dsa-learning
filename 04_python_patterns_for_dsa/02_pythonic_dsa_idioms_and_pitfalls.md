# 02. Pythonic DSA Idioms & Interview Pitfalls

Even strong Python engineers lose 10–15 minutes debugging these exact gotchas during LeetCode interviews.

---

## 1. The 2D Grid Initialization Trap
```python
# BUG: All rows reference the SAME inner list!
dp = [[0] * cols] * rows
dp[0][0] = 1  # Mutates dp[1][0], dp[2][0], ... too!

# CORRECT:
dp = [[0] * cols for _ in range(rows)]
```

---

## 2. Recursion Depth & `@cache` Inside Methods
- LeetCode inputs up to $N = 10^5$ can hit Python's 1000-frame limit.
- Use `sys.setrecursionlimit(max(sys.getrecursionlimit(), n + 500))` if using recursion on $10^4$–$10^5$ nodes, **or write iterative DFS/DP** (which is also faster and uses less memory).
- **Define `@cache` on a nested `dfs(...)` function inside your solution method**, NOT on `self.dfs(...)`! Putting `@cache` on a method leaks `self` across instances and fails if different calls pass different arrays/targets via `self`.

---

## 3. Arbitrary-Precision Integers & Bit Manipulation Pitfalls
In Java/C++, 32-bit `int` overflows and uses 32-bit two's complement for negative numbers.
**In Python, negative integers have an infinite sign-extension of leading `1` bits!**
- `~0` is `-1`, `~5` is `-6`.
- `(-1) >> 1` stays `-1` forever! A `while x:` loop shifting a negative number right **loops infinitely!**

### Fix for 32-bit Bitwise Problems (e.g. LeetCode #371 Sum of Two Integers)
Mask with `MASK = 0xFFFFFFFF`:
```python
MASK = 0xFFFFFFFF
MAX_INT = 0x7FFFFFFF
while b != 0:
    carry = ((a & b) << 1) & MASK
    a = (a ^ b) & MASK
    b = carry
return a if a <= MAX_INT else ~(a ^ MASK)
```

---

## 4. Sorting Idioms
- Multi-key sorting (e.g., sort by frequency descending, then lexicographically ascending):
  ```python
  words.sort(key=lambda w: (-freq[w], w))
  ```
- Custom pairwise comparator (when transitivity isn't expressible as a simple key, e.g. `"3"` vs `"30"` -> `"330"` > `"303"`):
  ```python
  from functools import cmp_to_key
  nums_str.sort(key=cmp_to_key(lambda a, b: -1 if a + b > b + a else (1 if a + b < b + a else 0)))
  ```

---

## 5. String Building & Hash Keys for Anagrams/Grids
- Build strings via `chars: list[str] = []` -> `"".join(chars)` (`O(N)`).
- Hashable keys:
  - Anagram canonical key: `tuple(counts)` (a 26-int tuple is faster than `"".join(sorted(s))` -> `O(K)` vs `O(K log K)`!).
  - Grid visited states: `(r, c)` or `(r, c, mask)` tuples.
  - Subtree serialization / structural hashing: `(node.val, left_id, right_id)` integer IDs (interned in a dict) avoid `O(N^2)` string concatenation!

---

## 6. Integer Division & Modulo with Negatives
- `(-1) % 5 == 4` in Python (always has the sign of the divisor — **actually awesome for circular arrays** `(i - 1) % n` without needing `+ n`!).
- `(-3) // 2 == -2` (floors toward $-\infty$). Use `int(a / b)` when you need C-style truncation toward 0.

---

## 7. Sentinel Values & Unpacking
- Swap without temp: `a, b = b, a`
- Partitioning/unpacking: `first, *middle, last = items`
- Infinity: `float("inf")` / `math.inf` (note: in tight numeric loops, `10**18` integer comparison is faster than `float("inf")` and keeps types strictly `int`).
