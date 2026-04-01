# Malformed DSL import can create a broken app

## Category
import

## Symptom
A malformed DSL import can produce a broken app state and may even lead to page issues after import.

## Trigger condition
Importing structurally invalid or semantically malformed DSL that is not rejected early enough.

## Affected layer
Import layer / UI layer

## Evidence
- GitHub issue #31804

## What it means
Import success/failure is not always a clean binary. Some malformed DSLs may partially create app records and leave the UI in a bad state.

## How to inspect
- Review YAML before import
- Check if app appears in list but opens abnormally
- Compare imported app behavior with minimal clean sample

## Known workaround / fix path
- Always run static review before import
- Test risky DSL in a non-production environment first
- Keep backups of last-known-good YAML
- Reduce to minimal working subset if import side effects appear

## Confidence
high
