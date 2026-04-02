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

## [ERR-20260330-002] dify-app-update-method-mismatch

**Logged**: 2026-03-30T21:30:00+08:00
**Priority**: medium
**Status**: pending
**Area**: config

### Summary
Updating Dify app metadata via `/console/api/apps/{id}` with POST returned HTTP 405; the endpoint requires PUT, while workflow draft and publish endpoints use POST.

### Error
```
405 {"code":"method_not_allowed","message":"The method is not allowed for the requested URL.","status":405}
```

### Context
During tonight's Dify repair work, bulk app/tool fixes were automated through browser-side XHR. Workflow draft updates and publishes succeeded with POST, but app metadata updates (`name`, `description`, icon fields) against `/console/api/apps/{id}` failed with 405 when sent as POST. Local code inspection also showed `updateAppInfo` uses `PUT /apps/{id}`.

### Suggested Fix
When modifying Dify app metadata, use PUT for `/console/api/apps/{id}`. Treat app-info updates, workflow-draft updates, and workflow publish as separate contracts; do not reuse the same HTTP method across them by assumption.

### Metadata
- Reproducible: yes
- Related Files: memory/2026-03-30.md, TOOLS.md
- Tags: dify, api, 405, put-vs-post, app-metadata
- See Also: ERR-20260328-001

---

## [ERR-20260331-001] dify-code-node-invalid-variable-and-string-literal

**Logged**: 2026-03-31T21:01:41+08:00
**Priority**: high
**Status**: pending
**Area**: config

### Summary
A Dify code node can appear structurally correct but still fail at runtime if it references missing start-node variables or embeds multiline payloads with unsafe Python string quoting.

### Error
```
Invalid variable in code node: referenced start variable not present (`tenant_id`).
Runtime error: SyntaxError: unterminated string literal
```

### Context
While hard-coding diet card protocol output in Dify, the workflow editor flagged an invalid variable because the start node did not actually define `tenant_id`. After that was fixed, runtime still failed because the embedded card JSON was inserted into Python as an unsafe multiline string. The main-agent test path obscured the root cause until the card workflow was tested directly through the draft-run endpoint.

### Suggested Fix
Before publishing a Dify code-node workflow:
1. Compare code-node variable selectors against actual start-node variables.
2. Wrap embedded JSON/card payloads in safe triple-quoted Python strings.
3. Run the workflow directly with `/workflows/draft/run` before using it through another mounted workflow tool.

### Metadata
- Reproducible: yes
- Related Files: memory/2026-03-31.md
- See Also: ERR-20260330-002
- Tags: dify, code-node, invalid-variable, syntaxerror, workflow-run

---
