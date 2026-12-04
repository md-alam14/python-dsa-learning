# 03. Descriptors, Metaclasses, `__init_subclass__` & Performance

---

## 1. The Descriptor Protocol (How `@property`, Methods, & ORMs Work)

Any object defining `__get__`, `__set__`, or `__delete__` is a **descriptor**:
- **Data descriptor**: defines `__set__` or `__delete__` (takes priority over instance `__dict__`).
- **Non-data descriptor**: defines only `__get__` (instance `__dict__` takes priority; this is how regular functions become bound methods, AND how `@functools.cached_property` replaces itself in `__dict__` after first evaluation!).

### Attribute Lookup Precedence (`obj.attr`)
1. Data descriptors on `type(obj)` (and MRO)
2. `obj.__dict__["attr"]`
3. Non-data descriptors & class attributes on `type(obj)`
4. `__getattr__(self, "attr")` fallback

### `__set_name__(self, owner, name)` (Python 3.6+)
Automatically tells the descriptor what attribute name it was assigned to on the class — enabling ultra-clean declarative validators like Pydantic/Django fields!

---

## 2. `__init_subclass__` vs Metaclasses

- **Metaclass (`class Meta(type)`)**: Controls *class creation* itself (`__new__`, `__init__`, `__call__`). Powerful, but causes metaclass conflicts if two bases have different metaclasses.
- **`__init_subclass__(cls, **kwargs)`**: Built-in hook on `object` (Python 3.6+) invoked whenever a class subclasses your base class. Handles 90% of plugin registration / validation / auto-wrapping cases **without** metaclass complexity!

> Tim Peters' rule: *"Metaclasses are deeper magic than 99% of users should ever worry about."* Use `__init_subclass__` or class decorators first; reach for a metaclass only when you need custom namespace preparation (`__prepare__`) or custom `ClassName(...)` instantiation control (`__call__` on the metaclass) across a hierarchy.

---

## 3. Profiling & Optimization Checklist

1. **Measure first**: `cProfile` / `pstats` (deterministic CPU), `py-spy` (sampling in prod with near-zero overhead), `tracemalloc` (memory allocations by file/line).
2. **Algorithmic wins first**: `O(N^2) -> O(N)` using `set`/`dict` beats micro-optimizations 1000x.
3. **Move loops into C**: `sum()`, `any()`, `all()`, `"".join()`, comprehensions, `bisect`, `itertools`, `collections.Counter` run core loops in C instead of Python bytecode.
4. **Avoid repeated global/attribute lookups in hot loops**: bind `local_append = res.append` or pass globals as default args only in extreme inner loops.
5. **Use `__slots__`** for high-cardinality classes.
