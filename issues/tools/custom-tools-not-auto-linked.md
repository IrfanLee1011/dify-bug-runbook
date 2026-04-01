# Imported DSL does not auto-link custom tools across environments

## Category
tools

## Symptom
After importing a workflow/DSL into another Dify environment, custom tools used by the project are not automatically recognized or linked.

## Trigger condition
Cross-environment import where source environment has custom tools/plugins that are not installed or not mapped identically in target environment.

## Affected layer
Tool / plugin layer

## Evidence
- GitHub issue #10911
- GitHub issue #20247
- GitHub issue #11964

## What it means
A successful YAML import does not guarantee working tool bindings.

## How to inspect
- Review `dependencies`
- Check target environment plugin/tool installation
- Inspect tool node fields: `provider_id`, `provider_name`, `tool_name`

## Known workaround / fix path
- Install required plugins first
- Do not assume custom tool auto-mapping across Dify instances
- Re-bind tool nodes after import where necessary

## Confidence
high
