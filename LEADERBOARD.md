# Leaderboard

No L2/L3 C data has been submitted yet.

The leaderboard lists only submissions that include raw data and pass `scripts/validate_submission.py`. Marketing claims and L1 software-only HID timestamps are not listed.

## Reference project

| Team | Device | Firmware | Report rate | USB | C p50 | C p99 | Level | Raw data |
|---|---|---|---:|---|---:|---:|---|---|
| T0 (reference) | T0/UWB1120 | S1 build | 1K | FS | — | — | not measured | — |

`—` means not measured, not zero. T0 is S1.

## How to appear

1. Read [METHOD.md](METHOD.md) and [SCORE.md](SCORE.md).
2. Prepare raw C data and a submission JSON (see [DATA_FORMAT.md](DATA_FORMAT.md)).
3. Open an issue with the C data submission template.
4. If accepted, a row is added with the level and raw-data link.

No firmware file is accepted. Firmware version and SHA256 are required for identification, not the binary.
