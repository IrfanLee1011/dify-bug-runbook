## [LRN-20260325-001] best_practice

**Logged**: 2026-03-25T19:22:00+08:00
**Priority**: high
**Status**: promoted
**Area**: config

### Summary
When creating a new OpenClaw Agent, document and configure the Agent body first (model, workspace, memory, skills), then configure channel integrations like Feishu.

### Details
A recurring mistake is to treat a new Agent rollout as only a channel-integration problem. In practice, a production-ready Agent needs both layers:
1. OpenClaw Agent definition: stable agent id/name, explicit default model, isolated workspace, independent memory strategy, and bounded skill set.
2. Channel integration: Feishu account/app binding, dmPolicy, allowFrom, bindings, event subscriptions, permissions, and release validation.

The successful rollout pattern learned from the 星期 New setup is:
- Define the Agent first
- Configure OpenClaw routing second
- Configure Feishu third
- Validate with event logs and real session/model checks last

### Suggested Action
For every future Agent rollout, use a single end-to-end checklist/skill that includes both OpenClaw core configuration and external channel configuration. Never write a partial integration-only playbook.

### Metadata
- Source: conversation
- Related Files: skills/feishu-news-agent/SKILL.md, skills/feishu-news-agent/references/feishu-agent-rollout-checklist.md
- Tags: openclaw, agent-rollout, feishu, config, best-practice
- Pattern-Key: rollout.agent-first-then-channel
- Recurrence-Count: 1
- First-Seen: 2026-03-25
- Last-Seen: 2026-03-25
- Promoted: AGENTS.md

### Resolution
- **Resolved**: 2026-03-30T09:00:00+08:00
- **Notes**: Promoted the durable “Agent first, channel second” rollout rule into `AGENTS.md` so future OpenClaw Agent setup work starts from agent-body definition before external channel integration.

---

## [LRN-20260325-002] best_practice

**Logged**: 2026-03-25T19:22:00+08:00
**Priority**: high
**Status**: pending
**Area**: infra

### Summary
For Feishu bot debugging, `im.message.receive_v1` event logs are the decisive split between platform-side and OpenClaw-side issues.

### Details
When a Feishu bot can respond in group chat but not in direct messages, the fastest diagnostic path is:
- Trigger a fresh direct message from the app homepage
- Check Feishu event logs for a new `im.message.receive_v1` entry

Interpretation:
- If no new event appears, the problem is on Feishu's side: permissions, reachability, app release, or entry path.
- If the event appears but there is no reply, the problem is on OpenClaw's side: bindings, account routing, agent mapping, or model hit.

This is much more reliable than guessing from UI behavior alone.

### Suggested Action
Bake event-log verification into every Feishu rollout and troubleshooting checklist. Treat it as mandatory, not optional.

### Metadata
- Source: conversation
- Related Files: skills/feishu-news-agent/SKILL.md
- Tags: feishu, logs, event-debugging, openclaw, routing
- Pattern-Key: debug.feishu-event-log-first
- Recurrence-Count: 1
- First-Seen: 2026-03-25
- Last-Seen: 2026-03-25

---

## [LRN-20260326-001] best_practice

**Logged**: 2026-03-26T09:05:00+08:00
**Priority**: high
**Status**: promoted
**Area**: infra

### Summary
For Feishu direct-message debugging, distinguish three stages in order: event receipt, agent dispatch, and reply delivery; do not infer “no DM received” from missing visible replies alone.

### Details
This round of Feishu debugging showed a repeatable failure pattern: the bot did receive p2p messages, OpenClaw did dispatch them to the correct agent, and the agent did generate a reply, but Feishu rejected the outbound send with permission errors (`im:message`, `im:message:send_as_bot`, and sometimes reaction permissions). Looking only at UI symptoms or missing fresh sessions can produce a false diagnosis of “single chat not received”.

The stable diagnostic order is:
1. Check gateway logs for `received message ... (p2p)` and `DM from ...` to confirm receipt.
2. Check for `dispatching to agent` to confirm routing.
3. Check for `final reply failed` or Feishu permission errors to confirm outbound delivery failure.

This split is more precise than using user-visible reply behavior as the primary signal.

### Suggested Action
When Feishu DMs appear silent, inspect gateway logs before concluding the event never arrived. Treat outbound send permissions as a separate layer from inbound event permissions.

### Metadata
- Source: conversation
- Related Files: /Users/irfan/.openclaw/logs/gateway.log, TOOLS.md
- Tags: feishu, dm, logs, send-as-bot, debugging
- See Also: LRN-20260325-002
- Pattern-Key: debug.feishu-receive-dispatch-send-split
- Recurrence-Count: 1
- First-Seen: 2026-03-26
- Last-Seen: 2026-03-26
- Promoted: TOOLS.md

### Resolution
- **Resolved**: 2026-03-28T21:39:00+08:00
- **Notes**: The three-stage Feishu DM diagnostic order was promoted into `TOOLS.md` under the Feishu single-chat troubleshooting notes so future debugging starts from gateway logs instead of UI symptoms.

---

## [LRN-20260328-001] best_practice

**Logged**: 2026-03-28T09:00:00+08:00
**Priority**: high
**Status**: promoted
**Area**: config

### Summary
When editing Dify workflows with similar names, lock the real app id first, then edit the draft, then publish; never rely on title matching alone.

### Details
Recent Dify workflow work surfaced a repeatable tool-level failure mode: multiple flows can have near-identical names, so editing by visible title or conversational reference can silently land changes in the wrong workflow. The stable prevention order is:
1. Confirm the current tab or target workflow's real app id.
2. Edit only that workflow's draft.
3. Publish after verifying the draft belongs to the intended app.

This is durable because the failure mode is not business-specific; it is caused by Dify's workflow identification surface and can recur in any future workflow iteration task.

### Suggested Action
Treat “lock app id → edit draft → publish” as a mandatory preflight for all Dify workflow changes. Keep the rule in workspace tool notes so it is reused instead of rediscovered.

### Metadata
- Source: conversation
- Related Files: memory/2026-03-26.md, memory/2026-03-27.md, memory/LOGGING_STANDARD.md, TOOLS.md
- Tags: dify, workflow, app-id, draft, publish, best-practice
- Pattern-Key: dify.lock-app-id-before-draft-edit
- Recurrence-Count: 2
- First-Seen: 2026-03-26
- Last-Seen: 2026-03-27
- Promoted: TOOLS.md

---

## [LRN-20260329-001] best_practice

**Logged**: 2026-03-29T21:00:00+08:00
**Priority**: medium
**Status**: resolved
**Area**: docs

### Summary
When a review/scoring tool uses separate display labels and internal scoring labels, normalize aliases first before compliance checks or ranking.

### Details
Today's self-improvement review found a silent-quality bug in `scripts/self_evolution_digest.py`: `check_logging_compliance()` validated entries against labels like `可复用经验 / 可落地改进`, while the action-card scoring path passed shorter aliases like `经验 / 改进`. Because the labels were semantically equivalent but not normalized, the compliance rule looked present yet was not actually applied to those categories during scoring. This kind of mismatch is dangerous because it does not throw a visible error; it quietly distorts ranking quality over repeated reviews.

### Suggested Action
For any workflow that has both presentation labels and machine-judged labels, add a single normalization layer before validation, scoring, or routing. Prefer one canonical label set internally and treat all display aliases as inputs to normalize.

### Metadata
- Source: conversation
- Related Files: scripts/self_evolution_digest.py, memory/2026-03-29.md
- Tags: self-improvement, normalization, scoring, compliance, silent-failure
- Pattern-Key: review.normalize-label-alias-before-check
- Recurrence-Count: 1
- First-Seen: 2026-03-29
- Last-Seen: 2026-03-29

### Resolution
- **Resolved**: 2026-03-29T10:22:00+08:00
- **Notes**: Added `normalize_compliance_label()` and verified that `经验 / 改进 / 薄弱点` samples now pass the intended compliance checks before scoring.

---

## [LRN-20260330-001] process

**Logged**: 2026-03-30T10:00:00+08:00
**Priority**: medium
**Status**: promoted
**Area**: process

### Summary
为 pending learnings 建立"场景触发-验证-推进"闭环：在对应技术场景出现时，按 checklist 回放 learning 并更新状态。

### Details
当前 `.learnings` 中 pending 项（如 Dify workflow-runs 405、飞书每日升级汇报）停留在"已记录、待验证"，缺少下次触发时的标准验收动作。建立闭环机制：
1. **触发条件识别**：当任务涉及 Dify API 调试 / 飞书群汇报 Agent / Agent rollout 时，先检索 `.learnings` 相关 pending 项
2. **标准验收动作**：按 learning 的 Suggested Action 执行，记录验证结果
3. **状态推进**：验证成功后把 Status 从 pending 改为 promoted/resolved，并更新 Resolution 字段

### Suggested Action
在涉及以下场景的任务开始时，先执行 `grep -i "pending" ~/.qclaw/workspace/.learnings/*.md` 检索相关 learning，按 checklist 回放验证后更新状态。

### Metadata
- Source: self-evolution cycle
- Related Files: `.learnings/LEARNINGS.md`, `.learnings/ERRORS.md`, `.learnings/FEATURE_REQUESTS.md`
- Tags: process, learning-lifecycle, pending-verification, checklist
- Pattern-Key: process.pending-learning-verification-loop
- Recurrence-Count: 1
- First-Seen: 2026-03-30
- Last-Seen: 2026-03-30
- Promoted: TOOLS.md

---

## [LRN-20260330-002] best_practice

**Logged**: 2026-03-30T21:00:00+08:00
**Priority**: high
**Status**: promoted
**Area**: config

### Summary
通过浏览器脚本批量改写 Dify workflow/tool 配置时，必须强制使用 UTF-8 端到端写入，并在写回后立即核对中文字段；否则极易把标题、提示词和工具文案写成乱码。

### Details
今晚在 Dify 的 6 个 app 上做批量 draft/tool 更新时，流程本身成功了，但中文标题、描述、工具文案出现了整体乱码。根因不是 Dify 业务配置错，而是浏览器脚本/AppleScript/JSON 串联写入时发生编码污染。这个失败模式有几个稳定特征：
1. API 返回 200，不代表中文内容安全；编码污染可以在“成功写入”的情况下发生。
2. 通过脚本拼接中文 JSON、再经 AppleScript 注入页面 JavaScript 时，最容易出现 mojibake。
3. 一旦 workflow tool 的 label/description 被污染，主智能体工具列表、页面文案、卡片输出都会一起变脏。
4. 最稳的预防方式是：UTF-8 文件落盘 → 读取文件内容注入 → POST 前后抽样校验中文字段 → 立即回读页面/接口确认。

### Suggested Action
后续凡是通过浏览器脚本批量更新 Dify 中文配置，统一采用“UTF-8 文件中转 + 写后即读回校验”的流程，不要直接在多层 shell/AppleScript/JS 字符串中内联大段中文配置。

### Metadata
- Source: conversation
- Related Files: TOOLS.md, memory/2026-03-30.md
- Tags: dify, encoding, utf8, applescript, browser-js, mojibake
- Pattern-Key: dify.bulk-write-utf8-roundtrip-check
- Recurrence-Count: 1
- First-Seen: 2026-03-30
- Last-Seen: 2026-03-30
- Promoted: TOOLS.md

---

## [LRN-20260331-001] best_practice

**Logged**: 2026-03-31T09:00:00+08:00
**Priority**: high
**Status**: promoted
**Area**: infra

### Summary
For OpenClaw cron jobs that proactively deliver to a Feishu conversation, specify both `delivery.channel=feishu` and an explicit `delivery.to=chat:...` (or user target); setting only the recipient can still fail with `SESSION_ERROR`.

### Details
Today's migration of the news digest from `newdaily` to `news-agent` exposed a delivery-layer contract that is easy to miss: the cron job may have a valid target chat id, but if the top-level delivery block does not also declare the channel, the run can still fail with `SESSION_ERROR` instead of routing the finished output into Feishu. The durable configuration pattern is:
1. Keep the cron payload/session target valid as usual.
2. For proactive Feishu delivery, set `delivery.channel=feishu`.
3. Also set `delivery.to=chat:<chat_id>` (or the intended explicit recipient).
4. Validate with a manual run before relying on the next scheduled trigger.

This is broadly reusable because it concerns OpenClaw cron delivery semantics rather than one specific news workflow.

### Suggested Action
Whenever creating or repairing a cron job that should proactively deliver into Feishu, treat `delivery.channel + delivery.to` as a mandatory pair and do one manual trigger to confirm routing before considering the schedule fixed.

### Metadata
- Source: conversation
- Related Files: memory/2026-03-31.md, TOOLS.md
- Tags: openclaw, cron, feishu, delivery, session-error, routing
- Pattern-Key: cron.feishu-delivery-channel-plus-target
- Recurrence-Count: 1
- First-Seen: 2026-03-31
- Last-Seen: 2026-03-31
- Promoted: TOOLS.md

### Resolution
- **Resolved**: 2026-03-31T09:00:00+08:00
- **Notes**: Promoted the Feishu cron delivery pairing rule into `TOOLS.md` after validating it during the news-agent migration.

---

## [LRN-20260331-001] best_practice

**Logged**: 2026-03-31T21:01:41+08:00
**Priority**: high
**Status**: pending
**Area**: config

### Summary
When converting a Dify workflow tool from LLM-generated output to hard-coded code-node output, you must validate three layers together: workflow graph wiring, code-node variable validity, and workflow-tool provider rebinding.

### Details
Today's diet-card repair showed a repeatable Dify failure mode. Updating prompt text alone did not change runtime output. Even after adding a code node, runtime still returned old cards because multiple layers were independently stale or invalid:
1. The code node referenced a non-existent start variable (`tenant_id`), which made the workflow editor report invalid variables.
2. The code node Python used unsafe multiline string literals, causing `unterminated string literal` errors at runtime even though the graph looked correct.
3. After workflow fixes, the mounted workflow tool provider (`diet_card_main`) still needed an explicit provider update to pick up the latest published workflow behavior.
4. Direct draft-run validation of the card workflow isolated the problem faster than repeatedly testing only through the main agent.

### Suggested Action
For future Dify workflow-tool repairs, use this order:
1. Validate start-node variables against code-node references.
2. Use safe triple-quoted Python literals for embedded JSON/card payloads.
3. Confirm graph wiring is exactly `start -> code -> end` if hard-coding output.
4. Publish the workflow.
5. Re-run `tool-provider/workflow/update` for the mounted tool.
6. Test the workflow directly via `/workflows/draft/run` before retesting through the main agent.

### Metadata
- Source: conversation
- Related Files: memory/2026-03-31.md
- Tags: dify, workflow-tool, code-node, provider-refresh, hardcoded-cards
- Pattern-Key: dify.workflow-tool.refresh-after-code-change
- Recurrence-Count: 1
- First-Seen: 2026-03-31
- Last-Seen: 2026-03-31

---

## [LRN-20260401-001] best_practice

**Logged**: 2026-04-01T09:00:00+08:00
**Priority**: high
**Status**: promoted
**Area**: infra

### Summary
When OpenClaw Control Center shows runtime jobs as “执行延迟”, triage startup mode before debugging workers; `dev:ui` / non-continuous mode can create false delay alarms, and agent deletion also requires runtime-state cleanup beyond main config.

### Details
The 2026-03-30 to 2026-03-31 Control Center cleanup exposed a reusable OpenClaw operating rule. Visible runtime alarms in the UI were not caused by broken heartbeat workers; they were caused by launching Control Center in a UI-only / non-continuous monitoring mode. At the same time, deleting an agent only from `openclaw.json` was insufficient because stale state also remained in QClaw/OpenClaw agent directories and Control Center runtime JSON, which kept the removed agent visible in the UI.

The stable diagnostic order is:
1. Separate **startup mode**, **runtime health**, and **config state** instead of trusting the UI label literally.
2. If Control Center shows `Task heartbeat worker` / `Runtime monitor loop` delayed, confirm whether it is running in continuous mode before treating it as a worker fault.
3. If an agent still appears after deletion, clean all state layers: main config, `~/.qclaw/agents`, `~/.qclaw/workspace-*`, `~/.openclaw/agents`, and Control Center runtime JSON.

### Suggested Action
Document Control Center false-delay triage and full agent-cleanup scope in workspace tool notes so future OpenClaw maintenance starts from startup mode + state-layer checks instead of repeated UI-level debugging.

### Metadata
- Source: self-improvement review
- Related Files: memory/2026-03-30.md, memory/2026-03-31.md, TOOLS.md
- Tags: openclaw, control-center, runtime-monitor, false-alarm, agent-cleanup
- Pattern-Key: openclaw.control-center-mode-and-runtime-state-split
- Recurrence-Count: 1
- First-Seen: 2026-03-30
- Last-Seen: 2026-04-01
- Promoted: TOOLS.md

### Resolution
- **Resolved**: 2026-04-01T09:00:00+08:00
- **Notes**: Promoted the Control Center startup-mode triage and full runtime-state cleanup rule into `TOOLS.md` for future OpenClaw maintenance.

---
