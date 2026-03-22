# Agent Team

目标：在 OpenClaw 上建立可长期运行的多 Agent 团队系统。

## 结构
- `agents/`：每个 Team 成员的角色定义
- `memory/agents/<agent>/`：每个 Agent 的私有记忆
- `memory/shared/`：团队共享记忆、handoff、决策

## 规则
1. 每个 Agent 只读写自己的私有记忆目录
2. 共享结论写入 `memory/shared/`
3. 老板级长期记忆不直接暴露给所有执行 Agent
4. Commander 负责任务拆解、派发、汇总

## 当前 Team 成员
- commander
- research
- build
- ops
- strategy
- news-daily
