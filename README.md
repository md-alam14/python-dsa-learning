# Python Basic-to-Advanced & 5-YoE LeetCode DSA Mastery Guide

Welcome to your complete, self-contained learning workspace for **Python (Basic → CPython Internals)**, **DSA Pattern Recognition**, and **5-Year-Experience (Senior) Python Interview Preparation**.

Every topic includes deep markdown guides, beginner-friendly intuition, senior interview traps, runnable code (where **every single line of Python code has an inline `# _purpose:` explanation**), and `unittest` test suites you can execute directly with Python 3.12+.

> **Start Here Every Week:** Follow the day-by-day & week-by-week 12-week schedule in [WEEKLY_MASTER_STUDY_PLAN.md](./WEEKLY_MASTER_STUDY_PLAN.md).

---

## Repository Map

| Module | Focus | What's Inside |
| :--- | :--- | :--- |
| [00_start_here_zero_to_hero](./00_start_here_zero_to_hero) | Absolute Beginner | `venv`/`pip`, basic syntax, loops, functions, JSON, Regex, & Big-O from zero |
| [01_python_fundamentals](./01_python_fundamentals) | Core Python | Memory model, mutability, interning, `is` vs `==`, scope/closures, built-in structures & Big-O |
| [02_python_intermediate](./02_python_intermediate) | Idiomatic Python | OOP, MRO, `@dataclass`, `__slots__`, iterators, generators, decorators, context managers, typing |
| [03_python_advanced_and_internals](./03_python_advanced_and_internals) | Senior Internals | CPython `PyObject`, refcounting & cyclic GC, GIL, `threading` vs `multiprocessing` vs `asyncio`, descriptors, metaclasses, 30+ 5-YoE Python Q&A |
| [04_python_patterns_for_dsa](./04_python_patterns_for_dsa) | Python DSA Arsenal | `collections`, `heapq` (including lazy deletion & max-heap), `bisect`, `itertools`, `functools.cache`, Python DSA pitfalls |
| [05_dsa_pattern_identification](./05_dsa_pattern_identification) | Pattern Recognition | Constraint-to-Algorithm cheat sheet (`N <= 20` to `10^9`), input-shape decision tree, 15 battle-tested Python templates |
| [06_leetcode_5yoe_interview_sheet](./06_leetcode_5yoe_interview_sheet) | 92 Core LeetCode Problems | High-frequency 5-YoE LeetCode problems grouped by pattern, with intuition, optimal Python solutions, senior follow-ups, & runnable unit tests |
| [07_5yoe_system_coding_and_mock_rounds](./07_5yoe_system_coding_and_mock_rounds) | 5-YoE LLD & Execution | Python Machine Coding (Rate Limiter, TTL Cache, Event Bus) + 45-min interview execution playbook |
| [08_faang_complete_roadmap_and_system_design](./08_faang_complete_roadmap_and_system_design) | FAANG Gaps, HLD & Behavioral | FAANG gap audit, beginner mental models, System Design HLD masterclass, STAR stories, CS Fundamentals (OS/Net/Sec), + 19 Advanced/Classic LeetCode problems |
| [09_my_resume_skills_and_interview_prep](./09_my_resume_skills_and_interview_prep) | Your CV (20-Yr Interviewer) | Dedicated Q&A + learning/revision system for all your CV projects & full tech stack |
| [10_ai_ml_llm_backend_engineering](./10_ai_ml_llm_backend_engineering) | AI / ML / LLM Backend | Prefill vs Decode/KV Cache, Hybrid RAG (BM25 + Dense + RRF + Reranker), `pgvector`/HNSW, Agents/MCP/Guardrails, SSE Streaming, RPM+TPM Limiter, Semantic Cache, Evals, + 25+ Q&A & HLD |
| [11_senior_backend_sql_and_distributed_mastery](./11_senior_backend_sql_and_distributed_mastery) | SQL Queries & Distributed Backend | SQL/Postgres/Mongo/DynamoDB Queries Workbook (`ROW_NUMBER`, Recursive CTE, `SKIP LOCKED`, `EXPLAIN`), 3-Layer Backend Architecture, Outbox/Saga/Circuit Breaker/Jitter, & Final Mock Drills |

---

## Quick Verification (Run All Tests)

From `/home/nafish/python-dsa-learning`, run all module & LeetCode test suites in one command:

```bash
python3 run_all_tests.py
```

Or run a specific module's tests:

```bash
python3 -m unittest 01_python_fundamentals/test_01_fundamentals.py -v
python3 -m unittest 06_leetcode_5yoe_interview_sheet/01_arrays_hashing_two_pointers/solutions.py -v
```

---

## What Companies Expect at 5 Years of Python Experience

At **5 YoE (Senior / SDE-2 to SDE-3)**, interviewers do **not** just check whether your solution passes sample cases:

1. **Python Fluency Under Pressure**: You immediately reach for `collections.Counter`, `deque`, `heapq`, `bisect`, `defaultdict`, `@cache`, slicing, and unpacking without writing verbose boilerplate.
2. **Internals & Memory Awareness**: You understand *why* `list.pop(0)` is `O(N)` while `deque.popleft()` is `O(1)`, why `[[0]*n]*m` corrupts state, how CPython's GIL affects threads vs processes vs `asyncio`, and how recursion depth/memory behaves on large inputs.
3. **Pattern Recognition Speed**: Within 2–3 minutes of reading a problem and its constraints (`N`, value ranges, sortedness, graph/tree shape), you identify the exact pattern and verify its Big-O budget.
4. **Production & Follow-Up Readiness**: At 5 YoE, LeetCode questions frequently end with: *"How would you make this thread-safe?"*, *"What if the data doesn't fit in RAM?"*, *"How would you handle 100k QPS / streaming updates?"*, or *"Design the class cleanly with type hints and error handling."*

---

## Recommended Study Plans

### Fast Track (4 Weeks — Active Interviewing)
- **Week 1**: `01` → `03` (skim basics, master internals & `04_senior_python_interview_qa.md`), `04` (DSA stdlib), `05` (Pattern Identification).
- **Week 2**: `06/01` Arrays & Two Pointers, `06/02` Sliding Window, `06/03` Stack & Linked List, `06/04` Binary Search & Intervals.
- **Week 3**: `06/05` Trees/Tries/Heaps, `06/06` Graphs/Union-Find/Dijkstra.
- **Week 4**: `06/07` Backtracking & DP, `06/08` Design/Bit/Greedy, `07` LLD & Mock Playbook.

### Deep Mastery (8 Weeks — Complete Language + DSA Rebuild)
- **Weeks 1–2**: Complete `01`, `02`, `03` thoroughly, implementing every concept from scratch without looking.
- **Week 3**: Master `04` and `05`; practice identifying patterns on 20 unseen problems in under 3 minutes each.
- **Weeks 4–7**: Solve 2–3 problems/day from `06` using spaced repetition (re-solve hard problems after 3 days and 10 days).
- **Week 8**: Time-boxed 45-minute mock rounds using `07` (1 LeetCode Medium/Hard + 1 Python LLD + Python internals rapid-fire).
