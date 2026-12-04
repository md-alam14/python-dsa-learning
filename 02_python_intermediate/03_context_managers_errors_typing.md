# 03. Context Managers, Exceptions & Modern Type Hints

---

## 1. Context Managers (`with` Statement)

Guarantees deterministic resource cleanup (files, locks, DB transactions, temporary state) even when exceptions occur.

### Class-Based Context Manager
- `__enter__(self)`: acquires resource, returns object bound to `as var`.
- `__exit__(self, exc_type, exc_val, exc_tb)`: cleans up. Returning `True` **suppresses** the exception; returning `False` or `None` propagates it.

### Generator-Based (`@contextlib.contextmanager`)
```python
from contextlib import contextmanager

@contextmanager
def managed_transaction(conn):
    conn.begin()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
```
**Always wrap `yield` in `try...finally` (or `try...except...raise`)**, because exceptions raised inside the `with` block are thrown directly into the generator at the `yield` line!

Other `contextlib` gems: `ExitStack` (dynamic number of context managers), `suppress(FileNotFoundError)`, `asynccontextmanager`.

---

## 2. Exception Best Practices

- Catch **specific** exceptions, never bare `except:`.
- Use `raise NewError("context") from orig_exc` to preserve the causal chain (`__cause__`).
- Use `try ... except ... else ... finally`: `else` runs **only** if `try` raised no exception (keeps `try` tight so you don't accidentally catch unrelated errors).
- Custom exception hierarchies inherit from a base `AppError(Exception)` carrying structured error metadata (`error_code`, `status_code`).

---

## 3. Modern Type Hints (Python 3.10–3.12+)

Static typing (`mypy`, `pyright`) is standard in senior Python codebases:

- **PEP 585 / 604 built-in generics & unions** (no need for `List`, `Dict`, `Optional`):
  ```python
  def find_user(user_id: int, cache: dict[int, str]) -> str | None:
      return cache.get(user_id)
  ```
- **`Protocol` (Structural Subtyping / Static Duck Typing)**:
  Unlike ABCs (nominal inheritance), any class implementing the required methods satisfies a `Protocol` without inheriting from it.
- **`TypeVar` & Python 3.12 Generic Syntax (`def first[T](items: list[T]) -> T`)**:
  Clean generic functions and classes.
- **`TypedDict`, `Literal`, `Final`, `Annotated`, `ParamSpec`**:
  `ParamSpec` lets you type-annotate decorators without erasing the wrapped function's signature!
