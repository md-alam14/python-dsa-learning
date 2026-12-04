# 01. SQL, PostgreSQL, MongoDB & DynamoDB Queries Workbook ("Every Query Intact")

Product-based company backend interviews regularly include a **live SQL/Query round** alongside DSA. Memorize and practice these exact query patterns.

---

## 1. Window Functions (`ROW_NUMBER`, `RANK`, `DENSE_RANK`, `LAG`, `LEAD`)

### Q1. Second-Highest Salary (or Top-N per Department/Category — #1 Asked SQL Query!)
```sql
WITH ranked AS (
    SELECT
        department_id,
        employee_name,
        salary,
        DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS rnk
    FROM employees
)
SELECT department_id, employee_name, salary
FROM ranked
WHERE rnk <= 3;
```
- `ROW_NUMBER()`: `1, 2, 3, 4` (strictly unique, breaks ties arbitrarily).
- `RANK()`: `1, 2, 2, 4` (skips `3` after tie).
- `DENSE_RANK()`: `1, 2, 2, 3` (no gaps — almost always what "2nd/3rd highest" expects!).

### Q2. Running Total & Month-over-Month Growth (`LAG`)
```sql
SELECT
    month_start,
    revenue,
    SUM(revenue) OVER (ORDER BY month_start) AS running_total,
    LAG(revenue, 1) OVER (ORDER BY month_start) AS prev_month_revenue,
    ROUND(
        100.0 * (revenue - LAG(revenue, 1) OVER (ORDER BY month_start))
        / NULLIF(LAG(revenue, 1) OVER (ORDER BY month_start), 0),
        2
    ) AS mom_pct
FROM monthly_sales;
```
*(Notice `NULLIF(..., 0)` prevents division-by-zero crashes!)*

---

## 2. Deduplication, Anti-Joins & Consecutive Streaks

### Q3. Delete Duplicate Emails Keeping Lowest `id` (PostgreSQL)
```sql
DELETE FROM users u
USING users dup
WHERE u.email = dup.email AND u.id > dup.id;
```

### Q4. Find Users Who Never Placed an Order (Anti-Join: `NOT EXISTS` beats `NOT IN`!)
```sql
SELECT u.id, u.email
FROM users u
WHERE NOT EXISTS (
    SELECT 1 FROM orders o WHERE o.user_id = u.id
);
```
**Why `NOT EXISTS` instead of `NOT IN`?** If `orders.user_id` contains even a single `NULL`, `WHERE u.id NOT IN (SELECT user_id ...)` returns **0 rows** due to SQL 3-valued logic (`NULL` makes `!=` evaluate to `UNKNOWN`)!

### Q5. Recursive CTE — Traverse Folder Hierarchy (Like MyFloppy!)
```sql
WITH RECURSIVE folder_tree AS (
    SELECT id, name, parent_id, 0 AS depth
    FROM folders
    WHERE id = $1
    UNION ALL
    SELECT f.id, f.name, f.parent_id, ft.depth + 1
    FROM folders f
    INNER JOIN folder_tree ft ON f.parent_id = ft.id
    WHERE ft.depth < 20  -- cycle/depth guard
)
SELECT * FROM folder_tree;
```

---

## 3. PostgreSQL Production Queries (Queue Workers, Cursor Pagination, JSONB)

### Q6. PostgreSQL Job Queue (`FOR UPDATE SKIP LOCKED`)
```sql
WITH next_job AS (
    SELECT id
    FROM jobs
    WHERE status = 'PENDING' AND run_at <= NOW()
    ORDER BY run_at ASC
    LIMIT 10
    FOR UPDATE SKIP LOCKED
)
UPDATE jobs
SET status = 'PROCESSING', locked_at = NOW()
FROM next_job
WHERE jobs.id = next_job.id
RETURNING jobs.*;
```
*Multiple concurrent Python/Node workers never block each other or pick the same job!*

### Q7. Keyset (Cursor) Pagination (Fast at Page 10,000!)
```sql
SELECT id, created_at, amount
FROM bookings
WHERE (created_at, id) < ($cursor_ts, $cursor_id)
ORDER BY created_at DESC, id DESC
LIMIT 20;
-- Supported by composite index: CREATE INDEX idx_bookings_cursor ON bookings(created_at DESC, id DESC);
```

### Q8. PostgreSQL `JSONB` Query + GIN Index
```sql
CREATE INDEX idx_events_meta_gin ON events USING GIN (metadata jsonb_path_ops);
SELECT id FROM events WHERE metadata @> '{"provider": "razorpay", "status": "captured"}';
```

### Q9. Reading `EXPLAIN (ANALYZE, BUFFERS)` — What Red Flags to Spot
- **`Seq Scan` on huge table** -> missing/non-selective index or wrapped column in function (`WHERE LOWER(email) = ...` disables B-Tree unless expression index exists!).
- **`actual rows=50000` vs `rows=10` (bad planner estimate)** -> run `ANALYZE table_name;` (stale stats!).
- **`Sort Method: external merge Disk`** -> `work_mem` too small; add index matching `ORDER BY`.
- **`Buffers: shared read=...`** -> cold disk reads vs `shared hit` (in-memory cache).

---

## 4. MongoDB Aggregation & DynamoDB Queries

### MongoDB Top-3 Categories by Revenue
```javascript
db.orders.aggregate([
  { $match: { status: "PAID", createdAt: { $gte: ISODate("2026-01-01") } } },
  { $unwind: "$items" },
  { $group: { _id: "$items.category", totalRevenue: { $sum: "$items.price" } } },
  { $sort: { totalRevenue: -1 } },
  { $limit: 3 }
]);
```

### DynamoDB Single-Table Access Pattern (Chatbot Messages)
- `PK = "USER#123#CHAT#456"`, `SK = "MSG#2026-12-04T10:15:00Z"`
- **Fetch latest 20 messages**: `Query(KeyConditionExpression="PK = :pk AND begins_with(SK, :prefix)", ScanIndexForward=False, Limit=20)`.
- **Optimistic locking update**: `UpdateItem(..., ConditionExpression="attribute_exists(PK) AND version = :expected_v")`.
