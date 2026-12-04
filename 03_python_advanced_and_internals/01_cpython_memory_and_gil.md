# 01. CPython Memory Management, Garbage Collection & the GIL

At 5 YoE, interviewers expect you to explain *how* CPython manages memory, *why* the GIL exists, and *when* memory leaks happen even in a garbage-collected language.

---

## 1. CPython Object Layout (`PyObject`)

Every Python object is a C struct starting with:
- `ob_refcnt` (reference count)
- `ob_type` (pointer to its `PyTypeObject`)

Because everything is heap-allocated and boxed in `PyObject`, a simple Python `int` (`28 bytes`) is ~7x larger than a C `int32_t` (`4 bytes`).

---

## 2. Two-Tier Memory Reclamation

### Tier 1: Reference Counting (Primary, Immediate)
- Increments on assignment, passing into a container, stack frame reference.
- Decrements on `del`, variable going out of scope, reassignment.
- When `ob_refcnt == 0`, memory is freed **immediately** (deterministic!).
- **Limitation**: Cannot reclaim **reference cycles** (`a.ref = b; b.ref = a`) because refcounts stay ≥ 1!

### Tier 2: Generational Cyclic Garbage Collector (`gc` module)
- Tracks only **container objects** capable of holding references (`list`, `dict`, `tuple`, custom instances, functions, cells). Atomic types (`int`, `str`) are not tracked.
- Organizes tracked containers into **3 Generations (`0, 1, 2`)** based on the *weak generational hypothesis* (most objects die young).
- Periodically detects unreachable cycles (`gc.get_threshold()`, e.g., `(700, 10, 10)`) and breaks them.
- Surviving objects are promoted to the next generation.

### Common Memory Leaks in Python
1. **Unbounded caches** (`@lru_cache` on methods pinning `self`, or global dicts growing forever).
2. **Module-level / closure references** holding large frames or tracebacks (`sys.exc_info()`).
3. **C-extensions** forgetting `Py_DECREF`.
4. **Callbacks / Observer registries** holding strong references instead of `weakref.WeakSet` / `weakref.WeakValueDictionary`.

---

## 3. Memory Allocator (`pymalloc`)

- Small objects ($\le 512$ bytes) are managed by CPython's **`pymalloc`** arena/pool/block allocator (256 KB arenas → 4 KB pools → size-classed blocks) to avoid `malloc`/`free` syscall overhead and fragmentation.
- **Interview fact**: When you free lots of small Python objects, CPython may keep the pools/arenas reserved in the process rather than immediately returning RSS to the OS.

---

## 4. The Global Interpreter Lock (GIL)

### What Is It?
A mutex in CPython that allows **only one thread to execute Python bytecode at a time** per process.

### Why Does It Exist?
`ob_refcnt` updates happen everywhere without per-object locks. Making refcounting thread-safe with fine-grained locks historically tanked single-threaded performance and risked deadlocks in C extensions.

### Impact on Workloads
- **I/O-bound (`requests`, DB queries, sockets, disk)**: CPython **releases the GIL** during blocking OS I/O syscalls! So `threading` and `asyncio` achieve massive concurrency.
- **CPU-bound (number crunching, JSON parsing, loops)**: Threads contend for the GIL and run *sequentially* (often slower than 1 thread due to context-switching!). Use `multiprocessing` or C/Rust extensions (`numpy`, `polars`) that release the GIL.

### Note on Modern Python (3.13+)
PEP 703 introduced an experimental **free-threaded (`--disable-gil`)** build in Python 3.13 (using biased reference counting and stop-the-world GC pauses), though standard CPython 3.12 (and default builds) still uses the GIL. Knowing both shows up-to-date senior awareness!
