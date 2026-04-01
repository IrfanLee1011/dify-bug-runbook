# yaml_content is required when import_mode is yaml-content

## Category
import

## Symptom
Import API returns:
`yaml_content is required when import_mode is yaml-content`

## Trigger condition
Calling Dify import API with `import_mode=yaml-content` but not sending real YAML content.

## Affected layer
Import layer

## Evidence
- GitHub issue #23492
- GitHub issue #20383
- Dify source: `api/services/app_dsl_service.py`

## What it means
This is not a generic YAML parse error. It usually means the import request mode and request body do not match.

## How to inspect
- Confirm whether you are using UI import or API import
- If API import: inspect request payload and check whether `yaml_content` is actually present
- Confirm you are not passing an empty string or only a filename

## Known workaround / fix path
- Prefer UI import when possible
- If using API import, explicitly send full YAML content
- If you actually want remote import, do not pretend it is `yaml-content`

## Confidence
high
