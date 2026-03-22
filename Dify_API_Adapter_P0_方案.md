# Dify API Adapter P0 方案

## 目标

将 Dify 作为 OpenClaw 的一个稳定外部编排武器接入，优先走 API Adapter 路线。

## P0 范围

### 1. workflow-run
用途：执行 Dify workflow

输入建议：
- `baseUrl`
- `apiKey`
- `inputs` (JSON)
- `responseMode` (`blocking` / `streaming`)
- `user` / `userId`

### 2. workflow-detail
用途：根据 workflow run id 查询执行详情

输入建议：
- `baseUrl`
- `apiKey`
- `runId`

## 推荐命令形态
- `opencli dify workflow-run`
- `opencli dify workflow-detail`

## 鉴权
- `Authorization: Bearer <apiKey>`
- 支持从参数或环境变量读取

## 输出
### workflow-run
- run id
- workflow id
- status
- outputs
- error

### workflow-detail
- status
- outputs
- error
- tokens
- elapsed time
- timestamps

## 错误模型
- baseUrl 缺失
- apiKey 缺失
- HTTP 非 2xx
- Dify 返回 error
- JSON 解析失败

## P1 扩展
- app run
- streaming 输出
- retry / polling helper
- trigger 接入
- 控制台 UI 自动化补足

## 接入建议
优先作为 public/API adapter，不依赖浏览器 session。

## 当前判断
Dify 适合作为 OpenClaw 的外部 workflow engine，
但 workflow 的“设计/管理/发布”能力未必都能稳定走官方公开 API，
因此后续可能需要 API + UI 双通道策略。
