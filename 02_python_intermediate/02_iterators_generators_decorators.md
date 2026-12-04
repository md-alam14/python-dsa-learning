# 02. Iterators, Generators, Decorators & `functools`

---

## 1. Iterator Protocol (`__iter__` & `__next__`)

- **Iterable**: implements `__iter__()` returning an iterator (e.g., `list`, `str`, `dict`, `range`). Can be iterated multiple times.
- **Iterator**: implements BOTH `__iter__()` (returns `self`) and `__next__()` (returns next item or raises `StopIteration`). **Single-pass / exhausted once consumed!**

`for x in obj:` desugars to:
```python
it = iter(obj)
while True:
    try:
        x = next(it)
    except StopIteration:
        break
```

---

## 2. Generators (`yield`, `yield from`, Lazy Pipelines)

A function containing `yield` returns a **generator object** (an iterator whose execution frame is suspended on `yield` and resumed on `next()`).

### Why Seniors Love Generators
1. **`O(1)` memory streaming**: Process 50 GB log files or infinite streams without loading into RAM.
2. **Composable pipelines**: Chain generators lazily (`filter` → `map` → `take`).
3. **`yield from`**: Delegates cleanly to a sub-generator (crucial in recursive tree/DFS traversal generators and pre-async coroutines!).

```python
def inorder(root):
    if root:
        yield from inorder(root.left)
        yield root.val
        yield from inorder(root.right)
```
This gives you a lazy BST iterator (like LeetCode #173 BST Iterator / #653 Two Sum IV in BST) in 4 lines!

---

## 3. Decorators (Function & Class)

A decorator is syntactic sugar:
```python
@dec
def fn(x): ...
# is identical to:
fn = dec(fn)
```

### Production-Grade Decorator Checklist
1. **Always use `@functools.wraps(func)`** on the inner wrapper so `__name__`, `__doc__`, `__annotations__`, and `__wrapped__` are preserved!
2. **Parameterize decorators** using a 3-level factory (`def retry(max_attempts=3): def decorator(fn): def wrapper(*args, **kwargs): ...`).
3. **Preserve return value** of `func(*args, **kwargs)`.

```python
import functools
import time

def retry(times: int = 3, exceptions: tuple[type[Exception], ...] = (Exception,)):
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            last_err = None
            for attempt in range(1, times + 1):
                try:
                    return fn(*args, **kwargs)
                except exceptions as exc:
                    last_err = exc
            raise last_err
        return wrapper
    return decorator
```

---

## 4. Essential `functools` Tools

- **`@functools.cache`** (Python 3.9+): Unbounded memoization (`lru_cache(maxsize=None)`). The #1 tool for Top-Down DP in LeetCode!
- **`@functools.lru_cache(maxsize=128)`**: Bounded LRU memoization. Beware of calling it on instance methods (`self` gets pinned in the cache, leaking the instance until evicted!).
- **`functools.partial(fn, *args, **kwargs)`**: Pre-binds arguments.
- **`functools.singledispatch`**: Function overloading by first argument's type (clean alternative to long `isinstance` `if/elif` chains).
- **`functools.cmp_to_key(cmp)`**: Converts a 2-arg comparator (`-1, 0, +1`) into a `key` for `sorted()` / `list.sort()` (indispensable for LeetCode #179 Largest Number!).
