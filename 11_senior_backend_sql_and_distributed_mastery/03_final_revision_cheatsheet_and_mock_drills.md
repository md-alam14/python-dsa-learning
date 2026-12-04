# 03. Master Final Revision Cheat Sheet & Mock Interview Drills

Use this single-page cockpit during your final 7–14 days before interviews to keep **every module intact**.

---

## 1. Complete 12-Module Revision Map

| Module | Topic | 10-Min Pre-Interview Check |
| :--- | :--- | :--- |
| `00` | Python Basics & Big-O | `O(1) < O(log N) < O(N) < O(N log N) < O(N^2) < O(2^N)` |
| `01` | Python Memory & Mutability | `is` vs `==`, mutable default `None`, shallow vs deep copy, `dict`/`set` `O(1)` |
| `02` | OOP, Generators, Decorators | C3 MRO `super()`, `@dataclass(frozen=True, slots=True)`, `yield from`, `@wraps` |
| `03` | CPython Internals & Concurrency | Refcount + cyclic GC, GIL, `asyncio` vs `threading` vs `multiprocessing`, `weakref` |
| `04` | Python DSA Stdlib | `deque`, `Counter`, `heapq` (`-val`, tie-breaker, lazy delete), `bisect`, `0xFFFFFFFF` |
| `05` | DSA Pattern Identification | Constraints `N` -> complexity; 15 templates memorized |
| `06` | 92 Core LeetCode Problems | Arrays/2P, Sliding Window, Stack/LRU/LFU, BS/Intervals, Trees/Trie/Heap, Graph/DSU/Dijkstra, Backtracking/DP, Design |
| `07` | 5-YoE LLD & Playbook | Token Bucket, TTL+LRU Cache, Event Bus + 45-min script |
| `08` | FAANG HLD, Behavioral, CS, Hard DSA | HLD 4-step, STAR stories with metrics, OS/Net, Fenwick/SegTree/Kruskal/KMP/Quickselect + 12 Classics |
| `09` | Your Resume & Full Stack (20-Yr Q&A) | Sarvdevsthanam, MyFloppy, MilestoneOS, Cal.com, Chatbot + JS/TS/NestJS/React/RN/SQL/NoSQL/AWS/GCP/WebRTC/SpiceDB/STORJ |
| `10` | AI / ML / LLM Backend | Prefill vs Decode, Hybrid RAG + RRF + Reranker, `pgvector`/HNSW, Agents + Guardrails, SSE, RPM+TPM, Semantic Cache, Evals |
| `11` | SQL Queries & Distributed Backend | Window functions, Recursive CTE, `SKIP LOCKED`, Outbox, Saga, Circuit Breaker, Backoff+Jitter |

---

## 2. Three Timed Full Mock Interview Simulations (Do 1 Every Weekend!)

### Mock Loop A — Product-Based Senior Backend Engineer
1. **45 min Coding**: LC #146 LRU Cache (custom DLL) + LC #239 Sliding Window Max (talk complexity & dry run).
2. **45 min SQL + LLD**: Write Top-3 per department query + `FOR UPDATE SKIP LOCKED` job claim, then code a thread-safe `TokenBucketRateLimiter`.
3. **45 min System Design**: Design a Booking & Payment System (double-booking prevention, Razorpay idempotency + webhook reconciliation, Outbox pattern).

### Mock Loop B — Senior AI Backend Engineer
1. **45 min Coding**: LC #208/#211 Trie + Wildcard OR LC #295 Median from Data Stream + `reciprocal_rank_fusion` in Python.
2. **45 min AI HLD**: Design a Multi-Tenant Enterprise RAG + Agent Platform (chunking, hybrid search, SpiceDB ACL filtering, RPM+TPM gateway, SSE streaming, evals).
3. **45 min Behavioral + CV Deep Dive**: Grill MyFloppy (STORJ/SpiceDB/40% throughput) + Sarvdevsthanam (30% Postgres/15% Razorpay) + 2 STAR stories.

### Mock Loop C — FAANG SDE-2 / L4 Full Loop Check
1. **Coding 1**: LC #269 Alien Dictionary + follow-up on cycle handling.
2. **Coding 2**: LC #322 Coin Change + LC #124 Binary Tree Max Path Sum.
3. **HLD**: Design WhatsApp / Real-Time Chat (WebSockets, Cassandra/DynamoDB PK/SK, fanout, offline push).
4. **Behavioral**: 4 Amazon Leadership Principles (Dive Deep, Ownership, Disagree & Commit, Deliver Results).
