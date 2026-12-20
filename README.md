# T0 Feel Benchmark

**一个不依赖固件、可以对鼠标端到端延迟进行数字验证的公开测试方法。**

- 本仓库不含任何鼠标固件：没有 hex、elf、bin、源码或 SDK。
- 只公开：C 的测量方法、数据格式、证据等级、提交模板和排行榜。
- 不公开：内部固件、内部传感器配置、内部算法、厂商 NDA 资料。
- 不是法规认证，也不能替代 SRRC/FCC/CE/EMC。

## 当前阶段

```text
S0  概念/架构
S1  代码 + 构建 + 回归          ← 参考实现 T0 当前
S2  板级 bring-up
S3  实测性能
S4  独立复现 + 认证 + 量产
```

T0 当前没有可提交的 C 数据：

```text
未上板
未测 C / p99
未做 RF/功耗实测
```

`—` 或 `not measured` 表示没有数据，不代表 0。

## 快速导航

- [C 的测量方法](METHOD.md)
- [证据等级与排行规则](SCORE.md)
- [提交 C 数据（不发固件）](SUBMISSION.md)
- [如何证明数据是真的](VERIFICATION.md)
- [排行榜](LEADERBOARD.md)
- [竞技固件公开资料观察名单](WATCHLIST.md)
- [数据格式](DATA_FORMAT.md)
- [脚本说明](scripts/README.md)

## 这个项目测什么

```text
C = 传感器帧产生 → 主机收到 USB 报告
```

必须报告：

```text
C p50 / p95 / p99 / max
样本数 N
原始数据
报告率
USB 模式（FS/HS）
固件版本 + SHA256
主机环境与测量夹具
```

证据等级：

```text
L0  只有口头/营销数据
L1  软件 HID 时间戳（不是 C）
L2  硬件夹具端到端 C + 原始数据
L3  独立第三方按同一方法复现
```

只有 L2/L3 原始数据进入排行榜。公开排行只按 **C p99** 比较，不公开内部评测目标或内部实现。

## 竞技固件和品牌比较

- 没有 L2/L3 C 数据的品牌/固件，不进入排行榜。
- “看起来更快/听说更快”不算证据。
- 公开可查的固件资料放入[观察名单](WATCHLIST.md)，并标注是否有 C 数据。
- 提交必须由提交者确认数据可以公开；不接受固件上传。

## 提交入口

- 公开征集 Issue：https://github.com/i11usoryCat/t0-feel-benchmark/issues
- 按 [SUBMISSION.md](SUBMISSION.md) 和 [DATA_FORMAT.md](DATA_FORMAT.md) 提交。
- 使用 `.github/ISSUE_TEMPLATE/c-data-submission.yml`。
- 提交内容先经过脚本检查；没有原始数据的记录不进入排行榜。

## 不做什么

```text
不发布固件
不发布未授权的 SDK/NDA 资料
不要求公开内部传感器配置或控制算法
不发布无法复核的排名
不代替法规认证
不把模型值写成实测值
```

## 许可证

- 文档与数据格式：CC BY 4.0（见 [LICENSE](LICENSE)）
- 脚本：MIT（见 [scripts/LICENSE](scripts/LICENSE)）

提交者需确认数据可按 CC BY 4.0 公开；测试方法可被再使用和再发布。
