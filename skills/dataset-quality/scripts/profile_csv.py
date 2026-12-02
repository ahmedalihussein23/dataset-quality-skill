#!/usr/bin/env python3
"""Summarize CSV integrity without printing row values."""
from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path


def profile(path: Path, row_limit: int = 250_000) -> dict:
    if row_limit < 1:
        raise ValueError("row_limit must be positive")
    missing = 0
    rows_seen = 0
    duplicates = 0
    truncated = False
    distinct: list[set[str]] = []
    numeric: list[list[float]] = []
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        try:
            headers = next(reader)
        except StopIteration:
            raise ValueError("CSV is empty and has no header") from None
        if not headers or any(not h.strip() for h in headers):
            raise ValueError("CSV must have non-empty column names")
        if len(set(headers)) != len(headers):
            raise ValueError("CSV contains duplicate column names")
        distinct = [set() for _ in headers]
        numeric = [[] for _ in headers]
        seen_rows: set[tuple[str, ...]] = set()
        for row in reader:
            if rows_seen >= row_limit:
                truncated = True
                break
            if len(row) != len(headers):
                raise ValueError(f"row {rows_seen + 2} has {len(row)} cells; expected {len(headers)}")
            rows_seen += 1
            values = tuple(row)
            if values in seen_rows:
                duplicates += 1
            else:
                seen_rows.add(values)
            for i, raw in enumerate(row):
                value = raw.strip()
                if not value:
                    missing += 1
                    continue
                distinct[i].add(value)
                try:
                    number = float(value)
                    if math.isfinite(number):
                        numeric[i].append(number)
                except ValueError:
                    pass
    columns = []
    for i, name in enumerate(headers):
        nums = numeric[i]
        columns.append({
            "name": name,
            "non_empty_unique_in_scan": len(distinct[i]),
            "constant_in_scan": rows_seen > 0 and len(distinct[i]) <= 1,
            "numeric_values_in_scan": len(nums),
            "numeric_min": min(nums) if nums else None,
            "numeric_max": max(nums) if nums else None,
        })
    return {
        "file_name": path.name,
        "columns": columns,
        "rows_scanned": rows_seen,
        "row_limit": row_limit,
        "truncated": truncated,
        "missing_cells": missing,
        "duplicate_rows_after_first": duplicates,
        "sample_values_emitted": False,
        "leakage_assessed": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--limit", type=int, default=250_000)
    parser.add_argument("--format", choices=("json", "markdown"), default="markdown")
    args = parser.parse_args()
    try:
        result = profile(args.csv_file, args.limit)
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        parser.error(str(exc))
    if args.format == "json":
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"# CSV quality profile: {result['file_name']}\n")
        for key in ("rows_scanned", "truncated", "missing_cells", "duplicate_rows_after_first", "sample_values_emitted", "leakage_assessed"):
            print(f"- {key.replace('_', ' ').title()}: {result[key]}")
        print("\n| Column | Unique non-empty | Constant in scan | Numeric count | Min | Max |\n|---|---:|:---:|---:|---:|---:|")
        for c in result["columns"]:
            print(f"| {c['name']} | {c['non_empty_unique_in_scan']} | {c['constant_in_scan']} | {c['numeric_values_in_scan']} | {c['numeric_min']} | {c['numeric_max']} |")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
