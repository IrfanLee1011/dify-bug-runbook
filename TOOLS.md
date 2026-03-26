# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics - the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

## Browser / ERP 本地备注

- 浏览器截图默认目录：`/Users/irfan/.openclaw/media/browser/`
- 如果要借助已登录 Chrome 执行页面内 JavaScript，先确认 Chrome 已开启：`查看 → 开发者 → 允许 Apple 事件中的 JavaScript`
- ERP 后台不是普通内容站。遇到"列表可读、详情点不开"时，优先提取列表数据，不要持续死磕点击动作。
- browser 工具一旦出现 targetId/标签页错映射，后续截图与点击都可能不可信；应立即切换降级路径。
- 若 browser 持续超时，先排查 **QClaw 新运行时 (`~/.qclaw`) 与旧 OpenClaw 全局链路 (`~/.openclaw`) 是否冲突**，重点看 gateway 端口、token、stateDir、旧 LaunchAgent 是否残留；不要盲目重试 browser。
- 标准降级手册：`browser-erp-fallback-runbook.md`
- 快速分诊脚本：`bash scripts/browser_fallback_check.sh`

### 富前端页面（JSON 编辑器/代码编辑器）交互

- 飞书开发者后台"批量导入权限"等 JSON 编辑器，普通 `type`/`fill` 会出现内容错位/叠字
- 根因：这类页面是 Monaco/CodeMirror/contenteditable 组件，不是普通 `<textarea>`
- 降级脚本：`node scripts/inject-json-editor.js --print`（输出可直接用于 `browser evaluate` 的脚本）
- 自定义 payload：`node scripts/inject-json-editor.js --file payload.json --print`
- 执行顺序：Monaco → CodeMirror → ContentEditable → Textarea → Generic
- 脚本会补发 `focus/input/change/blur` 事件，并尝试唤醒附近“确认/下一步/保存”按钮
- 如脚本仍失败，改为逐项配置或人工完成关键点击

## Feishu / 单聊排障 本地备注

- 飞书单聊排查不要只看“有没有回消息”。标准三段式：**收到事件**（`received message ... (p2p)`）→ **路由到 agent**（`dispatching to agent`）→ **回包成功/失败**（重点看 `final reply failed` 与 `im:message` / `im:message:send_as_bot` 权限报错）。
- 若日志里已经出现 `received message ... (p2p)` 和 `DM from ...`，说明**单聊已进 OpenClaw**；此时应优先查飞书发消息权限，而不是继续误判为“单聊没进来”。
- `contact:*` 权限缺失通常只影响发信人姓名解析，不等于消息收发主链路故障；主链路先看 `im:message*`。

## Messages / 验证码 本地备注

- 若要在 Mac 上用 `imsg` / 自动化读取 Messages,先确认当前运行时已获 **Full Disk Access**;否则读取 `~/Library/Messages/chat.db` 会直接被系统拒绝。
- 针对"验证码及时查看"的正确实现路径:**以 iPhone 为短信接收与垃圾过滤源**,Mac 只做同步与通知,不要额外在桌面侧建立一套独立短信抓取逻辑。
- 若目标是"Mac 只看到 iPhone 正常看到的信息",优先检查:iPhone 信息转发、Mac Messages 登录状态、Mac 通知样式是否为"提醒"。

## 自我进化 / 复盘 本地备注

- 最近几天的复盘速览:`python3 scripts/self_evolution_digest.py --days 3`
- 按日期窗口复盘:`python3 scripts/self_evolution_digest.py --since 2026-03-20 --until 2026-03-23`
- 按专题过滤(如 browser / ERP):`python3 scripts/self_evolution_digest.py --since 2026-03-20 --keyword browser`
- 把 `~/.qclaw/workspace/.learnings/` 中已 promoted / resolved 的经验一起纳入:`python3 scripts/self_evolution_digest.py --days 3 --with-learnings`
- 做专项梳理时连 pending learnings 也看:`python3 scripts/self_evolution_digest.py --days 3 --with-pending-learnings`
- 一键落地为文件:`python3 scripts/self_evolution_digest.py --days 3 --write reports/self-evolution-latest.md`
- 只输出本轮行动卡(适合 cron / 简报):`python3 scripts/self_evolution_digest.py --days 3 --plan`
- 行动卡直接写文件:`python3 scripts/self_evolution_digest.py --since 2026-03-21 --plan --write reports/self-evolution-action-card.md`
- 输出标准日志模板（复制到当天 memory 即可）:`python3 scripts/self_evolution_digest.py --template`
- 直接把标准模板追加到今日日志末尾:`python3 scripts/self_evolution_digest.py --append-template`
- 现在除了 bullet，也会提取叙述型日志中的 `**问题** / **根因** / **结论** / **修复操作**` 与“今日完成 / 待解决 / 问题解决”等标题；写 memory 时不必强行改成列表体
- 若要让行动卡更准，优先用脚本模板落地；至少显式写出“最近完成 / 最近失败/卡住 / 可复用经验 / 薄弱点 / 可落地改进 / 实际产出”六行
- 用途:自动汇总 `memory/` 中的"完成 / 失败卡住 / 经验 / 薄弱点 / 改进",并可联动 `~/.qclaw/workspace/.learnings/` 中已升格经验,支持专题过滤、行动卡、模板生成与写入文件,避免每次手工翻日志、手工抄摘要

Add whatever helps you do your job. This is your cheat sheet.
