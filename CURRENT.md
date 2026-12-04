# Current work

**Start here** for what the ecosystem is actively planning or executing.
**Status sync:** 2026-12-04 (S3 merged; full sync 2026-12-03; previous: 2026-09-08).

| | |
|---|---|
| **Stage** | **5 — cellpy 2.2** — 🟡 **partly done, never tagged** ([stage5 §13](roadmap/stages/stage5-github-issues.md#13-revision-2026-12-03--stage-5-shipped-as-patches-22-never-tagged)). Epics L, M (read path) and I4 are done; S, R and most of I are open |
| **Tracking** | [jepegit/cellpy#783](https://github.com/jepegit/cellpy/issues/783) (last updated 2026-10-01) · milestone `v.2.2` (**11 open / 9 closed**) · label `cellpy2-stage5` |
| **Latest cellpy** | **[v2.1.6](https://github.com/jepegit/cellpy/releases/tag/v2.1.6)** (2026-11-29) on **`cellpycore==0.2.6`**. Master is ahead of v2.1.6 by the unreleased #1226 large-raw stack, #1222 / #1223 / #1225, and the **`cellpycore==0.2.7` pin** ([#1242](https://github.com/jepegit/cellpy/pull/1242); conda-env pin [#1243](https://github.com/jepegit/cellpy/pull/1243)) and **S3 `cycle_opening`** ([#1244](https://github.com/jepegit/cellpy/pull/1244)) |
| **cellpycore** | **[v0.2.7](https://github.com/cellpy/cellpy-core/releases/tag/v0.2.7)** released 2026-12-03 with **core#152** (`CellMeta.uuid`) and **core#153** (discharge-first `renumber_cycles`, the core half of S3) |
| **Next stage** | **6 — cellpy 2.3** — 🟠 **draft, not confirmed** ([stage6](roadmap/stages/stage6-github-issues.md)); decisions in its §9 |
| **Coordinator** | [roadmap/cellpy2-architecture-plan.md](roadmap/cellpy2-architecture-plan.md) (Stage table) |
| **Issue set** | [roadmap/stages/stage5-github-issues.md](roadmap/stages/stage5-github-issues.md) |
| **Ecosystem primer** | [ecosystem/overview.md](ecosystem/overview.md) |

Shipped behind us: Stages 0–4 → stable **v2.0.0** / **v2.1.0**. Stage 5 features did land,
but they shipped inside the `v2.1.x` patch line (Epic L and the Epic M read path in
**v2.1.5.post7**, 2026-10-03), not as a 2.2 release. That breaks stage5 decision #6
("bugs go out as `v2.1.x` patches; features join 2.2"). The divergence is recorded in
[stage5 §13.2](roadmap/stages/stage5-github-issues.md#132-divergence-features-shipped-as-patches);
what to do about it is an **open decision for January** (below).

---

## Open decisions for January (maintainer)

None of these is decided here. They are listed so the January review can take them in order.

| # | Decision | Context |
|---|---|---|
| J1 | ~~Release cellpycore 0.2.7 and re-pin cellpy~~ — ✅ **done 2026-12-03**: core v0.2.7 released, cellpy master pinned by #1242, conda envs by #1243 | Unblocked S3 (#359, merged as #1244) and `CellMeta.uuid` in the BatBase adapter |
| J2 | **Version of the next cellpy release**: `2.2.0`, or another `2.1.x` patch | Master already carries new public API (#1226 stack, #1222 URI map). Stage 5 decision #6 says that is a 2.2 |
| J3 | **Stage 5 carry-over** for each open `v.2.2` item (stage6 H4): move to `v.2.3`, keep for `v.2.2.x`, or close | Open: #313 #312 #888 · #270 #338 #306 #827 · #687 #691 · #352 · tracker #783 |
| J4 | **Δ verdicts** for the number-changing patch fixes #1149 (ndax milli-units) and #1131 (nominal-capacity unit row) | Candidates Δ9 / Δ10 in [architecture plan §7](roadmap/cellpy2-architecture-plan.md#7-known-behavior-deltas-103--10420--the-delta-register); decision #11 wants a Δ-row for these |
| J5 | **Confirm Stage 6** (stage6 §9 decisions 1–6) and whether to add the proposed **P0** "chunked read as an optional loader protocol" (§9 decision 7) and the X1 amendment | See "Known debt" below |
| J6 | **`max_raw_files_to_merge` default** (20) for in-memory multi-file `get` | #1226 tail; the error already points at `build_cellpy_file` |

---

## Patch stream (`v2.1.x`)

Meant to be separate from 2.2 (stage5 decision #6, amended by #11). Since 2.1.4 it has
carried most of the Stage 5 features as well.

| Release | When | Highlights |
|---|---|---|
| **v2.1.1** (+post1–post8) | 2026-07-29 → 08-02 | App-builder conveniences: `from_cells` (#787), `save(xlsx/json)` (#789), `read_meta` (#799), custom-JSON journals (#345), orchestrated `batch.load` + `AUTO`/`NEWEST`/`force_recalc` (#822/#825) |
| **v2.1.2** (+post1) | 2026-08-09–10 | Plot families → `SummaryOptions` (#868), `collect_dva` (#863), static export (#818), **atomic `.cellpy` writes** (#845), **`refresh_after`** (#846) |
| **v2.1.3** (+post1–post3) | 2026-08-16 → 09-05 | Batch-load speed epic #896 (#897–#902, zstd v9 #912), `executor="processes"` (#920), `export_project` (#878), ICA recipe unification (#987) |
| **v2.1.4** | 2026-09-08 | On `cellpycore==0.2.5`. Capacity rebase-on-load **#989** (Δ8), journal `version` (#1000), `cellpy setup` TOML-only (#960) |
| **v2.1.5** (+post1–post6) | 2026-09-09 → 09-25 | On `cellpycore==0.2.6`. **L6 oracle** (#778 → #1016), **I4** fail-loud declared-but-absent column (#761 → #1049, post2) |
| **v2.1.5.post7** | 2026-10-03 | **Stage 5 flagship shipped as a patch:** Epic L (#779 protocol, #780 `load_since`, #164 `c.update()`, #781 `live.poll()`, #782 `Batch.refresh()` / `poll()`), Epic M read path (#784 `MetadataSource`, #1106) and M4 file pointers pulled forward from Stage 6 (#1107 → #1119, #1124 → #1126) |
| **v2.1.5.post8–post11** | 2026-10-16 → 11-13 | **#1131** nominal-capacity unit row and **#1149** ndax milli-units (both change numbers → Δ candidates), Neware aux channels via `aux_map` (#1184 → #1201), `save_bundle` `.cfz` (#1177), Bio-Logic start time (#1164) |
| **v2.1.6** | 2026-11-29 | `checkup_readings` (#1221; the "results half" of Epic M3), uv-first install docs (#1212) |
| *Unreleased on master* | 2026-12-01 → 12-03 | **#1226 large raw files** (`append_raw` #1233, `streaming.build_cellpy_file` / `append_to_cellpy_file` / `load_raw=False` #1234–#1235, PEC Phase A `passthrough_columns` #1238, PEC Phase B `chunk_rows` #1240–#1241), URI map **#1222** (#1232), zero-mass NaN **#1223** (#1237), pandas 3 `fillna` (#1225) |

---

## Active focus — Stage 5 status per item

Status as of 2026-12-03, checked against GitHub and the release tags.
✅ done · 🟡 partly done · ⬜ open.

| Epic | Items | Status | Notes |
|---|---|---|---|
| **L** Live / incremental | #778 · #779 · #780 · #164 · #781 · #782 | ✅ all six (v2.1.5 / v2.1.5.post7) | [active/cellpy2-live-incremental-design.md](active/cellpy2-live-incremental-design.md) executed. `pec_csv` has no `load_since`, so `c.update()` on a PEC cell always does a full reload |
| **M** External metadata (read path) | #784 (M1) · connectors#8 (M0) · connectors#9 (M2) | ✅ (v2.1.5.post7) | M4 (#1107) and #1124 pulled forward from Stage 6 and shipped. connectors#11 (`files[]` → `FileRef`) closed 2026-11-29. M3 push still Stage 6 |
| **S** Step/summary science | #313 (S1) · #312 (S2) · #359 (S3) · #888 (S4) | 🟡 1 / 4 — S3 ✅ ([#1244](https://github.com/jepegit/cellpy/pull/1244), merged 2026-12-04, unreleased) | S3: opt-in `CellpyCell.cycle_opening` (`None` / `"charge"` / `"discharge"`), default off, so no parity delta (Δ11). Follow-up candidates below |
| **I** Instruments / IO | #270 (I1) · #338 (I2) · #306 (I3) · #761 (I4) · #827 (I5) | 🟡 1 / 5 (#761 ✅) | #827 (PEC multi-cell) now collides with the new chunked-read code in `pec_csv.py` |
| **R** Remote / discovery | #687 (R1) · #691 (R2) | 🟡 R2 half done (#900); R1 untouched | unchanged since 2026-09-08 |
| *(opportunistic)* | #352 initial-OCV batch plot | ⬜ | on `v.2.2` |
| *(out of band)* | **#1226** large raw files | 🟡 closed on GitHub, partly solved in cellpy's issue-flow | Not in any plan until this sync; recorded in [stage5 §13.3](roadmap/stages/stage5-github-issues.md#133-1226-large-raw-files-out-of-band-epic-i-work). Tail: connectors switch to `build_cellpy_file`, the 90-file `cellpy-pec-fixtures` run, J6 |

**S3 follow-up candidates** (not scheduled; listed as out of scope in PR #1244, detail in
[stage5 §13.6](roadmap/stages/stage5-github-issues.md#136-s3-discharge-first-renumbering-cycle_opening-2026-12-03)):
a per-cell journal column (`CellSpec.cycle_opening`); a `config.reader.cycle_opening` default;
`cycle_opening` support in streaming continuation (and `chunk_rows`) builds.

## Known debt (new since 2026-09-08)

- **Chunked loading is PEC-only and outside any protocol.** `readers/streaming.py` checks
  `instrument != "pec_csv"` and imports `pec_csv.ChunkedRead` directly; the loader gets it as a
  `chunked=` keyword. There are now two partial-read mechanisms (`load_since` and `ChunkedRead`)
  where architecture plan §5.6 asked for one optional protocol, and `ChunkedRead` lives inside the
  `BaseLoader` shell that Stage 6 Epic P deletes. `pec_csv.py` grew from 693 lines (v2.1.6) to 1189.
  Proposed fix: Stage 6 **P0** (not confirmed, J5).
- **Two raw dialects.** Multi-file `from_raw` still runs the legacy loader plus `to_native` per
  file, while one file goes through `harmonize(parse())`; `append_raw` follows whichever built
  the cell. Proposed home: Stage 6 X1.
- **Implicit persisted state.** `passthrough_columns` must match between `build_cellpy_file` and
  `append_to_cellpy_file` but is not recorded in the file. A `load_raw=False` cell has an
  empty `raw` that consumers cannot tell apart from an empty test. Candidate for v10 metadata
  (Stage 6 F3).

## Design captured, not yet scheduled

| Topic | Plan | When |
|---|---|---|
| Data curation / provenance (#206) | [active/cellpy2-data-curation-provenance.md](active/cellpy2-data-curation-provenance.md) | Stage 6 Epic C (draft). Epic L, its prerequisite, has shipped |

## Stage 6 (2.3) — draft

[roadmap/stages/stage6-github-issues.md](roadmap/stages/stage6-github-issues.md) (2026-09-26,
amended 2026-12-03): SPEED-30 headline (F), loader-shell retirement (P, plus the proposed P0),
#206 phase 1 (C), Epic M push (M3), housekeeping (H) and v1.x-sunset preparation (X).
`v.2.3` milestone holds #73 GITT/PITT, #889 Fredrik ICA and #770 (**3 open**); label
`cellpy2-stage6` exists (on #1107 and #1124). No tracking issue yet. v1.x sunset gate:
**2027-07-26** (decision #438-6).

---

## Where to look next

| Need | Path |
|---|---|
| Full stage dashboard | [roadmap/cellpy2-architecture-plan.md](roadmap/cellpy2-architecture-plan.md) |
| Gap analysis / ownership | [roadmap/cellpy2-plans-gap-analysis.md](roadmap/cellpy2-plans-gap-analysis.md) |
| Plans still guiding open work | [active/](active/) |
| Executed topic plans | [archive/](archive/) |
| Evidence / scans | [research/](research/) |
| Package layout & conventions | [ecosystem/](ecosystem/) |
| Extensions / wishlist (unscheduled) | [ecosystem/wishlist.md](ecosystem/wishlist.md) |
| Old basename → new path | [PATHS.md](PATHS.md) |
