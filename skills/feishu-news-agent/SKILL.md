---
name: feishu-news-agent
description: "在飞书中从零落地一个新的 OpenClaw Agent。适用于：创建新的 Agent、给 Agent 绑定独立飞书应用、打通单聊和群聊 @、排查飞书消息事件不生效、为新闻/客服/运营等场景复制一套可复用的 Agent 接入流程。用户表达如：'新建一个飞书 Agent'、'给这个 Agent 接飞书'、'让它支持单聊和群聊'、'把 Agent 落地到飞书'、'复制一个和星期 New 类似的新机器人' 时使用。"
---

# Feishu Agent 落地 Skill

这个 skill 用来把一个新的 OpenClaw Agent 真正落到飞书里，形成**可单聊、可群聊 @、可独立模型、可独立账号**的一套接入方案。

## 适用范围

当用户要做以下事情时，使用本 skill：

- 新建一个独立 Agent（例如新闻 Agent、客服 Agent、销售 Agent）
- 给该 Agent 配一个独立飞书应用/机器人
- 打通飞书单聊入口
- 打通飞书群聊 @
- 检查为什么群聊可以、单聊不行
- 复制现有 Agent（如星期 New）的接入方式到另一个新 Agent

## 结果定义

完成后必须同时满足这 4 项：

1. OpenClaw 里有独立 Agent 路由
2. 飞书里有独立 App / Bot 账号
3. 单聊给机器人有响应
4. 群聊 @机器人 有响应

如果 4 项没全满足，不算完成。

---

## 核心工作流

### 第 1 步：创建新的 Agent 方案

先明确这 6 个字段：

- Agent 名称
- Agent 用途
- 绑定模型
- 飞书显示名称
- 飞书 App ID / App Secret
- OpenClaw 内部 account 名

推荐命名规则：

- Agent 名称：面向业务，例如 `news-agent` / `sales-agent`
- account 名：短、小写，例如 `news` / `sales`
- 飞书显示名称：面向人，例如 `星期 New` / `销售助理`

如果用户没有给齐，优先补这 3 个最关键字段：

- Agent 名称
- 飞书显示名称
- 模型

### 第 2 步：在 OpenClaw 配置中新增飞书 account

先明确：**新 Agent 落地飞书，不只是飞书后台开权限，还必须在 OpenClaw 配置文件里补齐 channel + account + binding。**

常见配置文件位置：

- `~/.openclaw/openclaw.json`

在飞书 channel 配置中新增一个独立 account，至少包含：

- `appId`
- `appSecret`
- `dmPolicy: open`
- `allowFrom: ["*"]`

同时确认：

- channel 已启用
- bindings 已把该飞书 bot 路由到目标 Agent
- 如需区分默认账号，检查 `defaultAccount`

**必须验证的配置点：**

- `channels.feishu.enabled = true`
- `channels.feishu.accounts.<accountName>` 已存在
- `channels.feishu.accounts.<accountName>.appId` 已填写
- `channels.feishu.accounts.<accountName>.appSecret` 已填写
- `channels.feishu.accounts.<accountName>.dmPolicy = open`
- `channels.feishu.accounts.<accountName>.allowFrom = ["*"]`
- `bindings` 中有该账号到目标 agent 的路由

#### 最小可用配置示例

下面是一个最小可用思路，按你的实际配置结构调整：

```json
{
  "channels": {
    "feishu": {
      "enabled": true,
      "defaultAccount": "main",
      "dmPolicy": "open",
      "accounts": {
        "main": {
          "appId": "cli_xxx_main",
          "appSecret": "main_secret",
          "dmPolicy": "open",
          "allowFrom": ["*"]
        },
        "news": {
          "appId": "cli_xxx_news",
          "appSecret": "news_secret",
          "dmPolicy": "open",
          "allowFrom": ["*"]
        }
      }
    }
  }
}
```

#### 新增第二个飞书 Agent 的典型增量

如果你已经有一个 `main` 飞书账号，现在要新增一个 `news` 账号，核心就是补这一段：

```json
{
  "channels": {
    "feishu": {
      "accounts": {
        "news": {
          "appId": "cli_a948f3772ef8dbd7",
          "appSecret": "YOUR_APP_SECRET",
          "dmPolicy": "open",
          "allowFrom": ["*"]
        }
      }
    }
  }
}
```

#### 路由绑定示例

除了 account，还要把该飞书 bot 命中到目标 Agent。不同配置版本的 bindings 结构可能略有差异，但原则不变：

- 识别来源 channel = `feishu`
- 命中 account = `news`
- 路由到目标 agent = `news-agent`

示意写法：

```json
{
  "bindings": [
    {
      "channel": "feishu",
      "account": "news",
      "agent": "news-agent"
    }
  ]
}
```

如果当前环境不是数组结构，而是对象结构，也保持同一原则：**让飞书 `news` 账号稳定落到 `news-agent`。**

#### 需要特别注意的配置项

1. `defaultAccount` 只决定默认走哪个账号，不会自动帮你把新 bot 正确路由到新 agent
2. `dmPolicy: open` 是单聊放行的关键项之一
3. `allowFrom: ["*"]` 可以先用于验证链路，后续如有安全要求再收紧
4. 只加飞书账号、不加 bindings，常见结果是：
   - 消息能进 OpenClaw
   - 但被默认 Agent 吃掉
   - 或者落不到你想要的模型

#### 修改配置后的动作

做完配置修改后，必须继续完成这 3 步：

1. 让 OpenClaw 重新加载配置
2. 去飞书后台确认权限 / 事件 / 发布状态
3. 做单聊与群聊验收测试

如果需要改 OpenClaw 配置，优先使用配置工具；如必须手改文件，也要记录变更内容。

### 第 3 步：在飞书开发者后台确认应用能力

进入该飞书应用后台，逐项检查：

1. **机器人** 页面已启用
2. **事件与回调** 页面已添加 `im.message.receive_v1`
3. **订阅方式** 为长连接（若当前方案依赖 OpenClaw 长连接）
4. **版本管理与发布** 中最新版本已发布

如果没发布版本，很多修改不会生效。

### 第 4 步：开通消息相关权限

进入 **权限管理**，检查并开通至少这些权限：

- 获取与发送单聊、群组消息（`im:message`）- 应用身份
- 获取与发送单聊、群组消息（`im:message`）- 用户身份（建议也开）
- 获取群组中所有消息（敏感权限）（如业务需要）
- 其他与消息事件相关的权限按事件页提示补齐

然后进入 **事件与回调 → 接收消息（im.message.receive_v1）**，确认该事件下方显示以下权限为**已开通**：

- 读取用户发给机器人的单聊消息
- 接收群聊中@机器人消息事件
- 获取群组中所有消息（敏感权限）（如果业务需要读全量群消息）

### 第 5 步：发布版本

凡是飞书后台改过以下内容后，都要确认已发布：

- 权限
- 事件订阅
- 机器人配置
- 可用范围相关设置

检查点：

- 版本页显示最新版本 `已发布`
- 页面顶部不再提示“版本发布后，当前修改方可生效”对应的待发布状态

### 第 6 步：做 4 段式测试

必须按这个顺序测：

#### 测试 A：群聊 @ 测试
在飞书群里 @机器人，发送一句简单话术，例如：

- `@机器人 你好`

目标：确认消息能进入目标 Agent。

#### 测试 B：单聊测试
从飞书里：

1. 搜索机器人名称
2. 打开**应用主页 / 机器人主页**
3. 点击“发消息”
4. 发送：`你好`

注意：**不要优先依赖旧聊天记录入口**，优先从应用主页发起。

#### 测试 C：事件日志测试
如果单聊或群聊不通，立刻去飞书后台的 **日志检索 → 事件日志检索**，筛选：

- `im.message.receive_v1`

观察刚才发出的消息有没有生成新的事件记录：

- 若有新事件：说明飞书已投递，问题在 OpenClaw 路由/处理侧
- 若没有新事件：说明问题在飞书入口/权限/可达性侧

#### 测试 D：OpenClaw 会话测试
在本机检查目标 Agent 的真实会话是否生成，重点看：

- 是否进入目标 agent session
- 是否使用了目标模型
- 是否不是被主 Agent 兜底回复

这一步用于确认“表面回复成功”背后是否真的路由正确。

---

## 故障定位规则

### 情况 1：群聊能用，单聊没反应
按下面顺序查：

1. 飞书应用主页发起的单聊是否测试过
2. `im.message.receive_v1` 是否已订阅
3. 事件页下“读取用户发给机器人的单聊消息”是否为已开通
4. 最新版本是否已发布
5. 事件日志里是否出现单聊对应的新事件

### 情况 2：飞书事件日志里没有单聊事件
优先判定为**飞书侧未投递**，重点查：

- 单聊权限
- 机器人入口可达性
- 当前应用是否真正发布生效
- 当前用户是否通过标准应用主页发起会话

### 情况 3：飞书事件日志里有事件，但 OpenClaw 没回复
优先查：

- bindings 路由是否正确
- account 是否绑定到目标 agent
- agent 模型是否配置正确
- OpenClaw channel/account 是否命中正确

### 情况 4：回复了，但不是目标 Agent / 不是目标模型
优先查：

- bindings 是否过宽或被默认 agent 吞掉
- defaultAccount / default agent 是否抢路由
- 真实 session 文件里的模型字段

---

## 实战经验（重要）

基于星期六 / 星期 New 的实际排查，记住这几个高价值经验：

1. **群聊能通，不代表单聊就通**
2. **权限管理页显示开通，不代表事件页下的消息事件一定可用，必须看事件页的权限状态**
3. **单聊测试必须优先从应用主页发起，不要只依赖旧聊天会话**
4. **是否真的命中目标 Agent，不能只看回复内容，要看 OpenClaw 会话和模型记录**
5. **飞书日志里有没有新的 `im.message.receive_v1`，是区分“飞书侧问题”和“OpenClaw 侧问题”的分水岭**

---

## 执行输出模板

完成一个新 Agent 落地后，输出结果应至少包含：

- Agent 名称
- 飞书显示名
- account 名
- 绑定模型
- 单聊状态：成功 / 失败
- 群聊 @ 状态：成功 / 失败
- 最新版本：已发布 / 未发布
- 若失败：卡在哪一层（飞书投递 / OpenClaw 路由 / 模型命中）

---

## 参考资料

需要具体排查步骤、验收清单或复用模板时，读取：

- `references/feishu-agent-rollout-checklist.md`

如果要基于现有成功案例复制，优先参考：

- 星期六（main account）
- 星期 New（news account）
