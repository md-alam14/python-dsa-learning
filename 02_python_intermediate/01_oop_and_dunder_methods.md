# 01. OOP, Dunder Methods, MRO, `@dataclass` & `__slots__`

---

## 1. Python Data Model (Dunder / Magic Methods)

Dunder methods let your classes integrate seamlessly with Python syntax:

| Protocol | Methods | Enables |
| :--- | :--- | :--- |
| Construction | `__new__`, `__init__`, `__del__` | Object creation (singleton, immutable subclasses) vs initialization |
| Representation | `__repr__`, `__str__`, `__format__` | Debugging (`repr` should ideally be unambiguous) vs user display |
| Comparison | `__eq__`, `__lt__`, `__hash__` | Sorting, `==`, `set`/`dict` keys (`@functools.total_ordering` fills the rest from `__eq__` + `__lt__`) |
| Container | `__len__`, `__getitem__`, `__setitem__`, `__contains__`, `__iter__` | `len(x)`, `x[i]`, `k in x`, `for v in x` |
| Callable | `__call__` | Stateful function objects, decorators |
| Context Manager | `__enter__`, `__exit__` | `with` blocks |
| Attribute Access | `__getattr__`, `__getattribute__`, `__setattr__`, `__delattr__` | Lazy proxies, ORMs, validation (`__getattr__` only fires if normal lookup fails; `__getattribute__` ALWAYS fires) |

---

## 2. Multiple Inheritance & MRO (C3 Linearization)

Python resolves attribute/method lookup along `cls.__mro__` using **C3 Linearization**, guaranteeing:
1. Subclasses appear before base classes.
2. Base class declaration order (`class D(B, C)`) is preserved left-to-right.
3. Monotonicity (a parent's MRO order is never contradicted).

**Always use `super()`** rather than calling `Base.method(self)` directly: `super()` follows the **next class in `type(self).__mro__`**, enabling cooperative multiple inheritance (e.g. Mixins).

```python
class A:
    def run(self): return ["A"]
class B(A):
    def run(self): return ["B"] + super().run()
class C(A):
    def run(self): return ["C"] + super().run()
class D(B, C):
    def run(self): return ["D"] + super().run()

# D.__mro__ == [D, B, C, A, object]
# D().run() == ["D", "B", "C", "A"]
```

---

## 3. `@dataclass` (Python 3.7+) and `@dataclass(slots=True, frozen=True)`

Reduces boilerplate for data-holding classes while generating `__init__`, `__repr__`, `__eq__`, and optionally `__lt__` (`order=True`), `__hash__` (`frozen=True`), and `__slots__` (`slots=True`, Python 3.10+).

```python
from dataclasses import dataclass, field

@dataclass(frozen=True, slots=True, order=True)
class Task:
    priority: int
    name: str
    tags: tuple[str, ...] = field(default_factory=tuple, compare=False)
```
- **Trap**: Never put a mutable default directly (`tags: list = []`); `dataclass` raises `ValueError`. Always use `field(default_factory=list)`.
- **`frozen=True`**: Prevents attribute mutation and automatically generates `__hash__` if all fields are hashable — great for graph state nodes or cache keys!

---

## 4. `__slots__` (Memory Optimization at Scale)

By default, every Python instance stores attributes in a per-instance `__dict__` (a hash table taking ~104–232 bytes overhead per object!).
Declaring `__slots__ = ("x", "y")` replaces `__dict__` with a fixed C-level array of pointers:
- **Saves 40–60% RAM** when creating millions of objects (e.g., Trie nodes, Linked List nodes, AST nodes, ORM rows).
- Faster attribute access.
- Prevents accidental dynamic attribute creation (`obj.typo = 1` raises `AttributeError`).
- **Caveat**: Subclasses must also define `__slots__` (even empty `()`) or they get a `__dict__` anyway.

---

## 5. `@classmethod`, `@staticmethod`, and `@property`

- **Instance method (`self`)**: operates on instance state.
- **`@classmethod` (`cls`)**: operates on class; ideal for **alternative constructors** (`User.from_json(raw)`) that respect subclassing!
- **`@staticmethod`**: utility namespaced under the class; receives neither `self` nor `cls`.
- **`@property`**: turns a method into a managed attribute (validation, lazy computation, read-only exposure) without breaking callers when migrating from a plain attribute.
