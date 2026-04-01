# dify-bug-runbook

> An evidence-based troubleshooting repository for real Dify bugs, import issues, compatibility problems, and workflow edge cases.

![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)
![Topics](https://img.shields.io/badge/dify-troubleshooting-orange)

This project is designed to answer a practical question:

> When Dify import / workflow / tool / variable / file / model behavior goes wrong, how do we locate it, explain it, and fix it without guessing?

---

## 中文简介

`dify-bug-runbook` 是一个面向 Dify 使用者、工作流开发者和 Agent 使用者的**问题排查知识库**。

它不是随便记几条坑，而是按结构整理：
- 问题现象
- 触发条件
- 所在层级
- 检查方法
- 修复 / 缓解路径
- 证据来源

目标是把 Dify 相关的 bug、导入问题、兼容问题、工作流边界问题，变成一套可复用的 troubleshooting 体系。

---

## What this repository contains

This repository is not a random bug list.
Each issue should ideally include:

- symptom
- trigger condition
- affected layer
- how to reproduce or recognize it
- how to inspect it
- known workaround / mitigation / fix path
- evidence source
  - GitHub issue
  - release note
  - source code
  - verified local practice

---

## Why this project exists

Dify problems are often misdiagnosed because people mix together:

- YAML syntax problems
- import API problems
- runtime node problems
- plugin binding problems
- selector / assigner compatibility problems
- frontend editor / UI issues

This repository exists to separate those layers and provide a more reliable troubleshooting path.

---

## Scope

The current scope focuses on Dify workflow-related issues in these layers:

1. **DSL / YAML layer**
2. **Import layer**
3. **Runtime layer**
4. **Tool / plugin layer**
5. **Variable / selector layer**
6. **File upload / file handling layer**
7. **Model / LLM configuration layer**
8. **UI / editor compatibility layer**

---

## Repository structure

```text
dify-bug-runbook/
├── README.md
├── docs/
│   ├── troubleshooting-methodology.md
│   ├── issue-template.md
│   └── problem-map.md
├── issues/
│   ├── import/
│   ├── tools/
│   ├── variables/
│   ├── files/
│   └── models/
└── references/
    └── evidence-index.md
```

---

## Included issue groups

### Import / DSL
- `yaml_content is required when import_mode is yaml-content`
- malformed DSL import risks
- GitHub blob/raw YAML import behavior
- version compatibility drift
- imported workflow keeps loading / no final output

### Tools / plugins
- imported workflows fail to auto-bind custom tools
- workflows can publish with uninstalled plugin nodes
- plugin not found / plugin runtime mismatch

### Variables / selectors / assigners
- assigner silently fails on legacy format
- assigner stuck in running state
- conversation variable assignment can crash UI
- loop/variable update issues

### Files
- file upload fields not preserved correctly in DSL export/import
- uploaded files not flowing correctly into workflow execution
- file output not shown in web app

### Models / LLM
- replacing LLM configuration can break workflow accessibility
- workflow hangs at LLM node on frontend-triggered requests
- model/provider mismatch behavior

---

## How to use this repository

### If the problem happens during import
Start with:
- `docs/troubleshooting-methodology.md`
- `docs/problem-map.md`
- `issues/import/`

### If the problem happens around tools/plugins
Start with:
- `issues/tools/`
- `references/evidence-index.md`

### If the problem happens around variables/selectors/assigners
Start with:
- `issues/variables/`
- `references/evidence-index.md`

### If the problem happens around file flows
Start with:
- `issues/files/`

### If the problem happens after changing model/provider settings
Start with:
- `issues/models/`

---

## References

This runbook is built from:
- official Dify GitHub issues
- Dify release notes
- Dify source-level evidence where available
- verified local troubleshooting experience

---

## License

Apache-2.0

---

## Author

Created by **Irfan Lee** (`IrfanLee1011`).
