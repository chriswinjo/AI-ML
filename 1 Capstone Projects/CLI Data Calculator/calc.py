#!/usr/bin/env python3
"""
calc.py — CLI Data Calculator
==============================

Reads a CSV file, computes descriptive statistics for every numeric column,
then prints a summary report and optionally exports it to a file.

Usage:
    python calc.py <file.csv> [options]

Options:
    -c, --columns COL [COL ...]   Only analyse these columns (default: all numeric)
    -f, --format  {txt,md,csv}    Output format  (default: txt)
    -o, --output  PATH            Save report to this file (optional)
    -q, --quiet                   Suppress console output when saving to file
    --no-color                    Disable ANSI color in console output
    -h, --help                    Show this help message

Examples:
    python calc.py data/sales.csv
    python calc.py data/sales.csv -c revenue profit
    python calc.py data/scores.csv -f md -o reports/scores.md
    python calc.py data/sales.csv -f csv -o reports/sales_summary.csv -q
"""

from __future__ import annotations
import argparse
import sys
import os
from pathlib import Path

# ── make src/ importable when running from any cwd ────────────────────────────
sys.path.insert(0, str(Path(__file__).parent / "src"))

from loader import load_csv, numeric_columns, column_values, DataError
from stats import summary_stats
from reporter import build_report, save_report


# ── ANSI colours ──────────────────────────────────────────────────────────────

class C:
    RESET  = "\033[0m"
    BOLD   = "\033[1m"
    GREEN  = "\033[92m"
    YELLOW = "\033[93m"
    CYAN   = "\033[96m"
    RED    = "\033[91m"
    DIM    = "\033[2m"

def _strip_color(text: str) -> str:
    import re
    return re.sub(r"\033\[[0-9;]*m", "", text)

def _color_enabled(args: argparse.Namespace) -> bool:
    return not args.no_color and sys.stdout.isatty()


def _info(msg: str, use_color: bool = True) -> None:
    prefix = f"{C.CYAN}ℹ{C.RESET} " if use_color else "i "
    print(prefix + msg)

def _ok(msg: str, use_color: bool = True) -> None:
    prefix = f"{C.GREEN}✔{C.RESET} " if use_color else "OK "
    print(prefix + msg)

def _warn(msg: str, use_color: bool = True) -> None:
    prefix = f"{C.YELLOW}⚠{C.RESET} " if use_color else "! "
    print(prefix + msg)

def _err(msg: str, use_color: bool = True) -> None:
    prefix = f"{C.RED}✖{C.RESET} " if use_color else "ERR "
    print(prefix + msg, file=sys.stderr)


# ── argument parsing ──────────────────────────────────────────────────────────

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="calc",
        description="CLI Data Calculator — mean / median / mode and more.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__.split("Usage:")[1] if "Usage:" in __doc__ else "",
    )
    p.add_argument("file", help="Path to the input CSV file")
    p.add_argument(
        "-c", "--columns", nargs="+", metavar="COL",
        help="Columns to analyse (default: all numeric columns)",
    )
    p.add_argument(
        "-f", "--format", choices=["txt", "md", "csv"], default="txt",
        help="Report format: txt (default), md, csv",
    )
    p.add_argument(
        "-o", "--output", metavar="PATH",
        help="Save the report to this file",
    )
    p.add_argument(
        "-q", "--quiet", action="store_true",
        help="Suppress console output when --output is given",
    )
    p.add_argument(
        "--no-color", action="store_true",
        help="Disable ANSI colour codes in console output",
    )
    return p


# ── main logic ────────────────────────────────────────────────────────────────

def run(args: argparse.Namespace) -> int:
    color = _color_enabled(args)

    # 1. Load CSV ──────────────────────────────────────────────────────────────
    _info(f"Loading {args.file} …", color)
    try:
        headers, rows = load_csv(args.file)
    except DataError as e:
        _err(str(e), color)
        return 1

    row_count = len(rows)
    _ok(f"Loaded {row_count:,} rows × {len(headers)} columns.", color)

    # 2. Resolve target columns ────────────────────────────────────────────────
    num_cols = numeric_columns(headers, rows)

    if args.columns:
        missing = [c for c in args.columns if c not in headers]
        if missing:
            _err(f"Column(s) not found in CSV: {', '.join(missing)}", color)
            _info(f"Available columns: {', '.join(headers)}", color)
            return 1
        non_numeric = [c for c in args.columns if c not in num_cols]
        if non_numeric:
            _warn(
                f"Skipping non-numeric column(s): {', '.join(non_numeric)}",
                color,
            )
        target_cols = [c for c in args.columns if c in num_cols]
    else:
        target_cols = num_cols

    if not target_cols:
        _err("No numeric columns found to analyse.", color)
        return 1

    _info(f"Analysing columns: {', '.join(target_cols)}", color)

    # 3. Compute statistics ────────────────────────────────────────────────────
    results: dict[str, dict] = {}
    for col in target_cols:
        vals = [v for v in column_values(rows, col) if isinstance(v, (int, float))]
        if len(vals) < len(rows):
            _warn(f"'{col}': {len(rows) - len(vals)} non-numeric cell(s) skipped.", color)
        results[col] = summary_stats(vals)

    # 4. Build report ──────────────────────────────────────────────────────────
    report = build_report(
        source_file=args.file,
        results=results,
        fmt=args.format,
    )

    # 5. Output ────────────────────────────────────────────────────────────────
    if args.output:
        saved = save_report(report, args.output)
        _ok(f"Report saved → {saved}", color)
        if not args.quiet:
            print(report)
    else:
        print(report)

    return 0


def main() -> None:
    parser = build_parser()
    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(0)
    args = parser.parse_args()
    sys.exit(run(args))


if __name__ == "__main__":
    main()
