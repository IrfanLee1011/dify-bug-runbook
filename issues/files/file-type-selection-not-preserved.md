# File input type selection not fully preserved in DSL export/import

## Category
files

## Symptom
File input configuration exported as DSL does not fully preserve selected supported file types.

## Trigger condition
Exporting/importing workflows with file input nodes and custom support file type selections.

## Affected layer
File layer / import layer

## Evidence
- GitHub issue #19114
- Related UI save issue #21449

## What it means
A file-upload workflow can look structurally valid, yet file behavior changes after export/import.

## How to inspect
- Review `allowed_file_types`
- Review `allowed_file_extensions`
- Review `allowed_file_upload_methods`
- Re-open imported workflow in UI and compare fields

## Known workaround / fix path
- Manually verify file input nodes after import
- Do not assume export fidelity for file node details
- Prefer post-import UI verification for file workflows

## Confidence
high
