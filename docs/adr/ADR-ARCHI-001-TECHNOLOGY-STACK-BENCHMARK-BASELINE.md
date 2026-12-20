# ADR-ARCHI-001 — Preferred Technology Stack & Equal-Condition Benchmark Baseline

- **Status:** PREFERRED BENCHMARK ARCHITECTURE / NOT ADOPTED AS A PRODUCTION STACK
- **Decision date:** 2026-12-20 (Asia/Makassar)
- **Authority:** GOV-01 direction recorded in the project decision context
- **Scope:** BIM-SALABIM Archi desktop and web product line
- **Baseline:** `FBIM-RM-0.1.0-DRAFT`
- **Implementation:** No production application stack, geometry kernel, renderer or deployment target is selected by this ADR.

## 1. Context

BIM-SALABIM Archi must provide one coherent BIM semantic core to desktop and web clients, preserve local-first operation, degrade gracefully when graphics acceleration is unavailable, and support increasing geometry complexity without loading every expensive subsystem for every task.

The declared extreme-legacy challenge envelope is below Intel Atom/Celeron class CPU, below 1 GB RAM, no discrete/usable GPU acceleration, 1–2 GB storage and Windows. This is a research target, not an accepted supported-device profile. A device below 1 GB RAM cannot be treated as a normal Windows 10/11 target. The actual Windows edition/build, architecture, drivers, available RAM and whether 1–2 GB means free or total storage must be captured before P0.2 can close.

The preferred stack below is therefore a benchmark hypothesis. It is not a claim that the application has been built, that a candidate won a benchmark, or that every target device can run it.

## 2. Decision summary

| Layer | Preferred direction | Current disposition |
|---|---|---|
| Shared BIM semantic and deterministic core | Rust workspace with platform-neutral domain crates and host adapters | PREFERRED |
| Desktop UI | Slint using its Software Renderer as the CPU-first candidate | BENCHMARK |
| Desktop UI comparison | egui | COMPARISON |
| Web UI | React + TypeScript + Vite; semantic DOM controls and Canvas 2D viewport | PREFERRED |
| Shared web compute | Rust compiled to WebAssembly for pure domain/validation/geometry routines that are compatible with the web target | PREFERRED |
| Desktop persistence | SQLite in a versioned local project container | PREFERRED |
| Browser persistence | IndexedDB behind the same logical project-store contract | PREFERRED |
| Basic 2D rendering | CPU-first software renderer on desktop; Canvas 2D in browser | BENCHMARK |
| B-rep kernel | Rust-native truck vs Open CASCADE Technology (OCCT) | NOT SELECTED |
| IFC exchange | IfcOpenShell as an optional, isolated adapter | OPTIONAL CANDIDATE |
| AI and language intelligence | Python/provider adapters outside the local BIM correctness core | OPTIONAL |
| Cloud/collaboration | Defer until local persistence and recovery semantics are accepted | DEFERRED |

## 3. Core architecture

Rust owns the canonical, platform-independent BIM semantics and deterministic behavior:

- stable project, revision and object identity;
- typed BIM entity and relationship validation;
- canonical physical quantities and deterministic unit conversion;
- project data integrity and change-set semantics;
- serialization contracts and schema migration rules;
- deterministic geometry primitives and bounded calculations;
- validation and evidence structures.

The shared core must not own operating-system windows, browser DOM, filesystem paths, network clients, cloud credentials, UI state or an external orchestration authority. Those concerns belong behind explicit platform adapters.

The desktop client uses the native Rust core and a local SQLite project store. The web client uses the same domain contracts and, where practical, the same pure Rust routines compiled to WebAssembly. Browser file access and persistence are implemented through browser APIs, not by assuming native filesystem or thread support.

### WebAssembly boundary

The `wasm32-unknown-unknown` target is suitable for web-oriented compilation, but it is not a drop-in operating-system runtime: filesystem operations are unavailable and `std::thread::spawn` is unsupported on that target. Keep filesystem, process, native threading and platform services outside the shared WASM core. Use browser APIs and explicitly designed worker integration where parallel computation is justified.

## 4. Lightweight geometry strategy

The optimization target is not “use Rust everywhere”. The optimization target is the lowest measured resource cost that preserves geometric correctness and engineering meaning.

Adopt a **progressive geometry architecture**:

1. **Always-loaded core:** typed geometry definitions, units, transforms, bounding boxes, 2D curves/primitives, parametric element definitions and validation. Keep this small and deterministic.
2. **CPU-first 2D path:** support drawing, selection, pan, zoom, dimensions and property editing without a discrete GPU.
3. **Lazy tessellation / selective 3D:** generate display meshes only when a view requests them; use bounded resolution, cache invalidation and explicit memory budgets.
4. **Optional exact B-rep adapter:** load a selected B-rep kernel only for operations that require exact topology, Boolean features or advanced surface modeling.
5. **Interchange adapter:** IFC parsing/mapping remains separate from internal object identity and semantics.

Geometry engines must not own project IDs, IFC identity mappings, BIM properties, material assignments, project revisions or approval state. Kernel-specific geometry is an implementation detail behind a versioned adapter contract.

### truck vs OCCT

- **truck** is the Rust-native candidate and the primary low-overhead hypothesis. Its main advantage to test is a Rust-native integration path that may reduce foreign-function interface and packaging friction.
- **OCCT** is the mature C++ comparison baseline for B-rep and CAD operations. It may provide broader proven functionality, but its build, runtime footprint and integration costs must be measured.
- Neither candidate is declared lighter, faster, more accurate or more suitable before the same operations pass the same fixtures and correctness oracles.

If truck cannot meet required geometric robustness, preserve OCCT behind the same replaceable adapter rather than weakening geometric correctness to satisfy a language preference.

## 5. UI decision boundaries

### Desktop: Slint

Slint is the preferred desktop UI benchmark candidate because it has a native UI path and a software-rendering option. The Software Renderer is not proof of acceptable performance on the extreme-legacy device, and its feature limits must be tested. Its software-rendered path is the target for no-GPU testing.

egui remains the comparison candidate for custom engineering workflows and viewport tooling. Neither framework becomes the owner of the BIM data model.

### Web: React + TypeScript + Vite

The web client should use normal browser DOM controls for accessibility, keyboard behavior and web integration. Canvas 2D is the first viewport candidate for CPU-compatible drawing. Rust WASM supplies shared deterministic calculations where portable.

Slint's web target renders into a WebGL canvas rather than the browser DOM and is not recommended by its documentation for general-purpose web applications. It is therefore not selected as the ARCHI Web client.

## 6. Persistence

- Desktop: SQLite provides embedded, transactional, local persistence. The project file format must still be versioned and tested for crash recovery, migration, backup/restore and corruption handling.
- Web: IndexedDB provides browser-local persistence. It must implement the same logical operations and identity/revision contract as the desktop store.
- Synchronization is an independent P4 concern. It must not be smuggled into the P1 persistence baseline.

The file/container format and database schema remain product-owned contracts. SQLite is a preferred candidate, not permission to expose raw database internals as the public project format.

## 7. IFC and licensing boundary

IfcOpenShell is an optional adapter candidate, not a mandatory dependency of the local BIM core. Evaluate only exact pinned components that are actually shipped. The official documentation states that the core libraries/viewer targets use LGPL-3.0-or-later, while Bonsai, Bonsai Viewer and IfcSverchok are GPL-3.0-or-later. The application must not bundle GPL tools merely because they are part of the wider IfcOpenShell ecosystem.

OCCT is available under LGPL-2.1 with an additional exception. The exact shipped distribution and corresponding notice/source obligations still require a per-component legal and license review.

## 8. Equal-condition benchmark protocol

No empirical result is accepted until the following fields are frozen for every run:

- exact device ID and physical/virtual/remote classification;
- CPU model, ISA, cores/threads, RAM installed/available, storage type/free space;
- exact Windows edition, version, build, architecture and graphics driver;
- power mode, display resolution/scaling, background workload and thermal conditions;
- application commit, build profile, compiler/toolchain and dependency versions;
- identical fixture ID, fixture digest, viewport size, operation script and expected-output oracle;
- network disabled for offline-core tests, with any required exception recorded.

### Candidate comparisons

| Comparison | Shared workload | Measurements and acceptance oracle |
|---|---|---|
| Slint vs egui | Same desktop shell, panels, property editor and input script | Process-tree idle/peak memory, CPU, startup, redraw and interaction latency, keyboard/accessibility behavior |
| Desktop software renderer vs browser Canvas 2D | Same 2D drawing fixture, resolution and interaction script | Memory, CPU, pan/zoom/select/edit latency, redraw latency and output correctness |
| truck vs OCCT | Same B-rep fixtures and operation sequence | Topology validity, volume/area deviation, tolerance, Boolean success/failure, memory and duration; correctness failures are hard failures |
| SQLite | Same project and transaction/recovery sequence | Save/open latency, data integrity, migration, corruption detection, rollback/forward-recovery, backup/restore |
| IfcOpenShell | Same IFC schema/entity/property/geometry fixture | Parse/write coverage, semantic round-trip, geometry deviation, loss report and memory |
| Rust native vs Rust WASM | Same pure deterministic operation fixtures | Output equivalence, binary size, CPU time and peak memory; browser-host overhead reported separately |

Run the same warm-up and predeclared repeated-run count. Preserve every raw run. Report medians, p95 only when sample size supports it, spread, failures, device conditions and exact artifact digests. Never average a correctness failure into a speed score.

### Mandatory low-resource behavior

- 2D authoring and local project persistence must not require GPU acceleration.
- Heavy B-rep and advanced 3D components must not be loaded for simple 2D/project-browser tasks.
- Geometry caches must have explicit eviction and memory limits.
- Unsupported operations must produce clear diagnostics, not silent simplification.
- A slower but correct result is preferable to a fast result with invalid topology or lost BIM semantics.

## 9. Consequences and risks

**Positive:** one source of BIM semantics; native performance path; web access without a second BIM model; independent replaceable adapters; progressive geometry loading; clear offline boundary.

**Risks:** Rust/WASM target restrictions; Slint software-renderer limits; browser memory and Canvas 2D limits; truck B-rep maturity and coverage; OCCT integration and license obligations; IfcOpenShell per-component licensing; SQLite project-file lifecycle and browser/desktop persistence divergence.

**Mitigation:** narrow platform-neutral core; adapter contracts; exact fixtures; per-component SBOM/license reports; explicit fallback behavior; no production adoption before benchmarks and ADR review.

## 10. Exit criteria

This ADR becomes an adopted production-stack decision only after:

1. P0.2 has at least one nominated, evidence-captured physical reference device and an explicit supported OS/architecture matrix.
2. The benchmark fixture corpus and measurement protocol are frozen.
3. Slint/egui, truck/OCCT, render paths, SQLite and IfcOpenShell have equal-condition results for relevant workloads.
4. Exact dependency versions, source provenance, transitive SBOM and license obligations are reviewed.
5. The alternatives, trade-offs, risks, fallback and recovery plan are recorded.
6. GOV-01 accepts the exact ADR revision and evidence digest.

Until then: `PREFERRED_BENCHMARK_BASELINE / STACK_NOT_ADOPTED / BENCHMARK_NOT_PASS`.

## 11. References

- [Slint Web target and limitations](https://docs.slint.dev/latest/docs/slint/guide/platforms/web/)
- [Slint renderers](https://docs.slint.dev/latest/docs/slint/guide/backends-and-renderers/backends_and_renderers/)
- [Rust wasm32-unknown-unknown limitations](https://doc.rust-lang.org/rustc/platform-support/wasm32-unknown-unknown.html)
- [truck Rust geometry kernel](https://github.com/ricosjp/truck)
- [Open CASCADE introduction and license](https://occt3d.com/dev/doc/overview/html/)
- [IfcOpenShell introduction and component licenses](https://docs.ifcopenshell.org/introduction)
- [SQLite application file format](https://sqlite.org/appfileformat.html)
