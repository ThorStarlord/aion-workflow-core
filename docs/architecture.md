# Architecture

## Layers

1. Universal orchestration layer
   - Pipeline phase execution
   - State transitions
   - Artifact lifecycle
   - Validation and retry policy hooks

2. Domain adapter layer
   - Domain vocabulary
   - Artifact expectations
   - Domain-specific generation and validation
   - Domain-specific acceptance criteria

3. Execution layer
   - File IO and artifact persistence
   - Deterministic checks
   - Run report output

## v0 Design Choice

This repository supports one-input, one-output UX:

- Human provides initial idea
- Pipeline runs full cycle internally
- Human reviews final report and artifacts at end

Internally, each phase is still tracked and auditable.

## Extraction Strategy

Do not force premature universal abstractions.

- Keep clearly shared logic in core modules
- Keep UI-specific and writing-specific logic in domain adapters
- Extract only after repetition is proven across domains
