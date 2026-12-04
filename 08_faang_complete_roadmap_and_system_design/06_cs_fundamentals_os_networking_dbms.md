# 06. CS Fundamentals for FAANG & B.Tech Interviews (OS, Networks, Security)

FAANG interviewers frequently weave OS, Networking, and Web Security questions into coding and system design rounds.

---

## 1. Operating Systems (OS)

### Process vs Thread vs Coroutine
- **Process**: Isolated virtual memory address space, own file descriptors, heavy context switch (TLB flush). Crashes don't corrupt sibling processes.
- **Thread**: Shares heap/code/open files with sibling threads inside the same process; has its own stack + CPU registers. Fast context switch, requires locks/mutexes.
- **Coroutine (`asyncio`)**: User-space cooperative task scheduled on a single OS thread — tiny memory (~KB vs ~8 MB thread stack), zero kernel context-switch cost.

### Deadlock: 4 Coffman Conditions (Must ALL hold simultaneously)
1. **Mutual Exclusion** (resource cannot be shared)
2. **Hold and Wait** (holds lock A while waiting for lock B)
3. **No Preemption** (locks can't be forcibly taken away)
4. **Circular Wait** (Thread 1 waits for Thread 2, Thread 2 waits for Thread 1)
- **Easiest Production Fix**: Break **Circular Wait** via **global lock ordering** (always acquire `lock(min(id1, id2))` before `lock(max(id1, id2))`)!

### Virtual Memory, Paging & Page Faults
- Every process sees contiguous virtual addresses mapped by the **MMU + Page Table** (cached in **TLB**) to physical RAM frames (typically 4 KB pages).
- **Page Fault**: Accessing a valid virtual page not yet in physical RAM triggers OS disk swap/load (major fault = slow; minor fault = already in RAM cache).

---

## 2. Computer Networks

### What Happens When You Type `https://api.example.com` in a Browser?
1. **DNS Resolution**: Browser cache -> OS cache -> Recursive Resolver -> Root -> TLD (`.com`) -> Authoritative DNS -> IP address.
2. **TCP 3-Way Handshake**: `SYN` -> `SYN-ACK` -> `ACK` (1 RTT).
3. **TLS 1.3 Handshake**: ClientHello (supported ciphers + key share) -> ServerHello (certificate + key share) -> session keys derived in **1 RTT** (down from 2 RTT in TLS 1.2!).
4. **HTTP Request / Response** -> **Load Balancer (L4/L7)** -> Backend API -> JSON response.

### TCP vs UDP
- **TCP**: Reliable, ordered byte stream, congestion control (slow start), retransmission -> HTTP, PostgreSQL, Redis, WebSockets.
- **UDP**: Connectionless, no ordering/retransmission guarantees, minimal header -> **WebRTC live media (Ant Media)**, DNS, gaming, HTTP/3 (QUIC).

### HTTP/1.1 vs HTTP/2 vs HTTP/3
- **HTTP/1.1**: Text-based, 1 request per TCP connection at a time (Head-of-Line blocking -> browsers open ~6 parallel connections).
- **HTTP/2**: Binary framing, **multiplexing** many streams over 1 TCP connection, header compression (HPACK). Still suffers TCP packet-loss HoL blocking!
- **HTTP/3 (QUIC)**: Runs over **UDP** with built-in TLS 1.3 and independent streams — losing 1 packet only stalls that single stream!

---

## 3. Web & API Security Essentials
- **Password Hashing**: Never SHA-256! Use slow, salted, memory-hard **Argon2id** or **bcrypt**.
- **SQL Injection**: Always use parameterized queries / ORM bindings (`$1`, `?`), never string concatenation.
- **XSS (Cross-Site Scripting)**: Escape output, sanitize HTML, set **CSP** and `HttpOnly` cookies so JS cannot steal session tokens.
- **CSRF**: `SameSite=Lax/Strict` cookies + CSRF token (or Authorization `Bearer` header, which browsers don't attach automatically across origins).
