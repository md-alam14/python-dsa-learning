# 03. Built-in Data Structures & CPython Time Complexities

At 5 YoE, knowing **how** `list`, `dict`, `set`, and `tuple` are implemented in CPython is essential for writing fast DSA solutions and answering systems questions.

---

## 1. `list` (Dynamic Contiguous Array of `PyObject*` Pointers)

- Internally a C struct with a pointer `PyObject **ob_item`, `size`, and `allocated` capacity.
- **Over-allocation growth factor** in CPython (~1.125x + constant): `0, 4, 8, 16, 24, 32, 40, 52, ...` so `append()` is **amortized `O(1)`**.
- Because it stores pointers (not raw values), a single `list` can hold heterogeneous types, at the cost of pointer indirection (unlike NumPy arrays).

| Operation | Average | Worst Case | Why |
| :--- | :--- | :--- | :--- |
| `arr[i]` / `arr[i] = v` | `O(1)` | `O(1)` | Direct pointer arithmetic |
| `arr.append(x)` | `O(1)`* | `O(N)` | Amortized; occasional resize + memcpy |
| `arr.pop()` | `O(1)` | `O(1)` | Decrements size (may shrink if < half) |
| `arr.pop(0)` / `arr.insert(0, x)` | `O(N)` | `O(N)` | Shifts all `N` elements left/right! **Use `deque` instead!** |
| `x in arr` | `O(N)` | `O(N)` | Linear scan |
| `arr.sort()` / `sorted(arr)` | `O(N log N)` | `O(N log N)` | **Timsort** (hybrid Merge + Insertion sort; `O(N)` on nearly sorted data, **stable**) |
| `arr[a:b]` | `O(b - a)` | `O(b - a)` | Copies `k = b - a` pointers |

---

## 2. `tuple` (Fixed-Size Immutable Array of Pointers)

- Stored in a single contiguous allocation (object header + pointers), slightly smaller than `list` and faster to construct.
- CPython caches small empty/reused tuples via a freelist.
- Hashable **if and only if** all its elements are hashable (`hash((1, [2]))` raises `TypeError`).

---

## 3. `dict` (Open-Addressing Hash Table — Insertion Ordered since Python 3.7!)

### Modern Compact Dict (Python 3.6+ / guaranteed 3.7+)
Old dicts stored sparse arrays of 24-byte entries `(hash, key*, value*)` wasting ~66% RAM.
Modern CPython splits `dict` into two arrays:
1. **`dk_indices`**: a sparse hash table holding indices (`1`, `2`, `4`, or `8` bytes wide depending on capacity) pointing into `dk_entries`.
2. **`dk_entries`**: a dense array of `(hash, key*, value*)` appended in **insertion order**.

**Why this matters:**
- **~20–25% less memory** than pre-3.6 dicts.
- **Insertion order is preserved** as a natural side effect of iterating `dk_entries`.
- **Collision resolution**: Open addressing with pseudo-random probing (`j = ((5 * j) + 1 + perturb) & mask; perturb >>= 5`), **not** separate chaining!
- Resizes when load factor exceeds **2/3 (~66.7%)**.

| Operation | Average | Worst Case | Notes |
| :--- | :--- | :--- | :--- |
| `d[k]`, `d[k] = v`, `k in d`, `del d[k]` | `O(1)` | `O(N)` | Amortized `O(1)` assuming good hash distribution |
| `d.popitem()` | `O(1)` | `O(1)` | LIFO (pops last inserted) |
| `d.keys()` / `d.values()` / `d.items()` | `O(1)` view | `O(1)` | Dynamic view objects; `keys()` & `items()` support set ops (`&`, `|`, `-`) |

---

## 4. `set` and `frozenset` (Hash Table without Values)

- Also open addressing (linear + pseudo-random probing for cache locality).
- `x in my_set` is `O(1)` average vs `O(N)` for `list` — the #1 easiest optimization in Python!
- Set operations:
  - Union `a | b`: `O(len(a) + len(b))`
  - Intersection `a & b`: `O(min(len(a), len(b)))`
  - Difference `a - b`: `O(len(a))`
  - Symmetric diff `a ^ b`: `O(len(a) + len(b))`
- `frozenset` is immutable and hashable — ideal for storing unordered pairs/subsets as `dict` keys or in another `set` (e.g., graph edges or visited states in BFS!).

---

## 5. `str` (Compact Unicode Representation — PEP 393)

- CPython stores each `str` using **1, 2, or 4 bytes per character** depending on the highest Unicode code point in the string (ASCII = 1 byte/char).
- `len(s)` is `O(1)` (stored in header).
- Indexing `s[i]` is `O(1)`.
- Substring search (`sub in s`, `s.find(sub)`) uses an optimized Boyer-Moore-Horspool / Two-Way hybrid (`O(N * M)` worst-case, sublinear average).

---

## 6. Hashability Contract (Senior Interview Favorite)

If you implement `__eq__` on a custom class:
1. Python automatically sets `__hash__ = None` (making instances unhashable) unless you also implement `__hash__`.
2. **Invariant**: `a == b` **MUST** imply `hash(a) == hash(b)`.
3. Never base `__hash__` on mutable attributes — mutating an attribute while the object is inside a `set` or `dict` makes it **unfindable** (orphaned at the wrong bucket!).
