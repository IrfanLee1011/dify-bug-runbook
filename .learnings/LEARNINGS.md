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
