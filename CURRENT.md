# Current work

**Start here** for what the ecosystem is actively planning or executing.
**Status sync:** 2026-12-04 (session decisions recorded; S3 merged; full sync 2026-12-03; previous: 2026-09-08).

| | |
|---|---|
| **Stage** | **5 — cellpy 2.2** — 🟡 **partly done, never tagged** ([stage5 §13](roadmap/stages/stage5-github-issues.md#13-revision-2026-12-03--stage-5-shipped-as-patches-22-never-tagged)). Epics L, M (read path) and I4 are done; S, R and most of I are open |
| **Tracking** | [jepegit/cellpy#783](https://github.com/jepegit/cellpy/issues/783) (last updated 2026-10-01) · milestone `v.2.2` (**11 open / 9 closed**) · label `cellpy2-stage5` |
| **Latest cellpy** | **[v2.1.6](https://github.com/jepegit/cellpy/releases/tag/v2.1.6)** (2026-11-29) still on **`cellpycore==0.2.6`**. **Master** (2026-12-04, `6876a09a`) pins **`cellpycore==0.2.7`** ([#1242](https://github.com/jepegit/cellpy/pull/1242)). Unreleased on that master: #1226 large-raw stack, #1222 / #1223 / #1225, **S3 `cycle_opening`** ([#1244](https://github.com/jepegit/cellpy/pull/1244), merged), #1245 balanced checkup cycles, #1246 SOC / Ah-balance columns. Conda env files also pin 0.2.7 ([#1243](https://github.com/jepegit/cellpy/pull/1243), merged) |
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
| J2 | Version of the next cellpy release | **2.2.0. Not another 2.1.x patch. Not tagged yet.** On 2026-12-04 Jan declined "tag 2.2.0 now and move every remaining Stage 5 item to 2.3". He said finish some of those items first, then tag. Stage 5 decision #6 already says features join 2.2, and master is carrying unreleased public API. The maintainer creates the GitHub release; a cloud-agent token cannot |
| J3 | Stage 5 carry-over (stage6 H4) | **Partly decided.** Some open Stage 5 items land before the 2.2.0 tag. The rest move explicitly to `v.2.3` (not closed as won't-do, no silent roll). **Which items is a recommendation, not a tick from Jan** — he said "finish some of them" and did not name the list. The list is the next section |
| J4 | Δ verdicts for #1149 (ndax milli-units) and #1131 (nominal-capacity unit row) | **Undecided.** Δ9 / Δ10 in [architecture plan §7](roadmap/cellpy2-architecture-plan.md#7-known-behavior-deltas-103--10420--the-delta-register) stay "verdict pending". Decision #11 still wants a Δ-row. No answer this session |
| J5 | Confirm Stage 6 (§9 decisions 1–6), proposed **P0** (chunked read as an optional loader protocol), and the X1 amendment | **Undecided.** The 2026-12-03 "yes" started bookkeeping (sync these docs, release core 0.2.7). It did not confirm Stage 6. After the 2.2.0 tag: confirm Stage 6, then start SPEED-30 **F1** in cellpy-core and the **X1** legacy inventory in cellpy |
| J6 | `max_raw_files_to_merge` default for in-memory multi-file `get` (#1226, CEL-5) | **Undecided. Stays 20.** Asked more than once. No answer. The error already points at `build_cellpy_file` |

## cellpy 2.2.0 scope (2026-12-04)

Jan's instruction: **finish some remaining Stage 5 items before tagging 2.2.0; the rest go to 2.3.**

The split below is the triage recommendation that implements that instruction. It comes from the open issues plus a 2026-12-04 code pass on master (a triage run that stopped mid-way through R1; its notes on S1, S4 and the instrument items are what this uses). **Jan has not confirmed this exact list.**

**Before the tag** — small, low risk, no new core release, independent of each other. One pull request per issue.

| Item | Why it is in 2.2.0 |
|---|---|
| **S1** [#313](https://github.com/jepegit/cellpy/issues/313) IR at the start and end of a (dis)charge | The step table already stores potential and current at the first and last point of each step. Ohm's law across the neighbouring rest is a small cellpy-side addition. The older "core-first" path (a `StepJumpIRExtractor` plus cellpycore 0.2.8) is not required for this tag |
| **I1** [#270](https://github.com/jepegit/cellpy/issues/270) BioLogic `.mpr` data-module version 3 | `biologics_mpr.py` accepts data-module versions 0 and 2 and raises otherwise. Galvani already treats version 3 like version 2. Bounded parser change. A new fixture needs its licence attribution (the galvani samples are CC-BY) |
| **R1** [#687](https://github.com/jepegit/cellpy/issues/687) `scp://` SSH-config Host aliases | Regression after the UPath switch: `scp://<Host from ssh config>/…` fails with `getaddrinfo failed` unless the URL carries a resolvable hostname and `CELLPY_KEY_FILENAME`. Small, and it is a bug |

**Move to 2.3** when 2.2.0 is tagged (stage6 H4). Do not close them as won't-do.

| Item | Why it waits |
|---|---|
| **S2** [#312](https://github.com/jepegit/cellpy/issues/312) split a CCCV step into CC and CV substeps | Still core-first. Needs a CC-to-CV index and substep columns. Not started. Medium |
| **S4** [#888](https://github.com/jepegit/cellpy/issues/888) reference-performance-test filters | Large. `filter_summary` only handles rate. `temperature_cell_*` is declared and never filled. Needs a private reference |
| **I2** [#338](https://github.com/jepegit/cellpy/issues/338) CSV format inspection | `list_instruments` already covers listing. What is left is content sniffing / a suggest helper. A wrong guess would change which loader runs, so it has to stay opt-in, and the shape is still vague |
| **I3** [#306](https://github.com/jepegit/cellpy/issues/306) exporter from an Arbin database | Needs Windows, MSSQL and pyodbc to check for real. CI has no Arbin database |
| **I5** [#827](https://github.com/jepegit/cellpy/issues/827) multi-cell PEC CSV | The "return a tuple of cells" API edits `pec_csv.py`, which now also owns `ChunkedRead`. Do the API after Stage 6 P0, if P0 is confirmed (J5). A small recipe that splits on repeated `Test` headers is low risk and is **not** a gate for the 2.2.0 tag |
| **R2** [#691](https://github.com/jepegit/cellpy/issues/691) second half | The exact project-folder join shipped in #900 (v2.1.3). Fuzzy folder-name hints remain. That is a feature, not a regression, and 2.2.0 does not need it to mean "the flagship is out" |
| [#352](https://github.com/jepegit/cellpy/issues/352) initial-OCV batch plot | Nice-to-have collector plot of OCV before cycle 1. Not started |

Already merged on master, so they ship **in** 2.2.0 whenever it is tagged (do not cut another 2.1.x patch for them, J2): the #1226 large-raw API, the #1222 URI map, #1223, S3 `cycle_opening` (#1244), #1245, #1246.

**Order after those three pull requests:**

1. Tag **2.2.0** from `master`. Jan creates the GitHub release (`gh release create v2.2.0 --target master`). Cloud-agent tokens cannot. `.github/workflows/release.yml` trusted-publishes to PyPI when that release is published. Then tick the finished boxes on [#783](https://github.com/jepegit/cellpy/issues/783) (same read-only token; S3 is still unticked).
2. Confirm Stage 6 (J5), including whether **P0** is in.
3. Then SPEED-30 **F1** (header object: value + unit + dtype, behind `Schema`) in cellpy-core, and the **X1** legacy inventory in cellpy (`native_schema=False`, `OldCellpyCellCore`, `to_legacy`, and the multi-file `from_raw` dialect). Those two can run in parallel. F1 is the core-first long pole.

**Known debt that 2.2.0 does not fix:** chunked loading exists only for PEC and sits outside any loader protocol. `readers/streaming.py` checks `instrument != "pec_csv"` and imports `pec_csv.ChunkedRead` directly. The proposed home is Stage 6 P0, which is undecided (J5).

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
| *Unreleased on master* | 2026-12-01 → 12-04 | On **`cellpycore==0.2.7`** (#1242; conda env files #1243). **#1226 large raw files** (`append_raw` #1233, streaming #1234–#1235, PEC Phase A #1238, PEC Phase B `chunk_rows` #1240–#1241), URI map **#1222** (#1232), zero-mass NaN **#1223** (#1237), pandas 3 `fillna` (#1225), **S3 `cycle_opening`** (#1244), balanced checkup cycles (#1245), SOC / Ah-balance columns (#1246) |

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
