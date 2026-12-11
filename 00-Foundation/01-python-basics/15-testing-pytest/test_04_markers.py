"""
Topic: Markers
--------------
Markers attach labels/behaviour to tests:

| Marker                                  | Effect                                      |
|-----------------------------------------|---------------------------------------------|
| @pytest.mark.skip(reason=...)           | never run                                   |
| @pytest.mark.skipif(condition, reason=) | skip when condition is True                 |
| @pytest.mark.xfail(reason=...)          | expected to fail (known bug); reported as x |
| @pytest.mark.slow  (custom)             | your own label; select with -m              |

Custom markers must be registered in pytest.ini.

Run:  pytest test_04_markers.py -v -rs
      pytest -m "not slow"        (skip slow tests)
"""

import sys
import time

import pytest

from calculator import divide


@pytest.mark.skip(reason="feature not implemented yet")
def test_future_feature():
    assert False


@pytest.mark.skipif(sys.platform != "win32", reason="Windows-only behaviour")
def test_windows_path_separator():
    import os
    assert os.sep == "\\"


@pytest.mark.skipif(sys.version_info < (3, 12), reason="needs Python 3.12+ (itertools.batched)")
def test_batched():
    from itertools import batched
    assert list(batched("abcd", 2)) == [("a", "b"), ("c", "d")]


@pytest.mark.xfail(reason="known float rounding issue")
def test_float_exact_equality():
    assert divide(1, 3) * 3 == 1.0000001


@pytest.mark.slow
def test_slow_training_step():
    time.sleep(0.5)                     # pretend this is a slow model-training test
    assert True


# Skip inside a test when a condition is only known at runtime
def test_needs_numpy():
    np = pytest.importorskip("numpy")   # skips if numpy isn't installed
    assert np.array([1, 2]).sum() == 3
