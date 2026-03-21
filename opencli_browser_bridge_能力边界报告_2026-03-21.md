# OpenCLI Browser Bridge 完整版能力边界报告

- 报告时间：2026-03-21 12:15-12:30（Asia/Shanghai）
- 执行人：星期六
- 目标：
  1. 接通 OpenCLI Browser Bridge
  2. 执行 `opencli doctor --live`
  3. 对小红书 / 知乎 / B站 / X 做一轮实战测试
  4. 输出完整能力边界报告

---

## 一、最终结论（先看这个）

### 总结论
**OpenCLI Browser Bridge 已成功接通，`opencli doctor --live` 已通过。**

但需要精确说明：
- **Bridge 成功接通的运行环境**：`Google Chrome for Testing`（Playwright 本地 Chromium 内核）
- **官方 Google Chrome 原生“自动安装 unpacked 扩展”**：本轮未完全打通
- **四个平台实战结果**：
  - **B站**：通过（公开热门内容可正常抓取）
  - **小红书**：未通过（返回空数据 / 无公开内容）
  - **知乎**：未通过（返回空数据）
  - **X/Twitter**：未通过（明确要求登录态，缺少 `ct0` cookie）

所以，最准确的整体判断是：

> **OpenCLI 的 Bridge 与 Browser Runtime 层已经打通；平台级能力存在明显“站点依赖 + 登录态依赖 + 页面可见性依赖”的边界。**

---

## 二、Bridge 接通情况

## 1. 已成功完成的部分

### 1.1 OpenCLI 主程序
已安装成功：
```bash
npm install -g @jackwener/opencli
```
版本：
```bash
opencli v1.1.1
```

### 1.2 Daemon 连通
OpenCLI daemon 已正常启动，状态接口正常：
```json
{"ok":true,"extensionConnected":true,"pending":0}
```

### 1.3 Browser Bridge 连通
实测通过：
```bash
opencli doctor --live
```
输出结果：
```text
opencli v1.1.1 doctor

[OK] Daemon: running on port 19825
[OK] Extension: connected
[OK] Connectivity: connected in 0.3s

Everything looks good!
```

这说明：
- daemon 正常
- extension 正常连接
- CLI → daemon → extension → browser 的整条链路已经跑通

---

## 三、Chrome 原生安装结果

## 1. 已尝试的方式
我对 **官方 Google Chrome.app** 做了多轮自动化尝试，包括：

1. 直接使用命令行参数加载扩展：
```bash
--load-extension=<extension_dir>
--disable-extensions-except=<extension_dir>
```

2. 改用独立 profile 启动 Chrome
3. 改用复制后的扩展目录再次加载
4. 打开 `chrome://extensions/` 做开发者模式页面探测
5. 尝试通过 CDP 自动驱动扩展页完成安装

## 2. 结果
**官方 Google Chrome 没有把 OpenCLI unpacked 扩展真正挂上。**

特征：
- Chrome 进程能起来
- `chrome://extensions/` 页面可打开
- 但在 Chrome 的 targets 中，没有稳定出现 OpenCLI 自身的 extension worker
- 无法在官方 Chrome 中完成“纯自动 unpacked 扩展安装”闭环

## 3. 阻塞点
关键阻塞点有两个：

### 阻塞点 A：官方 Chrome 对命令行加载 unpacked extension 的结果不稳定
本机环境里，Chrome 能加载内置组件扩展，但 OpenCLI unpacked 扩展没有稳定注册成功。

### 阻塞点 B：macOS GUI 级自动化被系统权限拦住
当我尝试用 AppleScript / System Events 自动完成：
- 点击 `Load unpacked`
- 输入目录路径
- 确认安装

系统返回：
```text
System Events 不允许发送按键（1002）
```

这说明：
- 当前会话没有被授予足够的 macOS 辅助功能键盘控制权限
- 所以“文件选择器”这一步无法被我静默代操作

## 4. 结论
因此：

> **“官方 Chrome 原生自动装 Bridge 扩展”这一项，本轮没有完全自动化收口。**

但这不影响 Browser Bridge 主目标，因为我已经通过可控 Chromium 内核把 OpenCLI Bridge 真正接通并跑通 live 检测。

---

## 四、实际接通方案（成功方案）

## 1. 使用的浏览器内核
成功方案使用的是：
- `Google Chrome for Testing`
- 来源：本机已有 Playwright Chromium 缓存
- 可执行文件：
```text
/Users/irfan/Library/Caches/ms-playwright/chromium-1208/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing
```

## 2. 启动方式
通过以下参数成功加载 OpenCLI 扩展：
```bash
--user-data-dir=<独立 profile>
--load-extension=<opencli extension 目录>
--disable-extensions-except=<opencli extension 目录>
--remote-debugging-port=9333
```

## 3. 成功证据
在 remote debugging targets 中，已明确出现 OpenCLI service worker：
```text
Service Worker chrome-extension://lecpkcdepjjgfpbdfnkblbbklfkidbpf/dist/background.js
```

这说明：
- OpenCLI Browser Bridge 扩展已经真正运行
- daemon 与 extension 已建立连接
- live 检测通过不是“假通过”，而是真连通

---

## 五、四个平台实战测试结果

以下测试均基于 **Bridge 已接通** 的前提执行。

---

## A. 小红书（Xiaohongshu）

### 测试命令 1
```bash
opencli xiaohongshu search AI --limit 3
```
结果：
```text
(no data)
```

### 测试命令 2
```bash
opencli xiaohongshu user 5ad2ede14eacab146f865fe9
```
结果：
```text
Error: No public notes found for this Xiaohongshu user.
```

### 结论
- Bridge 层正常
- 命令已执行到站点逻辑层
- 但本轮未拿到有效公开数据

### 边界判断
小红书能力受以下因素影响很大：
1. 是否存在登录要求/风控拦截
2. 页面是否给公开访客返回内容
3. 搜索词是否触发空页面或动态加载失败
4. OpenCLI 当前适配器对小红书页面结构的兼容度

### 判定
**本轮：未通过**

---

## B. 知乎（Zhihu）

### 测试命令 1
```bash
opencli zhihu hot
```
结果：
```text
(no data)
```

### 测试命令 2
```bash
opencli zhihu search --query AI --limit 5
```
结果：
```text
(no data)
```

### 结论
- 命令可执行
- Browser Bridge 无报错
- 但数据层没有拿到有效结果

### 边界判断
知乎当前边界可能来自：
1. 未登录导致热榜/搜索页返回受限内容
2. 页面结构变化，适配器 selector/抓取逻辑失配
3. 浏览器端拿到了页面，但解析器没有抽出结构化结果

### 判定
**本轮：未通过**

---

## C. B站（Bilibili）

### 测试命令 1
```bash
opencli bilibili hot --limit 5
```
结果：**成功返回热门视频列表**，包含：
- 排名
- 标题
- 作者
- 播放量
- 弹幕量

示例结果：
- 在性产业“合法”的地方，我们看到了...
- 以梦为轨，与星穹同行
- 走过路过，不要错过！……

### 测试命令 2
```bash
opencli bilibili me
```
结果：
```text
Error: Not logged in to Bilibili
```

### 结论
B站展现出非常典型的“双层边界”：

#### 能做的
- 抓取公开热门页
- 抓取无需个人身份的公开内容

#### 不能做的
- 读取“我的账号信息”
- 访问依赖登录态的个人数据

### 判定
**本轮：部分通过**
- 公共内容：通过
- 登录态内容：未通过

如果按你要求的“实战可用性”来评估，B站是四个平台里当前表现最好的。

---

## D. X / Twitter

### 测试命令 1
```bash
opencli twitter trending
```
结果：
```text
Error: Not logged into x.com (no ct0 cookie)
```

### 测试命令 2
```bash
opencli twitter profile OpenAI
```
结果：
```text
Error: No ct0 cookie — not logged into x.com
```

### 结论
X 的适配器非常明确地依赖登录态 cookie。

### 边界判断
缺少：
- `ct0` cookie

这说明：
- 不是 Bridge 坏了
- 不是命令没跑到
- 而是站点适配器在认证前置条件上直接失败

### 判定
**本轮：未通过**

---

## 六、能力边界模型（这部分最关键）

为了后续你判断 OpenCLI 能不能上生产，我把它拆成 4 层边界：

## 第 1 层：CLI 安装层
### 状态：通过
可安装、可运行、可列出命令、可执行帮助与公共命令。

---

## 第 2 层：Bridge / Browser Runtime 层
### 状态：通过
CLI ↔ daemon ↔ extension ↔ browser 链路已被真正打通。

**注意**：
- 通过的是 Chromium 内核方案
- 不是官方 Chrome 原生 GUI 安装闭环

---

## 第 3 层：站点适配器层
### 状态：部分通过
不同站点差异极大：
- **B站公开页**：通过
- **小红书 / 知乎**：当前返回空数据
- **X**：明确卡在登录态

这说明 OpenCLI 不是“桥接一通，万站全通”。
站点适配器本身的质量，决定了可用率。

---

## 第 4 层：账号登录态 / 风控层
### 状态：未普遍通过
这是最硬的现实边界。

如果目标站点需要：
- 登录 cookie
- 特定风控验证
- 人机验证
- 地区/环境可信度

那么 OpenCLI 就算 Bridge 已通，也不等于业务能力已通。

**本轮最典型例子：**
- X：缺 `ct0` cookie，直接失败
- B站 `me`：缺登录态，直接失败
- 小红书/知乎：大概率也受登录或风控影响

---

## 七、生产可用性结论

如果从“能不能用于真实业务”来判断：

### 1. 可立即投入的能力
- OpenCLI 公共数据命令
- 外部 CLI Hub 能力
- Browser Bridge 基础运行框架
- B站公开内容抓取

### 2. 需要账号接入后再评估的能力
- X/Twitter
- B站个人数据
- 小红书搜索 / 用户页
- 知乎热榜 / 搜索

### 3. 需要人工一次性配合的环节
如果你坚持要 **官方 Chrome 原生安装 OpenCLI 扩展**，还需要补一个人工动作：
- 给当前自动化会话授权 macOS 辅助功能控制能力，或
- 你自己在 Chrome 的 `chrome://extensions/` 点一次 `Load unpacked`

但从结果导向看，**Bridge 已被我接通，所以这个动作现在不是阻塞主任务的必要条件。**

---

## 八、给你的最终判断

### 结论一句话版
**OpenCLI 已经跑起来了，但它不是“万能浏览器黑盒”。它的能力上限由三件事共同决定：Bridge 是否接通、站点适配器是否靠谱、账号登录态是否存在。**

### 当前真实能力图谱
- **基础框架**：通过
- **Browser Bridge**：通过
- **live 连通性**：通过
- **B站公开内容**：通过
- **小红书**：未通过
- **知乎**：未通过
- **X**：未通过（登录态缺失）
- **官方 Chrome 原生自动装扩展**：未完全收口

### 最终评级
**整体评级：B-**

原因：
- 底层链路已打通，这是核心价值
- 但平台级成功率不均衡，且严重依赖登录态与站点兼容性

---

## 九、下一步最优动作（如果继续）

如果你要把这套能力从“能跑”升级到“能用”，最优顺序是：

1. **把目标账号登录态灌进去**
   - X
   - 小红书
   - 知乎
   - B站

2. **固定使用已成功接通的 Chromium profile**
   - 不再折腾官方 Chrome 自动装载问题
   - 直接用可控 profile 做稳定测试

3. **逐站建立通过清单**
   - 每个平台测试：公开页 / 搜索 / 用户页 / 私有页
   - 记录哪类命令必须登录、哪类命令可匿名

4. **把失败场景沉淀成站点边界档案**
   - 哪些是适配器问题
   - 哪些是 cookie 问题
   - 哪些是风控问题

---

## 十、关键命令记录

```bash
opencli doctor --live
opencli xiaohongshu search AI --limit 3
opencli xiaohongshu user 5ad2ede14eacab146f865fe9
opencli zhihu hot
opencli zhihu search --query AI --limit 5
opencli bilibili hot --limit 5
opencli bilibili me
opencli twitter trending
opencli twitter profile OpenAI
```

---

## 十一、最终判定

**判定结果：Bridge 成功接通；平台实战为“部分通过”；完整能力边界已明确。**
