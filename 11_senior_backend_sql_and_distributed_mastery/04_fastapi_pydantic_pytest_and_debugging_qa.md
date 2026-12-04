# 04. FastAPI, Pydantic v2, `pytest` TDD & Live Debugging Rounds

Since your CV highlights **NestJS + ExpressJS** alongside **Python**, product companies hiring for **Python / AI Backend** roles will specifically verify your fluency in Python's production backend stack (`FastAPI`, `Pydantic`, `pytest`) and **Live Code Review / Debugging**.

---

## 1. FastAPI vs. NestJS (Direct Comparison for Your Background)

| Concept | NestJS (Your CV) | FastAPI (Python Backend / AI) |
| :--- | :--- | :--- |
| Validation / DTOs | `class-validator` + `ValidationPipe` | **Pydantic v2** `BaseModel` (Rust-backed `pydantic-core`, automatic JSON Schema + OpenAPI) |
| Dependency Injection | `@Injectable()` container | **`Depends(...)`** per-route / sub-dependency DAG (supports `yield` cleanup for DB sessions!) |
| Request Lifecycle Guards/Interceptors | `Guards`, `Interceptors`, `ExceptionFilters` | **FastAPI Dependencies** (auth), **ASGI Middleware**, `@app.exception_handler(ApiError)` |
| Sync vs Async Trap | Single-threaded Node event loop (CPU blocks all users) | `async def` routes run on `asyncio` event loop; plain **`def` routes** run automatically in an **AnyIO threadpool**! |

### Critical FastAPI Traps Interviewers Test
1. **Blocking I/O inside `async def`**: Calling sync `requests.get()` or `time.sleep()` or sync `psycopg2` inside `async def` freezes the *entire* event loop! Use `httpx.AsyncClient`, `asyncpg`/`SQLAlchemy async`, or `def` (not `async def`) for sync libraries.
2. **DB Session Cleanup via `yield` Dependency**:
   ```python
   async def get_db():
       async with async_session_maker() as session:
           try:
               yield session
               await session.commit()
           except Exception:
               await session.rollback()
               raise
   ```
3. **`BackgroundTasks` vs. Queue Worker (Celery/ARQ/SQS)**: FastAPI's `BackgroundTasks` runs in-process after sending the HTTP response — if the pod restarts/crashes, the task is **lost forever**! Use `BackgroundTasks` only for best-effort fire-and-forget (telemetry); use a persistent queue (SQS/Kafka/Celery/Outbox) for emails, webhooks, and RAG ingestion.

---

## 2. `pytest` Testing & TDD Mastery

Stdlib `unittest` works everywhere with zero installs, while production Python codebases use **`pytest`**:
- **Fixtures (`@pytest.fixture` in `conftest.py`)**: Dependency injection for DB sessions, fake clocks, HTTP `TestClient` / `httpx.AsyncClient` (`scope="function" | "module" | "session"`). Yield fixtures handle teardown cleanly.
- **`@pytest.mark.parametrize`**: Run one test function against 10 edge cases (`empty`, `negative`, `boundary`, `duplicate`) cleanly without copy-pasting tests!
- **Mocking External APIs (`monkeypatch`, `unittest.mock.AsyncMock`)**: Always mock **at the boundary** (Razorpay HTTP client, OpenAI SDK, STORJ client), never mock the business logic you're trying to test!
- **`pytest -m smoke`** (or Playwright `@smoke`): Tag critical end-to-end paths to run on every PR in <2 minutes.

---

## 3. Live Debugging & Code Review Round Playbook (Stripe / Datadog / Razorpay Style)

When handed an unfamiliar 150-line repo with a failing test or production bug:
1. **Reproduce First (2 min)**: Run the failing test or trigger the endpoint immediately to observe the actual stack trace/output (never guess blindly!).
2. **Read Entry -> Service -> Data Flow (5 min)**: Trace one request end-to-end instead of reading random utility files.
3. **Check the "Usual Suspects"**:
   - Mutable defaults / shared global state across requests
   - Missing `await` (returning a coroutine object instead of its value!)
   - Off-by-one boundary (`<` vs `<=`), timezone-naive vs UTC-aware `datetime`, integer vs float (`paise` vs `rupees`)
   - Blocking call inside `async def`, N+1 queries, unclosed connections, silent `except Exception: pass` swallowing errors!
4. **Write a Regression Test -> Fix -> Verify Full Suite**: Always leave a test proving the bug stays dead.

---

## 4. Take-Home Project 10/10 Rubric
If a product company sends a 48-hour backend/AI take-home assignment:
- Clean `Controller -> Service -> Repository` layers + Pydantic DTOs + unified `{statusCode, message, errorCode}` errors.
- `Dockerfile` + `docker-compose.yml` (App + Postgres/Redis) working with ONE command.
- `Makefile` or clear `README.md` with architecture diagram, trade-offs, and `pytest` commands.
- High-signal unit tests (covering negative/edge cases) + OpenAPI docs matching real behavior.
