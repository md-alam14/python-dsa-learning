# 02. Control Flow, Functions, Scope & Closures

---

## 1. Truthiness & Short-Circuit Evaluation

Falsy values in Python:
- `None`, `False`
- Zero of any numeric type: `0`, `0.0`, `0j`, `Decimal(0)`, `Fraction(0, 1)`
- Empty sequences/collections: `""`, `()`, `[]`, `{}`, `set()`, `range(0)`
- Custom objects where `__bool__()` returns `False` or `__len__()` returns `0` (`__bool__` takes precedence over `__len__`).

Boolean operators return **the deciding operand**, not necessarily a `bool`:
- `a and b`: returns `a` if `a` is falsy, else `b`.
- `a or b`: returns `a` if `a` is truthy, else `b`.
- Chained comparisons work natively: `0 <= x < n` is equivalent to `(0 <= x) and (x < n)` (evaluating `x` only once).

---

## 2. Iteration Idioms (`enumerate`, `zip`, `for...else`)

```python
# Always prefer enumerate over range(len(arr))
for i, val in enumerate(nums, start=0):
    ...

# zip stops at the shortest iterable; use zip(..., strict=True) in Python 3.10+ to catch length mismatches
for a, b in zip(list1, list2, strict=True):
    ...

# for...else: the `else` block runs ONLY if the loop finished WITHOUT hitting `break`
for x in items:
    if is_target(x):
        break
else:
    handle_not_found()
```

### Walrus Operator (`:=`, Python 3.8+)
Assigns and returns a value inside an expression — great for `while` loops and comprehensions:
```python
while (line := f.readline()):
    process(line)
```

---

## 3. Comprehensions & Generator Expressions

```python
squares = [x * x for x in range(10) if x % 2 == 0]        # List (eager, O(N) memory)
unique_lens = {len(w) for w in words}                      # Set
freq = {k: v for k, v in pairs if v > 0}                   # Dict
total = sum(x * x for x in range(10_000_000))              # Generator expression (lazy, O(1) memory)
```

**Flattening 2D matrix (outer loop first, inner loop second):**
```python
flat = [cell for row in matrix for cell in row]
```

---

## 4. Function Signatures: Positional-Only, Keyword-Only, `*args`, `**kwargs`

Full parameter order in Python 3.8+:
```python
def api_call(pos_only, /, standard, *args, kw_only, **kwargs):
    ...
```
- Before `/`: **positional-only** (useful when parameter names shouldn't be part of the public API or could collide with `**kwargs`).
- Between `/` and `*`: positional or keyword.
- `*args`: collects extra positional args into a `tuple`.
- After `*` (or `*args`): **keyword-only** (great for boolean flags so call sites are self-documenting).
- `**kwargs`: collects extra keyword args into a `dict`.

---

## 5. LEGB Scope Rule & Closures

Python resolves names in order:
1. **L**ocal (inside current function)
2. **E**nclosing (outer functions, for nested closures)
3. **G**lobal (module level)
4. **B**uilt-in (`len`, `sum`, `Exception`, etc.)

- Modifying a global variable inside a function requires `global x`.
- Modifying an enclosing variable inside a nested function requires `nonlocal x` (huge in recursive DFS helpers in LeetCode when maintaining `count` or `max_val` without wrapping in a list `[0]`!).

### Classic Closure Late-Binding Trap
```python
# BUG: all lambdas capture the SAME variable `i`, which is 2 after the loop!
funcs = [lambda: i for i in range(3)]
[f() for f in funcs]  # [2, 2, 2]

# FIX: bind `i` at definition time via a default argument
funcs = [lambda i=i: i for i in range(3)]
[f() for f in funcs]  # [0, 1, 2]
```

---

## 6. Recursion in Python (Critical for Interviews)

- Default recursion limit: `sys.getrecursionlimit()` is typically **1000**.
- Python has **no Tail Call Optimization (TCO)** (Guido deliberately omitted it to preserve full stack traces).
- In LeetCode graph/tree/DP problems where depth can reach $10^5$ (e.g., skewed tree or long path):
  - Either increase limit `sys.setrecursionlimit(200_000)` (watch OS stack size; CPython still allocates a C stack frame per Python call on older versions, though Python 3.11+ reduces C stack usage for Python-to-Python calls),
  - **Or convert to iterative DFS with an explicit `stack` (safest in production and interviews!).**
