# Evidence Index

## Import / DSL
- #23492 — yaml_content is required when import_mode is yaml-content
- #20383 — same family of yaml-content import failure
- #24087 — import dsl by api
- #3643 — imported workflow keeps loading / final info not displayed
- #31804 — malformed DSL import can create broken app
- Dify source: `api/services/app_dsl_service.py`

## Tools / Plugins
- #10911 — imported DSL with custom tools not auto-recognized
- #20247 — custom tools not auto-linked across environments
- #29629 — workflow can publish with uninstalled plugin nodes
- #14049 — plugin not found while adding tools
- #4690 — workflow stuck running after custom built-in tool

## Variables / Selectors / Assigners
- #28862 — legacy V1 assigner silently fails
- #27334 — assigner never finishes execution
- #11327 — variable assigner += prevents publish
- #19981 — setting conversation variable can crash UI
- #27661 — loop variable update failure
- #20091 — if/else path execution anomaly around shared downstream node

## Files
- #19114 — DSL export does not respect file type selection
- #11360 — invalid upload file in workflow execution
- #5432 — code blocks and file upload limitations
- #9839 — workflow API pdf upload confusion
- #27880 — file upload API to workflow node linkage
- #18946 — workflow finished but file not shown

## Models / LLM
- #17169 — workflow breaks after LLM config change
- #22729 — frontend-triggered request hangs at LLM node
- #11985 — long workflow config loses stream output format
- #5940 — model not available due to endpoint accessibility
