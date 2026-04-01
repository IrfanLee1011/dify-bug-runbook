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

## Dify / Workflow 本地备注

- Dify 内若存在多条近似命名 flow，**先锁真实 app id，再改 draft，再发布**；不要只凭标题、标签页文案或口头描述判断目标 workflow。
- 若用户反馈“明明改了但页面没变化”，优先怀疑 **改错 workflow / draft 目标错位**，先回查当前 tab 对应 app id。
- 通过浏览器脚本 / AppleScript / 页面内 JavaScript **批量改写 Dify 中文配置**时，必须走 **UTF-8 文件中转 → 写入 → 立即读回校验**；不要在多层 shell/AppleScript/JS 字符串里直接内联大段中文 JSON，否则即使接口 200，也可能把标题、描述、工具文案整体写成乱码。
- 批量改写后，至少立即回读 3 类字段做抽样验收：**app 名称/工具 label、Prompt 中文正文、卡片/页面中文文案**；不要等用户反馈后才发现 mojibake。
- Dify 控制台接口不要想当然复用同一 HTTP method：**app 元信息更新**（`/console/api/apps/{id}`）与 **workflow draft 更新 / publish** 不是同一契约。已验证 app 信息更新走错 POST 会直接 405；改 app 名称/描述前先确认该接口 method。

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
- 对需要 **主动投递到飞书会话** 的 cron job，`delivery` 配置里不要只写目标会话；必须同时写 **`delivery.channel=feishu` + `delivery.to=chat:...`（或显式 user 目标）**，否则即使目标 chat id 正确也可能报 `SESSION_ERROR`。
- 修 cron 投递链路后，先 **手动 run 一次** 再等下次定时触发；不要只看配置表面正确就认为投递已修复。

## OpenClaw / Control Center 本地备注

- 若 `openclaw-control-center` 页面里 `Task heartbeat worker` / `Runtime monitor loop` 显示“执行延迟”，先查是不是只用 `dev:ui` / 非持续监控模式启动；**先确认 startup mode，再判断 worker 是否真的异常**。
- Control Center 类问题要拆成 3 层排查：**启动模式**、**运行态**、**配置态**；不要只看 UI 告警文案就直接判定服务坏了。
- 删除某个 agent 时，不能只改 `~/.openclaw/openclaw.json`；还要联查并清理 `~/.qclaw/agents/`、`~/.qclaw/workspace-*`、`~/.openclaw/agents/` 以及 Control Center `runtime/*.json`，否则 UI 可能继续显示已删除 agent 的残留。

## Messages / 验证码 本地备注

- 若要在 Mac 上用 `imsg` / 自动化读取 Messages,先确认当前运行时已获 **Full Disk Access**;否则读取 `~/Library/Messages/chat.db` 会直接被系统拒绝。
- 针对"验证码及时查看"的正确实现路径:**以 iPhone 为短信接收与垃圾过滤源**,Mac 只做同步与通知,不要额外在桌面侧建立一套独立短信抓取逻辑。
- 若目标是"Mac 只看到 iPhone 正常看到的信息",优先检查:iPhone 信息转发、Mac Messages 登录状态、Mac 通知样式是否为"提醒"。

## 自我进化 / 复盘 本地备注

### 强制规范（必读）

**日志书写规范文档**: `memory/LOGGING_STANDARD.md`

写 memory 前必须确认：
1. **问题事实 vs 流程结论必须分离** —— 不要混写，用 `**问题** / **根因** / **结论**` 格式
2. **自我进化记录必须使用标准6字段模板** —— 用 `--append-template` 一键生成
3. **可复用经验必须包含触发条件+标准动作+参考位置**
4. **薄弱点必须包含具体表现+影响范围**
5. **可落地改进必须包含具体动作+产出物+验证方式**

### 快速命令

| 场景 | 命令 |
|------|------|
| 最近3天复盘 | `python3 scripts/self_evolution_digest.py --days 3` |
| 日期窗口复盘 | `python3 scripts/self_evolution_digest.py --since 2026-03-20 --until 2026-03-23` |
| 专题过滤 | `python3 scripts/self_evolution_digest.py --keyword browser` |
| 含 learnings | `python3 scripts/self_evolution_digest.py --days 3 --with-learnings` |
| 输出行动卡 | `python3 scripts/self_evolution_digest.py --days 3 --plan` |
| 输出规范审计 | `python3 scripts/self_evolution_digest.py --days 3 --compliance-report` |
| 生成标准模板 | `python3 scripts/self_evolution_digest.py --template` |
| 追加模板到今日日志 | `python3 scripts/self_evolution_digest.py --append-template` |
| pending learning 验收 | 优先执行 `python3 scripts/self_evolution_digest.py --pending-checklist` 输出验收清单；若需原始检索再用 `grep -i "pending" ~/.qclaw/workspace/.learnings/*.md` |
| **追加模板到今日日志** | `python3 scripts/self_evolution_digest.py --append-template` |
| 落地到文件 | `python3 scripts/self_evolution_digest.py --days 3 --write reports/self-evolution-latest.md` |

### 书写技巧

- 现在除了 bullet，也会提取叙述型日志中的 `**问题** / **根因** / **结论** / **修复操作**` 与"今日完成 / 待解决 / 问题解决"等标题
- 行动卡会**优先挑可复用流程/规则/脚本类条目**，自动降权"已解决事项""一次性事实""单纯权限开通动作"
- 对**最近 1-3 天**的条目加权，避免旧经验压过当前问题
- 复盘脚本现在会**自动检查规范符合性**，违规条目会被降权
- 用途:自动汇总 `memory/` 中的"完成 / 失败卡住 / 经验 / 薄弱点 / 改进"，联动 `~/.qclaw/workspace/.learnings/`，支持专题过滤、行动卡、模板生成与写入文件
- 若本轮复盘只是**验证旧规则是否已落位**，不要为凑数量重复新增 learning；优先检查对应经验是否已进入 `.learnings / TOOLS.md / AGENTS.md`，并推进旧条目状态（pending → promoted/resolved）。

Add whatever helps you do your job. This is your cheat sheet.
