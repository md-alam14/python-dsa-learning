"""Module 00: Absolute Beginner Python (Files, JSON, Regex, Functions, Big-O)."""  # _purpose: Beginner-friendly runnable Python basics with line-by-line explanations.

import json  # _purpose: Built-in library for converting Python dicts/lists to JSON text and back.
import re  # _purpose: Built-in regular expressions library for pattern extraction and validation.
import tempfile  # _purpose: Creates temporary files/directories safely without cluttering your workspace.
from pathlib import Path  # _purpose: Modern object-oriented filesystem path helper.
import unittest  # _purpose: Built-in unit testing framework.


def summarize_scores(scores: list[int]) -> dict[str, float | int]:  # _purpose: Demonstrate loops, conditionals, and dict return in O(N) time.
    if not scores:  # _purpose: Handle empty list cleanly instead of crashing with ZeroDivisionError.
        return {"count": 0, "max": 0, "avg": 0.0}  # _purpose: Safe default summary for empty input.
    best = scores[0]  # _purpose: Initialize running maximum to the first score (works for negative numbers too!).
    total = 0  # _purpose: Accumulate sum of all scores.
    for s in scores:  # _purpose: Visit every score once -> O(N) linear time.
        total += s  # _purpose: Add current score to running total.
        if s > best:  # _purpose: Check if current score beats the best seen so far.
            best = s  # _purpose: Update running maximum.
    return {"count": len(scores), "max": best, "avg": total / len(scores)}  # _purpose: Return computed summary dictionary.


def extract_order_ids(log_text: str) -> list[int]:  # _purpose: Extract numeric order IDs from log lines using regex.
    matches = re.findall(r"order_id=(\d+)", log_text)  # _purpose: `\d+` captures one or more digits after `order_id=`.
    return [int(m) for m in matches]  # _purpose: Convert captured digit strings into integers using a list comprehension.


def save_and_load_json(filepath: Path, payload: dict[str, object]) -> dict[str, object]:  # _purpose: Write dict as JSON file and read it back.
    with filepath.open("w", encoding="utf-8") as f:  # _purpose: `with` guarantees file closes automatically even if an error occurs.
        json.dump(payload, f)  # _purpose: Serialize Python dict `payload` to JSON text in file `f`.
    with filepath.open("r", encoding="utf-8") as f:  # _purpose: Re-open file in read mode.
        return json.load(f)  # _purpose: Parse JSON text back into a Python dictionary.


class TestAbsoluteBasics(unittest.TestCase):  # _purpose: Verify every beginner example works as documented.
    def test_summarize_scores(self):  # _purpose: Test normal and empty score lists.
        self.assertEqual(summarize_scores([80, 95, 75]), {"count": 3, "max": 95, "avg": 250 / 3})  # _purpose: Check normal stats.
        self.assertEqual(summarize_scores([]), {"count": 0, "max": 0, "avg": 0.0})  # _purpose: Check empty guard.

    def test_extract_order_ids(self):  # _purpose: Test regex extraction from multi-line log string.
        logs = "INFO order_id=104 paid\nWARN retry\nINFO order_id=998 paid"  # _purpose: Sample multi-line log text.
        self.assertEqual(extract_order_ids(logs), [104, 998])  # _purpose: Expect `[104, 998]`.

    def test_json_roundtrip(self):  # _purpose: Test writing and reading JSON safely in a temp folder.
        with tempfile.TemporaryDirectory() as tmpdir:  # _purpose: Temp directory auto-deletes when block exits.
            path = Path(tmpdir) / "sample.json"  # _purpose: Build path inside temp directory.
            data = {"name": "Nafish", "skills": ["Python", "NestJS"]}  # _purpose: Sample dictionary payload.
            self.assertEqual(save_and_load_json(path, data), data)  # _purpose: Confirm loaded JSON matches original dict.


if __name__ == "__main__":  # _purpose: Direct script execution guard.
    unittest.main()  # _purpose: Run all Module 00 tests.
