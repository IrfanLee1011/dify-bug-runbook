# First Dispatch Drill

## Dispatch 1
### From Commander → Build

# Task Packet
- Owner: Build
- Requested By: Commander
- Goal: 继续 opencli 主线，准备下一阶段 Dify / adapter 增强项
- Background: 当前已完成 A1 可观测化、auth gate 骨架、Dify workflow-run/detail/wait
- Inputs:
  - opencli 当前分支进度
  - Dify adapter 现有 3 个命令
- Constraints:
  - 优先保持 typecheck / build / tests 稳定
  - 不引入高风险大改
- Priority: P0
- Expected Output:
  - 下一阶段代码施工建议
  - 明确是补 app-run 还是补真实示例 adapter
- Deliver Back To: Commander
- Notes: 以低 bug、可持续产品化为准

---

## Dispatch 2
### From Commander → Ops

# Task Packet
- Owner: Ops
- Requested By: Commander
- Goal: 为 Dify 与浏览器双链路形成更清晰的运行交付视角
- Background: 当前已有 opencli bridge、browser-use、Dify workflow API adapter
- Inputs:
  - Dify_API_Adapter_P0_方案.md
  - agent-team/team-mapping.md
- Constraints:
  - 先文档化和流程化，不急于大规模自动执行
- Priority: P1
- Expected Output:
  - 运行准备清单
  - 环境/交付/runbook 建议
- Deliver Back To: Commander
- Notes: 强调可运行、可交付、可恢复

---

## Dispatch 3
### From Commander → Strategy

# Task Packet
- Owner: Strategy
- Requested By: Commander
- Goal: 给出下一阶段优先级排序
- Background: opencli 主线、Dify 接入、Agent Team 第一阶段都已形成阶段性成果
- Inputs:
  - team-status-board.md
  - team-mapping.md
- Constraints:
  - 优先考虑老板的即时可用性和长期稳定性
- Priority: P0
- Expected Output:
  - 未来 1-2 轮最优施工顺序
- Deliver Back To: Commander
- Notes: 输出必须简洁可执行
