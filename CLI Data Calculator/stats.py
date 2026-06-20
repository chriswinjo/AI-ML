"""
stats.py — Core statistical computation functions.

Functions:
    mean, median, mode, variance, std_dev, percentile, min/max/range,
    frequency_table, summary_stats
"""

from __future__ import annotations
from typing import Any
import math


def mean(values: list[float]) -> float:
    """Arithmetic mean of a list of numbers."""
    if not values:
        raise ValueError("Cannot compute mean of an empty list.")
    return sum(values) / len(values)


def median(values: list[float]) -> float:
    """Middle value (or average of two middle values) after sorting."""
    if not values:
        raise ValueError("Cannot compute median of an empty list.")
    s = sorted(values)
    n = len(s)
    mid = n // 2
    return s[mid] if n % 2 else (s[mid - 1] + s[mid]) / 2


def mode(values: list[Any]) -> list[Any]:
    """Most frequent value(s). Returns a list (multimodal support)."""
    if not values:
        raise ValueError("Cannot compute mode of an empty list.")
    freq: dict[Any, int] = {}
    for v in values:
        freq[v] = freq.get(v, 0) + 1
    max_count = max(freq.values())
    return sorted(k for k, c in freq.items() if c == max_count)


def variance(values: list[float], population: bool = False) -> float:
    """Population variance (population=True) or sample variance."""
    if not values:
        raise ValueError("Cannot compute variance of an empty list.")
    n = len(values)
    if not population and n < 2:
        raise ValueError("Sample variance requires at least 2 values.")
    mu = mean(values)
    denom = n if population else n - 1
    return sum((x - mu) ** 2 for x in values) / denom


def std_dev(values: list[float], population: bool = False) -> float:
    """Standard deviation (square root of variance)."""
    return math.sqrt(variance(values, population))


def percentile(values: list[float], p: float) -> float:
    """
    p-th percentile using linear interpolation (0 <= p <= 100).
    Matches NumPy's default method.
    """
    if not values:
        raise ValueError("Cannot compute percentile of an empty list.")
    if not (0 <= p <= 100):
        raise ValueError("Percentile p must be between 0 and 100.")
    s = sorted(values)
    n = len(s)
    if n == 1:
        return s[0]
    idx = (p / 100) * (n - 1)
    lo, hi = int(idx), min(int(idx) + 1, n - 1)
    frac = idx - lo
    return s[lo] + frac * (s[hi] - s[lo])


def frequency_table(values: list[Any]) -> dict[Any, int]:
    """Return {value: count} sorted by descending frequency."""
    freq: dict[Any, int] = {}
    for v in values:
        freq[v] = freq.get(v, 0) + 1
    return dict(sorted(freq.items(), key=lambda x: -x[1]))


def summary_stats(values: list[float]) -> dict[str, Any]:
    """
    Compute a full statistical summary for a numeric column.

    Returns a dict with:
        count, mean, median, mode, std_dev, variance,
        min, max, range, q1, q3, iqr
    """
    if not values:
        return {}
    return {
        "count": len(values),
        "mean": mean(values),
        "median": median(values),
        "mode": mode(values),
        "std_dev": std_dev(values),
        "variance": variance(values),
        "min": min(values),
        "max": max(values),
        "range": max(values) - min(values),
        "q1": percentile(values, 25),
        "q3": percentile(values, 75),
        "iqr": percentile(values, 75) - percentile(values, 25),
    }
