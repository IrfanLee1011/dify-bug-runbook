# OpenClaw Agent + Feishu 落地检查清单

## 1. 输入信息

在开始前补齐：

- Agent 名称：
- Agent 显示名：
- Agent 用途：
- 默认模型：
- workspace 路径：
- memory 路径 / 方案：
- skill 范围：
- 飞书显示名：
- account 名：
- App ID：
- App Secret：

---

## 2. Agent 本体配置检查

### Agent 定义
- [ ] OpenClaw 中已存在独立 Agent 定义
- [ ] Agent 名称稳定且与 bindings 目标一致
- [ ] Agent 用途 / 边界已明确

### 模型
- [ ] 默认模型已显式配置
- [ ] 不依赖全局默认模型兜底

### Workspace
- [ ] 独立 workspace 已创建
- [ ] 输出文件不会与其他 Agent 混用

### Memory
- [ ] 独立 memory 策略已明确
- [ ] 长期记忆文件位置已明确
- [ ] daily memory 目录已明确

### Skills
- [ ] 独立或明确约束的 skill 范围已定义
- [ ] 不会无边界继承所有主 Agent 能力

---

## 3. OpenClaw 配置检查

### 配置文件
- [ ] 已确认配置文件位置（通常为 `~/.openclaw/openclaw.json`）

### Feishu Channel
- [ ] `channels.feishu.enabled = true`
- [ ] `channels.feishu.accounts.<account>` 已创建
- [ ] `channels.feishu.accounts.<account>.appId` 已填写
- [ ] `channels.feishu.accounts.<account>.appSecret` 已填写
- [ ] `channels.feishu.accounts.<account>.dmPolicy = open`
- [ ] `channels.feishu.accounts.<account>.allowFrom = ["*"]`

### 路由
- [ ] bindings 已指向目标 Agent
- [ ] 新增账号不会被 `defaultAccount` 或默认 agent 抢走
- [ ] 目标 Agent 模型已配置

### 修改后处理
- [ ] OpenClaw 已重新加载配置

---

## 4. 飞书后台检查

### 机器人
- [ ] 机器人能力已启用

### 事件与回调
- [ ] 已添加 `im.message.receive_v1`
- [ ] 接收方式为长连接（若当前方案依赖长连接）
- [ ] `读取用户发给机器人的单聊消息` = 已开通
- [ ] `接收群聊中@机器人消息事件` = 已开通
- [ ] `获取群组中所有消息（敏感权限）` 状态符合业务需要

### 权限管理
- [ ] `im:message`（应用身份）已开通
- [ ] `im:message`（用户身份）已开通或已确认不需要
- [ ] 其他消息权限按事件页提示补齐

### 版本管理与发布
- [ ] 最新版本已发布

---

## 5. 测试清单

### 群聊 @ 测试
- [ ] 在群聊 @机器人 发“你好”
- [ ] 收到正常回复

### 单聊测试
- [ ] 从飞书搜索进入应用主页
- [ ] 点击“发消息”
- [ ] 发送“你好”
- [ ] 收到正常回复

### 飞书事件日志测试
- [ ] 日志检索筛选 `im.message.receive_v1`
- [ ] 刚才的测试消息产生了新事件
- [ ] 返回状态为 `SUCCESS`

### OpenClaw 路由测试
- [ ] 真实会话进入目标 Agent
- [ ] 实际模型命中目标模型
- [ ] 不是主 Agent 兜底回复

---

## 6. 故障判断

### A. 群聊通、单聊不通
优先检查：
- 单聊是否从应用主页发起
- 单聊权限是否已开通
- 飞书日志里是否有单聊事件

### B. 飞书日志没有新事件
优先判断为飞书侧未投递。

### C. 飞书日志有事件，但没回复
优先判断为 OpenClaw 路由或 agent 绑定问题。

### D. 回复了，但不是目标 Agent
优先判断为 bindings / 默认路由配置问题。
