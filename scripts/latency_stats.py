#!/usr/bin/env python3
"""Compute C = USB report time - sensor frame time from raw CSV.

Input CSV:
  frame_us,usb_us
  1000,1076
  ...

Also accepts a single c_us column.

Percentiles use the nearest-rank method (ceil(p*N/100)-1), which is simple,
reproducible, and does not interpolate. Report p50/p95/p99/max plus N.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from pathlib import Path


def percentile(vals: list[float], p: float) -> float:
    if not vals:
        raise ValueError("empty samples")
    if not (0 < p <= 100):
        raise ValueError("p must be in (0, 100]")
    vals = sorted(vals)
    k = max(1, math.ceil(p / 100.0 * len(vals)))
    return vals[min(k - 1, len(vals) - 1)]


def load_csv(path: Path) -> list[float]:
    values: list[float] = []
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError("CSV has no header")
        fields = {x.strip() for x in reader.fieldnames}
        for row in reader:
            if "frame_us" in fields and "usb_us" in fields:
                try:
                    frame = float(row["frame_us"])
                    usb = float(row["usb_us"])
                except (TypeError, ValueError):
                    continue
                values.append(usb - frame)
            elif "c_us" in fields:
                try:
                    values.append(float(row["c_us"]))
                except (TypeError, ValueError):
                    continue
            else:
                raise ValueError("CSV must contain frame_us,usb_us or c_us")
    return values


def main() -> int:
    ap = argparse.ArgumentParser(description="T0 Feel Benchmark latency stats")
    ap.add_argument("csv", type=Path)
    ap.add_argument("--threshold", type=float, default=None,
                    help="optional pass/fail threshold in microseconds")
    ap.add_argument("--json", type=Path, default=None)
    ap.add_argument("--min-samples", type=int, default=1000)
    args = ap.parse_args()

    vals = load_csv(args.csv)
    if not vals:
        print("no numeric samples", file=sys.stderr)
        return 2
    if any(v < 0 for v in vals):
        print("warning: negative c_us values present; check clock sync", file=sys.stderr)

    n = len(vals)
    out = {
        "n": n,
        "c_p50_us": round(percentile(vals, 50), 3),
        "c_p95_us": round(percentile(vals, 95), 3),
        "c_p99_us": round(percentile(vals, 99), 3),
        "c_max_us": round(max(vals), 3),
        "c_min_us": round(min(vals), 3),
    }
    if args.threshold is not None:
        out["threshold_us"] = args.threshold
        out["threshold_p99_pass"] = out["c_p99_us"] <= args.threshold
    if n < args.min_samples:
        out["sample_warning"] = f"n={n} < min_samples={args.min_samples}"

    print(json.dumps(out, ensure_ascii=False, indent=2))
    if args.json:
        args.json.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n",
                             encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
