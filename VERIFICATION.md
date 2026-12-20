# Verification: How to prove C data is real

**A C number and raw CSV alone do not prove that the measurement is genuine.**
They prove the arithmetic is reproducible, not that the numbers were actually
captured from the claimed device/fixture.

## 1. What raw data can prove

From a submission package you can check:

```text
C timestamps are monotonic and plausible
summary p50/p95/p99 matches raw timestamps
reported sample_count matches raw rows
report rate is plausible for the USB mode
fixture/setup is documented
raw file hash matches the submitted manifest
```

This is **consistency**, not authenticity.

It cannot prove:

```text
the timestamps came from a physical mouse
the firmware was the claimed version
the device was not a golden/special sample
the fixture was not staged
```

## 2. Evidence levels

```text
L1  software HID timestamps only — not C, not ranked
L2  self-reported hardware fixture + raw data — "L2 self-reported"
L3  independent tester reproduces same method on physical sample
L3+ two independent testers, or random retail sample
```

Only L3/L3+ may be described as independently reproduced.

## 3. L2 self-report requirements

A vendor/team submission is accepted as L2 only if it includes:

```text
GitHub identity or vendor domain/contact
GPG/SSH-signed submission commit or issue (preferred)
device model and serial number
firmware version + SHA256
fab/hardware revision
report rate and USB mode
raw C CSV/JSON and original scope trace (not pre-aggregated)
scope/logic-analyzer model + probe/CH mapping
photo of fixture and device label
host OS and USB controller
sample_count and number of rounds
submitter_confirmation
```

L2 is labeled **`L2 self-reported`**, never `verified`.

## 4. L3 independent reproduction

An independent tester must:

```text
not be an employee/contractor of the vendor
not be paid by the vendor for a favorable result
have no financial interest in the result
use the same method and a comparable fixture
measure a physical device supplied for test
record device serial and firmware version/hash
publish raw data + fixture photos
sign the report (GPG/SSH or GitHub identity)
declare conflicts of interest
```

A **sealed sample** is preferred:

```text
vendor ships sample with tamper-evident seal
tester records serial + seal before opening
tester reads firmware version/hash through vendor tool or SWD
tester uses a random/unopened production unit where possible
```

No firmware binary has to be sent. The physical sample is the evidence anchor.

## 5. L3+ stronger evidence

```text
two independent testers reproduce the same result
or
tester buys a retail unit independently and tests it
```

A vendor cannot submit an L3+ row by itself.

## 6. Firmware hash is not enough

A firmware SHA256 proves which string the vendor claims. By itself it does not
prove that the tested device was running that binary.

For stronger identification:

```text
read firmware version/hash from the physical sample
use vendor-provided read-only firmware-version query
or SWD/readback if the vendor permits it
record serial and firmware version in the report
```

Firmware publication is **not** required.

## 7. Anti-fake checks in review

Maintainers can:

```text
recompute p50/p95/p99 from raw timestamps
check report intervals and monotonic timestamps
compare scope trace vs CSV
check sample_count/rounds
require a second independent trace
request re-test by a second tester
spot-check a random production unit
```

If a submission lacks raw data, is pre-aggregated, or only gives a screenshot
of a vendor tool, it cannot be L2/L3.

## 8. Leaderboard labels

```text
L2 self-reported
L3 independently reproduced
L3+ two independent / retail sample
```

No label means unverified / unranked. Internal score classifications are not
part of this public repository.

## 9. Revocation

If a later retest fails, or the sample/firmware does not match the submission,
the row can be moved to `disputed` and the raw evidence link kept for audit.
