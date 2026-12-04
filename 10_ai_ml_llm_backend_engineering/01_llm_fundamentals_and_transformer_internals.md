# 01. LLM Fundamentals, Transformer Mechanics & Embeddings

As an **AI Backend Engineer**, you don't need to train GPT from scratch in PyTorch to pass backend product-company interviews — **but you MUST deeply understand how LLMs behave under the hood** so your APIs, latency budgets, prompts, and cost estimates are accurate.

---

## 1. Tokens & Tokenization (BPE)
- LLMs do **not** read characters or words; they read **subword tokens** (Byte Pair Encoding — BPE).
- Rule of thumb for English: `1 token ≈ 4 characters ≈ 0.75 words` (`100 tokens ≈ 75 words`). Code & JSON consume **more** tokens per word because of symbols/indentation.
- **Backend impact**:
  - Pricing, rate limits (**TPM** = Tokens Per Minute), and context window caps (`128k`, `200k`, `1M`) are ALL measured in tokens, not characters!
  - Always estimate/count tokens (`tiktoken` or provider `count_tokens` API) **before** sending oversized RAG payloads so you don't hit `400 ContextLengthExceeded`.

---

## 2. How Inference Actually Works: Prefill vs. Decode (Critical Latency Concept!)

When you send a 4,000-token prompt and get a 300-token reply, the GPU runs **two completely different phases**:

1. **Prefill Phase (Time To First Token — TTFT)**:
   - Processes ALL 4,000 input prompt tokens **in parallel** through attention layers and populates the **KV Cache** (Key & Value tensors for past tokens).
   - **Compute-bound** (matrix-matrix multiplication). Larger prompts increase TTFT.
   - **Prompt Caching**: If 3,500 tokens are a shared static system prompt + tools, providers cache their KV state so TTFT drops 50–80% and input token cost drops!
2. **Decode Phase (Time Per Output Token — TPOT / Inter-Token Latency)**:
   - Generates output **1 token autoregressively at a time** (each new token attends to all prior KV entries, appending its own K/V to the cache).
   - **Memory-bandwidth-bound** (loading model weights + reading growing KV cache for every single token!).
   - **Takeaway**: **1 output token is 3x–10x more expensive and slower than 1 input token.** Keep outputs concise (JSON keys short, `max_tokens` bounded) and **stream via SSE** so users see tokens immediately!

---

## 3. Sampling Parameters (Determinism vs. Creativity)
The model outputs raw scores (**logits**) over the entire vocabulary (~50k–150k tokens), converted to probabilities via **Softmax**.
- **`temperature` (`0.0` to `2.0`)**: Scales logits before Softmax (`logits / T`).
  - `T = 0` (greedy): Picks highest-probability token -> deterministic (best for JSON extraction, SQL generation, classification, tool calls!).
  - `T = 0.7–1.0`: Diverse, natural prose (chatbots, creative writing).
- **`top_p` (Nucleus Sampling, e.g. `0.9`)**: Keeps only the smallest set of top tokens whose cumulative probability reaches `p`, cutting off the garbage tail. (Usually tune *either* `temperature` OR `top_p`, not both aggressively.)
- **`top_k`**: Hard-caps candidates to the top `k` tokens.

---

## 4. Embeddings & Vector Similarity Math
An **embedding model** maps text into a dense floating-point vector $\mathbf{v} \in \mathbb{R}^d$ (e.g., `d = 768`, `1536`, `3072`) where semantic meaning becomes geometric closeness.

- **Cosine Similarity**: Measures angle between two vectors ($\in [-1, 1]$), ignoring length:
  $$\text{cos}(\mathbf{a}, \mathbf{b}) = \frac{\mathbf{a} \cdot \mathbf{b}}{\|\mathbf{a}\| \|\mathbf{b}\|}$$
- **Dot Product**: Faster if vectors are already **L2-normalized** ($\|\mathbf{v}\| = 1$), because then $\text{cos}(\mathbf{a}, \mathbf{b}) = \mathbf{a} \cdot \mathbf{b}$!
- **L2 (Euclidean) Distance**: Measures straight-line distance $\|\mathbf{a} - \mathbf{b}\|$. On unit-normalized vectors, minimizing L2 distance gives the **exact same ranking** as maximizing cosine similarity!

---

## 5. Prompt Engineering vs. RAG vs. Fine-Tuning (Interview Decision Matrix)

| Approach | Best When | Cost / Speed to Ship | Avoid When |
| :--- | :--- | :--- | :--- |
| **Prompt Engineering + Few-Shot** | Output format, tone, reasoning steps (CoT), classification | Minutes, `$0` training | Needs private/fresh facts not in prompt |
| **RAG (Retrieval-Augmented Generation)** | Dynamic/private/verifiable knowledge (company docs, scriptures, user data, citations) | Hours–days, easy updates (just upsert docs!) | Teaching a completely new coding style/domain syntax |
| **Fine-Tuning (SFT / LoRA / QLoRA)** | Consistent strict style/tone, ultra-low-latency small model mimicking a large model (distillation), domain-specific tool syntax | Days–weeks, needs curated eval dataset | **Injecting frequently changing facts** (fine-tuning does NOT reliably store facts or eliminate hallucinations!) |
