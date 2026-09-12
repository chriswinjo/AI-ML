"""
loader.py — CSV reading, type inference, and column extraction.
"""

from __future__ import annotations
import csv
from pathlib import Path
from typing import Any


class DataError(Exception):
    """Raised for malformed or unreadable CSV files."""


def _coerce(value: str) -> Any:
    """Try to convert a string cell to int, then float, then keep as str."""
    stripped = value.strip()
    try:
        return int(stripped)
    except ValueError:
        pass
    try:
        return float(stripped)
    except ValueError:
        pass
    return stripped


def load_csv(filepath: str | Path) -> tuple[list[str], list[dict[str, Any]]]:
    """
    Read a CSV file and return (headers, rows).

    Each row is a dict mapping column name -> coerced value.
    Raises DataError on file-not-found or parse problems.
    """
    path = Path(filepath)
    if not path.exists():
        raise DataError(f"File not found: {path}")
    if path.suffix.lower() != ".csv":
        raise DataError(f"Expected a .csv file, got: {path.suffix}")

    try:
        with path.open(newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames is None:
                raise DataError("CSV appears to be empty (no headers).")
            headers = [h.strip() for h in reader.fieldnames]
            rows: list[dict[str, Any]] = []
            for i, raw in enumerate(reader, start=2):   # row 1 = header
                try:
                    rows.append({h: _coerce(raw[h]) for h in headers})
                except KeyError as e:
                    raise DataError(f"Row {i} is missing column {e}.") from e
    except UnicodeDecodeError as e:
        raise DataError(f"Could not decode file (try UTF-8): {e}") from e

    if not rows:
        raise DataError("CSV has headers but no data rows.")

    return headers, rows


def numeric_columns(
    headers: list[str], rows: list[dict[str, Any]]
) -> list[str]:
    """Return column names whose values are all int or float."""
    return [
        h for h in headers
        if all(isinstance(row[h], (int, float)) for row in rows)
    ]


def column_values(
    rows: list[dict[str, Any]], column: str
) -> list[Any]:
    """Extract all values for one column, in row order."""
    return [row[column] for row in rows]
