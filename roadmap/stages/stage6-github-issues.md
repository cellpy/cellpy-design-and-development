# Stage 6 — cellpy 2.4 scope plan (issue set; drafted for 2.3)

**Date:** 2026-09-26 · **Amended:** 2026-12-03 (proposals only: P0, X1/F3 notes, §9
decisions 7–8; status notes in §3/§6) · **Status:** 🟠 **draft — proposed for maintainer
confirmation, still not confirmed** (no tracking issue yet; label `cellpy2-stage6` exists, on
#1107 and #1124; `v.2.3` holds #73, #770, #889). Decisions to confirm in §9; once confirmed, cut the
issue set (label `cellpy2-stage6`, milestone `v.2.3`, tracking issue) and add the Stage 6
row to the [architecture dashboard](../cellpy2-architecture-plan.md).

Coordinating doc: [cellpy2-architecture-plan.md](../cellpy2-architecture-plan.md) (§3 "complete
cellpy 2", §5 loader contract, §6 timeline). Day-to-day: [`../../CURRENT.md`](../../CURRENT.md).
Grouped list: jepegit/cellpy `.issueflows/04-designs-and-guides/task-list.md`.
Predecessor: [stage5-github-issues.md](stage5-github-issues.md) (2.2, tracking #783).

**Filing (2026-12-05).** Nothing in F, P (including P0), C, M3, H2, H3 or X is a GitHub
issue yet. H1 is #770, A1 is #73, A2 is #889 (all three already on `v.2.3`). The proposed
rows wait on J5 (Stage 6 §9 decisions 1–8, still undecided). F1, and the note to leave
`internal_settings.py` until F1, also wait on cellpycore. After the 2.2.0 tag, then F1 and
X1. Do not file coupling-review items 9–12 a second time: 9 is P0, 10 is P1–P4, 11 is X1,
12 is that `internal_settings.py` note. Items 1–8 are fileable, are not this stage, and the
task list schedules them as later. The review is
`.issueflows/04-designs-and-guides/coupling-cohesion-review.md` in jepegit/cellpy
(PR #1261). Read it before filing 1–8. See CURRENT.md.

## Re-plan for 2.4 (confirmed by the maintainer 2026-12-18)

**Why.** This plan was written for 2.3. On 2026-12-18 2.3 shipped as the tidy release
(jepegit/cellpy#1334, tag `v2.3.0`), so Stage 6 moves to **2.4**. Three facts written
after this plan change its shape:

1. **2.4 uses pre-releases** (`release-lines-and-backports.md`, accepted 2026-12-18):
   beta plus at least one rc, master frozen from b1. A stage that runs for months must
   reach b1 with a scope that is finished, not half done.
2. **Deprecation policy.** Names deprecated in 2.N are removed in 2.N+2 (2.3 tidy rule;
   `DEPRECATIONS.md`). `BaseLoader`, `AutoLoader` and `TxtLoader` are public: custom
   loaders subclass them (`docs/examples/07_custom_loaders.md`,
   `local_instrument.py`). Deleting them in 2.4 without a deprecation breaks that rule.
3. **2.4 already removes** the names registered for removal in 2.4 (the
   `cellpy.utils.batch` shim, `loadcell`, `get_summary`, `set_*`, …; jepegit/cellpy#1325).

**What already exists (checked on master `6fc3d91`).** 18 loaders still subclass the
shell (`grep "class .*(BaseLoader|AutoLoader|TxtLoader)"`). Only
`maccor_txt_native.MaccorTxtLoader` is a plain Protocol loader, and it is used only in
tests. Every loader already has `parse()` + `declarations()`; single-file `from_raw`
already reads raw through `harmonize(parse())` (#560 Phase C); multi-file `from_raw` and
`append_raw` still use `loader()` + `to_native`. The oracles P needs are in place:
`tests/test_loader_goldens.py` (golden parquet per loader), `test_loader_port_parity.py`
(two-stage vs legacy values), `test_loader_two_stage.py`, and
`tests/test_tier3_check_loader.py`, whose test-side adapters already wrap `biologics_mpr`
and `batmo_bdf` as `InstrumentLoader` (they work around the `AtomicLoad.name` collision
with the contract's class-level `name`). `native_schema=False`: 39 hits in `src/` and
`tests/` (two src files: `cellreader.py`, `cell_schema.py`).

**Proposed 2.4 scope (cellpy only, no cellpycore release needed):**

| # | Change from the 2.3 draft |
|---|---|
| **P0** | In (decision 7 = yes). Chunked read becomes an optional protocol. Sequenced with #827, because both edit `pec_csv.py`. |
| **P1** | In. First commit: lift the `_two_stage_load` adapter from `test_tier3_check_loader.py` into `instruments/` as a production wrapper, so every legacy `DataLoader` gets an `InstrumentLoader` face. Then route `from_raw` (single and multi-file) and `set_instrument` through one boundary that calls `load()` and stamps provenance. Built-ins register in the same registry as entry-point loaders. |
| **P2, P3** | In. Ports in the order of the draft, `pec_csv` last. Oracle: the existing goldens and parity tests, unchanged. |
| **P4** | **Split.** **P4a (2.4):** deprecate `AtomicLoad`, `BaseLoader`, `AutoLoader`, `TxtLoader` and `processors/` (warn when subclassed or instantiated, register in `DEPRECATIONS.md`, removal 2.6). **P4b (2.6):** delete them. |
| **P5** | In, and it replaces the `BaseLoader` text in `07_custom_loaders.md`, so P4a has a documented replacement. |
| **X1** | In. After P1, multi-file `from_raw` and `append_raw` go through `harmonize` per file, so the two raw dialects become one. Inventory of `native_schema=False` / `OldCellpyCellCore` / `to_legacy` sites. This is what unblocks the `CellpyCell` split (coupling review 11). |
| **H** | In: remove everything due in 2.4 in `DEPRECATIONS.md`; H3 repo debris. H1 (#770) and the 2.2/2.3 removals are done. |
| **F, C, M3, X2** | **Move to 2.5.** F (SPEED-30) is core-first and can start in cellpy-core at any time; F3 (file v10), C2 and X2 follow it. Doing F in 2.4 as well would put a file-format change and the loader port in one frozen beta. |
| **A1, A2** (#73, #889) | Independent. Move from `v.2.3` to `v.2.4` as optional; they do not block b1. |
| **X3** | After the gate (2027-07-26). Release number decided then (decision 4 stays open). |
| `CellpyCell` split | 2.5, after X1 (coupling review 11, code review S13). |

**Release shape.** 2.4 b1 when P0–P3, P4a, P5, X1 and H are merged. Master is frozen
from b1 (accepted rule), so each item lands as its own PR before that.

**Decisions 1–8 under this re-plan:** 1 → Stage 6 = **2.4**, headline = loader migration
(not SPEED-30). 2 → yes. 3 → done (M read path shipped in 2.2). 4 → open until the gate.
5 → C to 2.5. 6 → unchanged. 7 → yes. 8 → yes (X1 part now; F3 part with F in 2.5).

**Created issue map (2026-12-18, jepegit/cellpy, milestone `v.2.4`, label `cellpy2-stage6`):**
tracking #1373 · P0 #1365 · P1 #1366 · P2 #1367 · P3 #1368 · P4a #1369 · P5 #1370 ·
X1 #1371 · H #1372. #73 and #889 moved to `v.2.4` (optional). F, C, M3 and X2 are filed
when 2.5 is planned. This confirms J5 under the re-plan; the 2.3-era sections below are kept
for history.

## 0. Why a Stage 6

Stage 5 was cut lean on purpose: additive features on the **current** schema, with the
contract-touching work pushed out. Three kinds of debt are therefore waiting, and none of
them has a stage:

1. **The deferred structural headline** — SPEED-30 versioned headers (`v.2.3` milestone,
   stage5 §6), plus the two analysis routines parked with it (#73, #889).
2. **Designs captured but unscheduled** — data curation & provenance (#206), written to be
   sequenced *after Epic L*, which shipped 2026-09-26 (#1016, #1100–#1104); and the push half
   of external metadata sources (#784) — its read path is pulled forward into 2.2 (§6).
3. **cellpy 1 left-overs with no owner.** 2.1 removed the *API* shims (stage4 track E). The
   *engine/IO* left-overs were never assigned: `OldCellpyCellCore` and the
   `native_schema=False` bridge, `cellpycore.legacy.mapping` / `to_legacy`, HDF5 v4–v8
   `legacy_read`, and — the biggest — the `BaseLoader` class hierarchy that every shipped
   instrument loader still subclasses, although the 2.0 contract is the structural
   `InstrumentLoader` Protocol and only the `maccor_txt_native` pilot conforms to it.
   Architecture plan §3 says "deleted when v1.x support ends"; that gate is **decision
   #438-6**: 12 months after stable v2.0.0 (2026-07-26) → **2027-07-26**.

Stage 6 is the release that takes (1) and (2) and *prepares* (3) so that the sunset date is
a deletion, not a project.

**Reactive stream stays separate**, as in Stage 5: v2 bug reports ship as `v2.2.x` patches
off `master`; Stage 6 scope does not absorb them. *(2026-12-03: Stage 5 did not hold this —
its features shipped as `v2.1.x` patches and 2.2 was never tagged, see
[stage5 §13.2](stage5-github-issues.md#132-divergence-features-shipped-as-patches). Whether
Stage 6 keeps the rule as written is part of decision 1 in §9.)* Open Stage 5 issues (S/I/R epics) are not
rolled into Stage 6 by default — they finish in 2.2 or are moved *explicitly* (§7).

## 1. Scope (proposed)

| In 2.3 | Prepared in 2.3, deleted at the v1.x sunset (≥ 2027-07-26) | Parked (spot kept) |
|---|---|---|
| **F** SPEED-30 value+unit+dtype **versioned headers** behind the Schema indirection; cellpy-file **v10**; `units_label()` re-pointed — **core-first**, the structural headline | **X** `OldCellpyCellCore` + `native_schema=False` bridge; `cellpycore.legacy.mapping` / `translate.to_legacy`; HDF5 v4–v8 `legacy_read` → `legacy-files` extra / standalone converter | UUID / BattINFO-EMMO ontology mapping (opens with M, decided there) |
| **P** Loader shell retirement: built-in loaders become plain `InstrumentLoader` classes (`can_load` / `load` → `LoaderResult` tuple); `BaseLoader` / `AutoLoader` / `TxtLoader` / `AtomicLoad` and `processors/` deleted — **cellpy-only**. *(Proposed 2026-12-03: **P0** chunked read as an optional loader protocol, §3)* | | narwhals evaluation (polars plan decision 2) |
| **A** Analysis: GITT/PITT #73 · Fredrik ICA #889 — on `cellpycore.curves` / `cellpy.ica` | | per-test `raw_units`; fsspec beyond ssh; volumetric mode |
| **C** Data curation & provenance #206, phase 1 (recipe object, `c.clean.*`, `revert_to_original`, in-memory) — persistence rides on F's v10 | | |
| **M** External metadata sources #784 — **read path stays in 2.2** (maintainer priority 2026-09-26: try BatBase as soon as possible); Stage 6 takes **M3** push/journal integration and **M4** file pointers (#1107, skip `filefinder`) | | |
| **H** Housekeeping: #770 migration-test cleanup · `DEPRECATIONS.md` removals due 2.2/2.3 · `_old_docs/` · `.cellpy_prms_*.conf` handling | | |

**Cross-repo (F9):** **F** is core-first (header object + Schema indirection live in
cellpycore; cellpy re-pins). **A** is core-first only for curve math that belongs in
`cellpycore.curves`; the ICA/GITT front ends are cellpy. **P, C, H, X are cellpy-only**
except the final `cellpycore.legacy` deletion in X. **M** spans cellpy (Protocol, resolver hook)
and `cellpy-connectors` (client + adapter).

---

## 2. Epic F — SPEED-30 versioned headers (structural headline)

Origin: cellpy-core `column-headers-review.md` §F, `SuperDuperCols` prototype; parked from
2.1 ([stage4 §1](stage4-github-issues.md)), deferred from 2.2 with reasoning in
[stage5 §6](stage5-github-issues.md). Gap analysis [F1](../cellpy2-plans-gap-analysis.md):
`df.attrs["units"]` and schema stamping "must converge on one mechanism".

Same weight class as the native-headers flip: a persisted format-contract change with its
own read-compat, migration and oracle surface. It gets the stage's focus.

| # | Issue | Repo | Spec / goal | Depends | yolo |
|---|---|---|---|---|---|
| F1 | Header object: value + unit + dtype, versioned | core | One `Schema`-indirected header type per column (`RawCols`/`StepCols`/`SummaryCols`); `dtype_map()` and `raw_units` derive from it; schema version bumped and readable at runtime. Replaces `df.attrs["units"]`. | — | no |
| F2 | cellpy consumes F1 | cellpy | `units_label()` / `with_cellpy_unit()` / `c.schema.*` re-pointed to the header object; `CellSchema` becomes a view over core's. Re-pin core. | F1 | no |
| F3 | cellpy-file **v10** | cellpy | Write v10 (headers carry unit+dtype+version); read v9 with upgrade-on-load; `CELLPY_FILE_VERSION` bump; golden fixtures regenerated by script (F8). *(Proposed 2026-12-03: also record the raw "projection" — `passthrough_columns` — and whether raw rows are present, so `append_to_cellpy_file` can check the projection and a `load_raw=False` cell is distinguishable from an empty test. A lazy `Data.raw` would be a core change → core-first.)* | F2 | no |
| F4 | Oracle + delta register | cellpy | Comparator through the header mapping; exceptions documented; Δ-row in architecture plan §7. | F3 | no |
| F5 | Docs + migration note | cellpy | Fundamentals "headers & units" page; migration guide entry; `llms.txt`. | F3 | yes |

Goal: per-column units resolved "for good"; no ad-hoc unit dicts anywhere in cellpy or core.

## 3. Epic P — Loader shell retirement (cellpy-only)

Current state (2026-09-26): every shipped loader is `class DataLoader(BaseLoader | AutoLoader
| TxtLoader)`. Stage 3 converted their *internals* to the two-stage `parse()` +
`declarations()` → `harmonize()` design but kept the 1.x shell: `AtomicLoad` temp-file
copying, `fid` generation, `is_db`, `get_raw_units()` statics, `headers_normal`,
`post_processors`, `loader() -> list[Data]`. `set_instrument` imports `DataLoader` modules
directly; `registry.find_loader` is only used for listing. Only
`maccor_txt_native.MaccorTxtLoader` is a pure Protocol loader. The optional
`SupportsIncrementalLoad` (Epic L) is already Protocol-style and is unaffected.

**Status 2026-12-03:** unchanged — 18 `BaseLoader` / `AutoLoader` / `TxtLoader` subclasses in
`readers/instruments/`, and `maccor_txt_native.MaccorTxtLoader` is still the only pure Protocol
loader. **New debt (unreleased on master, #1226 Phase B, jepegit/cellpy#1240/#1241):**
`pec_csv.ChunkedRead` reads one PEC export in cycle-aligned row chunks. It is passed as a
`chunked=` loader keyword, depends on the `DataLoader` `parse()` / `loader()` lifecycle (`fid`,
parse errors kept on `chunks.error`), and `readers/streaming.py` routes on
`instrument != "pec_csv"` and imports `ChunkedRead` directly. That is a second partial-read
mechanism next to `load_since`, outside any protocol, inside the shell P4 deletes.
`pec_csv.py` grew from 693 lines (v2.1.6) to 1189. Detail:
[stage5 §13.4](stage5-github-issues.md#134-debt-chunked-loading-is-pec-only-and-outside-any-protocol).

| # | Issue | Spec / goal | Depends | yolo |
|---|---|---|---|---|
| P0 *(proposed 2026-12-03, not confirmed — §9 decision 7)* | Chunked read as an optional loader protocol | Generalise `ChunkedRead` into an optional, `runtime_checkable` capability next to `SupportsIncrementalLoad` (architecture plan §5.6: "a second, optional protocol rather than complicating the base contract"). `readers/streaming.py` routes on the capability instead of `instrument != "pec_csv"`; the pre-pass state (`LoaderDeclarations.reset_state`, cycle shift) becomes part of the protocol rather than loader internals. Decide in the issue whether `pec_csv` also gets `load_since`, so `c.update()` on a PEC cell stops falling back to a full reload. Equality oracle: chunked frames == whole-file frames (cellpy `tests/test_pec_chunked.py` already asserts this for PEC). | — | no |
| P1 | Framework boundary for the outer contract | One boundary in `cellreader` / `readers/instruments`: resolve path (OtherPath → local `Path`), sniff via `registry.find_loader` / `can_load`, call `load()`, stamp provenance + `FileID` + `test_id` on each `LoaderResult`, build `Data`. `set_instrument(instrument=…)` routes through it; `model=` maps to `instrument_config`. Legacy `DataLoader.loader()` kept behind an adapter for the tiers not yet ported. | — | no |
| P2 | Port tier 1 loaders | `arbin_res`, `arbin_sql` (+ `_7`, `_csv`, `_h5`, `_xlsx`), `neware_txt`, `maccor_txt` (fold the `maccor_txt_native` pilot in): plain classes with `can_load` / `load`; `parse` + `declarations` unchanged; `load_since` kept. Conformance kit (`instruments/testing`) runs on each in CI. | P1 | no |
| P3 | Port tier 2/3 loaders | `custom`, `local_instrument`, `batmo_bdf`, `biologics_mpr`, `pec_csv`, `neware_nda` / `ext_nda_reader`, `neware_xlsx`. `pec_csv` multi-cell (#827, Stage 5 I5) lands as a multi-element `LoaderResult` tuple — coordinate. *(2026-12-03 proposal: port `pec_csv` last, after P0 and #827 — all three edit `pec_csv.py`.)* | P2 (`pec_csv`: also P0) | partly (per loader, pattern-following after P2) |
| P4 | Delete the shell | Remove `AtomicLoad`, `BaseLoader`, `AutoLoader`, `TxtLoader`, `processors/pre_processors.py` + `post_processors.py` (hooks stay), `get_headers_*`, `headers_normal` use inside `instruments/`. `LoaderError` semantics unchanged. | P3 | no |
| P5 | Third-party loader guide | Docs: "write a loader in 30 lines" against the Protocol, entry-point registration, conformance kit usage; agents chapter pointer. | P2 | yes |

Goal: `cellpy/readers/instruments/` contains vendor `parse()` code, declarations, hooks, the
contract, the registry and the conformance kit — nothing inherited from cellpy 1.

## 4. Epic A — Analysis routines

| # | Issue | Repo | Spec / goal | Depends | yolo |
|---|---|---|---|---|---|
| A1 | GITT/PITT #73 | cellpy (+ core curves if needed) | Diffusion-coefficient extraction from titration steps; seeded by `docs/examples/05_GITT.md` OCV workflow; `cellpy.gitt` module + tutorial. | — | no |
| A2 | Fredrik ICA #889 | cellpy (+ core curves) | Empirical delithiation analysis of galvanostatic curves (paper method); as an `ica` transform / recipe on `IcaOptions`; supervised summer-student code integrated with tests. | — | no |

Independent of F; both start any time. `collect.IcaOptions` removal (H2) lands in the same
release so A2 does not extend a deprecated surface.

## 5. Epic C — Data curation & provenance (#206), phase 1

Design: [cellpy2-data-curation-provenance.md](../../active/cellpy2-data-curation-provenance.md)
("sequence after / with the live-incremental design" — L is done). Confirm the 2026-09-08
note: the #989 rebase-on-load is *ingestion*, so "pristine raw" = post-rebase raw.

| # | Issue | Spec / goal | Depends | yolo |
|---|---|---|---|---|
| C1 | Recipe object + `c.clean.*` accessor | Ordered, serializable steps (`remove_spikes`, `interpolate`, `downsample`, …); each returns a new cell; `c.is_original()`, `c.history()`, `c.revert_to_original()`. Interaction with `c.update()` defined: new rows pass through the recipe, or recipe is re-applied — decide in the issue. | — | no |
| C2 | Persist recipe in cellpy-file | Recipe + derived cache in v10; `save(only_processed=True)`. | F3, C1 | no |
| C3 | Batch surface | `b.clean(...)` applying one recipe across cells; report column "curated". | C1 | yes |

## 6. Epic M — External metadata sources (#784): fast path in 2.2, push in 2.3

Design: [cellpy2-metadata-source-integration.md](../../active/cellpy2-metadata-source-integration.md).
**Priority change (2026-09-26):** the maintainer wants to interact with BatBase as soon as
possible, so the **read path stays in `v.2.2`** (Stage 5) and is *not* moved here. What
makes that cheap: the prerequisites already exist —

- BatBase: OAuth2 client-credentials (`/o/token/`, scopes `read`/`write`/`groups`),
  self-service API clients (`/o/applications/`, ife-bat/batbase#390 closed), project-scoped
  row access (#391 closed), DRF endpoints incl. `/api/test-cellpy-tag/`, `/api/test-batch/`,
  `/api/project/`, `/api/cell-*`; reference `scripts/get_bearer_token.py`,
  `scripts/check_api_connection.py`.
- cellpy-connectors: shared base shipped (cellpy/cellpy-connectors#3, #4): `ApiClientBase`,
  keyring/env credential resolution, `cellpy connectors configure <name>`, CLI mount on
  cellpy (jepegit/cellpy#1058/#1059).

| # | Issue | Repo | Where | Spec / goal | Depends | yolo |
|---|---|---|---|---|---|---|
| M0 | `BatBaseClient` | cellpy-connectors#1 | **2.2 — first** | Client-credentials token fetch + in-memory expiry cache, one re-auth on 401, keyring/env credentials, `configure batbase`, `scope="read"` default, `BatBaseAuthError`. Plus a `get(path, **params)` passthrough and `cellpy connectors batbase get <endpoint>` so the API can be explored the same day. | — | **yes** (well specified, on the shared base) |
| M1 | `MetadataSource` protocol + `MetaResolver` hook | cellpy (#784) | 2.2 | `fetch(key) -> MetaRecord | None`; entry-point registry `cellpy.metadata_sources`; JOURNAL/DB layer precedence; provenance names the source; null-object when unreachable; `CellMeta.uuid`. Read-only. | — | no |
| M2 | BatBase `MetadataSource` adapter | cellpy-connectors#2 | 2.2 | Map `/api/test-cellpy-tag/` (+ batch/cell rows) → `MetaRecord`; query key decided here (cellpy tag / cell name); offline ⇒ empty layer. | M0, M1 | no |
| M3 | Push (POST/PUT) + batch journal integration | cellpy + connectors | **2.3** | Explicit opt-in write-back with `write` scope; `batch.load(metadata_source=...)`; journal columns from the source. First payload: the files cellpy actually loaded (→ M4's pointers). | M2 | no |
| M4 | File pointers from the source (skip `filefinder`) | cellpy jepegit/cellpy#1107 + connectors | **2.3** | `MetaRecord.files: tuple[FileRef, ...]`; `cellpy.get(source=, key=)` / `batch.from_source(...)` open the pointed-to `.cellpy` / raw files (`OtherPath`) before falling back to `filefinder`; `size`/`mtime` can short-circuit `update()`. Optional: no `files` ⇒ today's behaviour. Server side: ife-bat/batbase#474 (`TestDataFile` model + `files` on the journal API). | M2, batbase#474 | no |

Status 2026-09-26: M0 shipped (cellpy-connectors#8), M1 merged (jepegit/cellpy#1106),
M2 merged (cellpy-connectors#9) — the 2.2 read path is complete on the cellpy side.
BatBase side done: #473 (journal annotations + name filters, ife-bat/batbase#475) and
#474 (`TestDataFile` + nested `files` + writable `/api/test-data-file/` with request-time
`write`-scope check, ife-bat/batbase#478) both merged 2026-09-26 — M4 (#1107) is
unblocked server-side. `CellMeta.uuid` landed in core (cellpy/cellpy-core#152; needs a
core release + cellpy re-pin before the adapter can set it). Live round-trip verified
against a BatBase dev server; user guide: cellpy `docs/guides/metadata_sources.md`
(jepegit/cellpy#1108).

Status 2026-10-01: **M4 cellpy side merged early** (jepegit/cellpy#1119, closes #1107):
`MetaRecord.files` / `FileRef`, `cellpy.get(source=, key=, kind=)`, `CellpyCell.from_source`,
`batch.from_source(source, key, kind="tag")`, `ExternalLink.files`. Split off as follow-ups:
jepegit/cellpy#1124 (`size`/`mtime` short-circuit in `update()`) and
cellpy/cellpy-connectors#11 (BatBase `files[]` → `FileRef` in the adapter; needs the cellpy
pin to include #1119). M3 push remains the only open Epic M item for 2.3.

Status 2026-12-03: M1, M4 and #1124 shipped in cellpy **v2.1.5.post7** (2026-10-03).
cellpy/cellpy-connectors#11 closed 2026-11-29; connectors-side BatBase processing commands
landed in November (connectors#15, #18, #20, #22, #23, #25; not checked against M3's scope
here). Outside this draft and before confirmation: `checkup_readings` (jepegit/cellpy#1221,
v2.1.6), which its PR calls the "results half" of M3, and the URI map for stored file pointers
(jepegit/cellpy#1222 → #1232, unreleased). `CellMeta.uuid` (core#152) shipped in
cellpycore 0.2.7 (2026-12-03) and cellpy master pins it (#1242), so the adapter can set it once a
cellpy release carries the pin. M3 **push** is still open.

Fastest "try it" order: **M0 → explore endpoints from the CLI → M1 ∥ M2**. M0 needs no
cellpy release; M1 is the only cellpy-side change and is additive.

Ontology mapping (BattINFO/EMMO, F10) stays parked; M1 only reserves the vocabulary hook.

## 7. Epic H — Housekeeping

| # | Issue | Spec / goal | yolo |
|---|---|---|---|
| H1 | #770 clean up migration tests | Remove v1→v2 migration-only tests from `master`; keep those that guard v9 read compat. | yes |
| H2 | DEPRECATIONS removals due ≤ 2.3 | `MultiCycleOcvFit.data` / `set_data` (due 2.2), `cellpy.collect.IcaOptions` (due 2.3); regenerate `DEPRECATIONS.md`. | yes |
| H3 | Repo debris | Delete `_old_docs/`; remove `.cellpy_prms_*.conf` legacy-config read path or keep behind a one-line warning; drop `batch_tools/` remnants. | yes |
| H4 | Stage 5 carry-over decision | Any S/I/R issue still open at 2.2 release is either closed as won't-do, or moved to `v.2.3` **explicitly** with a note here. No silent roll. *(2026-12-05: J3 is decided. #313, #270 and #687 are closed and ship in 2.2.0. To `v.2.3`: #312, #888, #338, #306, #827, #691, #352, and CEL-21 (the #1226 90-file run; connectors already call the streaming builders). Not ticked on #783. Those seven issues are still on milestone `v.2.2`. Detail in CURRENT.md.)* | — |

## 8. Epic X — v1.x sunset (prepared in 2.3, executed at the gate)

Gate: decision #438-6, 12-month `v1.x` bugfix window from stable v2.0.0 → **2027-07-26**.
Stage 6 makes the deletion mechanical; the deletion itself happens in the first release after
the gate (2.4 or 3.0, §9 decision 4).

| # | Issue | Spec / goal | Depends | yolo |
|---|---|---|---|---|
| X1 | Inventory + isolation | Enumerate every `native_schema=False` / `OldCellpyCellCore` / `to_legacy` / `legacy_read` call site (34 `native_schema=False` hits today, incl. `merge`'s "until native merge lands (5b)" note — verify native merge is complete first). Move them behind one module (`cellpy.legacy`) with a single import point; mark with `warn_once`. *(Proposed 2026-12-03: include multi-file `from_raw`, which still runs the legacy loader + `to_native` per file while a single file goes through `harmonize(parse())`; the column sets differ (`mask`, `epoch_time_utc`, int widths) and `append_raw` (#1226) follows whichever path built the cell. Move it to `harmonize` per file.)* | — | no |
| X2 | `legacy-files` extra | HDF5 v4–v8 read moves to an optional extra (pandas/pytables dependency isolated) or a standalone `cellpy convert` command producing v9/v10. Default install reads v9+ only. | F3 | no |
| X3 | Sunset deletion (post-gate) | Delete `cellpy.legacy`, `OldCellpyCellCore` and `cellpycore.legacy.mapping` (core PR), the `native_schema` constructor flag; `pandas` becomes an optional dependency if nothing else needs it. Release note + Δ-row. | X1, X2, gate | no |

---

## 9. Sequencing (the DAG) and decisions to confirm

```
 cellpycore-first ──►  F1 header object ─► F2 cellpy re-pin ─► F3 cellpy-file v10 ─► F4 oracle/Δ ─► F5 docs
                                                                    │
 cellpy-side:                                                        ├─► C2 persist recipe
              P1 boundary ─► P2 tier-1 loaders ─► P3 tier-2/3 ─► P4 delete shell   │
             (P0 chunked-read protocol, proposed) ─► P3 pec_csv port (last; after #827)
                         └─► P5 third-party guide                                  │
              C1 recipe (in-memory) ─────────────────────────────────────────────────┘ ─► C3 batch
              (M0 → M1 ∥ M2 in 2.2)  M3 push/journal ─► M4 file pointers (#1107)
              A1 GITT/PITT · A2 Fredrik ICA          (independent)
              H1 · H2 · H3 (anytime; H2 before A2 lands)
              X1 inventory ─► X2 legacy-files extra (needs F3) ─► [gate 2027-07-26] ─► X3 delete
```

Constraints:
1. **F is the only core-first critical path.** Start F1 first; everything else is parallel.
2. **P must not change loader output** while porting: the #778-style equality oracle
   (harmonized raw of `load()` == today's `loader()`) guards every P2/P3 port.
3. **C2 and X2 wait for F3** (v10). C1 and X1 do not.
4. **P4 before X3** — the shell is what keeps pandas-shaped `Data` alive on the loader side.
5. Inside the draft, once J5 is confirmed: **F1, P1, C1, A1, A2, H1–H3, X1** have no
   earlier Stage 6 dependency (M0–M2 already shipped). The task list does not start F1 or
   X1 before the 2.2.0 tag, and J5 is still undecided. #73, #889 and #770 are the only
   Stage 6 rows that already exist, on `v.2.3`.
6. *(2026-12-03)* **`pec_csv.py` is a collision point**: #1226 Phase B (merged), I5 #827, the
   proposed P0 and the P3 port all edit it. Sequence them; do not run them in parallel.

**Decisions to confirm (maintainer):**
1. **Stage 6 = cellpy 2.3** with SPEED-30 as the structural headline (carries stage5 §6
   decision 1 forward) — yes / re-scope.
2. **Loader shell retirement (P) is in 2.3**, not deferred to the sunset: it is cellpy-only,
   unblocks third-party loaders, and is a prerequisite for X3.
3. **#784 read path stays in `v.2.2`** (M0–M2 now, via cellpy-connectors#1/#2 + cellpy #784);
   only M3 (push) is Stage 6. Reflects the 2026-09-26 priority; confirm.
4. **Sunset release**: X3 lands in **2.4** (minor, after the gate) or is the trigger for
   **3.0** (drop pandas, drop `native_schema`). Recommendation: 2.4 if pandas can stay optional
   without an API break; otherwise 3.0.
5. **#206 phase 1 (C1) in 2.3, persistence (C2) with v10** — or C entirely to 2.4.
6. **Yolo policy**: only F5, P5, C3, H1–H3 and per-loader P3 ports are yolo-fit. Everything
   else is `yolo: no`; drive/auto runs on this epic need the non-yolo lane
   ([jepegit/issue-flow#386](https://github.com/jepegit/issue-flow/issues/386)) or run by hand.

**Added 2026-12-03 — proposed, not confirmed (J5, still undecided on 2026-12-04):**

7. **Add P0 "chunked read as an optional loader protocol"** to Epic P (§3), from the #1226
   chunked-PEC debt (stage5 §13.4). Alternative: keep `ChunkedRead` PEC-only and fold it into
   the P3 `pec_csv` port without a protocol.
8. **Amend X1 and F3**: X1 takes the multi-file legacy `from_raw` path (§8); F3's v10 metadata
   records the raw projection and "raw present" (§2).

Before any of decisions 1–8: tag cellpy 2.2.0 (J2/J3 in stage5 §13.5 and CURRENT.md).
J1 is done. J5 (these decisions, including P0) is still undecided.

## 10. Candidates considered (dispositions)

| Issue / item | Fits | Disposition |
|---|---|---|
| SPEED-30 | F | **In** — headline. |
| #73 GITT/PITT, #889 Fredrik ICA, #770 | A, H | **In** — already `v.2.3`. |
| #206 data curation | C | **In, phase 1**; persistence tied to v10. |
| #784 metadata sources | M | **Read path stays 2.2** (fast path §6); push M3 in 2.3. |
| Loader `BaseLoader` shells | P | **In** — new epic; unscheduled until now. |
| `OldCellpyCellCore`, `legacy_read`, `to_legacy` | X | **Prepare in 2.3, delete post-gate.** |
| narwhals / polars-native public frames | parked | Revisit with X3 (pandas optional) — not 2.3. |
| Volumetric mode, per-test `raw_units`, fsspec beyond ssh | parked | Spot kept; no trigger yet. |
| Open Stage 5 S/I/R issues | H4 | J3 decided: the still-open rows go to 2.3 (CURRENT.md). Milestone move and the #783 tick are still manual. No silent roll. |
| #340 plotly perf | perf | Separate triage (unchanged from stage5 §7). |
| #1226 chunked-PEC / streaming debt *(2026-12-03)* | P, X, F | **Proposed:** P0 protocol (coupling-review 9), multi-file `from_raw` into X1 (review 11), projection + raw-present into F3 (§9 decisions 7–8). Do not file these again. |
| #1226 tail | — | Connectors already call the streaming builders. CEL-21 (90-file fixture run) is 2.3 with the J3 set, not a Stage 6 issue. `max_raw_files_to_merge` is J6 (stays 20). |
| Coupling-review items 1–8 | — | **Not Stage 6.** Fileable later, after reading the review. CURRENT.md lists them. Review 12 is the F1 `internal_settings.py` note, not a new issue. |

## 11. Next steps

1. Maintainer confirms §9 decisions (edit this file: `Status: confirmed`).
2. Create tracking issue "cellpy 2.3 (Stage 6) — tracking issue", label `cellpy2-stage6`,
   milestone `v.2.3`; cut F1–F5, P1–P5 (+ P0 if decision 7 is confirmed), C1–C3, M3, H2, H3,
   X1–X2. A1, A2 and H1 already exist (#73, #889, #770). M4 (#1107) already shipped; do not
   cut it again. H4's carry-over list is decided (CURRENT.md); ticking #783 and moving the
   milestone are manual. Do not also file coupling-review items 9–12. X3 is created at the
   gate. Record numbers in the "Created issue map" header of this file, mirroring stage5.
3. Add the Stage 6 row to the architecture dashboard; move the "Deferred → 2.3" block in
   `CURRENT.md` to point here.
4. Draft the epic plan in cellpy (`/iflow-epic <tracking>`), stages = F | P+A+H | C+M | X.
