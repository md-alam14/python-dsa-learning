"""Runnable exercises & tests for Module 03: Advanced Python & Internals."""  # _purpose: Module docstring for CPython internals, descriptors, and concurrency.

import asyncio  # _purpose: Python's built-in async/await event loop library for high-concurrency I/O.
import gc  # _purpose: Interface to CPython's cyclic garbage collector.
import threading  # _purpose: OS-level threads and synchronization primitives (`Lock`, `RLock`, etc.).
import unittest  # _purpose: Standard test framework.
import weakref  # _purpose: Create references that do NOT keep an object alive in memory.


class PositiveInt:  # _purpose: Data descriptor (like a reusable `@property`) enforcing positive integer validation.
    """Data descriptor enforcing positive integer values."""  # _purpose: Class docstring explaining descriptor behavior.

    def __set_name__(self, owner, name):  # _purpose: Automatically called by Python when the class body finishes; tells us the attribute name.
        self.private_name = f"_{name}"  # _purpose: Derive backing field name (e.g. `"quantity"` -> `"_quantity"`) on each instance.

    def __get__(self, instance, owner=None):  # _purpose: Triggered whenever `obj.quantity` or `Order.quantity` is read.
        if instance is None:  # _purpose: Accessed on the class itself (`Order.quantity`), not an instance.
            return self  # _purpose: Standard descriptor convention: return the descriptor object itself.
        return getattr(instance, self.private_name)  # _purpose: Fetch the validated backing value from the instance.

    def __set__(self, instance, value):  # _purpose: Triggered whenever `obj.quantity = value` is assigned (including inside `__init__`).
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:  # _purpose: Reject non-ints, booleans (since `bool` subclasses `int`!), and `<= 0`.
            raise ValueError(f"{self.private_name[1:]} must be a positive int")  # _purpose: Fail fast with a descriptive error naming the field.
        setattr(instance, self.private_name, value)  # _purpose: Store the validated integer in `instance._<name>`.


class Order:  # _purpose: Domain model using the `PositiveInt` descriptor on two fields without repeating validation code.
    quantity = PositiveInt()  # _purpose: Class attribute descriptor managing `order.quantity`.
    price_cents = PositiveInt()  # _purpose: Class attribute descriptor managing `order.price_cents`.

    def __init__(self, quantity: int, price_cents: int) -> None:  # _purpose: Initialize an Order; assignments invoke `PositiveInt.__set__`.
        self.quantity = quantity  # _purpose: Triggers `PositiveInt.__set__` for `quantity`.
        self.price_cents = price_cents  # _purpose: Triggers `PositiveInt.__set__` for `price_cents`.


class PluginBase:  # _purpose: Base class that auto-registers subclasses using `__init_subclass__` (no metaclass needed!).
    registry: dict[str, type["PluginBase"]] = {}  # _purpose: Shared registry mapping plugin names to subclass types.

    def __init_subclass__(cls, *, plugin_name: str | None = None, **kwargs):  # _purpose: Hook automatically invoked whenever a class inherits from `PluginBase`.
        super().__init_subclass__(**kwargs)  # _purpose: Cooperate with `object.__init_subclass__` or other mixins.
        if plugin_name is not None:  # _purpose: Register only subclasses that declare a `plugin_name=...` keyword argument.
            PluginBase.registry[plugin_name] = cls  # _purpose: Store `plugin_name -> cls` in the global plugin registry.


class RedisPlugin(PluginBase, plugin_name="redis"):  # _purpose: Subclassing immediately triggers `PluginBase.__init_subclass__(plugin_name="redis")`.
    pass  # _purpose: No body needed; registration already happened at class definition time.


class SlottedNode:  # _purpose: Memory-optimized class using `__slots__` instead of a per-instance `__dict__`.
    __slots__ = ("val", "next", "__weakref__")  # _purpose: Fixed C pointer slots; `"__weakref__"` opts in to `weakref.ref()` support.

    def __init__(self, val: int) -> None:  # _purpose: Initialize slotted node.
        self.val = val  # _purpose: Stored in slot 0 (no hash table lookup!).
        self.next = None  # _purpose: Stored in slot 1.


class TestAdvancedPython(unittest.TestCase):  # _purpose: Test suite for advanced Python internals.
    def test_descriptor_validation(self):  # _purpose: Verify descriptor enforces positive ints and rejects `bool`.
        order = Order(3, 500)  # _purpose: Valid order passes descriptor checks.
        self.assertEqual(order.quantity, 3)  # _purpose: Triggers `PositiveInt.__get__` and returns 3.
        with self.assertRaises(ValueError):  # _purpose: Negative quantity must fail.
            Order(-1, 500)  # _purpose: Triggers `ValueError` inside `__set__`.
        with self.assertRaises(ValueError):  # _purpose: `True` is an `int` subclass (`isinstance(True, int) == True`), so ensure we explicitly reject it!
            order.price_cents = True  # type: ignore[assignment]  # _purpose: Triggers `ValueError`.

    def test_init_subclass_registration(self):  # _purpose: Confirm `RedisPlugin` was auto-registered without writing manual registration code.
        self.assertIn("redis", PluginBase.registry)  # _purpose: Check `"redis"` key exists.
        self.assertIs(PluginBase.registry["redis"], RedisPlugin)  # _purpose: Confirm it maps to the exact `RedisPlugin` class.

    def test_slots_no_dict_and_weakref(self):  # _purpose: Verify `__slots__` eliminates `__dict__` and `weakref` allows GC reclamation.
        node = SlottedNode(42)  # _purpose: Allocate a slotted instance.
        self.assertFalse(hasattr(node, "__dict__"))  # _purpose: Confirm no per-instance `__dict__` was allocated (saves ~50% RAM).
        ref = weakref.ref(node)  # _purpose: Hold a weak reference (does NOT increase `ob_refcnt`).
        self.assertIs(ref(), node)  # _purpose: While `node` is alive, calling `ref()` returns `node`.
        del node  # _purpose: Drop the only strong reference so `ob_refcnt` hits 0.
        gc.collect()  # _purpose: Ensure garbage collection completes.
        self.assertIsNone(ref())  # _purpose: Weak reference now returns `None` because the object was freed.

    def test_thread_safe_counter(self):  # _purpose: Show why `Lock` prevents lost updates across threads even under the GIL.
        lock = threading.Lock()  # _purpose: Create a mutual-exclusion lock protecting `counter["val"]`.
        counter = {"val": 0}  # _purpose: Shared mutable state across threads.

        def worker():  # _purpose: Function executed concurrently by 4 OS threads.
            for _ in range(1000):  # _purpose: Perform 1000 increments per thread.
                with lock:  # _purpose: Acquire lock before read-modify-write so `+= 1` cannot interleave.
                    counter["val"] += 1  # _purpose: Safely read, add 1, and store back.

        threads = [threading.Thread(target=worker) for _ in range(4)]  # _purpose: Spawn 4 threads.
        for t in threads:  # _purpose: Start all 4 threads.
            t.start()  # _purpose: Begin OS thread execution.
        for t in threads:  # _purpose: Wait for all threads to finish before asserting.
            t.join()  # _purpose: Block main thread until `t` terminates.
        self.assertEqual(counter["val"], 4000)  # _purpose: Exact 4000 proves zero race-condition lost updates.

    def test_asyncio_semaphore_bounded_gather(self):  # _purpose: Demonstrate bounding async concurrency with `asyncio.Semaphore`.
        async def run():  # _purpose: Async entry coroutine executed via `asyncio.run`.
            sem = asyncio.Semaphore(2)  # _purpose: Allow at most 2 tasks inside the critical I/O section at once.
            active = 0  # _purpose: Track current number of concurrent running tasks.
            max_active = 0  # _purpose: Track peak concurrency observed.

            async def task(i: int) -> int:  # _purpose: Simulated async I/O task.
                nonlocal active, max_active  # _purpose: Allow updating outer tracking counters.
                async with sem:  # _purpose: Wait until one of the 2 semaphore permits is available.
                    active += 1  # _purpose: Record task entering active I/O.
                    max_active = max(max_active, active)  # _purpose: Update observed peak concurrency.
                    await asyncio.sleep(0.005)  # _purpose: Yield control to event loop for 5ms (non-blocking).
                    active -= 1  # _purpose: Record task leaving active I/O before releasing permit.
                return i * 2  # _purpose: Return computed result.

            results = await asyncio.gather(*(task(i) for i in range(6)))  # _purpose: Launch 6 tasks concurrently; semaphore caps active ones to 2.
            return results, max_active  # _purpose: Return both collected results and peak concurrency.

        results, max_active = asyncio.run(run())  # _purpose: Boot event loop, run `run()`, and close loop cleanly.
        self.assertEqual(results, [0, 2, 4, 6, 8, 10])  # _purpose: Confirm `gather` preserves input order of results.
        self.assertLessEqual(max_active, 2)  # _purpose: Confirm semaphore prevented >2 tasks running simultaneously.


if __name__ == "__main__":  # _purpose: Direct script execution guard.
    unittest.main()  # _purpose: Run all tests in this module.
