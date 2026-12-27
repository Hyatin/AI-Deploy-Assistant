# AI Deploy Assistant

[English](README.md) · [简体中文](README.zh-CN.md) · [Project showcase](https://hyatin.com/projects/ai-deploy-assistant)

**Intelligent AI Configuration & Deployment**

*From intention to execution.*

| Project record | |
| --- | --- |
| Author | Hyatin |
| Lifecycle | Archived — development discontinued indefinitely |
| Maturity | Functional Prototype |
| Preserved source activity | 10–13 December 2025 |
| Archival decision | 26 December 2026 |

AI Deploy Assistant was an independent applied-AI engineering exploration of how a non-specialist might describe a desired AI capability and obtain a runnable deployment package without manually choosing every component of the software stack.

The preserved prototype connects rule-based task identification, a configuration knowledge base, stack recommendation, dependency resolution, code generation and an image-inference service. It is not a general-purpose AI deployment product.

## Engineering architecture

```mermaid
flowchart LR
    A["Natural-language requirement"] --> B["Rule-based task identification"]
    B --> C["Default stack recommendation"]
    K["YAML task library"] --> C
    C --> D["Dependency resolution and template generation"]
    T["Jinja2 templates"] --> D
    D --> E["Six-file deployment package"]
    E --> F["FastAPI inference service"]
    F --> G["JSON results and image artefacts"]
```

The recommender selects a default model, framework and deployment method for a detected task. The generator produces application code, dependency requirements, Windows and Linux deployment scripts, and installation documentation.

## Preserved capabilities

| Capability | Evidence and scope |
| --- | --- |
| CLI and intent classification | Keyword-based detection and fallback; previously retested |
| Configuration and stack recommendation | YAML-based default model/framework selection; previously retested |
| Deployment package generation | Six generated files; both task configurations and generated Python syntax previously retested |
| Image object detection | YOLO integration with historically validated Windows/FastAPI inference |
| Result management | JSON persistence, annotated images and listing endpoints; historically validated |
| OCR | Configuration and dependency generation only; no real inference |
| Linux deployment | Script preserved; runtime not independently verified |
| Hardware recommendation, live camera, optimisation, general-purpose orchestration | Original vision or later concepts; not implemented |

Historical verification is documented in [Technical notes](docs/TECHNICAL_NOTES.md). No model inference, builds or live deployment were rerun as part of this GitHub publication.

## Repository map

- [src/ai_deploy_assistant/](src/ai_deploy_assistant/) — CLI, task identification, recommendation and generation
- [knowledge/](knowledge/) — YAML task library
- [templates/](templates/) — generated FastAPI application and deployment materials
- [docs/PROJECT_HISTORY.md](docs/PROJECT_HISTORY.md) — dated project history and archival rationale
- [docs/TECHNICAL_NOTES.md](docs/TECHNICAL_NOTES.md) — capabilities, API surface and known limitations

## Why development ended

The original audience increasingly gained access to more capable remotely hosted AI services without having to manage models, hardware or inference environments. Continuing to maintain this general-purpose deployment assistant no longer offered sufficient value for the original use case. Local and edge AI remain valuable in privacy-sensitive, offline and latency-constrained applications.

Rather than continually redefine its purpose, the project was formally discontinued and preserved as historical engineering work.

> **Historical prototype, not maintained software.** Dependencies are not locked, and the original scripts bind the service to all network interfaces. The runtime lacks production-grade authentication, upload limits and lifecycle controls. Do not expose it to the public internet or use it for production or sensitive data. No future releases, support or security updates are planned.

No open-source license has been selected for the project source. Third-party dependencies and models retain their respective licenses; no weights or third-party binaries are included.

**Its development ends here. Its history remains.**
