"""
tests/test_stats.py — Unit tests for stats.py and loader.py
Run with:  python -m pytest tests/ -v
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

import pytest
from stats import mean, median, mode, variance, std_dev, percentile, summary_stats
from loader import load_csv, numeric_columns, column_values


# ── mean ──────────────────────────────────────────────────────────────────────

def test_mean_basic():
    assert mean([1, 2, 3, 4, 5]) == 3.0

def test_mean_floats():
    assert abs(mean([1.5, 2.5, 3.0]) - 7/3) < 1e-10

def test_mean_single():
    assert mean([42]) == 42.0

def test_mean_empty():
    with pytest.raises(ValueError):
        mean([])


# ── median ────────────────────────────────────────────────────────────────────

def test_median_odd():
    assert median([3, 1, 2]) == 2

def test_median_even():
    assert median([1, 2, 3, 4]) == 2.5

def test_median_single():
    assert median([7]) == 7

def test_median_empty():
    with pytest.raises(ValueError):
        median([])


# ── mode ──────────────────────────────────────────────────────────────────────

def test_mode_single():
    assert mode([1, 2, 2, 3]) == [2]

def test_mode_multimodal():
    result = mode([1, 1, 2, 2, 3])
    assert set(result) == {1, 2}

def test_mode_all_unique():
    # every value appears once → all are modes
    result = mode([1, 2, 3])
    assert set(result) == {1, 2, 3}

def test_mode_strings():
    assert mode(["a", "b", "a", "c"]) == ["a"]

def test_mode_empty():
    with pytest.raises(ValueError):
        mode([])


# ── variance & std_dev ────────────────────────────────────────────────────────

def test_variance_population():
    vals = [2, 4, 4, 4, 5, 5, 7, 9]
    assert abs(variance(vals, population=True) - 4.0) < 1e-10

def test_variance_sample():
    vals = [2, 4, 4, 4, 5, 5, 7, 9]
    # n-1 denominator → 32/7
    assert abs(variance(vals) - 32/7) < 1e-10

def test_std_dev_population():
    vals = [2, 4, 4, 4, 5, 5, 7, 9]
    assert abs(std_dev(vals, population=True) - 2.0) < 1e-10

def test_variance_single_sample():
    with pytest.raises(ValueError):
        variance([5])   # needs at least 2 for sample variance


# ── percentile ────────────────────────────────────────────────────────────────

def test_percentile_0():
    assert percentile([1, 2, 3, 4, 5], 0) == 1

def test_percentile_100():
    assert percentile([1, 2, 3, 4, 5], 100) == 5

def test_percentile_50():
    assert percentile([1, 2, 3, 4, 5], 50) == 3

def test_percentile_25():
    # linear interp: idx = 0.25 * 4 = 1.0 → s[1] = 2
    assert percentile([1, 2, 3, 4, 5], 25) == 2.0

def test_percentile_invalid():
    with pytest.raises(ValueError):
        percentile([1, 2], 101)


# ── summary_stats ─────────────────────────────────────────────────────────────

def test_summary_stats_keys():
    s = summary_stats([1, 2, 3, 4, 5])
    expected = {"count", "mean", "median", "mode", "std_dev", "variance",
                "min", "max", "range", "q1", "q3", "iqr"}
    assert set(s.keys()) == expected

def test_summary_stats_values():
    s = summary_stats([1, 2, 3, 4, 5])
    assert s["count"] == 5
    assert s["mean"] == 3.0
    assert s["min"] == 1
    assert s["max"] == 5
    assert s["range"] == 4

def test_summary_stats_empty():
    assert summary_stats([]) == {}


# ── loader ────────────────────────────────────────────────────────────────────

DATA_DIR = Path(__file__).parent.parent / "data"

def test_load_csv_sales():
    headers, rows = load_csv(DATA_DIR / "sales.csv")
    assert "revenue" in headers
    assert len(rows) == 12
    assert isinstance(rows[0]["revenue"], int)

def test_load_csv_scores():
    headers, rows = load_csv(DATA_DIR / "scores.csv")
    assert "math" in headers
    assert len(rows) == 10

def test_numeric_columns_sales():
    headers, rows = load_csv(DATA_DIR / "sales.csv")
    nc = numeric_columns(headers, rows)
    assert "revenue" in nc
    assert "month" not in nc   # text column

def test_column_values():
    headers, rows = load_csv(DATA_DIR / "sales.csv")
    vals = column_values(rows, "revenue")
    assert len(vals) == 12
    assert all(isinstance(v, (int, float)) for v in vals)

def test_load_csv_missing_file():
    from loader import DataError
    with pytest.raises(DataError, match="not found"):
        load_csv("nonexistent.csv")

def test_load_csv_bad_extension(tmp_path):
    from loader import DataError
    f = tmp_path / "data.txt"
    f.write_text("a,b\n1,2\n")
    with pytest.raises(DataError, match="Expected a .csv"):
        load_csv(f)
