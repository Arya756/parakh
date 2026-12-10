"""Tests for Wilson confidence intervals and run-to-run diff."""

from parakh.lab.diff import diff_runs
from parakh.lab.stats import fmt, wilson


def test_wilson_and_fmt():
    low, high = wilson(3, 40)
    assert 0.02 < low < 0.04
    assert 0.19 < high < 0.21
    assert fmt(3, 40) == "3/40 (8%, 95% CI 3% to 20%)"


def test_diff_runs():
    old_run = {
        "cases": [
            {"id": "c1", "passed": True},
            {"id": "c2", "passed": False},
            {"id": "c3", "passed": True},
        ]
    }
    new_run = {
        "cases": [
            {"id": "c1", "passed": False},
            {"id": "c2", "passed": True},
            {"id": "c3", "passed": True},
        ]
    }
    result = diff_runs(old_run, new_run)
    assert result == {"broke": ["c1"], "fixed": ["c2"]}
