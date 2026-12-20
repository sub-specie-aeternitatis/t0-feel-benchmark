# Evidence Levels and Ranking Rules

## 1. Stage scale

The stage scale describes evidence, not marketing.

```text
S0  Concept / architecture
S1  Code + build + regression
S2  Board bring-up (functional)
S3  Measured performance
S4  Independent reproduction + certification + production
```

Reference project T0 is currently S1 and has no C data. No board measurement is claimed.

## 2. Measurement levels

```text
L0  verbal/marketing claim only
L1  software HID timestamps (not C)
L2  hardware-fixture end-to-end C + raw data
L3  independent reproduction by a third party
```

Rules:

```text
L2: label as "L2 self-reported" only
L3: label as "independently reproduced"
L0/L1: not in the C leaderboard
```

See [VERIFICATION.md](VERIFICATION.md) for identity, raw data, sealed sample,
independent tester, and anti-fake rules.

## 3. Ranking rules

Sort by **C p99 ascending** within the same report rate and test level.

Never mix L1 with L2/L3. Never mix 1K/2K/4K/8K. Put missing data as blank, not zero.

No public L2/L3 data is present in this repository at the moment. A model or estimate cannot enter the leaderboard.

The public benchmark does not define an internal score target and does not request internal sensor configuration or control-algorithm details.

## 4. Required fields for any ranked row

```text
submission_id
team/vendor
device/model
firmware version + SHA256 (NOT the firmware file)
report_rate_hz
usb_mode (FS/HS)
c_p50_us
c_p95_us
c_p99_us
c_max_us
sample_count
test_level (L2/L3)
fixture
host_os
usb_controller
raw_data_url
date
submitter_confirmation
```

Missing fields = not ranked.

## 5. Subjective feel

Subjective questions (shape, coating, weight, click feel) may be attached as
`subjective` fields and must not be used to rank C. The numeric part is C/p99,
report-rate stability, and optional click latency.
