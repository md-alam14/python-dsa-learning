# 02. JavaScript, TypeScript, Node.js, NestJS & ExpressJS — 20-Yr Interviewer Q&A

---

## 1. JavaScript & Node.js Internals

### Q1. "Explain the Node.js Event Loop phases and why `process.nextTick` / `Promise.then` can starve I/O."
- **Phases** (via `libuv`):
  1. **Timers** (`setTimeout`, `setInterval`)
  2. **Pending Callbacks** (deferred OS errors)
  3. **Poll** (fetch & execute I/O callbacks; waits here if queue empty)
  4. **Check** (`setImmediate`)
  5. **Close Callbacks** (`socket.on('close')`)
- **Microtask Queue (`process.nextTick` -> `Promise.then`)**: Runs **between every phase** (and after every callback) until completely empty! Recursive `nextTick` or infinite promise chains starve the Poll phase so I/O never runs.

### Q2. "How does `libuv` handle file I/O vs network I/O differently?"
- **Network sockets**: Non-blocking OS multiplexing (`epoll` on Linux, `kqueue` on macOS) — zero thread pool needed!
- **File I/O (`fs`), DNS (`dns.lookup`), `crypto.pbkdf2`, `zlib`**: OS async file APIs vary/block, so `libuv` offloads them to a **default 4-thread worker pool** (`UV_THREADPOOL_SIZE`). Heavy `fs`/crypto calls can saturate those 4 threads!

### Q3. "Closure, `this` binding, and Event Delegation / Debounce vs Throttle in JS?"
- **Closure**: Inner function retains lexical environment reference to outer scope variables even after outer function returns.
- **`this`**: Determined by **how a function is called** (method call, `.call`/`.apply`/`.bind`, `new`, or lexical enclosing scope for arrow functions).
- **Debounce** waits until `X` ms of silence (search input); **Throttle** fires at most once every `X` ms (scroll/resize telemetry).

### Q4. "Why are Node.js Streams critical for file platforms like MyFloppy?"
- `fs.readFile` buffers an entire 2 GB file into V8 heap (crashing with OOM!). `stream.pipeline(readStream, transform, writeStream)` processes 64 KB chunks with **automatic backpressure** (pauses fast producer when slow consumer's buffer fills) in `O(1)` memory.

---

## 2. TypeScript

### Q5. "`interface` vs `type`, `unknown` vs `any`, and `never`?"
- `any` disables type checking completely (unsafe). `unknown` is the **type-safe top type** — you MUST narrow (`typeof`, `instanceof`, Zod schema) before using it!
- `never` represents impossible states (exhaustive `switch` checking: `const _exhaustive: never = x`) or functions that always throw.
- `interface` supports declaration merging & cleaner `extends` error messages; `type` supports unions (`A | B`), tuples, and mapped/conditional types.

### Q6. "Explain Utility Types (`Partial`, `Pick`, `Omit`, `Record`, `ReturnType`) and Discriminated Unions."
- Discriminated unions (`{ status: 'ok'; data: T } | { status: 'err'; error: string }`) let TS narrow fields safely via `switch (res.status)` — essential for NestJS/React API responses.
- `Pick<User, 'id' | 'email'>` / `Omit<CreateUserDto, 'password'>` keep DTOs DRY without duplicating types.

---

## 3. NestJS & ExpressJS

### Q7. "Walk me through the exact NestJS Request Lifecycle."
Order matters in interviews!
1. **Middleware** (Express/Fastify level — logging, CORS, body parsing)
2. **Guards** (`CanActivate` — Authentication & RBAC/SpiceDB Authorization!)
3. **Interceptors (Before)** (`NestInterceptor` — RxJS tap/timeout/caching/response timing)
4. **Pipes** (`PipeTransform` / `ValidationPipe` — DTO validation & transformation with `class-validator`)
5. **Controller Route Handler -> Service -> Repository**
6. **Interceptors (After)** (transform response envelope)
7. **Exception Filters** (`@Catch()` — unified `{ statusCode, message, errorCode }` JSON error format!)

### Q8. "How does NestJS Dependency Injection (DI) work? What are Circular Dependencies and Request-Scoped Providers?"
- NestJS scans `@Injectable()` constructor metadata (`reflect-metadata`) and resolves a singleton dependency graph per module container.
- **Circular Dependency** (`AuthService <-> UserService`): Fix cleanly by extracting a shared service or mediator event; avoid overusing `forwardRef()` which masks poor module boundaries.
- **Provider Scopes**: Default `SINGLETON` (fast, shared across requests). `REQUEST` scope creates a new instance *and bubbles up* to every controller/service injecting it per HTTP request — hurting throughput!

### Q9. "How do you gracefully shut down a NestJS/Express API in Kubernetes/Docker?"
- Listen for `SIGTERM`, call `app.enableShutdownHooks()` (NestJS `OnModuleDestroy`), stop accepting new HTTP connections, drain active DB queries/payment webhooks, then close Prisma/Redis connections cleanly so zero in-flight requests drop during rolling deploys.
