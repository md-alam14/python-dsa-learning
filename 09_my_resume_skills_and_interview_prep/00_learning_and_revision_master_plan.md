# 00. Resume Skills Inventory, Learning Process & Revision System

**Candidate Profile (from CV):** MD NAFISH ALAM — Software Engineer (3+ Years Experience: `MilestoneOS` Jul 2022–Oct 2023, `Madgical Techdom` Oct 2023–Present).

---

## 1. Complete Skill Inventory Tracked in This Folder

| Category | Skills from Your CV | Covered In |
| :--- | :--- | :--- |
| **Projects & Experience** | Sarvdevsthanam, MyFloppy, MilestoneOS, Chatbot Suite, Cal.com Open Source | [01_resume_project_deep_dives_qa.md](./01_resume_project_deep_dives_qa.md) |
| **Backend & JS/TS** | JavaScript, TypeScript, Node.js, NestJS, ExpressJS | [02_js_ts_nodejs_nestjs_expressjs_qa.md](./02_js_ts_nodejs_nestjs_expressjs_qa.md) |
| **Frontend, Mobile & Testing** | React.js, Next.js, React Native, Expo, TailwindCSS, Webpack, Jest, Playwright | [03_react_nextjs_react_native_testing_qa.md](./03_react_nextjs_react_native_testing_qa.md) |
| **Databases & ORM** | PostgreSQL (RDS), MySQL, Prisma ORM, MongoDB, DynamoDB | [04_databases_sql_nosql_prisma_qa.md](./04_databases_sql_nosql_prisma_qa.md) |
| **Cloud, DevOps & Specialized APIs** | AWS, GCP, Docker, CI/CD, Git/GitHub, REST APIs, Postman, Razorpay, WebRTC (Ant Media), SpiceDB, STORJ, WhatsApp API, SwiftChat API, Google Apps Script, GenAI / LLMs | [05_cloud_devops_apis_webrtc_spicedb_genai_qa.md](./05_cloud_devops_apis_webrtc_spicedb_genai_qa.md) & [06_rest_apis_auth_gcp_git_postman_qa.md](./06_rest_apis_auth_gcp_git_postman_qa.md) |
| **Python & FAANG DSA / HLD** | Python (Basic → Internals), 111 LeetCode Problems, Pattern Recognition, HLD, Behavioral, CS Fundamentals | Modules `00`–`08` in this repository |
| **AI / ML / LLM & Senior Backend** | Production RAG, Hybrid Search, Agents, SSE Streaming, RPM+TPM, Evals, SQL Queries Workbook, FastAPI/`pytest`, Distributed Reliability | Modules [10_ai_ml_llm_backend_engineering](../10_ai_ml_llm_backend_engineering/01_llm_fundamentals_and_transformer_internals.md) & [11_senior_backend_sql_and_distributed_mastery](../11_senior_backend_sql_and_distributed_mastery/03_final_revision_cheatsheet_and_mock_drills.md) |
| **End-to-End Interview Process** | Recruiter Screen, CV Pitch, Hiring Manager Round, Questions to Ask, Negotiation | [07_end_to_end_interview_process_hr_hm_negotiation.md](./07_end_to_end_interview_process_hr_hm_negotiation.md) |
| **Updated CV (DOCX & PDF)** | 1-Page ATS-Friendly Senior Backend & AI/LLM CV | Stored locally (gitignored) in `09_my_resume_skills_and_interview_prep/updated_cv/` (`MD_Nafish_Alam_Updated_CV.docx` & `.pdf`) |

---

## 2. How to Learn vs. How to Revise (The 20-Year Interviewer Method)

Most engineers fail because they **read passively** ("Oh yeah, I know what an index is"). In an interview, you must **explain aloud from memory and defend trade-offs**.

### Daily 2.5-Hour Split (6 Days/Week)
1. **Hour 1 — New DSA / Python Mastery**:
   - Read the pattern guide first (`05_dsa_pattern_identification`), solve 2 problems without looking at code, then read our line-by-line `# _purpose:` comments to check every edge case.
2. **Hour 2 — Existing Resume Tech Revision (Active Recall)**:
   - Pick ONE file from `09_my_resume_skills_and_interview_prep/`. Hide the answers, read the interviewer's question, and **speak your answer aloud for 90 seconds** as if on a live video call. Compare against the model answer and follow-ups.
3. **30 Min — System Design / Behavioral**:
   - Rehearse 1 STAR story or draw 1 HLD architecture on blank paper (`Dropbox/MyFloppy`, `Razorpay/Booking`, `Chat`).

### Spaced Repetition Revision Cycle (1 → 3 → 7 → 21 Days)
- **Day 1**: Learn or review topic deeply + run code/tests.
- **Day 3**: Re-solve the problem or answer the Q&A **from a blank screen** without notes.
- **Day 7**: Do a 15-minute timed rapid-fire verbal drill on that module.
- **Day 21**: Mix random questions across Modules `01`–`09` to simulate real unpredictable interview rounds.

### Red-Flag Checklist Before Any Interview
- Never claim `"improved by 30% / 40%"` on your resume without being ready to explain **how you measured it** (baseline latency before vs after, tool used, exact bottleneck fixed).
- Always explain **why you chose X over Y** (e.g., why PostgreSQL for bookings, DynamoDB for chatbot logs, SpiceDB for file collaboration permissions, STORJ for decentralized blobs).
