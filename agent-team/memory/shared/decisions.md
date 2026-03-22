# Team Decisions

## 2026-03-22
- 决定基于 OpenClaw 原生 session / agentId / 工具链搭建 Agent Team，而不是优先依赖外部多 Agent 壳子。
- 决定采用 1 个 Commander + 4 个专业 Agent（Research / Build / Ops / Strategy）的组织结构。
- 决定实行 per-agent memory isolation：私有记忆不默认共享，跨 Agent 信息必须写入 shared。
- 当前实施顺序：先完成 opencli 主线与 Dify P0，再继续实装 Agent Team。
