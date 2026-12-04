"""Discover and run all test suites across /home/nafish/python-dsa-learning."""  # _purpose: Unified test runner script for every Python module in this repo.

import importlib.util  # _purpose: Allows loading `.py` files by filesystem path even without `__init__.py` packages.
from pathlib import Path  # _purpose: Cross-platform object-oriented path handling.
import sys  # _purpose: Provides `sys.modules` registry where dynamically imported modules must be registered.
import unittest  # _purpose: Standard test loader and runner.


def main() -> int:  # _purpose: Load every `.py` file (except this runner) and execute its `unittest` cases.
    root = Path(__file__).resolve().parent  # _purpose: Locate the root learning directory containing this script.
    loader = unittest.TestLoader()  # _purpose: Create loader to extract `TestCase` subclasses from each module.
    suite = unittest.TestSuite()  # _purpose: Aggregate all discovered tests into a single suite.

    for idx, py_file in enumerate(sorted(root.rglob("*.py"))):  # _purpose: Recursively find all `.py` files in deterministic sorted order.
        if py_file == Path(__file__).resolve():  # _purpose: Skip `run_all_tests.py` itself to avoid infinite recursion.
            continue  # _purpose: Move to next file.
        module_name = f"learning_mod_{idx}_{py_file.stem}"  # _purpose: Generate a unique module name so two `solutions.py` files don't collide.
        spec = importlib.util.spec_from_file_location(module_name, py_file)  # _purpose: Create an import spec pointing to `py_file`.
        if spec and spec.loader:  # _purpose: Ensure a valid spec and loader were created.
            mod = importlib.util.module_from_spec(spec)  # _purpose: Allocate an empty module object.
            sys.modules[module_name] = mod  # _purpose: Register module before execution (required by `dataclasses` and `unittest`).
            spec.loader.exec_module(mod)  # _purpose: Execute the Python file's definitions and classes.
            suite.addTests(loader.loadTestsFromModule(mod))  # _purpose: Collect all unit tests defined inside `mod`.

    result = unittest.TextTestRunner(verbosity=2).run(suite)  # _purpose: Run every test with verbose per-test output.
    return 0 if result.wasSuccessful() else 1  # _purpose: Return exit code 0 on all pass, 1 on any failure (CI-friendly).


if __name__ == "__main__":  # _purpose: Run `main()` only when executed directly as a script.
    raise SystemExit(main())  # _purpose: Exit process with the test suite's status code.
