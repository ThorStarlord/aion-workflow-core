# AION Workflow Core

Incubator core for reusable orchestration across domain-specific agentic workflows.

This repository is the shared workflow layer underneath domain products such as Interface Skills and Auteur. It is designed to turn rough intent into structured, validated artifacts through a repeatable lifecycle:

intake -> clarify -> gather_context -> specify -> generate -> validate -> revise -> accept

## Current Scope (v0.1)

- Python-first core pipeline and state model
- Artifact store for run outputs
- Domain adapter interface
- Two initial adapters: `interface` (primary) and `auteur` (placeholder)
- End-only human review model (single input, final review)
- Minimal validators and run report generation
- CLI for local execution

## Repository Role

- `interface-skills` and `auteur` remain domain products
- `aion-workflow-core` provides reusable primitives they can share
- This repository is intentionally incubator-stage, not a finalized public framework

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e .
aion-workflow --domain interface --idea "Design a dashboard for freelance designers"
```

Run tests:

```bash
python -m unittest discover -s tests
```

Run one-command demos:

```bash
powershell -ExecutionPolicy Bypass -File scripts/run_interface_demo.ps1
powershell -ExecutionPolicy Bypass -File scripts/run_auteur_demo.ps1
```

## Project Layout

```text
src/aion_workflow_core/
  pipeline.py
  models.py
  artifact_store.py
  validators.py
  domain.py
  cli.py
  domains/
    interface.py
    auteur.py

docs/
  architecture.md

tests/
  test_pipeline.py
```

## Why This Exists

Skills define judgment. Python defines control.

This codebase captures the control layer: artifact contracts, state transitions, validation flow, and deterministic execution loops. Domain-specific intelligence lives in adapters and their prompt/validator packs.

## Roadmap

### v0.2 (next)

- Add strict artifact schemas (`schemas/interface/*.json`, `schemas/auteur/*.json`)
- Add deterministic schema validation in pipeline runs
- Enrich final report with per-artifact validation status and quality checks

### v0.3 (after repetition is proven)

- Extract only confirmed shared primitives from both domains
- Keep domain-specific logic in adapters unless reuse is clearly demonstrated

