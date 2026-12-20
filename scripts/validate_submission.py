#!/usr/bin/env python3
"""Validate a T0 Feel Benchmark submission JSON. No firmware accepted."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED = [
    "schema", "team", "device", "firmware_version", "firmware_sha256",
    "report_rate_hz", "usb_mode",
    "test_level", "sample_count", "c_p50_us", "c_p99_us",
    "raw_data_url", "date", "submitter_confirmation",
]
FORBIDDEN = [
    "firmware", "firmware_b64", "firmware_hex", "firmware_binary",
    "source", "sdk", "binary", "hex", "elf",
]
VALID_LEVELS = {"L2", "L3"}
VALID_USB = {"FS", "HS"}
VALID_RATES = {1000, 2000, 4000, 8000}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("json", type=Path)
    args = ap.parse_args()
    try:
        data = json.loads(args.json.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"FAIL: cannot parse JSON: {exc}", file=sys.stderr)
        return 2

    errors: list[str] = []
    warnings: list[str] = []

    if data.get("schema") != "t0-feel-benchmark/v1":
        errors.append("schema must be t0-feel-benchmark/v1")
    for key in REQUIRED:
        if key not in data or data[key] in (None, ""):
            errors.append(f"missing required field: {key}")
    for key in FORBIDDEN:
        if key in data:
            errors.append(f"forbidden firmware/source field: {key}")
    if not re.fullmatch(r"[0-9a-fA-F]{64}", str(data.get("firmware_sha256", ""))):
        errors.append("firmware_sha256 must be 64 hex chars")
    if data.get("test_level") not in VALID_LEVELS:
        errors.append("test_level must be L2 or L3")
    if data.get("usb_mode") not in VALID_USB:
        errors.append("usb_mode must be FS or HS")
    if data.get("report_rate_hz") not in VALID_RATES:
        warnings.append("unusual report_rate_hz")
    if data.get("submitter_confirmation") is not True:
        errors.append("submitter_confirmation must be true")
    if not isinstance(data.get("sample_count"), int) or data["sample_count"] < 1000:
        warnings.append("sample_count < 1000")
    for key in ["c_p50_us", "c_p99_us"]:
        if not isinstance(data.get(key), (int, float)) or data[key] < 0:
            errors.append(f"{key} must be non-negative number")
    if "c_p99_us" in data and "c_p50_us" in data:
        try:
            if float(data["c_p99_us"]) < float(data["c_p50_us"]):
                errors.append("c_p99_us < c_p50_us")
        except (TypeError, ValueError):
            pass
    if data.get("report_rate_hz") == 8000 and data.get("test_level") == "L2":
        warnings.append("8K L2: include HS 8K and fixture details")

    if errors:
        print("FAIL")
        for e in errors:
            print(" -", e)
        return 1
    print("PASS")
    for w in warnings:
        print(" - warning:", w)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
