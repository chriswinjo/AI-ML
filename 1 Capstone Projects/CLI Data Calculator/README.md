# CLI Data Calculator

A zero-dependency Python CLI tool that reads CSV files and produces full descriptive-statistics reports — **no NumPy, no pandas, everything from scratch**.

---

## Features

| Statistic | Notes |
|-----------|-------|
| Count | Row count per column |
| Mean | Arithmetic average |
| Median | Middle value (linear interpolation for even-length lists) |
| Mode | Multimodal-safe: returns all tied values |
| Std Dev | Sample standard deviation (n − 1) |
| Variance | Sample variance |
| Min / Max / Range | |
| Q1 / Q3 / IQR | 25th & 75th percentile via linear interpolation |

Export formats: **plain text** (default), **Markdown**, **CSV**.

---

## Project Layout

```
csv-calculator/
├── calc.py             # CLI entry point
├── src/
│   ├── stats.py        # Pure statistical functions
│   ├── loader.py       # CSV reading & type inference
│   └── reporter.py     # Report building & file export
├── tests/
│   └── test_stats.py   # 31 unit tests (pytest)
├── data/
│   ├── sales.csv       # Sample: monthly sales (12 rows × 6 cols)
│   └── scores.csv      # Sample: student scores (10 rows × 6 cols)
└── reports/            # Generated reports land here
```

---

## Quick Start

```bash
# Run on any CSV (no install needed — pure stdlib)
python calc.py data/sales.csv

# Only analyse specific columns
python calc.py data/sales.csv -c revenue profit

# Export as Markdown
python calc.py data/sales.csv -f md -o reports/sales.md

# Export as CSV (machine-readable)
python calc.py data/sales.csv -f csv -o reports/sales.csv -q

# Run tests
python -m pytest tests/ -v
```

---

## CLI Reference

```
usage: calc [-h] [-c COL [COL ...]] [-f {txt,md,csv}] [-o PATH] [-q] [--no-color] file

positional arguments:
  file                      Path to the input CSV file

options:
  -c, --columns COL [COL…]  Columns to analyse (default: all numeric)
  -f, --format  {txt,md,csv} Report format (default: txt)
  -o, --output  PATH        Save report to this file
  -q, --quiet               Suppress console output when saving
  --no-color                Disable ANSI colours
```

---

## Key Concepts Demonstrated

### File I/O
`loader.py` opens the CSV with `csv.DictReader`, infers each cell's type
(`int → float → str`) using `_coerce()`, and raises descriptive `DataError`
exceptions for missing files, wrong extensions, or malformed rows.

### Functions
Every statistic is a pure function in `stats.py` — no classes, no globals,
easy to test in isolation. `summary_stats()` composes them into a single dict.

### Data Structures
- **`dict[str, Any]`** — one per row after loading; one per column for results
- **`list[float]`** — extracted column values for computation
- **`dict[Any, int]`** — frequency table for mode
- Nested `dict[str, dict]` — the full results payload passed to the reporter

### Error Handling
`DataError` (a custom exception) carries actionable messages at every layer;
the CLI catches it and prints a friendly ✖ message without a traceback.

---

## Extending the Tool

**Add a statistic** → add a function to `stats.py` and a key to `summary_stats()`.
The reporters and tests pick it up automatically.

**Add an export format** → add an `_build_<fmt>()` function in `reporter.py`
and extend the `choices` list in `build_parser()`.

**Pipe input** → swap `load_csv(filepath)` for `csv.DictReader(sys.stdin)`
and pass `"-"` as the filename.
