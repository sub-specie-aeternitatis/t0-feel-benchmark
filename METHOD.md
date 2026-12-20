# Measurement Method: C

This method measures only **C (end-to-end latency)**. It does not require firmware publication, sensor configuration, or control-algorithm details.

## 1. Definition

```text
C = sensor frame event
    → host receives the USB HID report
```

C is not:

```text
air time from mouse to receiver
firmware processing time
software polling interval
HID report interval
a "competitive mode" label
```

C must report:

```text
p50
p95
p99
max
sample count N
raw CSV/JSON/waveform
```

## 2. Test conditions

Record:

```text
report rate (1K / 2K / 4K / 8K)
USB mode (FS / HS)
host OS
USB controller
firmware version + SHA256
hardware revision
measurement fixture
date
```

Internal sensor configuration, internal algorithms, and internal targets need not be published. A submission may provide only the C data and the public conditions above.

## 3. Hardware fixture

Minimum:

```text
oscilloscope or logic analyzer (2 channels minimum, 4 preferred)
device under test
USB host
optional: high-speed camera / photodiode
```

Suggested mapping:

```text
CH1  sensor frame event (MOTION or another known fixed-phase marker)
CH2  USB SOF / USB report indicator (or host-side synchronization point)
CH3  host capture point (optional)
```

Software HID timestamps only:

```text
L1 only
not L2/L3
not C
```

## 4. C measurement procedure

1. Fix firmware, hardware, USB port, host power plan, and report rate.
2. Disable background power saving / USB selective suspend; record OS and USB controller.
3. Capture the sensor frame event and USB report arrival event simultaneously.
4. Record one timestamp pair per sample:
   ```text
   frame_us, usb_us
   ```
5. Compute `c_us = usb_us - frame_us`.
6. At least 10,000 valid samples; multiple rounds at different times are recommended.
7. Save the raw file and run `scripts/latency_stats.py`.
8. Report p50/p95/p99/max, N, environment, and fixture.

Suggested rounds:

```text
3 rounds × ≥10,000 samples
```

Do not change settings within a round; a setting change requires a new record.

## 5. Fair comparison requirements

Each leaderboard row must provide:

```text
device/model
firmware version + SHA256 (no firmware file)
report rate
USB mode (FS/HS)
C p50 / p95 / p99 / max
sample count
test level (L2/L3)
host OS / USB controller
measurement fixture
raw data link
date
```

Missing fields = not ranked.

## 6. Disallowed measurements

```text
p50 only without p99
HID polling interval only
monitor refresh rate instead of C
mouse-vendor software readout instead of raw data
model/simulation values labeled as measured C
mixing definitions in one comparison
missing raw data labeled L2/L3
```

## 7. About "feel"

"Feel" is not a single number. This public method gives numeric standards only for latency:

```text
C / p99 / report-rate stability
```

Subjective impressions may be attached, but must be marked **subjective** and cannot enter the C leaderboard.
