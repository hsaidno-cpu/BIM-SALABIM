# BIM-SALABIM

**Smart-Standard Architecture & Lifecycle Autopilot for Built-Environment Intelligence Management**

> Engineering Magic Through Executable Intelligence.

BIM-SALABIM is a proposed low-resource-first, offline-capable OpenBIM platform for architecture, engineering, construction documentation, interoperability, standards-aware quality assistance, quantities, and built-environment lifecycle workflows.

## Repository status

**Current stage: engineering documentation baseline established; operational asset snapshots under review.**

The repository contains a merged documentation/governance baseline plus a separate source-asset synchronization proposal. It is not yet an implemented BIM application.

The initial and current synchronization increments remain documentation/contract snapshots only. They establish traceability from Notion product, governance, prompt, input-contract and delivery records to versioned Git artifacts without prematurely selecting a technology stack or claiming product capabilities.

| Area | Current disposition |
| --- | --- |
| Product definition | Documented in Notion; roadmap remains draft |
| Canonical GitHub repository | Established: this repository |
| Engineering source baseline | Initial commit exists; application source baseline not yet established |
| Technology stack | Not selected |
| BIM domain model | Not accepted |
| Reference hardware and benchmark | Not accepted / not run |
| Application build and runtime | Not implemented / not verified |
| GitHub Actions files | Four workflow files observed; three push-triggered examples failed at checkout, one manual-only; no valid product CI established |
| Product acceptance | Not reached |
| Production deployment | Not evidenced; Azure template job skipped |

## Product principles

- Low-resource-first access, measured on named reference hardware.
- Offline-first core workflows and local project sovereignty.
- OpenBIM interoperability with explicit support boundaries and loss reporting.
- Semantic and deterministic engineering data as the source for derived geometry and outputs.
- Standards-aware checks with authority, applicability, edition, rights, provenance, and qualified review.
- Evidence-driven implementation, evaluation, evolution, and release.
- Modular boundaries without duplicate ownership or hidden cloud/AI dependencies for core local work.

These are product requirements and design principles, not claims that the capabilities already exist.

## Start here

- [Documentation index](docs/README.md)
- [Notion source registry](docs/source-registry/notion-source-registry.md)
- [Source-of-truth and governance boundary](docs/governance/source-of-truth.md)
- [Roadmap baseline P0–P7](docs/roadmap/baseline.md)
- [WT-01 end-to-end workflow](docs/workflows/WT-01.md)
- [Architecture status](docs/architecture/status-baseline.md)
- [9E assurance baseline](docs/assurance/9E.md)
- [Contribution workflow](CONTRIBUTING.md)

## Authoritative project workspace

Notion remains the authoritative location for product decisions, roadmap state, work-item records, architecture proposals, decision records, and evidence indexes.

- [BIM-SALABIM Program Control Hub](https://app.notion.com/p/42c99868397f81a69f83f5762d80f37e)
- [BIM-SALABIM Delivery & Milestone Register](https://app.notion.com/p/42c99868397f81dbb4e1d76f999ef10a)

GitHub is the engineering source for implementation, source code, repository configuration, tests, build definitions, and versioned engineering artifacts. See the [governance contract](docs/governance/source-of-truth.md).

## Important boundary

No application framework, programming language, geometry kernel, IFC library, database, renderer, or third-party dependency is selected by this repository bootstrap. Those choices remain gated by P0 evidence, comparative evaluation, architecture decisions, and the required human approval.

Do not treat a design proposal, repository inventory, prompt, planned test, or documentation page as proof of implementation or operational capability.
