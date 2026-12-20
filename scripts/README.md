# Scripts

Python 3 standard library only.

## latency_stats.py

```bash
python scripts/latency_stats.py scripts/sample_c_data.csv --threshold 80
```

Accepts CSV with `frame_us,usb_us` or `c_us`. Reports nearest-rank p50/p95/p99,
max, N. It only analyzes C; it does not validate the fixture.

## validate_submission.py

```bash
python scripts/validate_submission.py scripts/sample_submission.json
```

Checks required fields and rejects firmware/source fields. It is a gate, not a
complete audit.

## Notes

- L1 software HID timestamps are not endpoints of C.
- L2 requires raw data and a fixture description.
- This benchmark only evaluates C; it does not require internal implementation details.
