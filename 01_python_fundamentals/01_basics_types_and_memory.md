# 01. Python Basics, Types & Memory Model

Understanding Python's object model from day one eliminates 80% of subtle bugs and directly answers classic senior interview questions.

---

## 1. Everything Is an Object (Names Bind to Objects)

In C/Java, variables are typed boxes holding values. **In Python, variables are labels (references) bound to objects on the heap.**

```python
a = [1, 2, 3]
b = a          # b points to the SAME list object, NOT a copy
b.append(4)
print(a)       # [1, 2, 3, 4]
```

Every object has three properties:
1. **Identity** (`id(obj)` — memory address in CPython)
2. **Type** (`type(obj)` — immutable for built-ins)
3. **Value** (mutable or immutable)

---

## 2. `is` vs `==` (Identity vs Equality)

- `a == b` calls `a.__eq__(b)` → compares **values**.
- `a is b` compares `id(a) == id(b)` → compares **object identity (same pointer)**.

**Rule of Thumb:**
- Always use `is` / `is not` for singletons (`None`, `True`, `False`, sentinel objects like `object()`).
- Always use `==` for value comparisons (`int`, `str`, `list`, etc.).

### Small Integer Caching & String Interning Trap
CPython pre-allocates integers in `[-5, 256]` and interns identifier-like strings:
```python
x = 256
y = 256
x is y  # True (cached singleton)

x = 257
y = 257
x is y  # False in separate statements/REPL! (True inside same code object due to constant folding)
```
**Interview Takeaway:** Never rely on `is` for integers or strings; it is a CPython implementation detail, not a language guarantee.

---

## 3. Mutability vs Immutability

| Category | Types | Consequence |
| :--- | :--- | :--- |
| **Immutable** | `int`, `float`, `bool`, `str`, `bytes`, `tuple`, `frozenset`, `None` | Operations create **new** objects. Safe as dict keys / set elements (if contents are hashable). |
| **Mutable** | `list`, `dict`, `set`, `bytearray`, custom objects (by default) | Mutated **in place**. Unhashable (`__hash__ = None`). Shared references observe mutations. |

### Nuance: Immutable Container Holding Mutable Elements
A `tuple` is immutable (its references cannot be reassigned), **not** deeply immutable:
```python
t = ([1, 2], "ok")
t[0].append(3)   # Valid! List inside tuple mutates.
hash(t)          # TypeError: unhashable type: 'list'
```

### Pass-by-Object-Reference ("Call by Sharing")
Python passes references **by value**:
- Reassigning the parameter inside a function (`param = new_val`) only rebinds the local name.
- Mutating the parameter (`param.append(x)`) mutates the caller's object.

### Classic Trap: Mutable Default Arguments
```python
# BUG: default list is evaluated ONCE at function definition (`def`), not per call!
def add_item(item, bucket=[]):
    bucket.append(item)
    return bucket

# FIX:
def add_item_safe(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket
```

---

## 4. Shallow Copy vs Deep Copy

- **Assignment (`b = a`)**: Both names point to the same object.
- **Shallow Copy (`a.copy()`, `list(a)`, `a[:]`, `copy.copy(a)`)**: Creates a new outer container, but inner elements still share references.
- **Deep Copy (`copy.deepcopy(a)`)**: Recursively clones nested mutable objects (maintains a `memo` dict to handle cyclic references).

```python
import copy
grid = [[1, 2], [3, 4]]
shallow = grid[:]
shallow[0][0] = 99   # Mutates grid[0][0] too!

deep = copy.deepcopy(grid)
deep[0][0] = 0       # Does NOT affect grid
```

---

## 5. Numbers, Strings & Slicing Essentials

### Numbers
- `int` has **arbitrary precision** (no 32-bit/64-bit overflow like C++/Java!). Good for big math, bad if you assume fixed-width 32-bit two's complement bitmasks (see Module 04 for bit-masking negative numbers in Python!).
- `/` is true division (`float`), `//` is **floor division** (rounds toward $-\infty$, NOT toward 0!).
  - `-3 // 2 == -2` in Python (in C++/Java `-3 / 2 == -1`).
  - To truncate toward zero (needed in LeetCode problems like Evaluate RPN): `int(a / b)`.
- `float` is IEEE 754 double precision (`0.1 + 0.2 != 0.3`). Use `decimal.Decimal` for money/finance and `math.isclose()` for float equality.

### Strings
- `str` is an immutable sequence of Unicode code points.
- Repeated `s += ch` in a loop can be `O(N^2)` in worst case (though CPython optimizes single-ref appends, it is not guaranteed across implementations). **Always collect in a `list` and `"".join(parts)` for `O(N)`.**
- Slicing `seq[start:stop:step]`: creates a shallow copy in `O(k)` time (`k` = slice length). `s[::-1]` reverses in `O(N)`.

---

## 5-YoE Rapid-Fire Check
1. **Why is `a += b` different for `list` vs `tuple`?**
   `list.__iadd__` mutates in place (`id(a)` stays same), while `tuple` has no `__iadd__`, so `a += b` falls back to `a = a + b` creating a new tuple (`id(a)` changes).
   *Bonus trap*: `t = ([1],); t[0] += [2]` raises `TypeError: 'tuple' object does not support item assignment` **AND STILL MUTATES `t[0]` to `[1, 2]`!** Because `list.__iadd__` mutates `t[0]` first, returns `t[0]`, and then tuple item assignment fails!
2. **How does `copy.deepcopy` avoid infinite recursion on self-referential lists (`a = []; a.append(a)`)?**
   It passes a `memo: dict[int, Any]` keyed by `id(obj)`. Before copying an object, it checks if `id(obj)` is already in `memo`.
