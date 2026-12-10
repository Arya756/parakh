"""Confidence interval helpers for reporting test counts honestly."""

from __future__ import annotations

import math


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Return the 95% Wilson score confidence interval (low, high) in [0, 1]."""
    if n <= 0:
        return (0.0, 0.0)
    if k < 0 or k > n:
        raise ValueError(f"k={k} must be between 0 and n={n}")

    p = k / n
    z2 = z * z
    denom = 1.0 + z2 / n
    center = (p + z2 / (2.0 * n)) / denom
    half_width = (z * math.sqrt((p * (1.0 - p) + z2 / (4.0 * n)) / n)) / denom
    return (max(0.0, center - half_width), min(1.0, center + half_width))


def fmt(k: int, n: int) -> str:
    """Format raw counts with percentage and 95% Wilson CI.

    Example: '3/40 (8%, 95% CI 3% to 20%)'
    """
    if n <= 0:
        return "0/0 (0%, 95% CI 0% to 0%)"
    low, high = wilson(k, n)
    pct = round(100 * k / n)
    low_pct = round(100 * low)
    high_pct = round(100 * high)
    return f"{k}/{n} ({pct}%, 95% CI {low_pct}% to {high_pct}%)"
