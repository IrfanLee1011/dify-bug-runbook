# Feature Requests

Use this file to record user-requested capabilities that do not yet exist or are not yet automated.

---

## [FEAT-20260326-001] feishu-self-upgrade-reporting

**Logged**: 2026-03-26T07:50:50+08:00
**Priority**: high
**Status**: pending
**Area**: infra

### Requested Capability
在飞书群里，每天两次自动向用户汇报主智能体的“自主升级 / 自我进化 / 学习改进”进展。

### User Context
用户刚明确指定我作为主智能体，要求不仅把新的协同规则写入 memory，还要建立稳定的、面向群聊的定时升级汇报机制。

### Complexity Estimate
medium

### Suggested Implementation
优先评估现有 OpenClaw 调度能力（如 heartbeat / system event / 可用 cron 链路）是否能直接向当前 Feishu 群稳定投递；若无现成能力，则补一条最小可维护的自动汇报方案，并把触发时间、汇报模板、失败补偿策略写清楚。

### Metadata
- Frequency: first_time
- Related Features: self-improvement, feishu group reporting, autonomous status digest

---
