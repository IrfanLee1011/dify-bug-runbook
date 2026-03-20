# 91秒手 ERP 售后页：第 5 个标题进入详情的稳定方案

## 结论

不要再依赖 `element.click()` / `dispatchEvent()` 直接点标题 DOM。
在这个页面里，**最稳的方案是：Chrome 内用 JS 做“定位 + 滚动 + 算坐标”，真正的点击改用 macOS 原生鼠标事件（Quartz）**。

也就是：

1. 用 AppleScript 找到已登录的 Chrome ERP 标签页
2. `execute javascript` 找到第 5 个售后标题所在元素
3. `scrollIntoView({ block: 'center' })`
4. 计算屏幕坐标
5. 用 Quartz 发真实鼠标点击
6. 若标题点击未跳转，回退点击同一行的订单号区域

对应脚本：`scripts/erp_click_5th_after_sale_title.py`

---

## 已确认的页面事实

- 页面 URL：`https://erp.91miaoshou.com/purchase/after_sale_order`
- 页面不是 iframe 场景：当前 DOM 可直接访问
- 目标标题 DOM 形态是：
  - `a.jx-link.jx-link--default.goods-title-text.pro-link`
- 该标题元素的特征：
  - `href === ""`
  - 无显式 `onclick`
  - DOM 层 `click()` 不稳定/基本不触发真实跳转
- 页面存在虚拟表格：
  - `.package-virtual-table__row-wrapper`
  - 同一商品标题可能在列表中重复出现
- 当前可稳定拿到目标行：
  - 第 5 个长标题对应订单号：`582454977195640825`

---

## 为什么 DOM click 不稳

大概率是以下几类原因叠加：

### 1) 组件库封装，不走原生 a[href]
标题虽然是 `<a>`，但：
- `href` 为空
- 不是标准超链接跳转
- 很可能只是组件样式层（`ProLink` / JX 组件）

结果：`element.click()` 只是点了一个“长得像链接”的 DOM，不等于触发业务跳转。

### 2) 前端框架监听可能挂在更高层 / 运行时代理层
页面是 Vue 路线，业务跳转可能不绑定在最终 DOM 的 `onclick` 上，而是：
- 框架 patch 过的事件系统
- 组件内部代理
- 更上层业务容器响应

所以你看到元素“可点”，但纯 DOM 事件不一定能命中真正的业务入口。

### 3) 虚拟列表导致元素复用
页面使用 `package-virtual-table`，说明：
- 行节点可能复用
- 屏外节点会回收/替换
- 你拿到的第 N 个元素未必一直对应原来那条业务数据

所以必须先滚到视口中心，再立即点击，不能先缓存元素引用后延迟操作。

### 4) 真正稳定的是“浏览器级用户点击”，不是 JS 合成点击
很多后台系统对“人工点击”和“脚本 click”处理路径不同：
- 原生用户点击会触发完整鼠标链路
- DOM `click()` 只是合成事件
- 某些场景会依赖焦点、hover、pointer、mouseup/down 顺序

因此最稳的是 **原生鼠标事件**。

### 5) 不是 iframe / shadow DOM 主因
当前检查结果里：
- 不是 iframe
- 没发现 shadow root 阻断
- `elementsFromPoint()` 也没看到明显遮罩盖住标题

所以主因不是 iframe/shadow/遮罩，而更像：
**组件封装 + 虚拟列表 + 非原生跳转链路**。

---

## 推荐执行方案

### 方案 A（首选）
**AppleScript + execute javascript + Quartz 原生点击**

优点：
- 不依赖 OpenClaw Browser Relay
- 复用已登录 Chrome
- 不需要猜内部路由
- 对虚拟列表最稳

执行：

```bash
python3 scripts/erp_click_5th_after_sale_title.py
```

成功标志：
- 输出 JSON 里 `navigated: true`
- `after` 不再是列表页 URL

### 方案 B（回退）
如果标题点击没跳，脚本会自动回退点击同一行订单号区域。

原因：
- 同一行订单号往往绑定的是更稳定的业务入口
- 至少可以把自动化从“点不到任何详情”提升到“能稳定进入对应订单上下文”

---

## 为什么不推荐继续深挖 DOM click

因为这个页面已经证明：
- 能找到标题元素
- 元素也在可视区
- 但 `click()` / 合成事件仍不稳定

这时继续堆：
- `mousedown` / `mouseup` / `pointerdown` / `pointerup`
- 冒泡/捕获
- `MouseEvent` 参数微调

收益很低，维护成本很高。

对这种 ERP 后台，**浏览器原生点击通常比前端事件模拟可靠一个数量级**。

---

## 注意事项

### 1. 需要辅助功能权限
脚本使用 Quartz 发鼠标事件，宿主需要 macOS Accessibility 权限。

### 2. 运行时不要移动鼠标
原生点击执行期间，尽量不要人工抢鼠标。

### 3. 保持 Chrome 缩放 100%
若浏览器缩放异常，坐标会偏；建议固定 100%。

### 4. 列表顺序变化时要重新确认“第 5 个”
当前“第 5 个长标题”是按：

```js
[...document.querySelectorAll('a')].filter(x => text.length > 20)
```

这一逻辑得到的第 5 个。
如果筛选逻辑或排序变了，目标也会变。

---

## 后续若还要再增强

建议方向：

1. 在脚本里加入“目标标题文本校验”
2. 点击后检测 URL / 页面关键字双重确认
3. 若进入失败，自动重试 1 次
4. 若需要更强稳定性，再补一版“按订单号精确命中行”的脚本

目前这版已经足够作为稳定执行基线。
