# OpenClaw Agent Team 设计方案 v1

## 目标

在 OpenClaw 上建立一套长期可运行、可扩展、低串味、可追责的 Agent Team 系统。

核心要求：
1. 每个 Team 成员有独立职责
2. 每个 Team 成员有独立记忆边界
3. 任务可以被稳定拆解、派发、汇总
4. 共享信息明确沉淀，避免上下文污染
5. 优先使用 OpenClaw 原生能力，而不是额外引入高复杂度外部多 Agent 壳子

---

## 一、总体架构

### 1. 组织形态

采用 **1 个总控 Agent + 4 个专业 Agent** 的结构：

- **Commander**：总控 / 派工 / 汇总
- **Research**：调研 / 搜索 / 证据收集
- **Build**：代码 / 修复 / 测试 / 实施
- **Ops**：自动化 / 浏览器 / 工作流 / 交付
- **Strategy**：路线图 / 优先级 / 架构取舍

### 2. 指挥链

老板 → Commander → 专业 Agent → Commander 汇总 → 老板

### 3. 原则

- 老板只需要对 Commander 下达目标
- Commander 负责把目标拆成可执行任务
- 专业 Agent 只处理自己专业边界内的问题
- 共享结论必须显式写入 shared，不允许靠“隐式记忆共享”

---

## 二、每个 Agent 的职责边界

## 1. Commander

### 职责
- 接收老板指令
- 判断该任务是单 Agent 处理还是多 Agent 协同
- 拆任务、分配优先级、指定交付物
- 汇总结果并向老板汇报
- 决定哪些结论进入共享记忆或长期记忆

### 不负责
- 深入做大规模代码实现
- 长时间做资料搜索
- 长时间做底层自动化调试

### 核心输出
- 任务拆解单
- 派工指令
- 汇总报告
- 决策摘要

---

## 2. Research

### 职责
- 搜集资料
- 查项目、查竞品、查技术路线
- 输出证据化结论
- 给出来源与可信度判断

### 不负责
- 最终产品化代码实现
- 生产环境流程维护

### 核心输出
- 调研报告
- 证据列表
- 可选方案对比
- 风险/可信度说明

---

## 3. Build

### 职责
- coding
- patch
- refactor
- test
- debug
- 生成可运行实现

### 不负责
- 长时间资料搜集
- 最终战略排序

### 核心输出
- commit
- patch
- test result
- build status
- implementation note

---

## 4. Ops

### 职责
- 自动化流程
- browser automation
- cron / workflow
- 运行链路
- 文件交付 / 执行交付

### 不负责
- 宏观战略判断
- 深度产品设计

### 核心输出
- 流程方案
- automation runbook
- 运行状态
- 交付清单

---

## 5. Strategy

### 职责
- 产品化路线图
- backlog 排序
- 架构取舍
- 中长期方案设计
- 风险与收益评估

### 不负责
- 具体代码施工
- 一线执行细节

### 核心输出
- 优先级方案
- 架构建议
- 路线图文档
- 风险评估

---

## 三、记忆系统设计

## 1. 记忆分层

采用三层记忆：

### A. 私有记忆（Per-Agent Private Memory）
路径：
- `agent-team/memory/agents/commander/`
- `agent-team/memory/agents/research/`
- `agent-team/memory/agents/build/`
- `agent-team/memory/agents/ops/`
- `agent-team/memory/agents/strategy/`

用途：
- 只记录该 Agent 的经验、偏好、坑位、工作方法
- 不给其他 Agent 默认读取

### B. 共享记忆（Shared Team Memory）
路径：
- `agent-team/memory/shared/project-status.md`
- `agent-team/memory/shared/handoffs.md`
- 后续可扩展：
  - `decisions.md`
  - `backlog.md`
  - `architecture.md`

用途：
- 跨 Agent 需要共享的信息
- 明确的交接内容
- 项目级状态

### C. 老板级长期记忆（Boss / Main Memory）
路径：
- `MEMORY.md`
- `memory/YYYY-MM-DD.md`

用途：
- 老板偏好
- 长期关系信息
- 重要决策
- 长周期战略背景

规则：
- 不是所有 Agent 都应该直接读老板级长期记忆
- 执行类 Agent 默认不直接暴露完整老板记忆

---

## 2. 防止记忆串味的规则

### 规则 1
私有记忆不共享。

### 规则 2
需要共享时，必须写入 shared 文件。

### 规则 3
老板级记忆只由 Commander 进行抽象转述，不直接全量散发。

### 规则 4
Research / Build / Ops / Strategy 的临时草稿，不直接进入 MEMORY.md。

### 规则 5
跨 Agent 传递任务时，优先传“任务包”，不传完整上下文历史。

---

## 四、任务路由机制

## 1. 单 Agent 路由

### 交给 Research
适用于：
- 搜索项目
- 查外部资料
- 竞品分析
- 项目筛选
- 可行性调研

### 交给 Build
适用于：
- 写代码
- 修 bug
- 写测试
- 调试实现
- patch / refactor

### 交给 Ops
适用于：
- 浏览器自动化
- cron / workflow
- 自动执行链路
- 文件交付
- 运行状态诊断

### 交给 Strategy
适用于：
- 路线图
- 优先级排序
- 架构取舍
- 方案比较
- 资源配置建议

---

## 2. 多 Agent 协同路由

### 模式 A：Research → Strategy → Commander
适用于：
- 新方向探索
- 外部项目筛选
- 产品决策输入

### 模式 B：Strategy → Build → Ops → Commander
适用于：
- 产品化实施
- 新功能落地
- 自动化系统建设

### 模式 C：Research → Build → Ops → Commander
适用于：
- 有明确目标，但实现路径需要先调查再落地

---

## 五、OpenClaw 中的实际映射方式

## 1. 推荐映射

每个 Team 成员最终映射为一个独立的 Agent / 会话边界：

- Commander → 主会话总控
- Research → 独立子会话 / 专项 agentId
- Build → 独立子会话 / ACP 或 coding session
- Ops → 独立子会话
- Strategy → 独立子会话

## 2. 工具层映射

### Commander
主要用：
- `sessions_spawn`
- `sessions_send`
- `sessions_history`
- `memory_search`
- `memory_get`

### Research
主要用：
- `web_search`
- `web_fetch`
- `browser`
- `read`

### Build
主要用：
- `read`
- `edit`
- `write`
- `exec`
- `sessions_spawn(runtime="acp")`

### Ops
主要用：
- `browser`
- `cron`
- `message`
- `exec`
- `gateway`（仅在明确授权时）

### Strategy
主要用：
- `read`
- `memory_search`
- `web_search`
- `sessions_history`

---

## 六、标准任务包格式

Commander 派工时，建议统一使用任务包格式：

```md
# Task Packet
- Owner:
- Goal:
- Background:
- Inputs:
- Constraints:
- Expected Output:
- Deadline/Priority:
```

作用：
- 降低上下文噪音
- 防止无关记忆污染
- 提高不同 Agent 的稳定性

---

## 七、共享文件规范

## 1. project-status.md
记录：
- 当前主线
- 当前阶段
- 已完成 / 进行中 / 待处理

## 2. handoffs.md
记录：
- From / To
- 输入
- 预期输出
- 特殊说明

## 3. 后续建议新增文件

### `agent-team/memory/shared/decisions.md`
记录正式决策。

### `agent-team/memory/shared/backlog.md`
记录待办池与优先级。

### `agent-team/memory/shared/architecture.md`
记录架构结论和边界。

---

## 八、老板如何高效指挥

老板不需要直接管所有 Agent。

推荐指挥方式：

### 方式 1：目标式
例：
- 继续推进 opencli 产品化 P0
- 把 Dify 接入纳入武器库
- 帮我找更适合 OpenClaw 的 Team 方案

### 方式 2：派工式
例：
- 让 Research 去查项目
- 让 Build 直接开工
- 让 Ops 把流程跑起来
- 让 Strategy 给优先级

### 方式 3：汇报式
例：
- 汇报当前进度
- 现在谁在做什么
- 哪个模块阻塞了

---

## 九、实施优先级建议

## Phase 1（已开始）
- 建立 Team 文件结构
- 建立共享/私有记忆边界
- 建立角色定义

## Phase 2（下一步）
- 为每个 Agent 建立更明确的 system/context 模板
- 建立任务包模板
- 建立 shared backlog / decisions

## Phase 3（后续）
- 把 Team 与 OpenClaw sessions / subagents 正式映射
- 建立 Commander 派工流程
- 建立自动汇报与交接机制

## Phase 4（增强）
- 引入 per-agent memory 检索约束
- 建立团队级 dashboard / 状态面板
- 建立自动任务路由

---

## 十、当前结论

最适合您的方案不是直接依赖外部花哨多 Agent 壳子，
而是：

**以 OpenClaw 原生 session / agentId / 工具链为底座，建立自定义 Agent Team 编排层。**

原因：
1. 更稳
2. 更容易 debug
3. 更容易做记忆隔离
4. 更适合长期演进
5. 更容易贴合您的实际工作流

---

## 下一步建议

1. 创建 `backlog.md`
2. 创建 `decisions.md`
3. 为每个 Agent 增加更详细的输入/输出模板
4. 开始把 Commander → Research / Build / Ops / Strategy 的派工流真正跑起来
