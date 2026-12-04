# 02. Concurrency & Parallelism: `threading` vs `multiprocessing` vs `asyncio`

Choosing the wrong concurrency model is one of the fastest ways to fail a senior Python system/coding round.

---

## 1. Decision Matrix

| Model | Best For | Memory | Bottleneck / Overhead | Max Scale |
| :--- | :--- | :--- | :--- | :--- |
| **`asyncio`** | High-concurrency network I/O (10k+ sockets, microservices, WebSockets) | Single process, single thread, tiny coroutine frames | Blocking calls freeze the *entire* event loop! | 10,000+ concurrent tasks |
| **`threading`** | Blocking legacy I/O libraries (sync DB drivers, `requests`, file I/O) | Shared memory (needs `Lock`, `RLock`, `Queue`) | OS thread stack (~8 MB) + context switching + GIL | 10s–100s of threads |
| **`multiprocessing`** | CPU-bound work (ML inference, image processing, heavy parsing) | Separate processes (IPC via pipes/shared memory; pickling cost) | Process spawn time & RAM duplication | ~`os.cpu_count()` workers |

---

## 2. `asyncio` Internals (What Seniors Must Know)

- Powered by an **event loop** (`selectors.EpollSelector` on Linux / `kqueue` on macOS).
- `async def` defines a **coroutine function**; calling it returns a coroutine object (does NOT execute until `await`ed or scheduled via `asyncio.create_task()`).
- **Cooperative multitasking**: A task only yields control at `await` points. Calling `time.sleep(1)` or sync `requests.get()` inside an `async def` blocks the entire event loop!
  - Fix: offload blocking sync code with `await asyncio.to_thread(blocking_fn, *args)`.
- **Structured Concurrency (Python 3.11+)**: `async with asyncio.TaskGroup() as tg:` automatically cancels sibling tasks if one raises an exception and collects errors in an `ExceptionGroup`.
- **Bounding concurrency**: Never fire 10,000 `asyncio.gather()` calls at a downstream API without an `asyncio.Semaphore(50)`!

---

## 3. Thread Synchronization Primitives

- `threading.Lock`: Non-reentrant mutex (same thread acquiring twice deadlocks!).
- `threading.RLock`: Reentrant lock (same thread can acquire multiple times; must release equal times).
- `threading.Condition` / `Event` / `Semaphore`: Signaling and bounded access.
- `queue.Queue`: Thread-safe FIFO queue (preferred producer-consumer pattern over manual locking).
- `concurrent.futures.ThreadPoolExecutor` / `ProcessPoolExecutor`: Clean high-level pool API returning `Future` objects.

### Subtle Python Concurrency Myth
*"Single bytecode operations like `x += 1` are atomic in Python."*
**FALSE!** `x += 1` compiles to `LOAD_FAST`, `LOAD_CONST`, `BINARY_OP +`, `STORE_FAST` — a thread switch can happen between load and store, causing lost updates! Always protect shared mutable state with a `Lock`.
