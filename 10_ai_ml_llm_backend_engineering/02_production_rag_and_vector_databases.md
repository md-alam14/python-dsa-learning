# 02. Production RAG & Vector Databases Deep Dive

Naive RAG (`split text -> embed -> top-3 cosine -> stuff into prompt`) fails in production on real user queries. Here is what **5-YoE AI Backend interviews** expect you to design.

---

## 1. Ingestion & Chunking Pipeline (Garbage In = Garbage Out)

- **Fixed-size + Overlap** (e.g. `400–512 tokens` with `50–80 tokens` overlap): Simple baseline, prevents cutting facts clean in half.
- **Structure-Aware / Semantic Chunking**: Split on Markdown headings (`##`), code AST functions/classes, PDF sections, or verse/chapter boundaries (huge for your Gita/Ramayana bot!).
- **Parent-Child (Small-to-Big) Retrieval**: Embed **small** crisp chunks (150 tokens) for high retrieval precision, then pass the **parent** section (800 tokens) to the LLM so it doesn't lose surrounding context!
- **Metadata Enrichment**: Attach `{doc_id, title, source_url, chapter, created_at, tenant_id, acl_roles}` to every chunk at ingestion time.

---

## 2. Retrieval: Why Pure Vector Search Fails (And How Hybrid Search Fixes It)

**Where Dense Vector Search Fails:**
- Exact error codes (`ERR_409_SLOT_LOCKED`), product SKUs, person names, acronyms, and exact SQL/API symbols — embeddings blur exact tokens!

**Production Solution: Hybrid Search + Reciprocal Rank Fusion (RRF)**
1. Run **Dense Vector Search** (semantic meaning) -> top 50 chunks.
2. Run **Sparse Keyword Search (BM25 / Postgres `tsvector`)** -> top 50 chunks.
3. Fuse both ranked lists cleanly without needing score calibration using **RRF**:
   $$\text{RRF}(d) = \sum_{r \in \text{rankers}} \frac{1}{k + \text{rank}_r(d)} \quad (k = 60 \text{ standard})$$
4. **Reranking (Two-Stage Retrieval)**:
   - Stage 1 (Bi-encoder / BM25): Fast recall over millions of chunks -> top 50–100.
   - Stage 2 (**Cross-Encoder Reranker**, e.g. Cohere Rerank / BGE-Reranker): Jointly attends query + document together (much more accurate, slower) -> trims top 50 down to **top 5–8** sent to the LLM!

---

## 3. Vector Database Internals (`pgvector`, Qdrant, Pinecone, Milvus)

Exact brute-force `O(N * d)` scan gets slow past ~50k vectors -> use **ANN (Approximate Nearest Neighbor)** indexes:

| Index Type | How It Works | Trade-Offs |
| :--- | :--- | :--- |
| **HNSW** (Hierarchical Navigable Small World) | Multi-layer proximity graph; greedy hop from coarse top layer down to dense layer | Fastest query & highest recall (~95–99%), **high RAM usage** (stores graph edges in memory) |
| **IVFFlat** | K-means partitions vectors into `lists` clusters; searches nearest `probes` clusters | Lower memory, slower build/lower recall if `probes` too small |
| **Product Quantization (PQ)** | Compresses floats (`float32 -> uint8/bits`) into centroid codes | 4x–16x RAM reduction with slight recall drop (often combined with HNSW/IVF) |

### Critical Production Trap: Pre-Filtering vs. Post-Filtering (ACLs / Multi-Tenancy!)
- **Post-filtering bug**: Fetch top-10 nearest vectors globally, *then* filter `WHERE tenant_id = 'acme'` -> if 9 of top 10 belong to other tenants, you return only 1 chunk (or 0!), destroying recall AND leaking risk if buggy!
- **Fix**: Partition by `tenant_id` (collection/namespace per tenant) OR use a Vector DB supporting **single-stage filtered HNSW** (Qdrant, `pgvector 0.7+` iterative index scans), AND enforce document-level permissions (e.g. **SpiceDB** check on retrieved `doc_id`s before building the LLM prompt!).

---

## 4. Context Window Discipline & Grounding
- **"Lost in the Middle"**: LLMs pay strongest attention to the **beginning** and **end** of the prompt, and drop facts buried in the middle. Place highest-ranked reranked chunks at the top/bottom.
- **Citation & Refusal**: Require structured output `{ "answer": "...", "citations": ["doc_12#v4"], "confidence": "high|insufficient_context" }` and instruct: *"Answer ONLY from provided sources; if missing, state that clearly."*
