# BIM-SALABIM License Declaration

**SPDX-License-Identifier:** Apache-2.0  
**Selected license:** Apache License, Version 2.0  
**Copyright notice:** Copyright 2026 Hary Saidno  
**Decision authority:** GOV-01, explicit project-owner direction recorded 18 December 2026  
**Scope:** first-party original BIM-SALABIM source code, plugin/skill instructions, schemas, configuration, tests and engineering documentation, except where a more specific file-level license or third-party notice applies.

## Why Apache-2.0

Apache-2.0 is selected as the default license for the engineering platform and its orchestration/plugin ecosystem because it permits commercial and non-commercial use, modification, redistribution and integration while providing an express contributor patent grant. It is suitable for a system intended to combine libraries, adapters, workers, plugins and downstream engineering tools. Redistribution conditions require recipients to receive the license and preserve relevant notices; modified files must carry prominent change notices.

The trade-off is intentional: Apache-2.0 is permissive, not copyleft. It does **not** require every downstream derivative or modification to be published under the same license. If a future product component needs file-level reciprocal sharing, evaluate MPL-2.0 for that component before it is first released; do not silently relicense already distributed material.

## Coverage and exclusions

1. The root `LICENSE` and plugin-local `LICENSE` contain the complete Apache License 2.0 text.
2. `NOTICE` records first-party copyright and exclusions. Apache-2.0 does not grant trademark rights in BIM-SALABIM names, logos or marks.
3. Third-party code, documents, standards, datasets, images, specifications, generated assets and source excerpts retain their own terms. Their presence does not imply that they are Apache-2.0 licensed.
4. Any file with its own license header or adjacent third-party notice overrides the repository default for that material.
5. Contributor submissions intended for inclusion are covered by Apache-2.0 unless the contributor clearly marks them otherwise and the project accepts a separate agreement.
6. No external standards text or proprietary content may be copied into the repository merely because this project is open-source.

## Repository declaration

New first-party files should include an SPDX identifier where the file format supports it, or be covered by the repository's `LICENSE` and `NOTICE`. Preserve original plugin v0.1.0 source files byte-for-byte; do not insert headers into the 21-file source mirror as part of this migration.

This declaration records the project-owner's license choice. It is not a legal opinion about ownership of disputed or third-party material. Rights/provenance checks remain required before each external asset is incorporated.
