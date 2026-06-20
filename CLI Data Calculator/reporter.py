"""
reporter.py — Build and export summary reports in multiple formats.

Supported formats:
    txt   — plain-text table (default, also printed to console)
    md    — GitHub-flavoured Markdown
    csv   — machine-readable summary CSV
"""

from __future__ import annotations
from datetime import datetime
from pathlib import Path
from typing import Any
import csv
import io


# ── formatting helpers ─────────────────────────────────────────────────────────

def _fmt(value: Any, decimals: int = 4) -> str:
    """Format a stat value: lists become comma-separated, floats are rounded."""
    if isinstance(value, list):
        return ", ".join(str(v) for v in value)
    if isinstance(value, float):
        return f"{value:.{decimals}f}"
    return str(value)


STAT_LABELS = {
    "count":    "Count",
    "mean":     "Mean",
    "median":   "Median",
    "mode":     "Mode",
    "std_dev":  "Std Dev",
    "variance": "Variance",
    "min":      "Min",
    "max":      "Max",
    "range":    "Range",
    "q1":       "Q1 (25th %)",
    "q3":       "Q3 (75th %)",
    "iqr":      "IQR",
}


# ── plain-text ─────────────────────────────────────────────────────────────────

def _build_txt(
    source_file: str,
    results: dict[str, dict[str, Any]],
) -> str:
    columns = list(results.keys())
    stat_keys = list(STAT_LABELS.keys())

    # build value table: stat_key -> [col_val, col_val, ...]
    table: dict[str, list[str]] = {k: [] for k in stat_keys}
    for col in columns:
        for k in stat_keys:
            table[k].append(_fmt(results[col].get(k, "N/A")))

    # column widths
    label_w = max(len(v) for v in STAT_LABELS.values())
    col_ws = [
        max(len(c), max(len(table[k][i]) for k in stat_keys))
        for i, c in enumerate(columns)
    ]

    sep = "+" + "+".join("-" * (w + 2) for w in [label_w, *col_ws]) + "+"
    header_row = (
        "| " + " " * label_w + " |"
        + "".join(f" {c:^{w}} |" for c, w in zip(columns, col_ws))
    )

    lines: list[str] = []
    title = f"  CSV DATA CALCULATOR — SUMMARY REPORT"
    ts    = f"  Source : {source_file}"
    ts2   = f"  Generated : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    width = len(sep)
    lines += ["=" * width, title.ljust(width), ts.ljust(width),
              ts2.ljust(width), "=" * width, ""]

    lines += [sep, header_row, sep]
    for k in stat_keys:
        row = (
            f"| {STAT_LABELS[k]:<{label_w}} |"
            + "".join(f" {v:>{w}} |" for v, w in zip(table[k], col_ws))
        )
        lines.append(row)
    lines += [sep, ""]

    return "\n".join(lines)


# ── Markdown ───────────────────────────────────────────────────────────────────

def _build_md(
    source_file: str,
    results: dict[str, dict[str, Any]],
) -> str:
    columns = list(results.keys())
    stat_keys = list(STAT_LABELS.keys())

    lines: list[str] = [
        "# CSV Data Calculator — Summary Report",
        "",
        f"**Source:** `{source_file}`  ",
        f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "## Statistics",
        "",
    ]

    # header
    lines.append("| Statistic | " + " | ".join(columns) + " |")
    lines.append("|:----------" + "|----------:" * len(columns) + "|")

    for k in stat_keys:
        row_vals = " | ".join(
            _fmt(results[col].get(k, "N/A")) for col in columns
        )
        lines.append(f"| {STAT_LABELS[k]} | {row_vals} |")

    lines.append("")
    return "\n".join(lines)


# ── CSV export ─────────────────────────────────────────────────────────────────

def _build_csv(
    source_file: str,
    results: dict[str, dict[str, Any]],
) -> str:
    columns = list(results.keys())
    stat_keys = list(STAT_LABELS.keys())

    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["source", source_file])
    writer.writerow(["generated", datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
    writer.writerow([])
    writer.writerow(["statistic"] + columns)
    for k in stat_keys:
        row = [STAT_LABELS[k]] + [
            _fmt(results[col].get(k, "")) for col in columns
        ]
        writer.writerow(row)
    return buf.getvalue()


# ── public API ─────────────────────────────────────────────────────────────────

def build_report(
    source_file: str,
    results: dict[str, dict[str, Any]],
    fmt: str = "txt",
) -> str:
    """Return the report as a string in the requested format."""
    fmt = fmt.lower()
    if fmt == "txt":
        return _build_txt(source_file, results)
    if fmt == "md":
        return _build_md(source_file, results)
    if fmt == "csv":
        return _build_csv(source_file, results)
    raise ValueError(f"Unknown report format '{fmt}'. Choose: txt, md, csv")


def save_report(
    content: str,
    output_path: str | Path,
) -> Path:
    """Write report string to disk, creating parent directories as needed."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path
