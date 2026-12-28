"""Run: python3 -m pytest checks/  (or python3 checks/test_denominator_checks.py)"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from denominator_checks import (
    correlation_p_check,
    percent_check,
    ratio_ci_p_check,
    series_relation,
)


def test_percent_consistent():
    assert percent_check(1146, 5413, 21.2)["consistent"]


def test_percent_inconsistent():
    assert not percent_check(817, 4000, 20.1)["consistent"]


def test_ratio_ci_symmetric():
    out = ratio_ci_p_check(0.65, 0.51, 0.82)
    assert out["consistent"] and out["recomputed_p"] < 0.05


def test_impossible_correlation_triple():
    # Calibration case: rho=0.760, p=0.045, N=48 cannot all be true.
    out = correlation_p_check(0.760, 48, 0.045)
    assert out["recomputed_p"] < 1e-9
    assert not out["consistent"]


def test_series_constant_ratio():
    out = series_relation([1.0, 2.0, 4.0], [1.39388133, 2.78776266, 5.57552532])
    assert out["relation"] == "constant_ratio"


def test_series_unrelated():
    assert series_relation([1.0, 2.0, 4.0], [1.1, 2.9, 3.7]) is None


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
