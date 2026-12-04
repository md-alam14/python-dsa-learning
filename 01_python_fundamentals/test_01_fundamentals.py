"""Runnable exercises & tests for Module 01: Python Fundamentals."""  # _purpose: Module docstring describing this beginner-friendly test suite.

import copy  # _purpose: Import Python's built-in copy module so we can compare shallow vs deep copying.
import unittest  # _purpose: Import Python's built-in unit testing framework to verify every concept.


def append_safe(item, bucket=None):  # _purpose: Define a function with `None` as default so we avoid sharing one mutable list across calls.
    if bucket is None:  # _purpose: Check whether the caller omitted `bucket` (or passed `None`).
        bucket = []  # _purpose: Create a brand-new empty list inside THIS call's local scope.
    bucket.append(item)  # _purpose: Add `item` to the end of `bucket` in O(1) amortized time.
    return bucket  # _purpose: Return the list back to the caller.


def make_multipliers_fixed(n: int):  # _purpose: Build `n` multiplier functions without falling into the loop closure trap.
    return [lambda x, i=i: x * i for i in range(n)]  # _purpose: `i=i` freezes the current loop value of `i` as a default argument for each lambda.


def trunc_div(a: int, b: int) -> int:  # _purpose: Divide two integers and truncate toward zero (like C++/Java), instead of Python's floor division.
    """Truncate toward zero (unlike Python's // which floors toward -inf)."""  # _purpose: Docstring explaining the difference between `//` and `int(a / b)`.
    return int(a / b)  # _purpose: `a / b` performs true float division; `int(...)` drops the decimal part toward zero.


class HashablePoint:  # _purpose: Define a custom 2D point class that can safely live inside a `set` or be a `dict` key.
    """Properly implements __eq__ and __hash__ using immutable coordinates."""  # _purpose: Explain the class contract: value equality must match hash equality.

    def __init__(self, x: int, y: int) -> None:  # _purpose: Constructor called when creating `HashablePoint(x, y)`.
        self._x = x  # _purpose: Store `x` in a private-by-convention attribute so callers don't mutate it accidentally.
        self._y = y  # _purpose: Store `y` in a private-by-convention attribute to keep the hash stable.

    @property  # _purpose: Expose `x` as a read-only attribute (getter only, no setter).
    def x(self) -> int:  # _purpose: Define the getter method for `point.x`.
        return self._x  # _purpose: Return the internal `_x` coordinate.

    @property  # _purpose: Expose `y` as a read-only attribute (getter only, no setter).
    def y(self) -> int:  # _purpose: Define the getter method for `point.y`.
        return self._y  # _purpose: Return the internal `_y` coordinate.

    def __eq__(self, other: object) -> bool:  # _purpose: Tell Python how `p1 == p2` should compare two objects.
        if not isinstance(other, HashablePoint):  # _purpose: Guard against comparing a Point with an unrelated type like `int` or `str`.
            return NotImplemented  # _purpose: Let Python try `other.__eq__(self)` or fall back to `False`.
        return (self._x, self._y) == (other._x, other._y)  # _purpose: Two points are equal when both `x` and `y` match.

    def __hash__(self) -> int:  # _purpose: Tell Python how to compute a hash integer for `set`/`dict` bucket lookup.
        return hash((self._x, self._y))  # _purpose: Hash an immutable tuple of `(x, y)` so equal points always share the same hash.


class TestFundamentals(unittest.TestCase):  # _purpose: Group all Module 01 verification tests in a `TestCase` subclass.
    def test_mutable_default_fix(self):  # _purpose: Test that calling `append_safe` twice creates two separate lists.
        first = append_safe(1)  # _purpose: First call with default `bucket=None` creates `[1]`.
        second = append_safe(2)  # _purpose: Second call creates its own fresh list `[2]`, not `[1, 2]`.
        self.assertEqual(first, [1])  # _purpose: Verify the first call's list was not polluted.
        self.assertEqual(second, [2])  # _purpose: Verify the second call received a clean list.
        self.assertIsNot(first, second)  # _purpose: Verify `first` and `second` are two distinct objects in memory.

    def test_shallow_vs_deep_copy(self):  # _purpose: Demonstrate how shallow copy shares inner lists while deep copy clones everything.
        original = [[1, 2], [3, 4]]  # _purpose: Create a nested 2D list (outer list holding references to two inner lists).
        shallow = original[:]  # _purpose: Slice `[:]` creates a new outer list, but still points to the SAME inner lists.
        deep = copy.deepcopy(original)  # _purpose: Recursively clone both outer and inner lists so nothing is shared.

        shallow[0][0] = 99  # _purpose: Mutate the inner list through `shallow`; this also affects `original`!
        self.assertEqual(original[0][0], 99)  # _purpose: Confirm `original` saw the mutation because inner lists were shared.
        self.assertEqual(deep[0][0], 1)  # _purpose: Confirm `deep` stayed `1` because its inner lists were independent copies.

    def test_cyclic_deepcopy(self):  # _purpose: Prove `deepcopy` does not infinite-loop on self-referencing containers.
        node = []  # _purpose: Create an empty list.
        node.append(node)  # _purpose: Make the list contain a reference to itself (a cycle!).
        cloned = copy.deepcopy(node)  # _purpose: `deepcopy` uses an internal `memo` dict keyed by `id(obj)` to break cycles.
        self.assertIsNot(cloned, node)  # _purpose: Confirm `cloned` is a brand-new object at a different memory address.
        self.assertIs(cloned[0], cloned)  # _purpose: Confirm `cloned[0]` points to `cloned` itself, preserving the cycle structure.

    def test_closure_early_binding(self):  # _purpose: Verify each lambda kept its own loop value `0, 1, 2, 3`.
        mults = make_multipliers_fixed(4)  # _purpose: Create 4 multiplier functions for `i = 0, 1, 2, 3`.
        self.assertEqual([fn(10) for fn in mults], [0, 10, 20, 30])  # _purpose: Call each with `10` and confirm distinct multipliers.

    def test_nonlocal_counter(self):  # _purpose: Show how `nonlocal` lets an inner function update a variable in an enclosing function.
        def count_calls():  # _purpose: Outer factory function holding the `count` state.
            count = 0  # _purpose: Initialize call counter in the enclosing (E of LEGB) scope.

            def inc():  # _purpose: Inner closure function that increments and returns `count`.
                nonlocal count  # _purpose: Tell Python `count` belongs to `count_calls`, not a new local variable in `inc`.
                count += 1  # _purpose: Safely mutate the enclosing `count` variable.
                return count  # _purpose: Return the updated count.

            return inc  # _purpose: Return the inner function (carrying its closure cell for `count`).

        counter = count_calls()  # _purpose: Instantiate a stateful counter closure.
        self.assertEqual(counter(), 1)  # _purpose: First invocation increments `count` from 0 to 1.
        self.assertEqual(counter(), 2)  # _purpose: Second invocation remembers state and increments to 2.

    def test_floor_vs_trunc_division(self):  # _purpose: Verify negative division behavior difference between `//` and `trunc_div`.
        self.assertEqual(-3 // 2, -2)  # _purpose: `-1.5` floors down toward negative infinity -> `-2`.
        self.assertEqual(trunc_div(-3, 2), -1)  # _purpose: `-1.5` truncated toward zero -> `-1`.
        self.assertEqual(trunc_div(3, -2), -1)  # _purpose: `-1.5` truncated toward zero -> `-1`.

    def test_tuple_iadd_trap(self):  # _purpose: Demonstrate the classic `t[0] += [2]` partial-mutation trap.
        t = ([1],)  # _purpose: Create a 1-element tuple holding a mutable list `[1]`.
        with self.assertRaises(TypeError):  # _purpose: Expect `TypeError` because tuples do not allow `t[0] = ...` reassignment.
            t[0] += [2]  # _purpose: Step 1: `list.__iadd__` mutates `[1]` to `[1, 2]`; Step 2: assigning back to `t[0]` raises `TypeError`!
        self.assertEqual(t[0], [1, 2])  # _purpose: Even though `TypeError` was raised, the inner list WAS still mutated!

    def test_hashable_point_in_set_and_dict(self):  # _purpose: Test `HashablePoint` equality and set lookup.
        p1 = HashablePoint(1, 2)  # _purpose: Create first point at `(1, 2)`.
        p2 = HashablePoint(1, 2)  # _purpose: Create a second distinct object with the same coordinates `(1, 2)`.
        self.assertEqual(p1, p2)  # _purpose: Confirm `__eq__` considers them equal by value.
        self.assertEqual(hash(p1), hash(p2))  # _purpose: Confirm equal objects produce identical hashes.
        seen = {p1}  # _purpose: Insert `p1` into a hash set.
        self.assertIn(p2, seen)  # _purpose: Confirm `p2 in seen` is `True` because both hash and equality match.


if __name__ == "__main__":  # _purpose: Run the unit tests only when this file is executed directly.
    unittest.main()  # _purpose: Discover and execute all `test_*` methods in this file.
