# 04. PostgreSQL (RDS), MySQL, Prisma ORM, MongoDB & DynamoDB — 20-Yr Interviewer Q&A

---

## 1. PostgreSQL (RDS) & MySQL Internals

### Q1. "How do PostgreSQL B-Tree indexes work, and why does column order `(a, b, c)` matter?"
- **Leftmost Prefix Rule**: An index on `(temple_id, status, booking_date)` accelerates:
  - `WHERE temple_id = ?`
  - `WHERE temple_id = ? AND status = ?`
  - `WHERE temple_id = ? AND status = ? AND booking_date >= ?`
  - It does **NOT** efficiently serve `WHERE status = ?` alone!
- **Equality before Range**: Put equality predicates (`=`) first, range predicates (`>`, `<`, `BETWEEN`) last (because once a range splits B-Tree nodes, later columns aren't globally sorted!).
- **Covering Index (`INCLUDE`)**: Enables **Index-Only Scan** without touching the heap table!
- **GIN Index**: Essential in PostgreSQL for `JSONB` containment (`@>`), arrays, and full-text search.

### Q2. "Explain MVCC (Multi-Version Concurrency Control) and Transaction Isolation Levels."
- Readers don't block writers and writers don't block readers! PostgreSQL creates a new row tuple version (`xmin`/`xmax` transaction IDs) on `UPDATE`/`DELETE`, while `VACUUM` cleans dead tuples later.
- **Isolation Levels** (weakest -> strongest):
  1. `READ COMMITTED` (Postgres default — prevents dirty reads; two `SELECT`s in same txn can see newly committed rows).
  2. `REPEATABLE READ` (MySQL InnoDB default — snapshot isolation; Postgres even prevents phantom reads!).
  3. `SERIALIZABLE` (strictest, detects serialization anomalies via SSI and asks client to retry on `40001`).

### Q3. "How do you prevent double-booking a pooja slot or overselling inventory in SQL?"
- **Pessimistic Locking**: `BEGIN; SELECT * FROM slots WHERE id = $1 FOR UPDATE; ... UPDATE ...; COMMIT;` (locks row during txn).
- **Optimistic Concurrency Control (better under low contention!)**: Add `version` integer column -> `UPDATE slots SET booked = true, version = version + 1 WHERE id = $1 AND version = $2 AND booked = false;` -> if `rowCount == 0`, return `409 Conflict`!
- **Database Constraint**: Unique partial index `CREATE UNIQUE INDEX uniq_active_booking ON bookings(slot_id) WHERE status = 'CONFIRMED'` guarantees correctness at the DB engine level regardless of app bugs!

### Q4. "PostgreSQL vs MySQL (InnoDB) — key architectural differences?"
- MySQL InnoDB uses a **clustered primary key index** (rows live inside the PK B-Tree; secondary indexes store PK, causing double lookup). PostgreSQL uses a **heap table** + separate indexes pointing to `ctid` physical tuple offsets.
- PostgreSQL excels at `JSONB`, partial/expression indexes, CTEs, window functions, and strict SQL compliance; MySQL shines in simple PK-heavy read workloads and easy replication.

---

## 2. Prisma ORM

### Q5. "What are the top Prisma performance traps in production?"
1. **N+1 Queries**: Looping over `bookings` and calling `prisma.user.findUnique(...)` inside `for` -> use `include` or `in: ids` batching. (Note: Prisma's DataLoader batches identical `findUnique` calls in the *same tick*, e.g. in GraphQL, but `await` inside a `for` loop defeats it!)
2. **Over-fetching (`SELECT *`)**: Always use `select` on large tables/text blobs.
3. **Connection Pool Exhaustion (RDS + Serverless/Containers)**: Each Prisma instance opens a pool (`connection_limit`); horizontally scaling 20 pods or Lambda functions exhausts RDS `max_connections` -> put **RDS Proxy / PgBouncer** in front!
4. **Prisma Transactions**: Use `prisma.$transaction(async (tx) => { ... })` interactive transactions for multi-step atomic writes (keeping them short so locks don't pile up).

---

## 3. MongoDB & DynamoDB

### Q6. "When do you pick MongoDB vs PostgreSQL? Explain MongoDB sharding & indexing."
- Pick **MongoDB** for polymorphic/nested documents where schemas evolve rapidly or data is naturally read/written as a single aggregate document (avoiding multi-table joins).
- Remember MongoDB supports multi-document ACID transactions (since 4.0) on replica sets, though heavy cross-collection joins (`$lookup`) signal you probably wanted SQL!

### Q7. "Explain DynamoDB Partition Key + Sort Key, GSI vs LSI, and Hot Partitions."
- **Primary Key**:
  - Simple (`PK` hash) or Composite (`PK` + `SK` range). All items with the same `PK` live on the same physical partition sorted by `SK` (perfect for `user_id` + `timestamp` in your Chatbot Suite!).
- **LSI (Local Secondary Index)**: Same `PK`, alternate `SK`; **must be created at table creation time**; shares partition throughput & 10 GB limit.
- **GSI (Global Secondary Index)**: Different `PK` and `SK`; can be added anytime; **eventually consistent**; has its own provisioned capacity (if GSI throttles, it can cause backpressure on base table writes!).
- **Hot Partition Trap**: Putting `status = "ACTIVE"` or `date = "2026-12-04"` as `PK` sends all traffic to 1 shard! Fix via **write sharding** (`PK = date + "#" + random(0..9)`).
