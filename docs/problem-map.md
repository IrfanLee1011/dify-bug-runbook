# Problem Map

## Import / DSL
Start here when:
- Import DSL File fails
- API import fails
- imported app behaves abnormally right after import

Read first:
- `issues/import/yaml-content-required.md`
- `issues/import/malformed-dsl-broken-app.md`
- `references/evidence-index.md`

## Tools / Plugins
Start here when:
- tool nodes fail after cross-environment import
- plugins appear missing
- workflow runs get stuck around tool execution

Read first:
- `issues/tools/custom-tools-not-auto-linked.md`
- `references/evidence-index.md`

## Variables / Selectors / Assigners
Start here when:
- assigner appears successful but state is wrong
- variable assignment never finishes
- selector-dependent behavior is inconsistent

Read first:
- `issues/variables/assigner-legacy-format-silent-failure.md`
- `references/evidence-index.md`

## Files
Start here when:
- file input behavior changes after export/import
- uploaded file cannot be consumed by the workflow
- final file is missing from output

Read first:
- `issues/files/file-type-selection-not-preserved.md`
- `references/evidence-index.md`

## Models / LLM
Start here when:
- changing model/provider breaks the workflow
- workflow hangs at LLM node
- frontend-triggered request differs from manual run

Read first:
- `issues/models/llm-config-change-breaks-workflow.md`
- `references/evidence-index.md`
