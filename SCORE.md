# Evidence Levels and Ranking Rules

## 1. Stage scale

The stage scale describes evidence, not marketing.

```text
S0  概念/架构
S1  代码 + 构建 + 回归
S2  板级 bring-up（功能）
S3  实测性能
S4  独立复现 + 认证 + 量产
```

Reference project T0 is currently S1 and has no C data. No board measurement is claimed.

## 2. Measurement levels

```text
L0  只有口头/营销声称
L1  软件 HID 时间戳（不是 C）
L2  硬件夹具端到端 C + 原始数据
L3  独立第三方按同一方法复现
```

Rules:

```text
L2: 只允许写 “L2 self-reported”
L3: 才允许写 “independently reproduced”
L0/L1: 不进入 C leaderboard
```

See [VERIFICATION.md](VERIFICATION.md) for identity, raw data, sealed sample, independent tester and anti-fake rules.

## 3. Ranking rules

Sort by **C p99 ascending** within the same report rate and test level.

Never mix L1 with L2/L3. Never mix 1K/2K/4K/8K. Put missing data as blank, not zero.

No public L2/L3 data is present in this repository at the moment. A model or estimate cannot enter the leaderboard.

The public benchmark does not define an internal score target and does not request
internal sensor configuration or control-algorithm details.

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
