## [LRN-20260325-001] best_practice

**Logged**: 2026-03-25T19:22:00+08:00
**Priority**: high
**Status**: pending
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
**Status**: pending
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

---
