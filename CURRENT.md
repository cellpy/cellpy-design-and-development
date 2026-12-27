# Current work

**Start here** for what the ecosystem is actively planning or executing.
**Status sync:** 2026-12-27 for the table below, J3 and the working conventions. The patch stream and the sections after it are from 2026-12-18 unless a note says otherwise.

| | |
|---|---|
| **Stage** | **7, cellpy 2.5**: scope confirmed and issues filed 2026-12-26. Plan: [stage 7](roadmap/stages/stage7-github-issues.md) |
| **Tracking** | [jepegit/cellpy#1420](https://github.com/jepegit/cellpy/issues/1420), milestone `v.2.5`. It replaced [#783](https://github.com/jepegit/cellpy/issues/783) (2.2), closed 2026-12-25 |
| **Latest cellpy** | **[v2.4.1](https://github.com/jepegit/cellpy/releases/tag/v2.4.1)** (2026-12-26) on **`cellpycore==0.2.9`**; maintenance line **[v2.3.2](https://github.com/jepegit/cellpy/releases/tag/v2.3.2)** (2026-12-26). See the [changelog](https://github.com/jepegit/cellpy/blob/master/HISTORY.md) |
| **Current milestone** | **`v.2.5`**. No open issues are left on `v.2.2`, `v.2.3` or `v.2.4` (checked 2026-12-27) |
| **Grouped list** | jepegit/cellpy [`.issueflows/04-designs-and-guides/task-list.md`](https://github.com/jepegit/cellpy/blob/master/.issueflows/04-designs-and-guides/task-list.md) (from 2026-12-04, before 2.2.0; use the tracking issue for current work) |
| **cellpycore** | **[v0.2.9](https://github.com/cellpy/cellpy-core/releases/tag/v0.2.9)** (2026-12-16); v0.2.8 (2026-12-14) added cross-test `equivalent_full_cycles` (core#159). conda-forge status: unknown (not checked) |
| **Previous stage** | **6, cellpy 2.4**: shipped as v2.4.0 (2026-12-26), tracking [#1373](https://github.com/jepegit/cellpy/issues/1373) closed. [Stage 6 plan](roadmap/stages/stage6-github-issues.md) |
| **Coordinator** | [roadmap/cellpy2-architecture-plan.md](roadmap/cellpy2-architecture-plan.md) (Stage table) |
| **Issue set** | [roadmap/stages/stage7-github-issues.md](roadmap/stages/stage7-github-issues.md) |
| **Ecosystem primer** | [ecosystem/overview.md](ecosystem/overview.md) |

Shipped behind us: Stages 0–4 → stable **v2.0.0** / **v2.1.0**. Stage 5 features first shipped
inside the `v2.1.x` patch line (Epic L and the Epic M read path in **v2.1.5.post7**, 2026-10-03),
recorded in [stage5 §13.2](roadmap/stages/stage5-github-issues.md#132-divergence-features-shipped-as-patches).
**v2.2.0** was tagged 2026-12-05 (J2) and the `v2.2.x` line followed, including epic
[#1298](https://github.com/jepegit/cellpy/issues/1298) (trustworthy per-cycle totals, closed 2026-12-14, in v2.2.3).

---

## Open decisions (maintainer)

Recorded 2026-12-04 from this Project's session. "Undecided" means Jan did not answer.
Do not invent an answer for those rows.

| # | Decision | Answer |
|---|---|---|
| J1 | Release cellpycore 0.2.7 and re-pin cellpy | ✅ **Done 2026-12-03/04.** Core v0.2.7 is on PyPI. Cellpy master pins it (#1242). Conda env files pin it too (#1243). conda-forge still lags at 0.2.6 (see the table above). Unblocked S3 (#359, merged as #1244) and `CellMeta.uuid` in the BatBase adapter |
| J2 | Version of the next cellpy release | ✅ **Done.** v2.2.0 released 2026-12-05 with #313, #270, #687; #1256, #1255, #1178 followed in v2.2.1 |
| J3 | Stage 5 carry-over (stage6 H4) | ✅ **Done.** #888 and #827 are closed. #312, #338, #306, #691 and #352 moved to milestone `v.2.5` on 2026-12-25 and are listed on #1420. #783 is closed. CEL-21 (the #1226 90-file PEC acceptance run): status unknown |
| J4 | Δ verdicts for #1149 (ndax milli-units) and #1131 (nominal-capacity unit row) | **Undecided.** Both issues are closed. Δ9 / Δ10 in [architecture plan §7](roadmap/cellpy2-architecture-plan.md#7-known-behavior-deltas-103--10420--the-delta-register) stay "verdict pending". Decision #11 still wants a Δ-row |
| J5 | Confirm Stage 6 (§9 decisions 1–8), including **P0** and the X1/F3 amendments | ✅ **Confirmed 2026-12-18 as the 2.4 re-plan** (stage6 doc; tracking #1373). History: The 2026-12-03 "yes" started bookkeeping (sync these docs, release core 0.2.7). It did not confirm Stage 6. 2026-12-18: 2.3 became a tidy milestone (#1334); Stage 6 is to be confirmed after it and starts with the loader migration (Epic P). §9 decisions 1–8 are still not confirmed. Stage 6 §9 decision 4 (delete the legacy bridge in 2.4, or call that deletion 3.0) is part of that set and is also undecided |
| J6 | `max_raw_files_to_merge` default for in-memory multi-file `get` (#1226) | **Undecided. Stays 20** until changed. Raising the default widens the in-memory path that runs out of memory. The error already points at `build_cellpy_file` |

## cellpy 2.2.0 scope — shipped

v2.2.0 (2026-12-05) and v2.2.1 (2026-12-06) shipped everything listed for 2.2.0 on 2026-12-05,
plus S4 #888. #1254 is closed. The J3 carry-overs are now on `v.2.5`
(see J3 above).

## Working conventions (this Project, 2026-12-04)

- **One pull request per item.** Do not bundle unrelated issues.
- **Releases (Jan, 2026-12-27):** Claude does every step, including merging the release pull requests once CI is green and creating the GitHub release. Jan only gives the final approval in the PyPI workflow. Creating the release from a cloud session fails (403), so it is done with `gh` on Jan's PC. **Other pull requests** are merged only when Jan says so. Boxes are ticked on #1420. A published GitHub release is what starts PyPI trusted publishing, in cellpy and in cellpy-core.
- **Models.** Until 2026-12-04, workers defaulted to Grok 4.7, and demanding work (multi-step code, releases, tricky debugging) used Opus 5.5. Other-model tokens are used up. **Only Auto is available.** Do not set a model override.

---

## Patch stream (`v2.1.x` → `v2.2.x`)

Meant to be separate from 2.2 (stage5 decision #6, amended by #11). Since 2.1.4 it carried
most of the Stage 5 features as well; `v2.2.x` continues it.

| Release | When | Highlights |
|---|---|---|
| **v2.1.1** (+post1–post8) | 2026-07-29 → 08-02 | App-builder conveniences: `from_cells` (#787), `save(xlsx/json)` (#789), `read_meta` (#799), custom-JSON journals (#345), orchestrated `batch.load` + `AUTO`/`NEWEST`/`force_recalc` (#822/#825) |
| **v2.1.2** (+post1) | 2026-08-09–10 | Plot families → `SummaryOptions` (#868), `collect_dva` (#863), static export (#818), **atomic `.cellpy` writes** (#845), **`refresh_after`** (#846) |
| **v2.1.3** (+post1–post3) | 2026-08-16 → 09-05 | Batch-load speed epic #896 (#897–#902, zstd v9 #912), `executor="processes"` (#920), `export_project` (#878), ICA recipe unification (#987) |
| **v2.1.4** | 2026-09-08 | On `cellpycore==0.2.5`. Capacity rebase-on-load **#989** (Δ8), journal `version` (#1000), `cellpy setup` TOML-only (#960) |
| **v2.1.5** (+post1–post6) | 2026-09-09 → 09-25 | On `cellpycore==0.2.6`. **L6 oracle** (#778 → #1016), **I4** fail-loud declared-but-absent column (#761 → #1049, post2), LLM-agent docs (`llms.txt`, post3/post5), MCP `find_cells` raw listing (#1088, post6) |
| **v2.1.5.post7** | 2026-10-03 | **Stage 5 flagship shipped as a patch:** Epic L (#779, #780, #164 `c.update()`, #781 `live.poll()`, #782 `Batch.refresh()`), Epic M read path (#784, #1106), M4 file pointers (#1107 → #1119, #1124 → #1126), `src/` layout (#1109) |
| **v2.1.5.post8–post11** | 2026-10-16 → 11-13 | **#1131** nominal-capacity unit row and **#1149** ndax milli-units (Δ candidates), Neware aux channels (#1201), `save_bundle` `.cfz` (#1132), Bio-Logic start time (#1164) |
| **v2.1.6** | 2026-11-29 | `checkup_readings` (#1221), uv-first install docs (#1212) |
| **v2.1.7** | 2026-12-04 | On `cellpycore==0.2.7`. #1226 large raw files (`append_raw`, streaming `build_cellpy_file`, PEC `chunk_rows`), **S3 `cycle_opening`** (#359), SOC / Ah-balance columns, rate-based checkup readings, URI map (#1222), zero-mass NaN (#1223) |
| **v2.2.0** | 2026-12-05 | **S1** step-jump IR (#313), **I1** Bio-Logic `.mpr` v3 (#270), **R1** SSH-config aliases (#687), `get(chunk_rows=)` for PEC (#1251), SoC across tests (#1268) |
| **v2.2.1** | 2026-12-06 | **S4** reference-performance tests (#888: recipe, `find_rpt_blocks`, `plot_rpt`), SoC re-anchoring (#1276), `cellpy_units` restored on reopen (#1256), `get(cell_name=)` (#1255), first-rest plot (#352 first slice), benchmark off PRs (#1178) |
| **v2.2.2** | 2026-12-10 | `cellpy.peek()` and `cellpy.read_frames()` — cheap partial reads of v9 files (#1294) |
| **v2.2.3** | 2026-12-15 | On `cellpycore==0.2.8`. Epic #1298: cross-test `equivalent_full_cycles` (#1296), opt-in energy columns (#1291), pulse DCIR (#1292), counter resets (#1297), IR in ohms for every loader (#1289), per-step counter helper (#1290, #1293), `cellpy serve` fix (#660) |
| *Unreleased on master* | 2026-12-16 → 12-18 | On **`cellpycore==0.2.9`**. Large-PEC ingest: chunked by default, parquet spool, opt-in stream engine (#1314 → #1315–#1318, #1319, #1321 partly). Code review follow-ups #1324–#1326 (Active focus) |

---

## 2.3 tidy milestone (finished)

> Finished: #1334 is closed and 2.3.0 is released. The text below is the 2026-12-18 record.

Status as of 2026-12-18. ✅ done · 🟡 partly done · ⬜ open.

**December code review follow-ups, merged 2026-12-18 (unreleased):**

| PR | What |
|---|---|
| [#1324](https://github.com/jepegit/cellpy/pull/1324) | Bug fixes (arbin_res, sql_dbreader, ocv_rlx), one `CellpyError` base, module loggers, `ruff check` in CI, `DEPRECATIONS.md` register, plot functions importable from `cellpy.plotting` |
| [#1325](https://github.com/jepegit/cellpy/pull/1325) | Deprecated names removed in **2.4**; `cellpy.utils.batch` shim deprecated; logging opt-in |
| [#1326](https://github.com/jepegit/cellpy/pull/1326) | `cellpy run` on journals / folders fixed via `cellpy.batch.load`; batch example notebook and cookie template rewritten for `cellpy.batch` |

**Next: `v.2.3` tidy** ([#1334](https://github.com/jepegit/cellpy/issues/1334)). No behaviour change beyond new
deprecation warnings, no `.cellpy` format change; names deprecated in 2.3 are removed in **2.5**.

| Round | Items | Status |
|---|---|---|
| 1 | Refresh `CURRENT.md` (this file) · [#1327](https://github.com/jepegit/cellpy/issues/1327) removal release for `utils.collectors` / `utils.ica` · [#1328](https://github.com/jepegit/cellpy/issues/1328) deprecate `concat_summaries` · [#1329](https://github.com/jepegit/cellpy/issues/1329) loaders read `cellpy.config` · [#1330](https://github.com/jepegit/cellpy/issues/1330) mypy + `py.typed` · [#770](https://github.com/jepegit/cellpy/issues/770) migration tests | ⬜ |
| 2 | [#1331](https://github.com/jepegit/cellpy/issues/1331) plot code → `cellpy.plotting`, then [#1332](https://github.com/jepegit/cellpy/issues/1332) split `sequence_plotter` | ⬜ |
| 3 | [#1333](https://github.com/jepegit/cellpy/issues/1333) diagnostic `print` → loggers, one module per PR | ⬜ |

**Stage 5 leftovers** (as of 2026-12-18; since then #827 is closed and the other open items are on `v.2.5`, #1420):

| Epic | Status | Open |
|---|---|---|
| **L** Live / incremental | ✅ | — (`pec_csv` has no `load_since`) |
| **M** External metadata (read path) | ✅ | M3 push not filed |
| **S** Step/summary science | 🟡 3 / 4 (S1, S3, S4) | S2 #312 |
| **I** Instruments / IO | 🟡 2 / 5 (I1, I4) | I2 #338, I3 #306, I5 #827 |
| **R** Remote / discovery | 🟡 R1 ✅ | R2 #691 fuzzy half |
| *(opportunistic)* | 🟡 first slice in v2.2.1 | #352 |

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

## Stage 6 (shipped as 2.4)

> Confirmed 2026-12-18 and shipped as 2.4. What was left out is planned in [stage 7](roadmap/stages/stage7-github-issues.md). The text
> below was written before that and is kept as a record.

2.3 is now the tidy milestone (#1334). Per #1334, **Stage 6 starts after it, with the loader
migration (Epic P)**. Its release number is unknown; the plan
[roadmap/stages/stage6-github-issues.md](roadmap/stages/stage6-github-issues.md) still says 2.3
and has not been revised. Scope there: SPEED-30 (F), loader-shell retirement (P, plus proposed P0),
#206 phase 1 (C), Epic M push (M3), housekeeping (H), v1.x-sunset preparation (X). F/P/X/H/M3/C
items are proposed and not filed; §9 decisions 1–8 (J5) are still unconfirmed. #73 GITT/PITT and
#889 Fredrik ICA sit on `v.2.3` but are not in #1334. v1.x sunset gate: **2027-07-26** (decision #438-6).
Note: #1325 already set **2.4** as the removal release for the deprecated names; how that relates to
§9 decision 4 (legacy bridge in 2.4 or 3.0) is unknown.

## Coupling and cohesion (not a second Stage 6)

Review: jepegit/cellpy
[`.issueflows/04-designs-and-guides/coupling-cohesion-review.md`](https://github.com/jepegit/cellpy/blob/master/.issueflows/04-designs-and-guides/coupling-cohesion-review.md)
(PR [#1261](https://github.com/jepegit/cellpy/pull/1261)). Read it before filing.

Eight proposals are fileable and are **not** Stage 6. The task list schedules them as later
(not 2.2.0, not 2.3). The review marks the same eight "When: now" (no cellpycore change, no
conflict with an unconfirmed stage). This index follows the task list: later, and only after
the review has been read.

| Review | Proposal |
|---|---|
| 1 | Stop `plotting` importing `plotutils`; keep the public wrappers |
| 2 | Split `data_structures.py` along its existing types, with re-exports |
| 3 | Read loader settings from `cellpy.config` only |
| 4 | Delete manual `_check_*` scripts inside loader modules |
| 5 | Use one database argument-string parser in both readers |
| 6 | Deprecate the unused summary-concat helpers |
| 7 | Split `sequence_plotter` without changing its signature |
| 8 | Split `cli_api.py` into setup, templates, and MCP |

Four more are already Stage 6. Do not file them a second time.

| Review | Stage 6 home |
|---|---|
| 9 | P0, chunked read as a loader protocol |
| 10 | P1–P4, port built-ins to `can_load` / `load` and delete the shell. Port `pec_csv` last |
| 11 | X1, list `native_schema=False`, `OldCellpyCellCore`, and both `from_raw` dialects before splitting `CellpyCell` again |
| 12 | Not a new issue. Leave `internal_settings.py` until F1 |

---

## Where to look next

| Need | Path |
|---|---|
| Grouped open work | cellpy `.issueflows/04-designs-and-guides/task-list.md` |
| Full stage dashboard | [roadmap/cellpy2-architecture-plan.md](roadmap/cellpy2-architecture-plan.md) |
| Gap analysis / ownership | [roadmap/cellpy2-plans-gap-analysis.md](roadmap/cellpy2-plans-gap-analysis.md) |
| Plans still guiding open work | [active/](active/) |
| Executed topic plans | [archive/](archive/) |
| Evidence / scans | [research/](research/) |
| Package layout & conventions | [ecosystem/](ecosystem/) |
| Extensions / wishlist (unscheduled) | [ecosystem/wishlist.md](ecosystem/wishlist.md) |
| Coupling / cohesion review and the eight fileable refactors | cellpy `.issueflows/04-designs-and-guides/coupling-cohesion-review.md` (section above) |
| Old basename → new path | [PATHS.md](PATHS.md) |
