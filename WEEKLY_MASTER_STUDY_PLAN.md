# 12-Week Master Weekly Study & Revision Document

**Target Roles:** 5-YoE Senior Backend Engineer (Product-Based / FAANG) & AI / ML / LLM Backend Engineer
**Time Commitment:** ~2.5 hours/day Mon–Fri + 3 hours Sat (Mock/Review) + 1.5 hours Sun (Spaced Repetition)
**Golden Rule:** Never move forward just by reading. Every `.py` file must be **re-written from scratch on a blank file** during Saturday/Sunday revision, and every Q&A question must be **answered aloud in 90 seconds**.

---

## Daily 2.5-Hour Block Template (Mon–Fri)

| Time Block | Duration | Focus |
| :--- | :--- | :--- |
| **Block 1** | 60 min | **Python & DSA Practice**: Understand pattern -> solve without peeking -> trace every line (`# _purpose:`) -> run `unittest` |
| **Block 2** | 60 min | **Backend / AI-LLM / SQL / System Design**: Deep technical reading + write SQL queries / design diagrams from scratch |
| **Block 3** | 30 min | **Active Recall (20-Yr Interviewer Q&A + STAR)**: Close notes, read question from `09/` or `10/`, speak answer aloud |

---

## Week 1 — Zero-to-Hero Python Foundations & Memory Model
- **Modules:** `00_start_here_zero_to_hero` + `01_python_fundamentals` + `09/01` (Resume Pitch)
- **Mon:** Setup `venv`, basic syntax, Big-O from zero -> [01_python_absolute_basics.md](./00_start_here_zero_to_hero/01_python_absolute_basics.md) & [test_00_absolute_basics.py](./00_start_here_zero_to_hero/test_00_absolute_basics.py).
- **Tue:** Python object model, `is` vs `==`, interning, mutability, shallow vs deep copy -> [01_basics_types_and_memory.md](./01_python_fundamentals/01_basics_types_and_memory.md).
- **Wed:** Truthiness, comprehensions, `*args/**kwargs`, LEGB closures, recursion limits -> [02_control_flow_and_functions.md](./01_python_fundamentals/02_control_flow_and_functions.md).
- **Thu:** CPython `list`, `tuple`, compact `dict` (`dk_indices`/`dk_entries`), `set`, `__hash__`/`__eq__` contract -> [03_built_in_data_structures.md](./01_python_fundamentals/03_built_in_data_structures.md) & run [test_01_fundamentals.py](./01_python_fundamentals/test_01_fundamentals.py).
- **Fri:** Recruiter pitch + Sarvdevsthanam project deep-dive -> [07_end_to_end_interview_process_hr_hm_negotiation.md](./09_my_resume_skills_and_interview_prep/07_end_to_end_interview_process_hr_hm_negotiation.md) & [01_resume_project_deep_dives_qa.md](./09_my_resume_skills_and_interview_prep/01_resume_project_deep_dives_qa.md).
- **Sat (Practice & Drill):** Re-implement `HashablePoint`, `trunc_div`, and `append_safe` blind. Rehearse your 90-second intro 5 times.
- **Sun (Revision):** Re-read every `# _purpose:` line in `test_00` and `test_01` and verify all assertions pass.
- **Week 1 Gate:** You can explain why `[[0]*n]*m`, `t[0] += [2]`, and mutable default args fail, and state `list` vs `deque` vs `dict` Big-O cleanly.

---

## Week 2 — Intermediate & Advanced Python Internals + DSA Stdlib
- **Modules:** `02_python_intermediate` + `03_python_advanced_and_internals` + `04_python_patterns_for_dsa`
- **Mon:** Dunders, C3 MRO & `super()`, `@dataclass(frozen=True, slots=True)`, `__slots__` -> [01_oop_and_dunder_methods.md](./02_python_intermediate/01_oop_and_dunder_methods.md).
- **Tue:** Iterators, `yield from` generators, parameterized `@wraps` decorators, context managers, `Protocol` -> [02_iterators_generators_decorators.md](./02_python_intermediate/02_iterators_generators_decorators.md), [03_context_managers_errors_typing.md](./02_python_intermediate/03_context_managers_errors_typing.md), [test_02_intermediate.py](./02_python_intermediate/test_02_intermediate.py).
- **Wed:** CPython `PyObject`, refcounting vs cyclic GC, `pymalloc`, GIL, `asyncio` vs `threading` vs `multiprocessing` -> [01_cpython_memory_and_gil.md](./03_python_advanced_and_internals/01_cpython_memory_and_gil.md) & [02_concurrency_async_parallelism.md](./03_python_advanced_and_internals/02_concurrency_async_parallelism.md).
- **Thu:** Descriptors (`__set_name__`), `__init_subclass__` vs metaclasses + drill all 30 Q&A -> [03_metaclasses_descriptors_perf.md](./03_python_advanced_and_internals/03_metaclasses_descriptors_perf.md), [04_senior_python_interview_qa.md](./03_python_advanced_and_internals/04_senior_python_interview_qa.md), [test_03_advanced.py](./03_python_advanced_and_internals/test_03_advanced.py).
- **Fri:** Python DSA Stdlib (`deque`, `Counter`, `OrderedDict`, `heapq` lazy delete, `bisect`, `0xFFFFFFFF` bitmask) -> [01_stdlib_dsa_arsenal.md](./04_python_patterns_for_dsa/01_stdlib_dsa_arsenal.md), [02_pythonic_dsa_idioms_and_pitfalls.md](./04_python_patterns_for_dsa/02_pythonic_dsa_idioms_and_pitfalls.md), [test_04_python_dsa_patterns.py](./04_python_patterns_for_dsa/test_04_python_dsa_patterns.py).
- **Sat:** Drill all 30 Q&A in `03/04` verbally; write a custom descriptor + `asyncio.Semaphore` script from scratch.
- **Sun:** Review Week 1 + Week 2 tests; memorize the 15 DSA templates in [03_15_core_patterns_templates.md](./05_dsa_pattern_identification/03_15_core_patterns_templates.md).
- **Week 2 Gate:** You can explain the GIL, why `@lru_cache` leaks on methods, and implement a lazy-deletion heap without looking.

---

## Week 3 — Pattern Recognition, Arrays/Hashing, Two Pointers & Sliding Window
- **Modules:** `05_dsa_pattern_identification` + `08/02` (Beginner Mental Models) + `06/01` + `06/02` + `09/02` (JS/TS/NestJS)
- **Mon:** Master constraint-to-complexity tree & beginner intuition -> [01_pattern_recognition_cheat_sheet.md](./05_dsa_pattern_identification/01_pattern_recognition_cheat_sheet.md), [02_complexity_and_constraints_guide.md](./05_dsa_pattern_identification/02_complexity_and_constraints_guide.md), [02_beginner_dsa_step_by_step_intuition.md](./08_faang_complete_roadmap_and_system_design/02_beginner_dsa_step_by_step_intuition.md).
- **Tue (LC #1, #49, #128, #238, #347):** Hashing, tuple frequency keys, Bucket Sort -> [01/guide.md](./06_leetcode_5yoe_interview_sheet/01_arrays_hashing_two_pointers/guide.md) & [01/solutions.py](./06_leetcode_5yoe_interview_sheet/01_arrays_hashing_two_pointers/solutions.py).
- **Wed (LC #560, #15, #11, #42, #75):** Prefix Sum + Hash Map, 3Sum, Rain Water, Dutch Flag -> [01/solutions.py](./06_leetcode_5yoe_interview_sheet/01_arrays_hashing_two_pointers/solutions.py).
- **Thu (LC #121, #3, #424, #567, #76, #239):** Fixed/Variable Sliding Window & Monotonic Deque -> [02/guide.md](./06_leetcode_5yoe_interview_sheet/02_sliding_window/guide.md) & [02/solutions.py](./06_leetcode_5yoe_interview_sheet/02_sliding_window/solutions.py).
- **Fri (Resume JS/TS/NestJS):** Node `libuv` event loop, Streams backpressure, NestJS lifecycle & DI -> [02_js_ts_nodejs_nestjs_expressjs_qa.md](./09_my_resume_skills_and_interview_prep/02_js_ts_nodejs_nestjs_expressjs_qa.md).
- **Sat:** Re-solve `#42`, `#76`, `#239`, `#560` blind in 45 min under timer.
- **Sun:** Revise Week 2 Python internals + Week 3 patterns.
- **Week 3 Gate:** Given any array/string problem, you decide within 2 minutes between **Two Pointers**, **Sliding Window**, or **Prefix Sum + Dict**.

---

## Week 4 — Stack, Monotonic Stack, Linked List, LRU/LFU & React/Next/RN/Testing
- **Modules:** `06/03` + `09/03` (Frontend/Mobile/Testing) + `11/04` (FastAPI/`pytest`/Debugging)
- **Mon (LC #20, #155, #150, #739, #84):** Stack, `int(a/b)` truncation, Decreasing/Increasing Monotonic Stack -> [03/guide.md](./06_leetcode_5yoe_interview_sheet/03_stack_monotonic_and_linked_list/guide.md) & [03/solutions.py](./06_leetcode_5yoe_interview_sheet/03_stack_monotonic_and_linked_list/solutions.py).
- **Tue (LC #206, #21, #141, #143, #19, #23, #25):** Linked list reversals, Floyd cycle, Merge K Lists, k-Group -> [03/solutions.py](./06_leetcode_5yoe_interview_sheet/03_stack_monotonic_and_linked_list/solutions.py).
- **Wed (LC #146, #460):** Build `LRUCache` (custom DLL) and `LFUCache` (`OrderedDict` freq buckets) from scratch!
- **Thu (Resume Frontend/Mobile/Testing):** React Fiber, Next.js RSC/ISR, RN JSI/Hermes, Jest & Playwright `@smoke` -> [03_react_nextjs_react_native_testing_qa.md](./09_my_resume_skills_and_interview_prep/03_react_nextjs_react_native_testing_qa.md).
- **Fri (FastAPI & Debugging):** FastAPI `Depends`, blocking async traps, `pytest` fixtures/`AsyncMock`, Live Debugging playbook -> [04_fastapi_pydantic_pytest_and_debugging_qa.md](./11_senior_backend_sql_and_distributed_mastery/04_fastapi_pydantic_pytest_and_debugging_qa.md).
- **Sat:** Implement `LRUCache` (no `OrderedDict`!) + `#84` Histogram + `#25` Reverse k-Group in 45 minutes.
- **Sun:** Re-solve 4 missed Week 3 problems from memory.
- **Week 4 Gate:** You can code `LRUCache` cleanly in <12 minutes and explain why FastAPI `def` vs `async def` behave differently.

---

## Week 5 — Binary Search, Intervals & Complete SQL/NoSQL Queries Mastery
- **Modules:** `06/04` + `09/04` (Databases Q&A) + `11/01` (SQL/NoSQL Queries Workbook)
- **Mon (LC #704, #153, #33, #875, #4, #981):** Rotated BS, BS on Answer (`Koko`), `Median of Two Sorted Arrays`, `TimeMap` -> [04/guide.md](./06_leetcode_5yoe_interview_sheet/04_binary_search_and_intervals/guide.md) & [04/solutions.py](./06_leetcode_5yoe_interview_sheet/04_binary_search_and_intervals/solutions.py).
- **Tue (LC #56, #57, #253, #435):** Merge/Insert Intervals, Meeting Rooms II heap, Non-overlapping end-time greedy -> [04/solutions.py](./06_leetcode_5yoe_interview_sheet/04_binary_search_and_intervals/solutions.py).
- **Wed (SQL Queries Workbook — Part 1):** `DENSE_RANK`, `LAG`/`LEAD`, `NOT EXISTS`, Recursive CTE folder tree -> [01_sql_postgres_mongodb_dynamodb_queries_workbook.md](./11_senior_backend_sql_and_distributed_mastery/01_sql_postgres_mongodb_dynamodb_queries_workbook.md).
- **Thu (SQL/NoSQL Queries — Part 2):** `FOR UPDATE SKIP LOCKED`, Keyset Cursor Pagination, `JSONB` GIN, `EXPLAIN ANALYZE`, Mongo `$unwind/$group`, DynamoDB `PK`/`SK` -> [01_sql_postgres_mongodb_dynamodb_queries_workbook.md](./11_senior_backend_sql_and_distributed_mastery/01_sql_postgres_mongodb_dynamodb_queries_workbook.md).
- **Fri (DB Internals Q&A):** B-Tree leftmost prefix, MVCC, Isolation Levels, Double-booking locks, Prisma N+1 & PgBouncer, DynamoDB LSI/GSI -> [04_databases_sql_nosql_prisma_qa.md](./09_my_resume_skills_and_interview_prep/04_databases_sql_nosql_prisma_qa.md).
- **Sat:** Write 6 SQL queries from blank page + solve `#33`, `#875`, `#253` timed.
- **Sun:** Revision of Weeks 1–4 tricky problems (`#42`, `#76`, `#146`).
- **Week 5 Gate:** You write Top-N per department, Recursive CTE, and `SKIP LOCKED` SQL queries cleanly without syntax errors.

---

## Week 6 — Trees, Tries, Heaps & Cloud / WebRTC / SpiceDB / STORJ
- **Modules:** `06/05` + `09/05` + `09/06`
- **Mon (LC #104, #226, #102, #98, #230, #236):** Tree BFS, BST bounds, iterative inorder `k`-th, LCA -> [05/guide.md](./06_leetcode_5yoe_interview_sheet/05_trees_tries_and_heaps/guide.md) & [05/solutions.py](./06_leetcode_5yoe_interview_sheet/05_trees_tries_and_heaps/solutions.py).
- **Tue (LC #124, #105, #297):** Max Path Sum, Build Tree (iterator, no slicing!), Serialize/Deserialize -> [05/solutions.py](./06_leetcode_5yoe_interview_sheet/05_trees_tries_and_heaps/solutions.py).
- **Wed (LC #208, #211, #212, #703, #295, #621, #355):** Trie + pruning in `Word Search II`, Two Heaps `MedianFinder`, `Twitter` K-way merge -> [05/solutions.py](./06_leetcode_5yoe_interview_sheet/05_trees_tries_and_heaps/solutions.py).
- **Thu (CV Infra & APIs 1):** AWS VPC/S3 Pre-signed URLs, Docker multi-stage, Expand-Contract Prisma CI/CD, WebRTC ICE/STUN/TURN, SpiceDB ZedTokens, WhatsApp/SwiftChat webhooks -> [05_cloud_devops_apis_webrtc_spicedb_genai_qa.md](./09_my_resume_skills_and_interview_prep/05_cloud_devops_apis_webrtc_spicedb_genai_qa.md).
- **Fri (CV Infra & APIs 2):** GCP Cloud Run vs GKE, Git `rebase` vs `merge` & `bisect`, REST cursor pagination, JWT Refresh Rotation, CORS, Postman -> [06_rest_apis_auth_gcp_git_postman_qa.md](./09_my_resume_skills_and_interview_prep/06_rest_apis_auth_gcp_git_postman_qa.md).
- **Sat:** Re-solve `#124`, `#297`, `#212`, `#295` timed; explain MyFloppy & Sarvdevsthanam end-to-end aloud.
- **Sun:** Review SQL queries from Week 5 + Intervals from Week 5.
- **Week 6 Gate:** You can code `Codec` (Serialize Tree) and `MedianFinder` bug-free, and defend every architectural choice in MyFloppy & Sarvdevsthanam.

---

## Week 7 — Graphs, Topological Sort, Union-Find & Shortest Paths
- **Modules:** `06/06` + `08/06` (CS Fundamentals)
- **Mon (LC #200, #133, #994, #417):** Grid BFS, Clone Graph cycle memo, Multi-source BFS (`Rotting Oranges`), Reverse uphill BFS (`Pacific Atlantic`) -> [06/guide.md](./06_leetcode_5yoe_interview_sheet/06_graphs_union_find_shortest_path/guide.md) & [06/solutions.py](./06_leetcode_5yoe_interview_sheet/06_graphs_union_find_shortest_path/solutions.py).
- **Tue (LC #207, #210, #269, #684):** Kahn's Topological Sort, Alien Dictionary prefix trap, Union-Find (`Redundant Connection`) -> [06/solutions.py](./06_leetcode_5yoe_interview_sheet/06_graphs_union_find_shortest_path/solutions.py).
- **Wed (LC #743, #787, #127):** Dijkstra stale-entry skip, Bellman-Ford `nxt` copy for `k` stops, Word Ladder wildcard buckets -> [06/solutions.py](./06_leetcode_5yoe_interview_sheet/06_graphs_union_find_shortest_path/solutions.py).
- **Thu (CS Fundamentals):** OS (Process/Thread/Coroutine, Deadlocks, Virtual Memory) & Networks (DNS -> TCP -> TLS 1.3 -> HTTP/3, Security) -> [06_cs_fundamentals_os_networking_dbms.md](./08_faang_complete_roadmap_and_system_design/06_cs_fundamentals_os_networking_dbms.md).
- **Fri:** Re-solve `#269` Alien Dictionary + `#787` Cheapest Flights + `#127` Word Ladder without notes.
- **Sat:** Mock Coding Round: `#210` Course Schedule II + `#743` Network Delay Time + OS/Network rapid-fire.
- **Sun:** Revise Week 5–6 weak spots (`#4`, `#212`, `#297`).
- **Week 7 Gate:** You never forget why BFS marks `visited` on **enqueue**, why Dijkstra skips `d > dist[u]`, and why Bellman-Ford copies `prices[:]`.

---

## Week 8 — Backtracking, Dynamic Programming & Backend Reliability Code
- **Modules:** `06/07` + `11/02` + `11/test_11_backend_patterns.py`
- **Mon (LC #78, #39, #46, #79, #51):** Choose-Explore-Unchoose template, pruning, N-Queens diagonal sets -> [07/guide.md](./06_leetcode_5yoe_interview_sheet/07_backtracking_and_dp/guide.md) & [07/solutions.py](./06_leetcode_5yoe_interview_sheet/07_backtracking_and_dp/solutions.py).
- **Tue (LC #70, #198, #213, #322, #139, #300):** 1D DP, Unbounded Knapsack, Word Break `max_len`, Patience Sorting LIS -> [07/solutions.py](./06_leetcode_5yoe_interview_sheet/07_backtracking_and_dp/solutions.py).
- **Wed (LC #1143, #72, #416, #312):** Rolling-row LCS & Edit Distance, Bitset Partition Sum, Interval DP `Burst Balloons` -> [07/solutions.py](./06_leetcode_5yoe_interview_sheet/07_backtracking_and_dp/solutions.py).
- **Thu (Backend Reliability):** 3-layer architecture, Cache Avalanche/Stampede/Penetration, Transactional Outbox, Saga, Circuit Breaker, Backoff+Jitter -> [02_python_backend_architecture_fastapi_redis_queues.md](./11_senior_backend_sql_and_distributed_mastery/02_python_backend_architecture_fastapi_redis_queues.md).
- **Fri (Hands-on Backend Code):** Study & re-implement `CircuitBreaker`, `retry_with_full_jitter`, and `BookingController/Service/Repo` -> [test_11_backend_patterns.py](./11_senior_backend_sql_and_distributed_mastery/test_11_backend_patterns.py).
- **Sat:** Solve `#322` Coin Change + `#72` Edit Distance + `#51` N-Queens timed.
- **Sun:** Spaced repetition on Graph & DP transitions (write recurrence on paper before coding!).
- **Week 8 Gate:** You can derive 1D/2D DP recurrences using the 4-question method and explain Outbox vs Dual-Write bug clearly.

---

## Week 9 — Greedy, Bitwise, Design, FAANG Hard Patterns & 12 Classics
- **Modules:** `06/08` + `08/05` + `08/07`
- **Mon (LC #53, #55, #45, #134, #136, #191, #338, #371, #380, #588):** Kadane, Jump Game, RandomizedSet swap-with-last, In-Memory FS -> [08/guide.md](./06_leetcode_5yoe_interview_sheet/08_greedy_bit_math_and_design/guide.md) & [08/solutions.py](./06_leetcode_5yoe_interview_sheet/08_greedy_bit_math_and_design/solutions.py).
- **Tue (FAANG Hard Patterns Part 1):** Fenwick Tree (`i & -i`), Segment Tree Max, Kruskal MST -> [05_faang_hard_patterns_and_solutions.py](./08_faang_complete_roadmap_and_system_design/05_faang_hard_patterns_and_solutions.py).
- **Wed (FAANG Hard Patterns Part 2):** KMP `lps` table, 3-way Quickselect, Unique Paths, Longest Increasing Path Matrix -> [05_faang_hard_patterns_and_solutions.py](./08_faang_complete_roadmap_and_system_design/05_faang_hard_patterns_and_solutions.py).
- **Thu (12 Classics Part 1 — LC #48, #54, #73, #50, #5, #647, #10):** Matrix rotations/spirals, `my_pow`, Palindromes, Regex DP -> [07_faang_missing_classics_and_math.py](./08_faang_complete_roadmap_and_system_design/07_faang_missing_classics_and_math.py).
- **Fri (12 Classics Part 2 — LC #543, #162, #34, #721, #778):** Diameter, Peak, Search Range, Accounts Merge, Swim in Rising Water -> [07_faang_missing_classics_and_math.py](./08_faang_complete_roadmap_and_system_design/07_faang_missing_classics_and_math.py).
- **Sat:** Re-implement `#380`, `KMP`, and `#721` Accounts Merge blind.
- **Sun:** Full LeetCode audit — pick your 6 slowest problems from Weeks 3–9 and re-solve them.
- **Week 9 Gate:** All 111 LeetCode problems completed and tested!

---

## Week 10 — AI / ML / LLM Backend Engineering Mastery
- **Module:** `10_ai_ml_llm_backend_engineering`
- **Mon:** Tokens, BPE, Prefill (TTFT) vs Decode (TPOT/KV cache), Temperature/Top-P, Embeddings math, RAG vs Fine-Tuning -> [01_llm_fundamentals_and_transformer_internals.md](./10_ai_ml_llm_backend_engineering/01_llm_fundamentals_and_transformer_internals.md).
- **Tue:** Chunking, Hybrid Search (BM25 + Dense + RRF), Cross-Encoder Reranking, `pgvector` HNSW vs IVFFlat, Multi-tenant ACL pre-filtering -> [02_production_rag_and_vector_databases.md](./10_ai_ml_llm_backend_engineering/02_production_rag_and_vector_databases.md).
- **Wed:** Tool Calling, Constrained JSON, ReAct vs Workflows, MCP, Agent Memory, Indirect Prompt Injection & PII Guardrails -> [03_ai_agents_tool_calling_mcp_and_guardrails.md](./10_ai_ml_llm_backend_engineering/03_ai_agents_tool_calling_mcp_and_guardrails.md).
- **Thu:** SSE Streaming, Dual RPM+TPM Limiter, Semantic Cache, Model Routing, vLLM PagedAttention, RAG Triad Evals -> [04_ai_backend_serving_streaming_cost_evals.md](./10_ai_ml_llm_backend_engineering/04_ai_backend_serving_streaming_cost_evals.md).
- **Fri:** Hands-on AI Backend Python implementation & 15 Q&A + 2 AI HLD designs -> [05_ai_backend_20yr_interviewer_qa.md](./10_ai_ml_llm_backend_engineering/05_ai_backend_20yr_interviewer_qa.md) & [test_10_ai_backend_patterns.py](./10_ai_ml_llm_backend_engineering/test_10_ai_backend_patterns.py).
- **Sat:** Write `top_k_vector_search`, `reciprocal_rank_fusion`, and `DualTokenBucketLimiter` from scratch + draw Enterprise Multi-Tenant RAG HLD on paper.
- **Sun:** Drill all 15 AI Backend Q&A aloud in 90 seconds each.
- **Week 10 Gate:** You can explain Prefill vs Decode, PagedAttention, RRF, and defend an Enterprise RAG + LLM Gateway design end-to-end.

---

## Week 11 — System Design (HLD + LLD) & Behavioral / HM Mastery
- **Modules:** `07_5yoe_system_coding_and_mock_rounds` + `08/03` + `08/04` + `09/07`
- **Mon (LLD Coding):** Re-implement `TokenBucketRateLimiter`, `TTLLRUCache`, and `EventBus` with `FakeClock` -> [01_lld_and_python_machine_coding.md](./07_5yoe_system_coding_and_mock_rounds/01_lld_and_python_machine_coding.md) & [test_07_lld.py](./07_5yoe_system_coding_and_mock_rounds/test_07_lld.py).
- **Tue (HLD Part 1):** 4-Step HLD Framework, QPS/storage math, Consistent Hashing, TinyURL & Distributed Rate Limiter -> [03_faang_system_design_hld_masterclass.md](./08_faang_complete_roadmap_and_system_design/03_faang_system_design_hld_masterclass.md).
- **Wed (HLD Part 2):** WhatsApp Chat, Dropbox/MyFloppy (4MB chunks + Pre-signed URLs), Payment/Booking System (Sarvdevsthanam + Razorpay) -> [03_faang_system_design_hld_masterclass.md](./08_faang_complete_roadmap_and_system_design/03_faang_system_design_hld_masterclass.md).
- **Thu (Behavioral STAR):** Polish your 5 personal STAR stories with exact metrics (`30%`, `40%`, `15%`, `25%`) -> [04_faang_behavioral_star_playbook.md](./08_faang_complete_roadmap_and_system_design/04_faang_behavioral_star_playbook.md).
- **Fri (HM & Negotiation):** Practice 45-min coding script + HM signals + Questions to Ask + Salary Negotiation -> [02_45min_interview_playbook.md](./07_5yoe_system_coding_and_mock_rounds/02_45min_interview_playbook.md) & [07_end_to_end_interview_process_hr_hm_negotiation.md](./09_my_resume_skills_and_interview_prep/07_end_to_end_interview_process_hr_hm_negotiation.md).
- **Sat:** Run **Mock Loop A** (Product Senior Backend) from [03_final_revision_cheatsheet_and_mock_drills.md](./11_senior_backend_sql_and_distributed_mastery/03_final_revision_cheatsheet_and_mock_drills.md).
- **Sun:** Run **Mock Loop B** (Senior AI Backend) from [03_final_revision_cheatsheet_and_mock_drills.md](./11_senior_backend_sql_and_distributed_mastery/03_final_revision_cheatsheet_and_mock_drills.md).
- **Week 11 Gate:** You complete an LLD + HLD + Behavioral mock without rambling or running out of time.

---

## Week 12 — Full-Stack Active Recall, Mock Loop C & Application Launch
- **Modules:** All (`00`–`11`) + [03_final_revision_cheatsheet_and_mock_drills.md](./11_senior_backend_sql_and_distributed_mastery/03_final_revision_cheatsheet_and_mock_drills.md)
- **Mon:** Random 45-min 2-problem coding drill across Arrays/Window/Stack/BS + 10 SQL queries.
- **Tue:** Random 45-min 2-problem coding drill across Trees/Graphs/DP + 15 Resume Stack Q&A (`09/01`–`09/06`).
- **Wed:** Run **Mock Loop C** (FAANG SDE-2 Full Loop: 2 Coding + HLD + 4 LP Behavioral).
- **Thu:** Run `python3 run_all_tests.py` + live-debug drill (`11/04`) + refresh AI Backend Q&A (`10/05`).
- **Fri:** Finalize updated CV (highlighting 4+ YoE, Python/NestJS, Postgres/DynamoDB, AI/LLM RAG & Agent systems) and submit targeted applications + referrals.
- **Sat–Sun:** Light 60-min confidence review using [03_final_revision_cheatsheet_and_mock_drills.md](./11_senior_backend_sql_and_distributed_mastery/03_final_revision_cheatsheet_and_mock_drills.md) — rest well before live interviews!

---

## Weekly Progress Tracker

- [ ] Week 1: Zero-to-Hero Python & Memory Model (`00`, `01`, `09/01`)
- [ ] Week 2: OOP, Internals, Concurrency & DSA Stdlib (`02`, `03`, `04`)
- [ ] Week 3: Patterns, Arrays/2P, Sliding Window & JS/TS/NestJS (`05`, `06/01–02`, `09/02`)
- [ ] Week 4: Stack, Linked List, LRU/LFU, React/Next/RN & FastAPI/pytest (`06/03`, `09/03`, `11/04`)
- [ ] Week 5: Binary Search, Intervals, SQL/NoSQL Workbook & DB Internals (`06/04`, `09/04`, `11/01`)
- [ ] Week 6: Trees, Tries, Heaps & AWS/GCP/WebRTC/SpiceDB/Git (`06/05`, `09/05–06`)
- [ ] Week 7: Graphs, Topo Sort, DSU, Dijkstra/BF & OS/Networks (`06/06`, `08/06`)
- [ ] Week 8: Backtracking, DP & Backend Outbox/Circuit Breaker (`06/07`, `11/02`, `test_11`)
- [ ] Week 9: Greedy, Bitwise, Design, FAANG Hards & 12 Classics (`06/08`, `08/05`, `08/07`)
- [ ] Week 10: AI / ML / LLM Backend Mastery (`10` complete)
- [ ] Week 11: LLD, HLD, Behavioral STAR & Mocks A & B (`07`, `08/03–04`, `09/07`)
- [ ] Week 12: Final Mock Loop C, Full Revision & Applications (`11/03`)
