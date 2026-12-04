"""Runnable exercises & tests for Module 02: Intermediate Python."""  # _purpose: Module docstring for intermediate Python concepts.

from contextlib import contextmanager  # _purpose: Decorator that turns a `yield` generator into a `with`-statement context manager.
from dataclasses import dataclass, field  # _purpose: Helpers to auto-generate boilerplate (`__init__`, `__repr__`, `__eq__`) and safe defaults.
import functools  # _purpose: Provides `@wraps` so decorators keep the original function's name and docstring.
from typing import Protocol  # _purpose: Enables structural subtyping ("duck typing" checked statically without inheritance).
import unittest  # _purpose: Standard library test runner.


@dataclass(frozen=True, slots=True, order=True)  # _purpose: Make `Job` immutable (hashable), memory-compact (`slots`), and sortable (`<`, `>`).
class Job:  # _purpose: Represent a prioritized background job.
    priority: int  # _purpose: First field used for ordering (`order=True` compares fields top-to-bottom).
    name: str  # _purpose: Second field used to break ties in ordering.
    tags: tuple[str, ...] = field(default_factory=tuple, compare=False)  # _purpose: Default empty tuple; excluded from `<` and `==` comparisons.


class Serializer(Protocol):  # _purpose: Define a structural interface: any class with `.serialize() -> str` satisfies it.
    def serialize(self) -> str: ...  # _purpose: Method signature required by the `Serializer` protocol.


class JsonUser:  # _purpose: Notice this class does NOT inherit from `Serializer`, yet matches its shape.
    def __init__(self, username: str) -> None:  # _purpose: Store username on the instance.
        self.username = username  # _purpose: Save `username` attribute.

    def serialize(self) -> str:  # _purpose: Implement the exact method required by `Serializer`.
        return f'{{"username": "{self.username}"}}'  # _purpose: Return a JSON-formatted string containing `username`.


def export_item(item: Serializer) -> str:  # _purpose: Accept any object matching the `Serializer` protocol.
    return item.serialize()  # _purpose: Call `.serialize()` polymorphically.


def count_calls(fn):  # _purpose: Define a decorator that counts how many times `fn` is invoked.
    @functools.wraps(fn)  # _purpose: Copy `__name__`, `__doc__`, and annotations from `fn` onto `wrapper`.
    def wrapper(*args, **kwargs):  # _purpose: Accept any positional and keyword arguments so the decorator works on any function.
        wrapper.calls += 1  # _purpose: Increment the call counter stored as an attribute on `wrapper`.
        return fn(*args, **kwargs)  # _purpose: Forward all arguments to the original function and return its result.

    wrapper.calls = 0  # _purpose: Initialize the counter attribute to 0 when `@count_calls` wraps `fn`.
    return wrapper  # _purpose: Return the wrapped function to replace `fn`.


@count_calls  # _purpose: Syntactic sugar equivalent to `add = count_calls(add)`.
def add(a: int, b: int) -> int:  # _purpose: Simple function being decorated.
    """Add two ints."""  # _purpose: Docstring we expect `@functools.wraps` to preserve.
    return a + b  # _purpose: Return the sum of `a` and `b`.


@contextmanager  # _purpose: Convert this generator into a context manager usable with `with`.
def transaction_log(log: list[str]):  # _purpose: Simulate DB begin/commit/rollback lifecycle on a list.
    log.append("begin")  # _purpose: Runs on `__enter__` (before the `with` block body).
    try:  # _purpose: Guard the `yield` so we catch exceptions thrown inside the `with` block.
        yield log  # _purpose: Pause here and hand `log` to the `as` variable; resume after the `with` block exits.
        log.append("commit")  # _purpose: Runs only if the `with` block finished without raising an exception.
    except Exception:  # _purpose: Catch any exception raised inside the `with` block.
        log.append("rollback")  # _purpose: Record rollback cleanup before letting the error escape.
        raise  # _purpose: Re-raise the original exception so callers aren't silently misled.


class A:  # _purpose: Root base class in a diamond inheritance hierarchy.
    def trace(self):  # _purpose: Base method returning `["A"]`.
        return ["A"]  # _purpose: End of the MRO cooperative chain.


class B(A):  # _purpose: Left branch inheriting from `A`.
    def trace(self):  # _purpose: Override `trace` while cooperatively calling `super()`.
        return ["B"] + super().trace()  # _purpose: `super()` calls the NEXT class in `type(self).__mro__` (not necessarily `A`!).


class C(A):  # _purpose: Right branch inheriting from `A`.
    def trace(self):  # _purpose: Override `trace` while cooperatively calling `super()`.
        return ["C"] + super().trace()  # _purpose: Delegates to the next class in MRO (`A` when called from `D`).


class D(B, C):  # _purpose: Diamond class inheriting from `B` first, then `C`.
    def trace(self):  # _purpose: Starts the cooperative `super()` chain along MRO `[D, B, C, A, object]`.
        return ["D"] + super().trace()  # _purpose: Calls `B.trace()`, which calls `C.trace()`, which calls `A.trace()`.


def gen_tree_preorder(node):  # _purpose: Lazily yield values from a binary tree represented as `(val, left, right)`.
    """Yield values from nested tuple tree (val, left, right) lazily."""  # _purpose: Explain recursive generator pattern.
    if node is None:  # _purpose: Base case: empty subtree yields nothing and returns.
        return  # _purpose: Stop this recursive generator branch.
    val, left, right = node  # _purpose: Unpack current node value and its left/right child tuples.
    yield val  # _purpose: Emit root value first (pre-order).
    yield from gen_tree_preorder(left)  # _purpose: Delegate cleanly to yield all values from the left subtree.
    yield from gen_tree_preorder(right)  # _purpose: Delegate cleanly to yield all values from the right subtree.


class TestIntermediate(unittest.TestCase):  # _purpose: Test suite verifying intermediate Python concepts.
    def test_mro_c3_linearization(self):  # _purpose: Verify diamond inheritance follows C3 MRO `[D, B, C, A]`.
        self.assertEqual(D().trace(), ["D", "B", "C", "A"])  # _purpose: Confirm `super()` visits `B`, then sibling `C`, then shared base `A` once.
        self.assertEqual([cls.__name__ for cls in D.__mro__[:4]], ["D", "B", "C", "A"])  # _purpose: Inspect `D.__mro__` directly.

    def test_frozen_slotted_dataclass(self):  # _purpose: Test ordering, hashing, and immutability of `@dataclass(frozen=True, slots=True)`.
        j1 = Job(1, "high", ("ops",))  # _purpose: Create priority-1 job.
        j2 = Job(2, "low")  # _purpose: Create priority-2 job with default empty tags.
        self.assertLess(j1, j2)  # _purpose: Priority 1 compares less than priority 2.
        self.assertEqual(len({j1, Job(1, "high", ("other",))}), 1)  # _purpose: Same `(priority, name)` hashes equal because `tags` has `compare=False`.
        with self.assertRaises(Exception):  # _purpose: Confirm frozen dataclass forbids attribute reassignment.
            j1.priority = 5  # type: ignore[misc]  # _purpose: Attempt to mutate frozen attribute -> raises `FrozenInstanceError`.

    def test_decorator_preserves_metadata(self):  # _purpose: Verify `@functools.wraps` preserved metadata and counting works.
        self.assertEqual(add.__name__, "add")  # _purpose: Function name is still `"add"`, not `"wrapper"`.
        self.assertEqual(add.__doc__, "Add two ints.")  # _purpose: Original docstring was preserved.
        self.assertEqual(add(2, 3), 5)  # _purpose: First call returns 5 and increments counter to 1.
        self.assertEqual(add(4, 1), 5)  # _purpose: Second call returns 5 and increments counter to 2.
        self.assertEqual(add.calls, 2)  # _purpose: Verify total invocation count is 2.

    def test_yield_from_generator(self):  # _purpose: Test lazy pre-order generator traversal.
        tree = (1, (2, None, None), (3, (4, None, None), None))  # _purpose: Build a small 4-node tree with nested tuples.
        self.assertEqual(list(gen_tree_preorder(tree)), [1, 2, 3, 4])  # _purpose: Consume generator into a list and verify pre-order sequence.

    def test_context_manager_commit_and_rollback(self):  # _purpose: Test both normal commit and exception rollback paths.
        ok_log: list[str] = []  # _purpose: Track events for the happy-path transaction.
        with transaction_log(ok_log):  # _purpose: Enter context manager (appends `"begin"`).
            ok_log.append("work")  # _purpose: Simulate work inside the transaction.
        self.assertEqual(ok_log, ["begin", "work", "commit"])  # _purpose: Exiting cleanly appends `"commit"`.

        fail_log: list[str] = []  # _purpose: Track events for the failing transaction.
        with self.assertRaises(RuntimeError):  # _purpose: Expect the `RuntimeError` to propagate after rollback.
            with transaction_log(fail_log):  # _purpose: Enter context manager (appends `"begin"`).
                fail_log.append("work")  # _purpose: Simulate partial work before crash.
                raise RuntimeError("boom")  # _purpose: Trigger an error inside the `with` block.
        self.assertEqual(fail_log, ["begin", "work", "rollback"])  # _purpose: Confirm `"rollback"` ran instead of `"commit"`.

    def test_protocol_structural_typing(self):  # _purpose: Test structural typing with `Serializer` protocol.
        self.assertEqual(export_item(JsonUser("nafish")), '{"username": "nafish"}')  # _purpose: `JsonUser` works seamlessly without inheriting from `Serializer`.


if __name__ == "__main__":  # _purpose: Standard entry point check.
    unittest.main()  # _purpose: Run all tests in this module.
