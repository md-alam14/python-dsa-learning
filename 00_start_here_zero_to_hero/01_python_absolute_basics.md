# 00. Start Here: Absolute Beginner Python & Big-O From Zero

If you are completely new to Python or algorithmic thinking, start **right here** before opening Module `01`.

---

## 1. Python Setup & Workflow (`venv`, `pip`, Running Files)

Always isolate each project's libraries inside a virtual environment so packages never clash:

```bash
python3 -m venv .venv          # Create isolated Python environment in .venv/
source .venv/bin/activate      # Activate it on Linux/macOS
pip install -r requirements.txt
python3 my_script.py           # Run any Python file
```

---

## 2. Core Syntax in 5 Minutes

- **Printing & f-strings**: `name = "Nafish"; print(f"Hi {name}, 2+2={2+2}")`
- **Indentation defines blocks** (4 spaces — never mix tabs and spaces).
- **Conditionals**: `if score >= 90: ... elif score >= 75: ... else: ...`
- **Loops**:
  - `for x in [10, 20, 30]:` iterates values directly.
  - `for i in range(5):` generates `0, 1, 2, 3, 4`.
  - `while count > 0:` repeats until condition becomes `False`.
- **Functions**:
  ```python
  def greet(name: str) -> str:
      return f"Hello, {name}"
  ```
- **Files & JSON** (every backend engineer uses this daily):
  ```python
  import json
  with open("data.json", "w", encoding="utf-8") as f:
      json.dump({"user": "nafish"}, f)
  with open("data.json", "r", encoding="utf-8") as f:
      data = json.load(f)
  ```
- **Regex (`re`)**: `re.findall(r"\d+", "order 42 item 7")` -> `["42", "7"]`.

---

## 3. What Is Big-O Complexity? (Plain-English Intuition)

Big-O does **not** measure seconds (which depend on CPU speed). It measures **how fast the number of steps grows as input size `N` grows**.

| Big-O | Name | Real-Life Analogy | If `N = 1,000,000` |
| :--- | :--- | :--- | :--- |
| **`O(1)`** | Constant | Checking array index `arr[5]` or dict lookup `d["key"]` | **1 step** |
| **`O(log N)`** | Logarithmic | Binary search in a phonebook (cut in half every guess!) | **~20 steps** |
| **`O(N)`** | Linear | Reading every item in a list once | **1,000,000 steps** |
| **`O(N log N)`** | Linearithmic | Sorting a deck of cards (`nums.sort()`) | **~20,000,000 steps** |
| **`O(N^2)`** | Quadratic | Nested `for` loop comparing every pair `(i, j)` | **1,000,000,000,000 steps (TOO SLOW!)** |
| **`O(2^N)`** | Exponential | Trying every subset (`include / exclude` per item) | **Explodes past `N = 25`** |

### Space Complexity Rule
- Count **extra** memory your algorithm allocates (`set`, `dict`, `dp` array, and recursion call stack frames!).
- Example: Looping with two integer variables `l, r` uses `O(1)` extra space. Storing a `seen` set of `N` elements uses `O(N)` space.
