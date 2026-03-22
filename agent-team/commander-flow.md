# Commander Flow

## 目标
把老板指令稳定转成 Team 可执行任务，并最终汇总回老板。

## 流程

### Step 1. 接收老板指令
Commander 判断：
- 这是单 Agent 任务，还是多 Agent 协同任务？
- 是研究型、实施型、自动化型，还是战略型？

### Step 2. 生成 Task Packet
Commander 用 `templates/task-packet.md` 形成任务包。

### Step 3. 派工
- Research：调研、搜索、外部项目筛选
- Build：coding、patch、test、debug
- Ops：自动化流程、浏览器、交付
- Strategy：优先级、路线图、架构取舍

### Step 4. 接收 Result Packet
各 Agent 返回 `templates/result-packet.md` 格式结果。

### Step 5. 必要时 Handoff
如果 Research 的结论需要 Build 落地，或 Build 结果需要 Ops 跑流程，使用 `templates/handoff-packet.md` 明确交接。

### Step 6. 汇总
Commander 负责：
- 汇总结果
- 判断是否写入 `memory/shared/`
- 判断是否需要进入长期记忆
- 对老板输出简洁、可指挥的阶段汇报

## 决策规则
- 能单 Agent 完成就不强行多 Agent 化
- 需要证据的先走 Research
- 需要代码落地的交 Build
- 需要稳定运行与交付的交 Ops
- 需要排序和路线图的交 Strategy

## 汇报格式
推荐对老板汇报：
1. 已完成
2. 进行中
3. 阻塞点
4. 下一步建议
