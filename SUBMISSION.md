# Submit C Data

## What we accept

```text
L2: hardware-fixture end-to-end C + raw data
L3: independent reproduction of L2
```

Not accepted:

```text
firmware binaries/source
L0 marketing claims
L1 software HID timing only
“competitive mode” labels without C data
requests to hide the raw data
```

## Rules

1. Do not upload firmware. Version + SHA256 are enough.
2. Raw C data must be available (file or stable external link).
3. State the report rate, USB mode and measurement level.
4. State whether measurement is L2 (self) or L3 (independent).
5. Confirm the data may be published under CC BY 4.0.
6. No NDA material, no confidential calibration/register data, no internal algorithm details.

The benchmark does not ask for internal implementation details.

## Process

1. Open an issue using `.github/ISSUE_TEMPLATE/c-data-submission.yml`.
2. Include:
   - a `submission.json` (see [DATA_FORMAT.md](DATA_FORMAT.md))
   - raw C CSV/JSON
   - fixture/photo/wiring description
   - firmware version and SHA256
3. Maintainers run:
   ```bash
   python scripts/validate_submission.py submission.json
   python scripts/latency_stats.py raw_c.csv
   ```
4. Accepted rows are added to [LEADERBOARD.md](LEADERBOARD.md) with level and raw link.
5. Rejected/needs-work rows stay in the issue; no silent edits.

## Permission

By submitting, you confirm:

```text
I have permission to publish this data.
I allow the data and report to be redistributed under CC BY 4.0.
I am not uploading firmware or NDA material.
```

We do not require firmware publication. We do require evidence.

## What we ask vendors/teams

If your firmware has a “competitive” profile, submit:

```text
raw C data
report rate / USB mode
firmware version + SHA256
fixture and test conditions
```

Then your row can appear in the leaderboard at L2 or L3. Without raw data, it stays in [WATCHLIST.md](WATCHLIST.md), not the leaderboard.
