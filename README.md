# dify-bug-runbook

A structured, evidence-based troubleshooting repository for **real Dify bugs, import issues, compatibility problems, workflow edge cases, and field-level pitfalls**.

This project is designed to answer a practical question:

> When Dify import / workflow / tool / variable / file / model behavior goes wrong, how do we locate it, explain it, and fix it without guessing?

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
│   └── issue-template.md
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

## Initial issue groups included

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

Created by **Irfan Lee** (`lif199010-stack`).
