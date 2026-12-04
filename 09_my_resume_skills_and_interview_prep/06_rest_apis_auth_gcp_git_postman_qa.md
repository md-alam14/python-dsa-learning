# 06. GCP, Git/GitHub, REST API Design, Auth & Postman — 20-Yr Interviewer Q&A

This completes 100% of the skills listed on your CV (`GCP`, `Git`, `GitHub`, `RESTful APIs`, `Postman`, `Auth`, `CI/CD`).

---

## 1. Google Cloud Platform (GCP)

### Q1. "Compare AWS vs GCP services you work with, and explain Cloud Run vs GKE."
- **Service mapping**:
  - AWS S3 -> **GCS (Google Cloud Storage)**
  - AWS ECS / Fargate -> **Cloud Run** (serverless containers scaling to zero, pay-per-request, great for NestJS/FastAPI APIs!)
  - AWS EKS -> **GKE (Google Kubernetes Engine)** (full Kubernetes control when you need custom sidecars, stateful sets, or multi-service mesh)
  - AWS SQS/SNS -> **Cloud Pub/Sub**
  - AWS IAM -> **GCP IAM** (Resource hierarchy: Organization -> Folder -> Project -> Resource; Principle of Least Privilege via Service Accounts).

---

## 2. Git & GitHub Workflows

### Q2. "When do you `git merge` vs `git rebase`, and what is `git bisect`?"
- **`git merge`**: Preserves exact branch history with a merge commit (safe on shared public branches like `main`).
- **`git rebase`**: Replays your local feature commits linearly on top of latest `main` for a clean history — **Golden Rule**: NEVER rebase a shared branch others already pulled! Use `git push --force-with-lease` (never raw `--force`) after rebasing your own PR branch.
- **`git cherry-pick <sha>`**: Copies one specific bugfix commit onto a release/hotfix branch.
- **`git bisect`**: Binary searches commit history (`O(log N)` commits) to pinpoint the exact commit that introduced a regression!

---

## 3. RESTful APIs, Auth & Postman

### Q3. "Design a clean REST API for Bookings. Explain Pagination, Versioning, Idempotency, and Status Codes."
- **Plural nouns, no verbs in URLs**: `GET /api/v1/bookings`, `POST /api/v1/bookings`, `PATCH /api/v1/bookings/:id`.
- **Correct Status Codes**: `200` OK, `201` Created, `400` Bad Input, `401` Unauthenticated, `403` Forbidden (RBAC/SpiceDB denied), `404` Not Found, `409` Conflict (slot already booked), `422` Business Validation Error, `429` Too Many Requests, `500` Internal Error.
- **Pagination**:
  - **Offset (`?page=2&limit=20`)**: Easy UI page numbers, but slow (`OFFSET 100000` scans and discards 100k rows!) and skips/duplicates rows if new records insert mid-scroll.
  - **Cursor (`?cursor=last_id&limit=20`)**: Uses indexed `WHERE id > cursor LIMIT 20` — `O(log N)` constant speed even at page 10,000!
- **Consistent Error Envelope**: `{ "statusCode": 409, "message": "...", "errorCode": "SLOT_ALREADY_BOOKED" }`.

### Q4. "Explain JWT vs Stateful Sessions, Access + Refresh Token Rotation, and CORS."
- **JWT**: Signed (`HS256`/`RS256`) self-contained token — stateless verification, **but cannot be revoked before expiry** unless you keep a Redis denylist or use short-lived **Access Tokens (15 min)** + stateful/revocable **Refresh Tokens (HttpOnly Secure cookie)** with **Refresh Token Rotation** (detecting token theft if a rotated token is reused!).
- **CORS**: Browser security policy (not a server-to-server block!). Preflight `OPTIONS` checks `Access-Control-Allow-Origin`, `Methods`, `Headers`; never combine `Access-Control-Allow-Origin: *` with `Access-Control-Allow-Credentials: true`!

### Q5. "How do you use Postman as a Senior Engineer (beyond manual clicking)?"
- Maintain shared **Collections + Environments (`local`, `staging`, `prod`)**, use **Pre-request Scripts** (auto-generate HMAC Razorpay signatures or refresh JWT tokens into `pm.environment`), **Post-response Test assertions** (`pm.test(...)`), and run them headlessly in CI/CD via **Newman**.
