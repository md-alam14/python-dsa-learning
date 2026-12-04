# 07. End-to-End Interview Process Playbook (Recruiter -> HM -> Negotiation)

Cracking a job at a product-based company or FAANG requires passing **non-coding gates** cleanly from first recruiter call to final offer signature.

---

## 1. Resume Positioning & Critical Detail Check
- **Experience Timeline Calibration**: Your CV lists `MilestoneOS` (Jul 2022–Oct 2023) + `Madgical Techdom` (Oct 2023–Present), which by Dec 2026 totals **~4.4 years of professional experience**, while your CV summary currently writes `3+ years`.
  - When applying for **4–5 YoE Senior Backend / AI Backend** roles, update your resume headline/summary to reflect your full tenure accurately (e.g., `4+ years`), and spotlight **AI Backend & Python/LLM work** prominently alongside NestJS/Postgres/Cloud so recruiters immediately route you into Senior & AI Backend pipelines!

---

## 2. Stage 1: Recruiter Phone Screen & "Tell Me About Yourself" (60–90 Seconds)

**Script Template (Rehearse Aloud Until Effortless):**
> *"I'm Nafish, a Backend and AI Software Engineer with over 4 years of production experience building scalable APIs, distributed storage systems, and production RAG/LLM applications.*
> *Most recently at Madgical Techdom, I architected backend services for Sarvdevsthanam (NestJS, PostgreSQL, Prisma), cutting API latency by 30% through composite indexing and query tuning, integrated Razorpay with idempotent webhooks reducing payment errors by 15%, integrated WebRTC live streaming via Ant Media, and built BGBot—a multilingual FastAPI + LlamaIndex + Weaviate + PyTorch RAG chatbot with semantic caching and New Relic observability.*
> *Earlier, I also engineered MyFloppy—a decentralized cloud storage platform using STORJ, SpiceDB fine-grained permissions, and Docker CI/CD—where caching and DB optimization boosted throughput by 40%, and contributed to Cal.com open source.*
> *Now I'm looking to join a product-focused engineering team where I can own high-scale backend systems and production AI/LLM infrastructure."*

---

## 3. Stage 2: Hiring Manager (HM) Round — What Gets 5-YoE Candidates Rejected
At 3–5 YoE, coding gets you in the door; the **Hiring Manager round** decides whether you get **SDE-2/Senior** vs **down-leveled** or rejected!

**HMs Look For 4 Senior Signals:**
1. **Ownership Beyond Code**: Did you monitor p95 latency, alerts, error budgets, and cost after shipping?
2. **Product & Trade-off Sense**: Can you say *"We intentionally skipped microservices / extra complexity here because X wasn't needed yet"*?
3. **Mentoring & Cross-Team Leverage**: How did you unblock mobile/frontend teams, run PR reviews, or document contracts?
4. **Blameless Postmortems**: When something broke in production, how did you mitigate fast and add guardrails (alerts, idempotency, DB constraints) so it could never repeat?

---

## 4. High-Signal Questions YOU Must Ask Interviewers (End of Every Round)

Never say *"No questions, I'm good."* Pick 2 tailored to the interviewer:

- **To Coding / Staff Engineer**:
  1. *"What has been the hardest scaling or reliability bottleneck in your backend or AI pipeline over the last 6 months?"*
  2. *"How does the team evaluate prompt/model or schema changes before shipping to production?"*
- **To Hiring Manager**:
  1. *"What does success look like in the first 90 days for someone stepping into this Senior Backend / AI Backend role?"*
  2. *"Where is the biggest technical debt or architectural migration the team plans to tackle next quarter?"*
- **To Recruiter**:
  1. *"Could you share the exact round breakdown (DSA vs LLD/Debugging vs HLD vs AI Design) and which programming languages are allowed?"*

---

## 5. Offer Evaluation & Negotiation Rules
1. **Never share expected CTC first if avoidable**: Ask *"What is the approved compensation band for this level and role?"* or anchor on total compensation (Base + Variable + Equity/RSU/ESOP) backed by market data and competing interviews.
2. **Evaluate Equity Carefully**: Public FAANG RSUs = cash-equivalent liquid value; late-stage/early startup ESOPs = inspect strike price, vesting cliff, liquidity events, and focus strongly on **Base Salary + Sign-on**.
3. **Never give a verbal yes/no immediately**: Say *"Thank you — I'm very excited about the team; let me review the full breakdown and get back to you within 24–48 hours."*
