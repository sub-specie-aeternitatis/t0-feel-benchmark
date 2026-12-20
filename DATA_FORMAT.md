# Data Format

## Raw C CSV

```csv
frame_us,usb_us
1000,1076
1200,1276
...
```

`frame_us` = sensor frame/marker timestamp (µs)
`usb_us` = USB report arrival timestamp (µs)
`c_us = usb_us - frame_us`

Keep original timestamps; do not pre-aggregate.

## Submission JSON

```json
{
  "schema": "t0-feel-benchmark/v1",
  "team": "Example Team",
  "device": "Example Mouse",
  "firmware_version": "1.2.3",
  "firmware_sha256": "64 hex characters",
  "report_rate_hz": 8000,
  "usb_mode": "HS",
  "test_level": "L2",
  "host_os": "Windows 11",
  "usb_controller": "xHCI controller model",
  "fixture": "scope CH1 sensor marker, CH2 USB SOF/report",
  "sample_count": 10000,
  "c_p50_us": 93.1,
  "c_p95_us": 110.0,
  "c_p99_us": 120.0,
  "c_max_us": 140.0,
  "raw_data_url": "https://example.invalid/raw.csv",
  "date": "2026-12-20",
  "submitter_confirmation": true
}
```

## Required

```text
schema, team, device, firmware_version, firmware_sha256
report_rate_hz, usb_mode, test_level
sample_count, c_p50_us, c_p99_us
raw_data_url, date, submitter_confirmation
```

## Optional

```text
c_p95_us, c_max_us
host_os, usb_controller, fixture, notes
```

## Forbidden

```text
firmware binary/base64
source code
SDK/NDA files
internal sensor configuration
internal control algorithms
personal data
keys/tokens
```

The benchmark does not require internal implementation details.
