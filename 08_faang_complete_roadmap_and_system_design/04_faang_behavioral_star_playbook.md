# 04. FAANG Behavioral & Leadership Principles (STAR Playbook)

In FAANG interviews, **weak behavioral answers reject strong coders**. Every story MUST follow **STAR**:
- **S**ituation (1–2 sentences context)
- **T**ask (what **YOU** were specifically responsible for)
- **A**ction (60% of your answer: concrete technical decisions, trade-offs, *"I"* not *"we"*)
- **R**esult (quantified metrics + what you'd do differently next time)

---

## Your Personal Story Bank (Mapped from Your Resume)

Prepare **5–6 deep stories** you can adapt to almost any FAANG prompt (Ownership, Deep Dive, Disagree & Commit, Tight Deadline, Failure/Bug, Ambiguity):

### Story 1: Sarvdevsthanam API Latency & Schema Optimization (30% Faster APIs)
- **Use for**: *Dive Deep, Ownership, Delivering Results, Performance Optimization*
- **STAR Outline**:
  - **S/T**: Bookings & donations APIs on Sarvdevsthanam (NestJS + PostgreSQL + Prisma) slowed down under growing devotee/priest traffic.
  - **A**: Profiled slow endpoints, inspected PostgreSQL query plans (`EXPLAIN ANALYZE`), identified N+1 Prisma queries and missing composite indexes on booking/date/priest filters, refactored queries and added targeted indexes/schema normalization.
  - **R**: Improved API response times by **30%** and helped drive **25%** higher user engagement.

### Story 2: MyFloppy API Throughput & Fine-Grained Access Control (40% Throughput Gain)
- **Use for**: *Invent & Simplify, Security/Architecture Ownership, Scaling*
- **STAR Outline**:
  - **S/T**: Needed secure team collaboration (viewer/editor/commenter) and higher throughput for decentralized file storage (STORJ + Node/NestJS + MongoDB/PostgreSQL).
  - **A**: Modeled relationship-based access control (ReBAC) using **SpiceDB** instead of brittle hardcoded role checks, tuned DB queries, added caching on hot metadata lookups, and automated CI/CD Docker deployments on AWS/GCP.
  - **R**: Boosted API throughput by **40%** while keeping permission checks centralized and auditable.

### Story 3: Razorpay Payment Reliability & Webhook Idempotency (15% Error Reduction)
- **Use for**: *Handling Ambiguity, Customer Obsession, Learning from Bugs/Edge Cases*
- **STAR Outline**:
  - **S/T**: Donation/booking payments faced edge-case failures (network timeouts, duplicate callbacks, signature mismatches).
  - **A**: Implemented strict server-side order creation, cryptographic signature verification, idempotent webhook handling, and clean transaction history reconciliation.
  - **R**: Reduced transaction errors by **15%** and prevented duplicate/stuck payment states.

### Story 4: Live Virtual Pooja via WebRTC + Ant Media Server
- **Use for**: *Stepping Outside Comfort Zone, Technical Challenge, Cross-Team Collaboration*
- **STAR Outline**:
  - **S/T**: Needed low-latency live video streaming between priests and devotees on mobile/web.
  - **A**: Integrated WebRTC signaling and media streaming via Ant Media Server, handled reconnect/network-drop states cleanly, and coordinated API contracts with frontend/mobile teams.
  - **R**: Delivered reliable low-latency live rituals directly in the app.

### Story 5: Contributing to Cal.com Open Source & MilestoneOS Bug Fixes
- **Use for**: *Bias for Action, Navigating Unfamiliar Codebases, Code Review/Disagreement*
- **STAR Outline**:
  - **S/T**: Working in large unfamiliar TypeScript/Next.js/Prisma codebases (`Cal.com` & `MilestoneOS`).
  - **A**: Read existing architecture conventions, wrote reproducible test cases before fixing root causes, and collaborated via PR reviews.
  - **R**: Landed clean fixes and accelerated sprint release stability.

---

## 10 Must-Prepare FAANG Behavioral Questions
1. Tell me about the most complex technical problem you solved end-to-end.
2. Tell me about a time you made a mistake or shipped a bug to production. How did you detect, fix, and prevent recurrence?
3. Tell me about a time you disagreed with a teammate or manager on architecture. How did you resolve it?
4. Tell me about a time you had to deliver under a tight deadline — what trade-offs did you make?
5. Tell me about a time you took ownership of something outside your assigned ticket.
6. Tell me about a time you optimized a slow system or database query.
7. Tell me about a time requirements were vague or changed mid-sprint.
8. Tell me about a piece of critical feedback you received and how you acted on it.
9. Why do you want to leave your current role and why FAANG?
10. What would you redesign if you rebuilt MyFloppy or Sarvdevsthanam from scratch today?
