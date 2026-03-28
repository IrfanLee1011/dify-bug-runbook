# Error Log

Use this file to record command failures, tool failures, integration issues, and reproducible errors.

---
## [ERR-20260328-001] dify-workflow-runs-405

**Logged**: 2026-03-28T21:39:00+08:00
**Priority**: medium
**Status**: pending
**Area**: config

### Summary
Calling a Dify `workflow-runs` URL directly returned HTTP 405 method_not_allowed, indicating the request method or endpoint contract was mismatched.

### Error
```
STATUS 405 {"code":"method_not_allowed","message":"The method is not allowed for the requested URL.","status":405}
```

### Context
A scheduled reminder surfaced an earlier exec result against `.../s/84e5e73d-634b-45a2-be13-139ca3b8584d/workflow-runs`. The preserved snippet did not include the full request method, headers, or API contract, so the exact misuse is still unconfirmed.

### Suggested Fix
Before retrying Dify workflow-run diagnostics, confirm the API contract first: required HTTP method, exact endpoint shape, auth requirements, and whether `workflow-runs` is a list/create endpoint versus a run detail endpoint. Do not assume browser-visible paths can be queried directly with the same method.

### Metadata
- Reproducible: unknown
- Related Files: memory/2026-03-28.md
- Tags: dify, api, 405, method-not-allowed, workflow-runs

---
