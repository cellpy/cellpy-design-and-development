# Stage 5 — cellpy 2.2 scope plan (issue set)

**Date:** 2026-07-28 (issue set cut 2026-07-29) · **Status sync:** 2026-12-05 ·
**Status:** 🟡 **partly done, never tagged** — milestone `v.2.2` **8 open / 12 closed** (2026-12-05). Epic L,
the Epic M read path and I4 shipped inside the `v2.1.x` patch line (v2.1.5 / v2.1.5.post7).
S1 #313, I1 #270 and R1 #687 closed 2026-12-04 and are unreleased (they ship in 2.2.0).
Still open, and decided for 2.3 (J3): S2, S4, I2, I3, I5, the R2 fuzzy half, #352.
**Latest revision: §13 (status 2026-12-05; body 2026-12-03).**
Earlier revisions: §11 (2026-09-08), §12 (2026-09-26).
Tracking [#783](https://github.com/jepegit/cellpy/issues/783); scope decisions in §9.
Latest cellpy **v2.1.6** (2026-11-29) on **`cellpycore==0.2.6`**.

> **Closed 2026-12-25.** #783 is closed. #312, #338, #306, #691 and #352 moved to 2.5
> ([jepegit/cellpy#1420](https://github.com/jepegit/cellpy/issues/1420), [stage 7](stage7-github-issues.md)).
> The text in this file is the record up to 2026-12-05.

**Created issue map (2026-07-29):** tracking **#783** · label `cellpy2-stage5` · milestone
`v.2.2`. **L** L1–L6 → #779/#780/**#164 (L3)**/#781/#782/#778 · **S** S1–S3 → #313/#312/#359 ·
**I** I1–I4 → #270/#338/#306/#761 · **R** R1–R2 → #687/#691. Deferred: `v.2.3` milestone
created (#73 GITT/PITT moved there; SPEED-30 to follow).

2.2 is a **minor, additive feature release**, the mirror of 2.1. Where 2.0 "finalized what
can't be shimmed" and 2.1 "spent the shims", **2.2 delivers the deferred "complete cellpy 2"
features** from [architecture plan §3](../cellpy2-architecture-plan.md) — the ones parked with a
spot, not forgotten. The 2.2 test is not "can it be shimmed" but **"is it additive and does
it version cleanly?"** The items that would touch a *contract* (the SPEED-30 header format;
a `cycle_mode` convention change) are handled with schema-version + oracle-exception care —
and the heaviest of them (SPEED-30) is deferred to 2.3 to keep 2.2 shippable.

**Reactive capacity — kept deliberately.** A wave of **v2-migration bug reports** is expected
as users move onto the v2 series. Those are handled **out-of-band as `v2.1.x` patch releases
off `master`** (trunk-based; same path as the v2.1.0.post1 docs patch) — *not* folded into
the 2.2 feature line. 2.2 scope is therefore held **lean on purpose**, so the feature release
can absorb slippage and the team keeps headroom for urgent fixes. If an incoming migration
issue turns out to be a feature rather than a bug, it joins 2.2 explicitly; bugs do not.

Coordinating doc: [cellpy2-architecture-plan.md](../cellpy2-architecture-plan.md).
Tracking: **[#783](https://github.com/jepegit/cellpy/issues/783)** (*cellpy 2.2 (Stage 5) — tracking*).
Day-to-day: [`../../CURRENT.md`](../../CURRENT.md).

**Milestone `v.2.2` (2026-09-08: 20 open / 0 closed):** original set
#778/#779/#780/#164/#781/#782 · #313/#312/#359 · #270/#338/#306/#761 · #687/#691 ·
tracking #783 — plus milestone adds **#784** (external metadata sources),
**#352** (initial-OCV batch plot), and (since 2026-08) **#827** (PEC multi-cell csv → **I5**)
and **#888** (reference-performance-test filters → **S4**), see §11. Net of the decisions
below: **#73 → 2.3**, **#761 → pulled into 2.2**. `v.2.3` now also holds **#889** (Fredrik ICA).

---

## 1. Scope (agreed)

| In 2.2 | Deferred → 2.3 | Parked (spot kept) |
|---|---|---|
| **L** Live / incremental refresh (`c.update()`, #164) — **cellpy-only**, design done | **F** SPEED-30 value+unit+dtype versioned headers — the **2.3 structural headline** (§6) | UUID / BattINFO-EMMO ontology mapping (metadata OQ6, F10) |
| **S** Step/summary science: IR-at-endpoints #313, CCCV split #312, discharge-first #359 (on the **current** schema); *(2026-08 add)* RPT filters **#888** | **#73** GITT/PITT — greenfield analysis routine, early-2.3; *(2026-08 add)* **#889** Fredrik ICA | narwhals evaluation (polars plan decision 2) |
| **I** Instruments / IO: Biologic mpr v3 #270, better csv #338, Arbin-db exporter #306, loader robustness **#761**; *(2026-08 add)* PEC multi-cell csv **#827** | | per-test `raw_units`; fsspec beyond ssh; **volumetric mode** |
| **R** Remote paths & discovery: scp SSH-alias regression #687, project-scoped filefinder #691 | | |

**Design-only, post-2.2 (captured, not scheduled):**
- **Data curation & provenance** ([#206](https://github.com/jepegit/cellpy/issues/206)) —
  pristine-raw + serializable-cleaning-recipe subsystem
  ([cellpy2-data-curation-provenance.md](../../active/cellpy2-data-curation-provenance.md)); couples to
  `c.update()` (Epic L) → sequenced **after** L (2.4 headline / 2.3-secondary).
- **External metadata sources** — pluggable `MetadataSource` protocol + adapters (first: the
  BatBase Django/PostgreSQL HTTP API), realizing metadata-plan Step 7
  ([cellpy2-metadata-source-integration.md](../../active/cellpy2-metadata-source-integration.md)); adds
  `CellMeta.uuid`, pairs with BattINFO vocab. Adjacent issue #243. 2.3+.

**Cross-repo (F9):** only the **S-epic engine changes** (IR/CCCV/cycle-mode tools) are
**core-first** (core PR → PyPI → cellpy re-pin). **L needs no new core work** — the
incremental primitive (`update_data`) already ships, and its loader protocol lives in cellpy
(§2). I and R are cellpy-side. So 2.2 has exactly **one** cross-repo dependency (Epic S), not
the three the first draft implied.

---

## 2. Epic L — Live / incremental refresh (#164)

The flagship, fully specified in **[cellpy2-live-incremental-design.md](../../active/cellpy2-live-incremental-design.md)**
(poll a running test; refresh `raw`/`steps`/`summary` reading only new rows). The core
engine primitives already exist (`update_data`/`update_core_data`); the rest is app-side.

**Decision — protocol home = cellpy (not cellpycore).** `SupportsIncrementalLoad` is a
contract *only* between cellpy loaders and `CellpyCell.update()`; core's `update_data` never
sees it (it just takes `new_raw`). Hosting it in cellpy keeps core pure and — with
`update_data` already shipped — makes the **entire L epic cellpy-only, no core release in the
critical path.** This is the main de-risking of the flagship.

| Issue | Where | Content |
|---|---|---|
| L1 | cellpy | `SupportsIncrementalLoad` protocol + `LoadMarker`/`IncrementalChunk` types (arch §5.6), hosted app-side |
| L2 | cellpy loaders | `load_since(source, marker)` for cheap-partial sources first (arbin_res, arbin_sql, neware_txt, maccor_txt); others stay full-read and fall back |
| L3 | cellpy `CellpyCell` | `.update()` — change-detect (FileID size+mtime / tip marker) → protocol path or full-reload fallback; `_load_marker` state **persisted into the cellpy file** |
| L4 | cellpy utils | `live.py` `poll(...)` loop (replaces the stub); **delete `processor.py`** (fold thread-pool into `batch.runner`). ~~fix `batch_core.py:180` `lstrip`~~ — **obsolete** (§11): `batch_tools/batch_core.py` is gone and `batch/store.py` already uses `removeprefix` |
| L5 | cellpy batch | `b.update(live=True)` / `b.poll(interval, until)` — iterate journal cells, re-run collectors/report per tick |
| L6 | tests | **golden equality anchor**: load a truncated file, append the tail, assert `update()` == full-load summary. Write first |

Owning issue **#164** = L3. Internal order: **L6 first** (oracle) → **L1 → L2 → L3 → L4/L5.**

## 3. Epic S — Step/summary science engine

New derived quantities, all **additive columns** on `steps`/`summary`, on the **current
schema** (SPEED-30 deferred, §6). Engine math lands in **cellpycore** (core-first); cellpy
gets a thin surface.

| Issue | Content | Notes |
|---|---|---|
| S1 = **#313** | Internal resistance at start/end of (dis)charge from the rest→step potential jump (Ohm's law): `ir_start`/`ir_end` on `steps`; `ir_{start,end}_{charge,discharge}` on `summary`. Optionally relaxation/OCV-potential columns from the following rest step. | Relates to the **corrected-IR-semantics** note (arch §3); today's `_ir_to_summary()` is Maccor-value-based. Decide default vs opt-in; record any oracle exception. |
| S2 = **#312** | Split single-step CCCV into CC + CV **substeps** (prefer `sub_type`/substep columns, keep the cycler's original designation); compute **CV-share** into `summary`. | Needs a robust CC→CV transition detector (potential plateaus, current decays) tested on noisy files. Ties to the `cellreader.py` "split merged steps" TODO. |
| S3 = **#359** | Full cells that **start with a discharge**: a `cycle_mode`/cycle-counter option (or `update_cycle_counter(...)`) so CE and curve extraction stay correct for commercial cells. | Labelled **`to core`** — cycle-mode polarity is a core-engine contract (`_guard_mixed_cycle_modes`). User-visible convention change → release-note + comparator exception. |
| S4 = **#888** *(added 2026-08-11)* | **Reference-performance-test (RPT) filters**: a structured filter (`ReferencePerformanceTest(...)`: c-rate, temperature-with-slack, step pattern) usable as `filter=` on `get_cap` / summary access, composable with single criteria; bonus: mark RPT cycles on raw/summary plots. | **cellpy-side** on the existing `cellpy.filters` package (`filter_cycles`, summary filters; design in `filters-and-plot-filtering.md`). No core work unless cycle classification needs new step-table columns. Commercial-cell / lifetime-test workflow — pairs with S3. IFE `VLT` filter code is the reference. |

**#73 (GITT/PITT) → 2.3.** Grounding: `docs/examples/05_GITT.md` already demonstrates OCV
*extraction* with existing tools, but there is **no dedicated GITT/PITT routine** in the
package (the diffusion-coefficient analysis is greenfield). Summer-student work (Vilde) can
seed it; integrating research code well is its own effort → early-2.3, doesn't gate 2.2.

Order within S: **S1 + S2 land their summary columns together** (one schema addition, one
migration-guide entry). S3 is independent but shares the CE/convention delta register.

## 4. Epic I — Instruments / IO

Additive loader coverage + one robustness fix. All cellpy-side, behind the two-stage loader
contract ([loader plan](../../archive/foundations/cellpy2-loader-port-and-extraction-plan.md)); each ships a golden
fixture (F8) + `check_loader`.

| Issue | Content | Notes |
|---|---|---|
| I1 = **#270** | Biologic **mpr v3** — adapt `biologics_mpr.py`. Reference: galvani (echemdata/galvani#36). | Distinct from #187 (mpt) / #87. Vendor-`parse()`-stage extension. |
| I2 = **#338** | Better **csv** support: make `instrument=/model=` discoverable, easy to tweak, more auto format-inspection. | UX + declarations ergonomics. Candidate to fold **#161** (Arbin SQL enhancements). |
| I3 = **#306** | Exporter dumping new-Arbin data → one file per test (`.h5`/v9). | An **exporter** in `cellpy/exporters/`, not a loader. |
| I4 = **#761** | Loader robustness: a custom loader **silently omits a declared-but-absent column** — should warn/fail (fail-loud posture). Carried from the 2.1 H2 Phase-2 deferral. | **Decided: pull into 2.2.** On `v.2.2`. Posture precedent now shipped: #938 (missing `mdb-export` / pyodbc raise `OptionalDependencyError`; `list_instruments()` rows carry `available` / `reason`). |
| I5 = **#827** *(added 2026-08-03)* | **PEC csv with several cells in one file** (repeated header blocks): `pec_csv` detects the blocks and returns one `Data` per cell. | The loader contract already returns `tuple[LoaderResult, ...]` (arch §5.6 decision) — this is the **first built-in multi-test source** exercising it end-to-end (`cellpy.get` → several cells / batch fan-out). Sample file attached to the issue → golden fixture. |

All independent and parallelizable. New loader-side dependencies must go into an extra
(the dependency-budget test guards the base install since #937).

## 5. Epic R — Remote paths & file discovery

| Issue | Content | Notes |
|---|---|---|
| R1 = **#687** | Regression: `scp://<ssh-config-Host-alias>/...` stopped resolving after the UPath/fsspec OtherPath switch. Either restore `Host`→`HostName` (+ `IdentityFile`/`User`) rewriting, **or** fail loudly + fix the misleading `remote_paths.md`. | **Bug.** UPath/Paramiko treats the URL host as DNS, skips OpenSSH `Host` rewriting. Acceptance incl. a regression test / `check_connection`. **Likely also a v2.1.x patch candidate** if a migrating user hits it before 2.2. |
| R2 = **#691** | Scope discovery to a **project subfolder** of `rawdatadir` (wire `project_dir` through `create_journal`/`auto_use_file_list`), with **fuzzy match hints** on a missing folder instead of a silent empty list. | Companion to the #688 full-tree perf fix. **Half shipped in v2.1.3 (#900):** `auto_use_file_list` is wired into `journal_from_db` / `find_files`, scoped to `project` by an **exact** join, and a missing project folder now **raises** with the joined path. **Remaining R2 = the fuzzy-match hints** (near-miss folder names in that error) + scoping the per-cell `search_for_files` path the same way. |

R1 is a standalone bug (fixable anytime, possibly ahead of 2.2 as a patch); the v2.1.3
OtherPath work (#901 fs reuse, #961 clearer auth errors) did **not** touch SSH-alias
resolution, so #687 is untouched. R2 is now a small follow-on to #900.

## 6. SPEED-30 headers → 2.3 (deferred, with reasoning)

Parked from 2.1 ([stage4 §1](stage4-github-issues.md)): value+unit+dtype, **versioned**
headers behind the Schema indirection — resolves per-column units for good; `units_label()`
re-points onto it.

**Decision: 2.3, as its own structural headline — not 2.2.** Rationale:

- The "born on SPEED-30 avoids a double migration" argument is weak: new S-epic columns
  migrate *with every other column* whenever SPEED-30 lands, regardless of which release
  first added them. Being born on the new format saves almost nothing.
- SPEED-30 is a **persisted format-contract change** (v9→v10-shaped) with its own read-compat,
  migration and oracle surface — the same weight class as the native-headers flip, which got
  its **own** stage. Bundling it with four science features + a cross-package live feature
  makes 2.2 heavy and slow.
- Deferring it also removes SPEED-30 as a **sequencing pivot** for 2.2: with it out, the
  S-epic just starts on the current schema.

2.2 therefore adds S columns to the current schema; SPEED-30 is the 2.3 headline where a
format change gets the focus it deserves.

## 7. Candidates considered (dispositions)

| Issue | Fits | Disposition |
|---|---|---|
| **#761** loader silent-omit | **I4** | **Pulled into 2.2** (retarget to `v.2.2`). |
| #303 cycle-statistics · #315 specify summarised values | S | **Optional-additive** S siblings — fold if a contributor picks them up; don't gate 2.2. |
| #340 plotly plotting too slow | perf | **Separate triage** — a perf investigation, not a 2.2 feature; don't bury it in-scope. |
| #161 Arbin SQL · #187 Biologic mpt · #238 voltaic | I | Loader coverage; fold near I1/I2 opportunistically. |
| **#206** original vs processed | own subsystem | **Design captured** ([cellpy2-data-curation-provenance.md](../../active/cellpy2-data-curation-provenance.md)); post-2.2, sequenced after Epic L. |
| #318 legacy-Arbin metadata | metadata | Metadata-plan adjacent; leave unmilestoned for now. |
| #302 Apache Spark · #243 sqlite dbreader | parked | Spark → narwhals-parking; sqlite dbreader is a larger refactor. |

## 8. Sequencing (the DAG)

```
 cellpycore-first ──►  S engine tools (#313 IR / #312 CCCV / #359 cycle-mode)
                             │  (core PR → PyPI → cellpy re-pin)
 cellpy-side:                ▼
              S1 + S2 ── land summary columns together ──┐
              S3 (cycle_mode) ── convention delta ────────┤─► migration/release notes (last)

              L6 (golden equality, first) ─► L1 (protocol) ─► L2 (load_since)
                                                                 ─► L3 (c.update) ─► L4/L5
              (entire L epic cellpy-only — no core in the critical path)

              I1 · I2 · I3 · I4 · I5 (all independent, parallel)
              R1 (bug, anytime)      R2 (fuzzy hints on top of #900)
              S4 (RPT filters, cellpy.filters) — independent of the core-first S1–S3
```

Constraints:
1. **S1/S2 share one schema addition** — coordinate, don't bump twice.
2. **S3 is a user-visible convention change** — goes in the #-delta register with an explicit
   verdict + comparator exception, like the 2.0 CE flip.
3. **L6 first** (the equality oracle anchors the feature); then **L1 → L2 → L3 → L4/L5**.
4. Only Epic **S** is core-first (F9). L, I, R are cellpy-only.
5. Startable immediately: **L6, S-oracle characterization, I1, I3, I4, R1**.

**yolo candidates** (additive, crisp criteria, fixture-guarded): I1, I3, I4, R2. L*, S1/S2/S3
and R1 involve engine contracts, a convention change, or root-cause debugging — not yolo.

## 9. Decisions (resolved 2026-07-28, maintainer)

1. **SPEED-30 → 2.3**, its own structural headline; 2.2 S-columns land on the current schema
   (§6). Removes the sequencing pivot from 2.2.
2. **Live-incremental protocol home = cellpy** (not cellpycore) → the whole L epic is
   cellpy-only, no core release in the critical path (§2).
3. **GITT/PITT (#73) → 2.3** — greenfield analysis routine; the OCV-extraction workflow is
   already covered by existing tools + the 05_GITT tutorial.
4. **#761 → pulled into 2.2** (Epic I4); retarget to `v.2.2`.
5. **Volumetric mode → parked**; **#303/#315 → optional-additive**; **#340 → separate perf
   triage** (§7).
6. **Reactive stream kept separate:** v2-migration bug reports ship as **`v2.1.x` patches off
   master**, not folded into 2.2; 2.2 scope stays lean to preserve that headroom.

**Done (2026-07-29):** tracking [#783](https://github.com/jepegit/cellpy/issues/783) +
`cellpy2-stage5` label created; L1–L6 / S1–S3 / I1–I4 / R1–R2 wired to the tracker; #761
pulled into `v.2.2`; `v.2.3` milestone created with #73 moved there; Stage 5 row added to the
architecture dashboard. SPEED-30 and GITT/PITT open the 2.3 planning.

---

## 10. Progress (updated 2026-09-08)

> **Superseded by [§13.1](#131-progress-per-item-2026-12-03)** (2026-12-03). Kept as the
> pre-execution snapshot.

| Epic / item | Status | Evidence |
|---|---|---|
| **L** Live / incremental (#778→#164→#782) | ⬜ not started — **prerequisites moved** (§11.1) | all open; no open PRs. `live.py` still the 10-line stub, `processor.py` still 57-line scratch; `batch_core.py` deleted (L4 lstrip item gone) |
| **S** Step/summary science (#313/#312/#359 + **#888**) | ⬜ not started | all open; no core PRs. Core and pin at parity: `cellpycore 0.2.5` released and pinned 2026-09-08 — first S PR opens the next core version |
| **I** Instruments / IO (#270/#338/#306/#761 + **#827**) | ⬜ not started | all open; #938 shipped the fail-loud posture I4 needs |
| **R** Remote / discovery (#687/#691) | 🟡 R2 half done | #900 (v2.1.3) did the project-scoped exact join + raise-on-missing; fuzzy hints remain. #687 untouched |
| **#784** MetadataSource | ⬜ open (design ready) | on `v.2.2`; design in [`active/cellpy2-metadata-source-integration.md`](../../active/cellpy2-metadata-source-integration.md) |
| **#352** initial OCV batch plot | ⬜ open | opportunistic add to `v.2.2` |
| **Reactive `v2.1.x` stream** | 🟢 shipping, **heavy** | **v2.1.1.post4–post8 · v2.1.2 (+post1) · v2.1.3 (+post1–post3)**; ≈85 issues closed 2026-07-31→09-08 (`v.2.1.2` 25, `v.2.1.3` 27, `v2.1.3.post` 5, `v.2.1.4` 14) — **v2.1.4 released 2026-09-08**, all patch milestones closed |
| Tracking #783 | open | checklist unchanged (all `[ ]`); body still shows the 2026-07-31 progress note |

**Startable now** (revised, §11.4): L6 (#778), S-oracle characterization, **S4 (#888)**,
I1 (#270), I3 (#306), I4 (#761), **I5 (#827)**, R1 (#687), R2 remainder (#691).

---

## 11. Revision 2026-09-08 — what five weeks of patches changed for Stage 5

Between the 2026-07-31 sync and today the project shipped **no Stage 5 work** but
**≈85 closed issues** across `v2.1.1.post4` … `v2.1.3.post3` (plus the 14 waiting in
`v.2.1.4`). Most of it was driven by dogfooding from `cellpy-simple-gui` and the new
`cellpy-mcp` server ([#840](https://github.com/jepegit/cellpy/issues/840)). Decision #6
(patches off master, 2.2 lean) **held** — but the patch stream moved the ground under
several Stage 5 items. This section records what changed; §1–§9 stay as the original plan
with inline corrections.

### 11.1 Epic L — prerequisites landed in the patch stream

The design ([live-incremental](../../active/cellpy2-live-incremental-design.md)) is intact:
core `update_data` / `update_core_data` unchanged, protocol still cellpy-hosted, L6 still
first. What changed is the **app-side substrate L3–L5 build on**:

| Shipped | Where | Effect on L |
|---|---|---|
| `SourcePreference.NEWEST` + `check_file_ids` raw-vs-cellpy freshness check (#825, v2.1.1.post6) | `batch/policy.py`, `cellreader.py` | **L3 change-detect reuses this** (FileID size + mtime) instead of a new mechanism |
| `refresh_after(...)` + `SUMMARY_META_DEPENDENCIES` (#846, v2.1.2) | `CellpyCell` | The app-side "derived refresh" hook L3 step 3 wanted already exists — extend it, don't add a second one |
| Orchestrated `batch.load` (#822), `force_recalc`, skip-redundant-save (#825), executors fixed for `processes` (#920), tqdm progress (#916) | `cellpy.batch` | **L5 rides on `Batch.update()` + runner**; `b.poll()` is a loop over that, not new orchestration. Progress callbacks already exist for the tick UI |
| Journal JSON `version` field (#1000, 2.1.4) | `batch/journal` | If L5 persists per-cell load markers in the journal, that is the **first journal version bump (v1 → v2)** — the mechanism is now in place |
| `batch_tools/batch_core.py` **deleted**; `batch/store.py` uses `removeprefix` | — | **L4 lstrip fix is obsolete** (struck in §2). L4 = `live.py` poll loop + delete `processor.py` only |
| Atomic `.cellpy` writes (#845) | `cellpy_file/` | A poll loop that saves every tick can no longer corrupt the file mid-write — one L3 risk gone |

**Consumers are real now.** `cellpy-simple-gui` (desktop) and `cellpy-mcp` (agent tools)
both want "is the test still running / refresh" — L6/L3 should ship a surface those two can
call without a batch (`c.update()` → bool changed) *before* L5.

### 11.2 Epic S — a convention change already slipped into the patch stream

- **#989 (v2.1.4): vendor capacity/energy that does not restart at 0 each cycle is now
  rebased on load**, with a `UserWarning` when values actually change. 1.x kept the tester
  column as-is. This is a **behavior delta vs 1.x** shipped as a patch → it must get a
  delta-register row (**Δ8**, architecture plan §7) and a comparator exception, exactly
  like S3 will. It also touches [#206](https://github.com/jepegit/cellpy/issues/206)
  (pristine raw vs processed): the rebase mutates `raw` on load, so the curation design's
  "pristine raw" needs to say whether the rebase is part of *ingestion* (harmonize) or the
  first *cleaning recipe step*. Recommendation: ingestion — it is a tester bookkeeping fix,
  not analysis — and record that in the curation doc.
- **Core and pin at parity (2026-09-08).** `cellpycore 0.2.5` (core #143 legacy `cycle_mode`
  list unwrapping) was released and cellpy re-pinned in the same day; v2.1.4 ships on it. The
  first S-epic core PR opens the **next** core version and re-pins per
  `v2-cellpycore-pin-gate.md`. No S work has started in core (0 open core issues).
- **EFC** (`equivalent_full_cycles`, core #138 in 0.2.4) is already surfaced in the
  summary — an example of an additive S-style column that landed without ceremony; S1/S2
  follow the same route (one schema addition, together).
- **S4 = #888 (RPT filters)** joins Epic S as the commercial-cell / lifetime-test companion
  of S3, but is **cellpy-only** on `cellpy.filters` — it does not wait for the core-first
  S1–S3 chain.
- Rule added to decision #6 (§11.5): a *bug fix that changes 1.x-visible numbers* is
  allowed in a patch, **but** it gets a Δ-row and a HISTORY line saying so — #989 is the
  precedent.

### 11.3 Epics I and R — posture shipped, one item half done

- **I4 (#761)**: the fail-loud posture it asks for now has a shipped precedent — #938
  (`OptionalDependencyError` for missing `mdb-export`/pyodbc; `list_instruments()` rows carry
  `available` / `reason`). I4 applies the same posture to declared-but-absent columns.
- **I5 = #827** (PEC multi-cell csv) joins Epic I. The contract already returns a tuple of
  results; I5 is the first built-in loader to *use* it, so it also tests `cellpy.get` /
  batch fan-out for a multi-test source. Fixture from the issue attachment.
- **I2 (#338)** overlaps with what `cellpy-mcp` / GUI now need from `list_instruments()`
  (discoverable `instrument=` / `model=`) — the discovery half of I2 may already be
  satisfied by #786/#938; re-scope I2 to the **format-inspection** half when picked up.
- **R2 (#691)** is half shipped by #900 (exact-join project scoping + raise-on-missing).
  Remaining: fuzzy near-miss hints in that error and per-cell `search_for_files` scoping.
- **R1 (#687)** untouched by the OtherPath perf/error work (#901/#961). Still a standalone
  bug and still a `v2.1.x` patch candidate.
- Dependency budget (#937: matplotlib/ipykernel optional; #969: xlrd added) — any new loader
  dependency for I1/I3/I5 goes in an extra.

### 11.4 Revised startable set and yolo fitness

Startable now: **L6 (#778)**, S-oracle characterization, **S4 (#888)**, **I1 (#270)**,
**I3 (#306)**, **I4 (#761)**, **I5 (#827)**, **R1 (#687)**, **R2 remainder (#691)**.

yolo candidates (additive, crisp, fixture-guarded): I1, I3, I4, **I5**, R2. **Not** yolo:
L*, S1–S3 (engine contracts / convention change), **S4** (design surface — filter API shape
needs a plan), R1 (root-cause debugging), #784.

### 11.5 Decisions (2026-09-08, proposed for maintainer confirmation)

7. **Ship `v2.1.4` before Stage 5 code starts.** ✅ done 2026-09-08 (v2.1.4 on PyPI,
   `v.2.1.4` + `v2.1.3.post` milestones closed; HISTORY promotion via
   [jepegit/cellpy#1007](https://github.com/jepegit/cellpy/pull/1007)). 2.2 work starts
   from a released master.
8. **#827 → I5, #888 → S4** (both already on `v.2.2`; add the `cellpy2-stage5` label and
   the checklist lines on #783). **#889 (Fredrik ICA) → 2.3** with GITT/PITT (#73) — both are
   greenfield analysis routines.
9. **#989 → Δ8** in the delta register + comparator exception; curation design (#206) records
   the rebase as an ingestion step.
10. **L4 re-scoped** to `live.py` + `processor.py` only (lstrip item done via `batch/store.py`);
    **R2 re-scoped** to the fuzzy-hint remainder of #900.
11. **Decision #6 amendment:** patch-stream fixes that change 1.x-visible numbers get a
    Δ-row and an explicit HISTORY note (precedent #989). Everything else about #6 stands.
12. **Ecosystem:** `cellpy-mcp` is a sibling / dogfood repo alongside `cellpy-simple-gui`;
    Stage 5 L-epic surfaces are designed with both as consumers (§11.1).

GitHub housekeeping ✅ done 2026-09-08: #783 body carries the S4/I5 lines + progress note,
#827/#888 labelled `cellpy2-stage5`, `v2.1.4` tagged and published, patch milestones closed.

## 12. Revision 2026-09-26 — Epic L shipped; Epic M read path pulled forward

- **Epic L done** (2026-09-26): #778 (#1016), #779 (#1100), #780 (#1101), #164 (#1102),
  #781 (#1103), #782 (#1104). `c.update()`, `live.poll()`, `Batch.refresh()/poll()` on master.
- **Epic M (#784, external metadata sources) — read path stays in 2.2.** Maintainer
  priority: interact with BatBase as soon as possible. Prerequisites already exist on both
  sides (BatBase OAuth2 client-credentials + self-service API clients ife-bat/batbase#390/#391;
  `cellpy-connectors` shared base cellpy/cellpy-connectors#3/#4). Work breakdown, mirrored in
  [stage6 §6](stage6-github-issues.md):
  - **M0** `BatBaseClient` + `get` passthrough + `cellpy connectors batbase get` —
    cellpy/cellpy-connectors#1 (yolo-fit, first)
  - **M1** `MetadataSource` Protocol + `MetaResolver` hook + `CellMeta.uuid` — jepegit/cellpy#784
  - **M2** BatBase `MetadataSource` adapter — cellpy/cellpy-connectors#2
  - **M3** push / journal integration → **2.3** (Stage 6).
- Stage 6 draft cut: [stage6-github-issues.md](stage6-github-issues.md) (SPEED-30, loader-shell
  retirement, #206 phase 1, v1.x-sunset preparation).
- Orchestration note: every Stage 5 L issue was `yolo: no`, so `/iflow-drive` halted at #779
  and the epic was run by hand — jepegit/issue-flow#386.

## 13. Revision 2026-12-03 — Stage 5 shipped as patches, 2.2 never tagged

Checked 2026-12-03 against jepegit/cellpy `master` @ `ce5f9eb6`, cellpy/cellpy-core `main` @ `6feca37`,
the release tags, and milestone `v.2.2` (then 8 closed / 12 open). Re-checked 2026-12-05:
`v.2.2` is **8 open / 12 closed** (master `69f4b83d`). Source review:
`cellpy2-plan-review.md` (2026-12-03, Project store), corrected here where the tags disagree
with it. §1–§12 stay as written; this section records where things actually stand.

### 13.1 Progress per item (2026-12-03)

✅ done · 🟡 partly done · ⬜ open. "Shipped in" is the first tag that contains the merge.

| Item | Issue | Status | Evidence |
|---|---|---|---|
| L6 golden equality oracle | #778 | ✅ | #1016 → v2.1.5 |
| L1 `SupportsIncrementalLoad` | #779 | ✅ | #1100 → v2.1.5.post7 |
| L2 `load_since` (arbin_res, arbin_sql, neware_txt, maccor_txt) | #780 | ✅ | #1101 → v2.1.5.post7. `pec_csv` has no `load_since` (full-reload fallback) |
| L3 `c.update()` | #164 | ✅ | #1102 → v2.1.5.post7 |
| L4 `live.poll()`, `processor.py` removed | #781 | ✅ | #1103 → v2.1.5.post7 |
| L5 `Batch.refresh()` / `update(live=True)` / `poll()` | #782 | ✅ | #1104 → v2.1.5.post7 |
| M0 `BatBaseClient` | connectors#1 | ✅ | connectors#8 (2026-09-26) |
| M1 `MetadataSource` + resolver hook | #784 | ✅ | #1106 → v2.1.5.post7. `CellMeta.uuid` (core#152) released in **cellpycore 0.2.7** (2026-12-03); cellpy master pins it (#1242), not yet in a cellpy release |
| M2 BatBase adapter | connectors#2 | ✅ | connectors#9 (2026-09-26); connectors#11 (`files[]` → `FileRef`) closed 2026-11-29 |
| *(Stage 6 M4, pulled forward)* file pointers | #1107, #1124 | ✅ | #1119, #1126 → v2.1.5.post7 |
| S1 IR at step ends | #313 | ✅ (2026-12-04) | [#1260](https://github.com/jepegit/cellpy/pull/1260), unreleased. Cellpy-side; no new core release |
| S2 CCCV split | #312 | ⬜ | no PR; core-first |
| S3 discharge-first cycles | #359 | ✅ (2026-12-04) | Core half: core#153 `renumber_cycles` / `StepDirection`, released in cellpycore 0.2.7 (2026-12-03), pinned on master by #1242. cellpy half: [#1244](https://github.com/jepegit/cellpy/pull/1244) (merged 2026-12-04, unreleased; #359 closed) adds opt-in `CellpyCell.cycle_opening`, default off. See §13.6 |
| S4 RPT filters | #888 | ⬜ | no PR |
| I1 Biologic mpr v3 | #270 | ✅ (2026-12-04) | [#1258](https://github.com/jepegit/cellpy/pull/1258), unreleased |
| I2 csv support | #338 | ⬜ | |
| I3 Arbin-db exporter | #306 | ⬜ | |
| I4 declared-but-absent column | #761 | ✅ | #1049 → v2.1.5.post2 |
| I5 PEC multi-cell | #827 | ⬜ | now overlaps the chunked-read code in `pec_csv.py` (§13.4) |
| R1 scp SSH-alias | #687 | ✅ (2026-12-04) | [#1259](https://github.com/jepegit/cellpy/pull/1259), unreleased |
| R2 project-scoped discovery | #691 | 🟡 | exact-join half via #900 (v2.1.3); fuzzy hints remain |
| *(add)* initial-OCV batch plot | #352 | ⬜ | Decided for 2.3 (J3). Still on milestone `v.2.2` |
| Tracking | #783 | open | body last updated 2026-10-01 (progress note 2026-09-26). Finished boxes not ticked |

Totals (2026-12-05): L 6/6, M read path 3/3 (+M4), S 2/4 (S1 and S3 ✅), I 2/5 (I1 and I4 ✅), R 1/2 (R1 ✅, R2 half), #352 open → 2.3.

### 13.2 Divergence: features shipped as patches

Decision #6 says bugs go out as `v2.1.x` patches and features join 2.2. Since 2.1.4, the
patch line has shipped 13 releases (`v2.1.5`, `.post1`–`.post11`, `v2.1.6`) and they carried
most of the Stage 5 features:

- **v2.1.5.post7 (2026-10-03)** shipped Epic L (`c.update()`, `live.poll()`, batch live
  refresh), the Epic M read path (`MetadataSource`) and Stage 6's M4 file pointers.
- Smaller features in later patches: Neware aux channels (#1184, post11), `save_bundle`
  `.cfz` (#1177, post11), `checkup_readings` (#1221, v2.1.6).
- **Not yet released:** the whole #1226 large-raw API (§13.3) and the URI map (#1222) sit on
  master after v2.1.6. Whatever version the next release gets, it will carry new public API.

The result: 2.2 was never tagged, although its flagship (L) and the maintainer's priority (M)
are done, and the version number no longer tells users which API exists. Decision #6 itself
is **not** changed here. **J2/J3** (§13.5) are decided: the next release is 2.2.0, and
#312, #888, #338, #306, #827, #691, #352 and CEL-21 go to 2.3. #313, #270 and #687 are
closed and ship in 2.2.0.

Decision #11 (a Δ-row for any patch fix that changes 1.x-visible numbers) has not been applied
since 2.1.4. Two candidates: **#1149** (v2.1.5.post8: Neware `.ndax` current and capacity are
taken as mA / mAh, so gravimetric capacity and C-rate no longer treat them as A / Ah) and
**#1131** (v2.1.5.post8: the Excel unit row is no longer applied, so a bare nominal capacity in
a journal sheet is the number on the sheet, read as mAh/g). Both are registered as **Δ9 / Δ10 with verdict pending** in
[architecture plan §7](../cellpy2-architecture-plan.md); whether either changes a number a
1.x user saw is part of decision **J4**.

### 13.3 #1226 large raw files (out-of-band Epic I work)

[#1226](https://github.com/jepegit/cellpy/issues/1226) was in no plan doc and no milestone. It
is recorded here as out-of-band Epic I work. A 3-year commercial cell (90 PEC exports, 4 GiB,
17 M rows) ran out of memory on 32 GiB. What landed on master (all **unreleased**):

| PR | What |
|---|---|
| #1233 | `CellpyCell.append_raw(files)` reads only unrecorded files (name + size + mtime; a changed recorded file raises). Multi-file `from_raw` concatenates once instead of O(N²) |
| #1234, #1235 | `readers/streaming.py`: `build_cellpy_file(files, path, mode=)` and `append_to_cellpy_file(path, files, mode=)` fold one file at a time, spool raw rows to parquet parts and stream `raw.parquet` into the v9 zip. `cellpy.get(path, load_raw=False)` opens a v9 file without raw rows |
| #1238 | PEC Phase A: one read, no pandas↔polars round trips, core gets only the schema columns (all loaders), new `passthrough_columns=[]` |
| #1240, #1241 | PEC Phase B: `chunk_rows=n` via `pec_csv.ChunkedRead`, cut at cycle ends; a pre-pass computes the cycle shift and reset threshold (`LoaderDeclarations.reset_state`). Frames equal the whole-file read |

What fits the plan: it reuses core's `update_core_data` gap-append (no core change), checks
every slice against a full-load oracle (the L6 pattern), fails loud on unsupported shapes, and
adds benchmarks under `benchmarks/`.

What does not: architecture plan §5.6 said streaming/chunked loading should be a second
**optional protocol**, designed with the incremental path. The incremental half became
`SupportsIncrementalLoad` (L1); the chunked half shipped as a loader keyword instead (§13.4).

Status: the GitHub issue is closed (2026-12-02), but cellpy's issue-flow keeps it in
`02-partly-solved-issues/` (`- [ ] Done`). The cellpy slice ships in 2.2.0. Remaining tail,
from the cellpy task list:
- connectors already call `build_cellpy_file` / `append_to_cellpy_file`;
- **CEL-21** (2.3, with the J3 set): the 90-file `cellpy-pec-fixtures` acceptance run
  (~4 GiB target). That repo is not on the agent VM;
- the `max_raw_files_to_merge` default (20) — decision **J6**, stays 20;
- multi-file `from_raw` raw dialect (legacy loader + `to_native`) vs single-file `harmonize`
  (`mask`, `epoch_time_utc`, int widths) — Stage 6 X1 (coupling-review item 11; do not file
  a second issue);
- a grown last file in a multi-file cell (`update()`), and continuation streaming with
  `step_kwargs` / `summary_kwargs` (raises today). Not a separate task-list row.

### 13.4 Debt: chunked loading is PEC-only and outside any protocol

- `streaming.py` checks `instrument != "pec_csv"` and imports `pec_csv.ChunkedRead` directly;
  the loader receives it as a `chunked=` keyword. No other loader can opt in.
- So there are two partial-read mechanisms (`load_since` and `ChunkedRead`), and `pec_csv`
  implements only the second: `c.update()` on a PEC cell always falls back to a full reload.
- `ChunkedRead` depends on the `BaseLoader` `DataLoader` lifecycle (`parse()` / `loader()`,
  `fid`, parse errors kept on `chunks.error`) that Stage 6 Epic P deletes. `pec_csv.py` grew
  from 693 lines (v2.1.6) to 1189.
- It overlaps I5 #827 (PEC multi-cell), which edits the same file.
- `passthrough_columns` must match between `build_cellpy_file` and `append_to_cellpy_file` but
  is not recorded in the file, and a `load_raw=False` cell's empty `raw` cannot be told apart
  from an empty test.

Proposed response (not confirmed): Stage 6 **P0** "chunked read as an optional loader
protocol" ([stage6 §3](stage6-github-issues.md#3-epic-p--loader-shell-retirement-cellpy-only)),
with `pec_csv` ported last in P3, after P0 and #827. Recording "projection" and "raw present"
in the cell-file metadata is proposed for v10 (stage6 F3).

### 13.5 Open decisions (answered 2026-12-04 where Jan answered)

The answers, the 2.2.0 item split, and the working conventions live in
[`CURRENT.md`](../../CURRENT.md#open-decisions-maintainer). This list only mirrors them
so §13 does not keep saying they are all open.

- ~~**J1** Release cellpycore 0.2.7 and re-pin.~~ ✅ Done. PyPI 0.2.7; cellpy master #1242;
  conda env files #1243. conda-forge was still **0.2.6** on 2026-12-04 (autotick bot).
- **J2** Next cellpy release is **2.2.0**, not another 2.1.x. **Decided. Not tagged yet.**
  #313, #270 and #687 are closed and ship in that tag. Still open and in 2.2.0: #1256,
  #1255, #1178.
- **J3** **Decided.** #312, #888, #338, #306, #827, #691 (fuzzy half), #352 and CEL-21 go
  to 2.3. Not ticked on #783. Those seven issues are still on milestone `v.2.2`
  (8 open / 12 closed, 2026-12-05). Detail in CURRENT.md.
- **J4** Δ9 (#1149) / Δ10 (#1131): **undecided**. Both issues are closed.
- **J5** Confirm Stage 6 (§9 decisions 1–8), including P0 and the X1/F3 amendments:
  **undecided**. After the tag, then SPEED-30 F1 in core and X1 in cellpy. §9.4 (delete
  the legacy bridge in 2.4, or call that deletion 3.0) is inside that set.
- **J6** `max_raw_files_to_merge` default: **undecided, stays 20**.

### 13.6 S3 discharge-first renumbering (`cycle_opening`, 2026-12-03)

[jepegit/cellpy#1244](https://github.com/jepegit/cellpy/pull/1244) (merged 2026-12-04, unreleased;
closed #359) wires core's `renumber_cycles` / `StepDirection` (core#153, cellpycore 0.2.7)
into loading, step-table and summary building. Design note in cellpy:
`.issueflows/04-designs-and-guides/cycle-opening.md`.

```python
c = cellpy.get("commercial_cell.res", cycle_mode="full_cell", cycle_opening="charge")
```

Decisions taken in the PR (made hands-off; the PR merged 2026-12-04):

1. **A separate `cycle_opening` axis, not a new `cycle_mode` spelling.** `cycle_mode` is a
   free string read in many places (core `TestMode`, ICA direction labels, plotting,
   `capacity_curves`). Polarity (`cycle_mode` / `TestMode`) and ordering (`cycle_opening` /
   `StepDirection`) stay two axes, as in core. Values: `None` (default, the tester's
   counter), `"charge"`, `"discharge"`.
2. **Stored on cellpy's `Data`**, as a top-level v9 `meta.json` key written only when set —
   not on `CellpyMetaIndividualTest`, which would break core's pinned legacy field list.
   Existing files and goldens are unchanged; legacy HDF5 does not store it.
3. **One value per cell**; on a merged multi-test cell it applies to every test.
4. **CE of a lone leading discharge stays `inf`** (core's documented value).
5. **A test with no charge or discharge steps folds into one cycle** when set.
6. **No comparator exception.** The default is off, so no golden or parity number changes.
   This replaces §8 constraint 2's plan (S3 as a default convention change with a
   comparator exception): S3 shipped as an opt-in instead. Registered as **Δ11** in
   [architecture plan §7](../cellpy2-architecture-plan.md#7-known-behavior-deltas-103--10420--the-delta-register).

Behaviour on the other paths: `update()` does a full reload when set; `append_raw()` rebuilds
from the whole raw; `get("x.cellpy", cycle_opening=...)` rebuilds when the value differs from
the stored one and raises with `load_raw=False`; streaming continuation and `chunk_rows` builds
raise `ValueError` (campaign mode works per file); `batch.load(..., cycle_opening=)` forwards it
to every cell.

**Follow-up candidates** (out of scope in #1244; not scheduled, not milestoned):

- a per-cell journal column (`CellSpec.cycle_opening`), so a batch can mix half and full cells;
- a `config.reader.cycle_opening` default;
- `cycle_opening` support in streaming continuation builds (today they raise, because the
  streaming fold holds only the raw tail; §13.3/§13.4 debt applies).

#1244 merged 2026-12-04 and closed #359; S3 is ✅ in §13.1. Still to do: tick S3 on the #783
tracker checklist (needs a write-capable GitHub token).
