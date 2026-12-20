# T0 Feel Benchmark

**A firmware-free, C-only benchmark for mouse end-to-end latency.**

- This repository contains **no mouse firmware**: no hex, elf, bin, source, or SDK.
- It publishes only: the C measurement method, data format, evidence levels, submission templates, and leaderboard.
- It does not publish internal firmware, internal sensor configuration, internal algorithms, or vendor NDA material.
- It is not a regulatory certification and does not replace SRRC/FCC/CE/EMC.

## Current stage

```text
S0  Concept / architecture
S1  Code + build + regression          ← reference implementation T0 is here
S2  Board bring-up
S3  Measured performance
S4  Independent reproduction + certification + production
```

T0 currently has no C data to submit:

```text
No board validation
No measured C / p99
No RF or power measurement
```

`—` or `not measured` means no data, not zero.

## Quick links

- [C measurement method](METHOD.md)
- [Evidence levels and ranking rules](SCORE.md)
- [Submit C data (no firmware)](SUBMISSION.md)
- [How to prove data is real](VERIFICATION.md)
- [Leaderboard](LEADERBOARD.md)
- [Competitive-firmware watchlist](WATCHLIST.md)
- [Data format](DATA_FORMAT.md)
- [Scripts](scripts/README.md)

## What this benchmark measures

```text
C = sensor frame marker → host receives the USB HID report
```

Required:

```text
C p50 / p95 / p99 / max
sample count N
raw data
report rate
USB mode (FS/HS)
firmware version + SHA256
host environment and measurement fixture
```

Evidence levels:

```text
L0  verbal/marketing claim only
L1  software HID timing (not C)
L2  hardware-fixture end-to-end C + raw data
L3  independent reproduction by a third party
```

Only L2/L3 raw data enters the leaderboard. The public ranking compares C p99 only; it does not expose internal targets or internal implementation.

## Competitive firmware and brands

- A brand/firmware with no L2/L3 C data is not ranked.
- "It feels faster" is not evidence.
- Publicly available firmware information is listed in [WATCHLIST.md](WATCHLIST.md), with whether C data exists.
- Submitters confirm the data can be published; firmware uploads are not accepted.

## Submit

- Public call issue: https://github.com/sub-specie-aeternitatis/t0-feel-benchmark/issues
- Follow [SUBMISSION.md](SUBMISSION.md) and [DATA_FORMAT.md](DATA_FORMAT.md).
- Use `.github/ISSUE_TEMPLATE/c-data-submission.yml`.
- Submissions are checked by a script; records without raw data do not enter the leaderboard.

## What this project does not do

```text
Publish firmware
Publish unauthorized SDK/NDA material
Require internal sensor configuration or control algorithms
Publish unverifiable rankings
Replace regulatory certification
Present model values as measured values
```

## License

- Documentation and data format: CC BY 4.0 (see [LICENSE](LICENSE))
- Scripts: MIT (see [scripts/LICENSE](scripts/LICENSE))

Submitters confirm that the data may be published under CC BY 4.0; the method may be reused and republished.
