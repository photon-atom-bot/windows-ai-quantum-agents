---
name: windows-ai-quantum-agents
description: Use when changing or reviewing this repository’s static audit sandbox for Q# orchestration, Bonsai, and sensor prototypes, including its checks, provenance, and CI.
---

# Windows AI Quantum Agents repository skill

## Purpose and boundaries

This repository describes itself as a sandbox for auditing three Q# prototype areas: orchestration, Bonsai, and sensors. Treat its checks as static integrity checks, including checks around identifiers that lack declarations, not as evidence that Q# circuits compile, execute, or control real sensors. Do not describe this repository as a production-ready autonomous agent, or claim real quantum or photonic execution or external-service availability.

The `upstream/WINDOWS-AI-QUANTUM-AGENT/AGENTS/` content is documented as a versioned snapshot copied from `alexandrepedrosaai/Windows-AGI-Mesh` at a specific commit, not as a demonstrated live dependency. Do not assume it stays synchronized or invent a dependency/workflow relationship. Keep changes to that snapshot narrowly scoped and explain when an upstream change is needed.

## Workflow

1. Identify the requested prototype area and inspect only the relevant files, tests, documentation, or workflow. Use the README and `SOURCE.md` for the repository’s stated purpose and provenance; do not infer APIs or behavior from names alone.
2. Make the smallest change that addresses the request. Preserve the distinction between the vendored snapshot and this repository’s own tests and workflows. Avoid unrelated edits or adding external-service assumptions.
3. For a change covered by the repository checks, review `tests/` and run `python -m unittest discover -s tests -v` when the environment permits. The README notes that the orchestrator WSL checks require `requirements-test.txt`, the HTTP adapter requires `requirements.txt`, and the unit tests do not access external services. Report unavailable dependencies or skipped checks rather than silently broadening the validation.
4. Keep verification proportional and safe. For syntax-only requests, limit conclusions to syntax/static inspection and relevant static checks. Do not claim runtime validation, Q# compilation, quantum execution, sensor control, or service integration unless the task explicitly requests an appropriate separate validation and it is actually performed. For benchmark or performance requests, do not run expensive workloads or anything that may affect hardware unless explicitly asked; prefer explaining a safe, bounded plan first.
5. In the final report, state the files or areas changed, the exact checks/commands run and their outcomes, and any checks not run. Distinguish static evidence from runtime or hardware evidence, and call out assumptions and limitations.

## Zenith Training and Brainwave Inference Context

- Perform model training locally in the configured Zenith environment. Project Brainwave is an FPGA target for inference with an already-trained model; it is not a training accelerator.
- Keep training, model conversion/compatibility, and inference/deployment as separate stages. Treat Brainwave as a possible inference destination only after training has produced an identified artifact.
- Do not assume a Zenith runner, hardware details, commands, data or artifact paths, resource limits, Brainwave model format, compiler/runtime, endpoint, service, or credentials. Follow only configuration documented in the project or explicitly supplied by the user; identify missing requirements instead of guessing.
- Do not start or resume training, consume compute, incur costs, deploy, or invoke inference unless explicitly requested and the relevant authorized configuration is available. Do not claim target compatibility or successful execution without validation evidence.
- Protect datasets, checkpoints, model artifacts, and credentials; keep them in authorized locations, preserve existing outputs, and respect applicable data/model licenses and approvals.
