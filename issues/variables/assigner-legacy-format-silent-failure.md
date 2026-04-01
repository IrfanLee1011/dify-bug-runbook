# Variable Assigner silently fails with legacy format

## Category
variables

## Symptom
Variable Assigner node appears to succeed, but no real assignment happens.

## Trigger condition
Legacy V1 Variable Assigner data format used in newer workflow/runtime contexts.

## Affected layer
Variable / selector layer

## Evidence
- GitHub issue #28862

## What it means
This is especially dangerous because it can look like a runtime success while actually losing state updates.

## How to inspect
- Check assigner structure in YAML
- Verify whether newer fields like version/items are present when expected
- Perform real input replay instead of trusting the visual success state

## Known workaround / fix path
- Migrate assigner nodes to current format
- Re-test assignment behavior with real runs
- Treat old assigner nodes as high-risk during migration

## Confidence
high
