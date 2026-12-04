# 04. 30+ Senior (5-YoE) Python Interview Questions & Model Answers

Use this file to drill the exact conceptual and internals questions asked in Senior Python / Backend interviews.

---

### Memory, Types & Mutability
1. **Explain `is` vs `==` and why `a = 257; b = 257; a is b` can be `False` in the REPL but `True` inside a function.**
   - `==` invokes `__eq__` (value equality); `is` compares pointer identity (`id`). CPython interns ints `[-5, 256]`. Inside a single function/module compilation unit, CPython's bytecode compiler folds identical constants into the same `co_consts` slot, whereas separate REPL lines compile separate code objects.
2. **How does `copy.deepcopy` handle circular references?**
   - It passes a `memo` dictionary mapping `id(original) -> copy`. If an object's `id` is already in `memo`, it returns the already-created copy immediately.
3. **What happens in `t = ([1],); t[0] += [2]`?**
   - `list.__iadd__` mutates `[1]` in-place to `[1, 2]` and returns itself. Then `STORE_SUBSCR` attempts `t[0] = ...`, raising `TypeError`. So both an exception AND mutation occur.
4. **If you define `__eq__` on a class, what happens to `hash(obj)`?**
   - Python implicitly sets `__hash__ = None`, making instances unhashable, to preserve the invariant `a == b => hash(a) == hash(b)`.
5. **How does CPython prevent reference cycle leaks?**
   - Reference counting frees acyclic objects immediately. A separate 3-generation cyclic GC scans tracked container objects (`gc` module) for unreachable reference islands and breaks them.
6. **Why might a Python service's memory usage stay high even after deleting millions of objects?**
   - `pymalloc` retains freed 4 KB pools inside 256 KB arenas for reuse, and OS `malloc` may not return fragmented heap pages immediately. Also check global caches, `lru_cache` on methods, or circular references with `__del__` / unclosed frames.

---

### Data Structures & Language Mechanics
7. **How does `dict` work internally in Python 3.7+, and why is it insertion-ordered?**
   - Compact open-addressing hash table split into `dk_indices` (sparse array of integer indices) and `dk_entries` (dense array of `(hash, key, value)` appended in insertion order). Resize triggers at >2/3 load factor.
8. **Why is `list.pop(0)` slow while `deque.popleft()` is `O(1)`?**
   - `list` is a contiguous array of `PyObject*` pointers; removing index 0 shifts all `N-1` pointers (`O(N)`). `collections.deque` is a doubly-linked list of fixed-size C blocks (64 pointers per block), giving `O(1)` at both ends.
9. **What sorting algorithm does Python use and what are its guarantees?**
   - **Timsort** (`O(N log N)` worst case, `O(N)` on already/nearly sorted data, **stable**). It finds naturally ordered runs and merges them using a stack invariant + galloping mode.
10. **Explain LEGB and `nonlocal` vs `global`.**
    - Lookup order: Local -> Enclosing -> Global -> Built-in. `nonlocal` rebinds a variable in the nearest enclosing function scope; `global` rebinds in module scope.
11. **What is the late-binding closure bug and how do you fix it?**
    - Lambdas/functions inside a loop capture the variable *cell* (not its value at iteration time), so all see the final loop value. Fix with a default arg (`lambda i=i: ...`) or `functools.partial`.
12. **What is the difference between an Iterable, an Iterator, and a Generator?**
    - Iterable has `__iter__`; Iterator has `__iter__` (returns `self`) + `__next__`; Generator is a concise iterator built via `yield` (or genexpr) that suspends stack frame state automatically.

---

### OOP, Descriptors & Metaprogramming
13. **Explain MRO and why `super()` is not "call my parent class".**
    - `super()` calls the next class in `type(self).__mro__` (computed via C3 linearization), which may be a sibling class in a diamond inheritance hierarchy.
14. **How do `@property` and bound methods work under the hood?**
    - Both use the **descriptor protocol**. `property` is a data descriptor (`__get__`, `__set__`, `__delete__`); plain functions in a class body are non-data descriptors whose `__get__` binds `self` to produce a bound method object.
15. **What is `__slots__` and when shouldn't you use it?**
    - Replaces per-instance `__dict__` with fixed pointer offsets, cutting memory ~50%. Avoid when you need dynamic attributes, `weakref` (unless `"__weakref__"` is in `__slots__`), or complex multiple inheritance with multiple non-empty `__slots__` bases.
16. **When would you use `__init_subclass__` vs a Metaclass?**
    - Prefer `__init_subclass__` for plugin registration, validation, or wrapping subclass methods. Use a metaclass only if you need `__prepare__` (custom class namespace dict) or custom `cls(...)` instantiation (`Meta.__call__`) inherited across subclasses.
17. **Difference between `__new__` and `__init__`?**
    - `__new__(cls, ...)` is a static method that *allocates and returns* the new instance (essential when subclassing immutable types like `str`/`tuple`/`int` or implementing Singletons). `__init__(self, ...)` initializes the already-created instance and returns `None`.
18. **What does `@functools.wraps` actually do?**
    - Copies `__name__`, `__doc__`, `__module__`, `__qualname__`, `__annotations__`, and sets `__wrapped__` on the wrapper so `inspect.signature` and debugging work properly.

---

### Concurrency, Async & Production Systems
19. **Explain the GIL. Does it make Python code thread-safe?**
    - The GIL serializes bytecode execution per CPython process, NOT multi-step logical operations! Compound operations like `count += 1` or `if k not in d: d[k] = v` can interleave across threads and still have race conditions. Always use locks.
20. **When do threads actually run in parallel in Python?**
    - During blocking I/O syscalls (sockets, file reads, `time.sleep`) and inside C extensions (`numpy`, `hashlib`, `zlib`, `sqlite3`) that explicitly release the GIL via `Py_BEGIN_ALLOW_THREADS`.
21. **How does `asyncio` achieve concurrency on a single thread?**
    - An event loop multiplexes non-blocking I/O via OS selectors (`epoll`/`kqueue`) and schedules suspended coroutines whenever their awaited I/O becomes ready.
22. **What happens if you call `requests.get()` or `time.sleep()` inside an `async def` endpoint in FastAPI?**
    - It blocks the entire event loop thread, stalling all concurrent requests! Use `httpx.AsyncClient` / `asyncio.sleep()` or offload sync calls via `asyncio.to_thread()`.
23. **Why is `@lru_cache` dangerous on instance methods?**
    - The cache stores `(self, *args)` as keys, keeping a strong reference to `self` forever (until evicted), preventing garbage collection of the instance. Fix: `@cached_property`, cache on a static/module helper passing an ID, or `weakref`.
24. **How does `weakref` help prevent memory leaks?**
    - A `weakref.ref` does not increment `ob_refcnt`, allowing the referent to be GC'd when no strong references remain. Great for caches (`WeakValueDictionary`) and observer patterns (`WeakSet`).
25. **Why does Python lack Tail Call Optimization?**
    - Preserving stack frames keeps tracebacks accurate for debugging, and Python favors explicit iteration/generators over recursion.
26. **How do you profile a slow Python API in production safely?**
    - Sampling profilers like `py-spy` (reads process memory externally with near-zero overhead), OpenTelemetry spans, and `tracemalloc` snapshots in staging to pinpoint allocation growth.
27. **Why is `"".join(parts)` faster than `s += part` in a loop?**
    - Strings are immutable; `join()` does two passes (computes total byte length once, allocates exact buffer once, copies all parts). Repeated `+=` risks `O(N^2)` reallocation/copying if refcount > 1.
28. **How does `multiprocessing` pass data between processes and what is the trap?**
    - Default `Queue`/`Pool` serializes objects via `pickle`, which is slow for large payloads and fails on lambdas/unpicklable objects. For large shared arrays, use `multiprocessing.shared_memory`. Also beware `fork` vs `spawn` deadlocks when threads/locks exist pre-fork!
29. **Explain `Protocol` vs `ABC`.**
    - `ABC` requires explicit inheritance (nominal typing) and can enforce instantiation checks at runtime (`@abstractmethod`). `Protocol` enables static duck typing (structural subtyping) without coupling classes to a base class.
30. **What are `ParamSpec` and `TypeVar` used for?**
    - Writing type-safe generic containers/functions (`TypeVar` or Python 3.12 `[T]` syntax) and decorators that preserve the decorated function's parameter types (`ParamSpec`).
