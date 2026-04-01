# Changing LLM configuration can break workflow accessibility

## Category
models

## Symptom
After changing LLM provider/model configuration, the workflow becomes inaccessible or starts erroring.

## Trigger condition
Replacing model/provider or changing core LLM configuration on an existing workflow.

## Affected layer
Model / LLM layer

## Evidence
- GitHub issue #17169

## What it means
Not every workflow survives provider/model swaps cleanly, especially across versions or provider-specific assumptions.

## How to inspect
- Compare working vs broken node config
- Check provider / model / completion params
- Verify whether the target model is really supported in that runtime path

## Known workaround / fix path
- Change one LLM node at a time
- Export/backup before swapping models
- Roll back to last working config if workflow becomes inaccessible

## Confidence
medium-high
