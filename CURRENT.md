# Current work

**Start here** for what the ecosystem is actively planning or executing.
**Status sync:** 2026-12-05 (task list; S1 / I1 / R1 closed). Previous: 2026-12-04 session decisions; full sync 2026-12-03.

| | |
|---|---|
| **Stage** | **5 — cellpy 2.2** — 🟡 **partly done, never tagged** ([stage5 §13](roadmap/stages/stage5-github-issues.md#13-revision-2026-12-03--stage-5-shipped-as-patches-22-never-tagged)). L and the M read path are done. S1, S3, I1, I4 and R1 are done. Still open, and decided for 2.3 (J3): S2, S4, I2, I3, I5, the R2 fuzzy half, #352 |
| **Tracking** | [jepegit/cellpy#783](https://github.com/jepegit/cellpy/issues/783) (last updated 2026-10-01) · milestone `v.2.2` (**8 open / 12 closed**, checked 2026-12-05). The eight open rows are tracking #783 plus the seven J3 carry-overs, which still sit on `v.2.2` until they are moved · label `cellpy2-stage5` |
| **Latest cellpy** | **[v2.1.6](https://github.com/jepegit/cellpy/releases/tag/v2.1.6)** (2026-11-29) still on **`cellpycore==0.2.6`**. **Master** (2026-12-05, `69f4b83d`) pins **`cellpycore==0.2.7`** ([#1242](https://github.com/jepegit/cellpy/pull/1242)). Unreleased on that master: #1226 large-raw stack, #1222 / #1223 / #1225, **S3 `cycle_opening`** ([#1244](https://github.com/jepegit/cellpy/pull/1244), merged), #1245 balanced checkup cycles, #1246 SOC / Ah-balance columns, and closed Stage 5 items **#270** ([#1258](https://github.com/jepegit/cellpy/pull/1258)), **#313** ([#1260](https://github.com/jepegit/cellpy/pull/1260)), **#687** ([#1259](https://github.com/jepegit/cellpy/pull/1259)). `checkup_readings` (#1221) shipped in v2.1.6. Conda env files also pin 0.2.7 ([#1243](https://github.com/jepegit/cellpy/pull/1243), merged) |
| **Grouped list** | jepegit/cellpy [`.issueflows/04-designs-and-guides/task-list.md`](https://github.com/jepegit/cellpy/blob/master/.issueflows/04-designs-and-guides/task-list.md) (2026-12-04; GitHub re-checked 2026-12-05) |
| **cellpycore** | **[v0.2.7](https://github.com/cellpy/cellpy-core/releases/tag/v0.2.7)** on PyPI (2026-12-03): **core#152** (`CellMeta.uuid`) and **core#153** (discharge-first `renumber_cycles`). **conda-forge still has 0.2.6** (checked 2026-12-04). The feedstock autotick bot is what publishes the bump; until it does, scheduled conda CI cannot solve the 0.2.7 pin |
| **Next stage** | **6 — cellpy 2.3** — 🟠 **draft, not confirmed** ([stage6](roadmap/stages/stage6-github-issues.md)); decisions in its §9 |
| **Coordinator** | [roadmap/cellpy2-architecture-plan.md](roadmap/cellpy2-architecture-plan.md) (Stage table) |
| **Issue set** | [roadmap/stages/stage5-github-issues.md](roadmap/stages/stage5-github-issues.md) |
| **Ecosystem primer** | [ecosystem/overview.md](ecosystem/overview.md) |

Shipped behind us: Stages 0–4 → stable **v2.0.0** / **v2.1.0**. Stage 5 features did land,
but they shipped inside the `v2.1.x` patch line (Epic L and the Epic M read path in
**v2.1.5.post7**, 2026-10-03), not as a 2.2 release. That breaks stage5 decision #6
("bugs go out as `v2.1.x` patches; features join 2.2"). The divergence is recorded in
[stage5 §13.2](roadmap/stages/stage5-github-issues.md#132-divergence-features-shipped-as-patches);
the forward answer is in the decisions below (next release is 2.2.0, not another 2.1.x patch).

---

## Open decisions (maintainer)

Recorded 2026-12-04 from this Project's session. "Undecided" means Jan did not answer.
Do not invent an answer for those rows.

| # | Decision | Answer |
|---|---|---|
| J1 | Release cellpycore 0.2.7 and re-pin cellpy | ✅ **Done 2026-12-03/04.** Core v0.2.7 is on PyPI. Cellpy master pins it (#1242). Conda env files pin it too (#1243). conda-forge still lags at 0.2.6 (see the table above). Unblocked S3 (#359, merged as #1244) and `CellMeta.uuid` in the BatBase adapter |
| J2 | Version of the next cellpy release | **Decided. 2.2.0. Not another 2.1.x patch. Not tagged yet.** The Stage 5 items still open on the morning of 2026-12-04 (#313, #270, #687) are closed and ship in that tag. Publishing the GitHub release is still manual. Still open and in 2.2.0: #1256, #1255, #1178 |
| J3 | Stage 5 carry-over (stage6 H4) | **Decided.** #312, #888, #338, #306, #827, #691 and #352 go to 2.3, together with CEL-21 (the #1226 90-file PEC acceptance run; connectors already call the streaming builders). Not closed as won't-do. The list is not ticked on #783. Those seven issues are still on milestone `v.2.2` (checked 2026-12-05). Moving them and ticking #783 are manual |
| J4 | Δ verdicts for #1149 (ndax milli-units) and #1131 (nominal-capacity unit row) | **Undecided.** Both issues are closed. Δ9 / Δ10 in [architecture plan §7](roadmap/cellpy2-architecture-plan.md#7-known-behavior-deltas-103--10420--the-delta-register) stay "verdict pending". Decision #11 still wants a Δ-row |
| J5 | Confirm Stage 6 (§9 decisions 1–8), including **P0** and the X1/F3 amendments | **Undecided.** The 2026-12-03 "yes" started bookkeeping (sync these docs, release core 0.2.7). It did not confirm Stage 6. After the 2.2.0 tag: confirm Stage 6, then start SPEED-30 **F1** in cellpy-core and the **X1** legacy inventory in cellpy. Stage 6 §9 decision 4 (delete the legacy bridge in 2.4, or call that deletion 3.0) is part of that set and is also undecided |
| J6 | `max_raw_files_to_merge` default for in-memory multi-file `get` (#1226) | **Undecided. Stays 20** until changed. Raising the default widens the in-memory path that runs out of memory. The error already points at `build_cellpy_file` |

## cellpy 2.2.0 scope (2026-12-05)

J2 and J3 are decided. The grouped list is the cellpy task list linked above. GitHub was re-checked 2026-12-05: the three items that were still "before the tag" on 2026-12-04 morning are closed.

**Closed; ships when 2.2.0 is tagged** (do not cut another 2.1.x patch, J2):

| Item | State |
|---|---|
| **S1** [#313](https://github.com/jepegit/cellpy/issues/313) IR at the start and end of a charge or discharge | Closed 2026-12-04 ([#1260](https://github.com/jepegit/cellpy/pull/1260)). Unreleased |
| **I1** [#270](https://github.com/jepegit/cellpy/issues/270) BioLogic `.mpr` data-module version 3 | Closed 2026-12-04 ([#1258](https://github.com/jepegit/cellpy/pull/1258)). Unreleased |
| **R1** [#687](https://github.com/jepegit/cellpy/issues/687) `scp://` SSH-config host aliases | Closed 2026-12-04 ([#1259](https://github.com/jepegit/cellpy/pull/1259)). Unreleased |
| [#1226](https://github.com/jepegit/cellpy/issues/1226) large-raw append, streaming, PEC chunked read | Closed 2026-12-02. Cellpy slice done. Tail is CEL-21, in 2.3 |
| **S3** [#359](https://github.com/jepegit/cellpy/issues/359) cycle opening | Closed. [#1244](https://github.com/jepegit/cellpy/pull/1244), unreleased |
| [#1222](https://github.com/jepegit/cellpy/issues/1222) URI map · [#1223](https://github.com/jepegit/cellpy/issues/1223) zero mass | Closed. #1232 and #1237, unreleased |

Also unreleased on that master, and in the same tag: #1225, #1245, #1246. `checkup_readings` (#1221) is already in **v2.1.6**.

**Still open, in 2.2.0:**

| Item | What is left |
|---|---|
| [#1256](https://github.com/jepegit/cellpy/issues/1256) | Restore `cellpy_units` when a v9 `.cellpy` is opened again. [#1254](https://github.com/jepegit/cellpy/issues/1254) is the one-line probe duplicate; close it (manual) |
| [#1255](https://github.com/jepegit/cellpy/issues/1255) | Accept `cell_name` on `cellpy.get` and store it on the cell |
| [#1178](https://github.com/jepegit/cellpy/issues/1178) | Move the flaky benchmark onto the scheduled suite |

**Move to 2.3** (J3, stage6 H4). Do not close them as won't-do. They are still on milestone `v.2.2` until moved.

| Item | Why it waits |
|---|---|
| **S2** [#312](https://github.com/jepegit/cellpy/issues/312) split a CCCV step into CC and CV substeps | Still core-first. Needs a CC-to-CV index and substep columns. Not started |
| **S4** [#888](https://github.com/jepegit/cellpy/issues/888) reference-performance-test filters | `filter_summary` only handles rate. `temperature_cell_*` is declared and never filled |
| **I2** [#338](https://github.com/jepegit/cellpy/issues/338) CSV format inspection | What is left is opt-in content sniffing. A wrong guess would change which loader runs |
| **I3** [#306](https://github.com/jepegit/cellpy/issues/306) exporter from an Arbin database | Needs Windows, MSSQL and pyodbc to check for real. CI has no Arbin database |
| **I5** [#827](https://github.com/jepegit/cellpy/issues/827) multi-cell PEC CSV | Edits `pec_csv.py`, which also owns `ChunkedRead`. Only after P0, if Stage 6 confirms P0 (J5) |
| **R2** [#691](https://github.com/jepegit/cellpy/issues/691) fuzzy half | The exact project-folder join shipped in #900 (v2.1.3). Fuzzy folder-name hints remain |
| [#352](https://github.com/jepegit/cellpy/issues/352) initial-OCV batch plot | OCV before cycle 1. Not started |
| CEL-21 | #1226 tail: 90-file PEC acceptance run against `cellpy/cellpy-pec-fixtures`. Connectors already call the streaming builders |

**Order:**

1. The three open rows above are the remaining 2.2.0 code. Jan publishes **2.2.0** from `master` (`gh release create v2.2.0 --target master`). Cloud-agent tokens cannot. `.github/workflows/release.yml` trusted-publishes to PyPI when that release is published. Then tick the finished boxes on [#783](https://github.com/jepegit/cellpy/issues/783) and move the J3 issues to milestone `v.2.3`. Close #1254.
2. Confirm Stage 6 (J5): §9 decisions 1–8, including P0 and the X1/F3 amendments. Decision 4 (delete the legacy bridge in 2.4, or call that deletion 3.0) stays inside that set.
3. Then SPEED-30 **F1** (header object: value + unit + dtype, behind `Schema`) in cellpy-core, and the **X1** legacy inventory in cellpy (`native_schema=False`, `OldCellpyCellCore`, both `from_raw` dialects). Those two can run in parallel. F1–F5, P0–P5, X1–X2, H2, H3 and M3 are proposed and not filed. F1, and leaving `internal_settings.py` until F1, wait on cellpycore. The others wait on Stage 6.

**Known debt that 2.2.0 does not fix:** chunked loading exists only for PEC and sits outside any loader protocol. `readers/streaming.py` checks `instrument != "pec_csv"` and imports `pec_csv.ChunkedRead` directly. The proposed home is Stage 6 P0 (coupling-review item 9). Undecided (J5). Do not file that a second time.

## Working conventions (this Project, 2026-12-04)

- **One pull request per item.** Do not bundle unrelated issues.
- **Jan merges, Jan releases, Jan ticks boxes on #783.** Cloud-agent tokens are read-only for those three. A published GitHub release is what starts PyPI trusted publishing, in cellpy and in cellpy-core.
- **Models.** Until 2026-12-04, workers defaulted to Grok 4.7, and demanding work (multi-step code, releases, tricky debugging) used Opus 5.5. Other-model tokens are used up. **Only Auto is available.** Do not set a model override.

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
| *Unreleased on master* | 2026-12-01 → 12-05 | On **`cellpycore==0.2.7`** (#1242; conda env files #1243). **#1226 large raw files** (`append_raw` #1233, streaming #1234–#1235, PEC Phase A #1238, PEC Phase B `chunk_rows` #1240–#1241), URI map **#1222** (#1232), zero-mass NaN **#1223** (#1237), pandas 3 `fillna` (#1225), **S3 `cycle_opening`** (#1244), balanced checkup cycles (#1245), SOC / Ah-balance columns (#1246), **S1 #313** (#1260), **I1 #270** (#1258), **R1 #687** (#1259) |

---

## Active focus — Stage 5 status per item

Status as of 2026-12-05, checked against GitHub and the release tags.
✅ done · 🟡 partly done · ⬜ open.

| Epic | Items | Status | Notes |
|---|---|---|---|
| **L** Live / incremental | #778 · #779 · #780 · #164 · #781 · #782 | ✅ all six (v2.1.5 / v2.1.5.post7) | [active/cellpy2-live-incremental-design.md](active/cellpy2-live-incremental-design.md) executed. `pec_csv` has no `load_since`, so `c.update()` on a PEC cell always does a full reload |
| **M** External metadata (read path) | #784 (M1) · connectors#8 (M0) · connectors#9 (M2) | ✅ (v2.1.5.post7) | M4 (#1107) and #1124 pulled forward from Stage 6 and shipped. connectors#11 (`files[]` → `FileRef`) closed 2026-11-29. M3 push is Stage 6 and is not filed |
| **S** Step/summary science | #313 (S1) · #312 (S2) · #359 (S3) · #888 (S4) | 🟡 2 / 4 — S1 ✅ (#1260), S3 ✅ ([#1244](https://github.com/jepegit/cellpy/pull/1244)) | S2 and S4 go to 2.3 (J3). S3 is opt-in `cycle_opening`, default off (Δ11) |
| **I** Instruments / IO | #270 (I1) · #338 (I2) · #306 (I3) · #761 (I4) · #827 (I5) | 🟡 2 / 5 — I1 ✅ (#1258), I4 ✅ | I2, I3 and I5 go to 2.3. #827 waits on P0 if J5 confirms it |
| **R** Remote / discovery | #687 (R1) · #691 (R2) | 🟡 R1 ✅ (#1259); R2 exact join done (#900) | Fuzzy half of #691 goes to 2.3 |
| *(opportunistic)* | #352 initial-OCV batch plot | ⬜ | Decided for 2.3. Still on milestone `v.2.2` |
| *(out of band)* | **#1226** large raw files | ✅ cellpy slice closed | Recorded in [stage5 §13.3](roadmap/stages/stage5-github-issues.md#133-1226-large-raw-files-out-of-band-epic-i-work). Connectors already call the streaming builders. Remaining tail is CEL-21 (90-file run, 2.3) and J6. Issue-flow file stays in `02-partly-solved-issues/` (`- [ ] Done`) |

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
`v.2.3` milestone holds #73 GITT/PITT, #889 Fredrik ICA and #770 (**3 open**, checked
2026-12-05); label `cellpy2-stage6` exists (on #1107 and #1124). No tracking issue yet.
F1–F5, P0–P5, X1–X2, H2, H3, M3 and C are proposed and not filed. They wait on J5.
F1 also waits on cellpycore. v1.x sunset gate: **2027-07-26** (decision #438-6).
§9 decision 4 (delete the legacy bridge in 2.4, or call that deletion 3.0) is undecided.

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
