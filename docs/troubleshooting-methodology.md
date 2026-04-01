# Dify Troubleshooting Methodology

## First principle

Never mix all Dify problems together.
Always classify the problem into one of these layers first:

1. DSL / YAML layer
2. Import layer
3. Runtime layer
4. Tool / plugin layer
5. Variable / selector layer
6. File layer
7. Model / LLM layer
8. UI / editor layer

## Standard flow

### Phase 1: static inspection
- top-level YAML structure
- nodes / edges existence
- duplicated ids
- source / target validity
- answer/end existence

### Phase 2: import inspection
- Import DSL File behavior
- API import mode correctness
- version compatibility
- app creation / broken import symptoms

### Phase 3: minimal runtime verification
- verify the shortest path first
- test start → core node → answer
- only then re-add complex nodes

### Phase 4: dependency inspection
- tool/plugin installation
- provider/model availability
- custom tool binding
- file handling chain

## Conservative debugging rule

If there is no verified fix:
- do not invent one
- reduce to minimal repro
- compare UI-hand-built version vs imported version
- re-add nodes one by one
