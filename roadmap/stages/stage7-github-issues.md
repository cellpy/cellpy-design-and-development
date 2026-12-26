# Stage 7 — cellpy 2.5: order of the work and draft issues

**Date:** 2026-12-26 · **Status:** 🟢 scope and split confirmed by the maintainer 2026-12-26; issues filed (§6).
**Tracking:** [jepegit/cellpy#1420](https://github.com/jepegit/cellpy/issues/1420), milestone `v.2.5`.
**Design for the split:** [cellpy2-cellpycell-split.md](../../active/cellpy2-cellpycell-split.md).
**Earlier plan for F, C, M3 and X:** [stage6-github-issues.md](stage6-github-issues.md).

"Stage 7" is a proposed name. It follows Stage 6 = 2.4.

## 1. Proposal

**2.5 is the release where `CellpyCell` is split up and cleaning of data arrives in memory.
The new file format, v10, moves to 2.6.**

| Item in #1420 | Proposal | Why |
|---|---|---|
| Split of `CellpyCell` | **2.5, first** | Unblocked by #1371. Most other items add code to the same methods |
| C, data curation (#206) | **2.5 in memory (C1); saving the recipe in 2.6 (C2)** | C1 needs no file change |
| F, versioned headers | **F1 and F2 in 2.5; F3 (v10) in 2.6** | F1 is core-only and additive. See §2 |
| M3, push to metadata sources | **2.5, optional** | Mostly work in cellpy-connectors; does not hold the release |
| X2, old HDF5 files | **2.5, small** | Most of it is already done. See §2 |
| Removals due in 2.5 | **2.5, early** | Ten names in `DEPRECATIONS.md` |
| #312 CCCV split | **2.5** | Core first, then cellpy after the steps and summary code has moved |
| #691, #1288 | **2.5, right after 2.4.0** | Being built now as separate pull requests. #1288 has no milestone yet |
| #306, #338, #352 | **2.5, optional** | Independent of everything else |
| #73 GITT/PITT, #889 Fredrik ICA | **2.5, optional** | Independent, but each needs input from people (§5) |

## 2. Three things that differ from what #1420 says

**v10 closes the door on older versions.** The v9 reader accepts only `cellpy_file_version == 9`. I
changed the number to 10 in a test file, and cellpy 2.4.0rc2 refused it with `WrongFileVersion`. So the
day cellpy writes v10 by default, colleagues on 2.4 or older cannot open new files. Proposed roll-out in 2.6:

1. 2.6 reads v9 and v10, and writes v9 unless asked for v10.
2. A later release writes v10 by default.
3. v10 stores the oldest reader version that can open it, so that small additions need no new version.

The 2.4 plan gave the same reason for moving F out of 2.4: no file-format change and large rebuild in
the same frozen beta.

**Saving the curation recipe could fit in v9, but should wait.** The curation design says no new version is needed, and
technically that holds: v9 readers ignore an unknown key in `meta.json` and an unknown file in the zip. But an older
cellpy would then show the untouched raw data next to a summary made from cleaned data, with no hint,
and its `save()` drops the recipe. Both were checked with a modified file or by reading the reader. So C2 waits for v10.

**X2 is mostly done.** PyTables has been an optional extra (`cellpy[legacy-files]`) since 2.0, files older than v8 are
refused with a message, and `cellpy convert` writes v9. What is left is to decide when cellpy stops
reading and writing v8 directly. That does not need v10.

## 3. Order

```
2.4.0 out ─┬─► #1288, #691                    (pull requests already in progress)
           ├─► B1, B2 bug fixes ──► 2.4.1 and the 2.3 roll-up
           ├─► H removals due in 2.5
           ├─► S1 guard ─► S2 merge ─► S3 raw loading ─► S4 steps + summary ─► S5 update
           │               (S3 after #1288)                 │                    │
           │                                                ├─► #312 in cellpy   └─► S6 optional columns ─► C1 curation
           │                                                └─► S7 queries, files, metadata ─► S8 get
           ├─► cellpy-core: #312 core part, F1 ─► core release ─► F2
           └─► any time: M3 · X2 · #306 · #338 · #352 · #73 · #889

b1 when B1, B2, S1–S6, C1, #312 and H are merged, and S7, S8 and F2 are merged or moved to 2.6.
Then rc, then 2.5.0.
```

Rules behind the order:

1. **Bug fixes before moves**, so that they can be backported.
2. **#1288 before S3.** Both edit `from_raw` and `_continuation_raw`.
3. **New behaviour after the move of the code it touches.** #312 after S4, C1 after S6.
4. **cellpy-core first.** #312 and F1 can share one core release. Only the maintainer can publish it.
5. **Optional items never hold b1.** At the freeze they are merged or moved to 2.6.

If time runs short, cut in this order: M3, then F2, then S8, then S7. S1–S6, C1, #312 and H are the core of the release
and are not cut without a new decision.

## 4. What 2.6 would then contain

F3–F5 (v10, oracle, docs), C2 and C3 (saving the recipe, batch), P4b (deleting the loader shell, already set
for 2.6). X3 follows after 2027-07-26.

## 5. Questions for the maintainer

| # | Question | Recommendation |
|---|---|---|
| 1 | Move v10 (F3) and saving of the curation recipe (C2) to 2.6? | **Answered 2026-12-26: yes, both are 2.6** |
| 2 | Split with functions and thin methods, or with component objects such as `c.summaries`? | **Answered 2026-12-26: functions and thin methods** |
| 3 | Fix B1 and B2 in 2.4.0 or in 2.4.1? | **Answered 2026-12-26: 2.4.1** |
| 4 | May #73 and #889 stay optional? Where is Vilde's GITT code, and may the code behind the Fredrik ICA paper be used? | Yes, optional (still open) |
| 5 | File the issues in §6 as they stand? | **Answered 2026-12-26: yes, filed** |

---

## 6. Issues

Filed 2026-12-26. The issues on GitHub are now the current text; what follows is the text as drafted.

All go to `jepegit/cellpy`, milestone `v.2.5`, unless stated. Titles are in bold.

### B1

Not filed as an issue. Fix: [jepegit/cellpy#1424](https://github.com/jepegit/cellpy/pull/1424)

**`update()` and `append_raw()` fail after `add_step_ir()`, and a retry can skip rows**
Labels: `bug`, `backport-2.3` · Milestone: 2.4.1 (to be created) · Depends on: nothing

> After `c.add_step_ir()` or `make_summary(calculate_ir=True)`, an incremental `update()` and `append_raw()` raise
> `polars.exceptions.ShapeError: unable to append to a DataFrame of width 68 with a DataFrame of width 64`.
> Seen on 2.3.1 and 2.4.0rc2.
>
> ```python
> import pathlib, cellpy
>
> lines = pathlib.Path("testdata/data/neware_uio.csv").read_text().splitlines(keepends=True)
> raw = pathlib.Path("growing.csv")
> raw.write_text("".join(lines[:5000]))
> c = cellpy.get(raw, instrument="neware_txt", model="UIO", mass=1.0, nominal_capacity=2.0)
> c.add_step_ir()
> raw.write_text("".join(lines))
> c.update()            # ShapeError
> c.make_step_table()   # drops the extra step columns
> c.make_summary()
> c.update()            # True, but 5348 rows; a fresh get gives 9065
> ```
>
> **Causes.** (1) The stored steps carry the IR columns and the new ones do not. (2) `_update_incremental` sets
> `_load_marker` before the rows have been added, so a retry starts too late in the file.
>
> **Done when**
> - [ ] `update()` and `append_raw()` work after `add_step_ir()`, also on a reopened `.cellpy`, and the IR columns
>       match those of a fresh load.
> - [ ] `_load_marker` changes only after the rows are in the cell. A test makes the step after `load_since` fail, retries,
>       and gets every row.

### B2

Not filed as an issue. Fix: [jepegit/cellpy#1426](https://github.com/jepegit/cellpy/pull/1426)

Correction to the text below: the loss of `ir_charge` and `ir_discharge` has another cause. `make_summary()` has
`find_ir=False` by default and drops them on a fresh cell too.

**A reopened cell uses the default instrument's raw limits, so `make_step_table()` can change step types**
Labels: `bug`, `backport-2.3` · Milestone: 2.4.1 (to be created) · Depends on: nothing

> `set_instrument` puts the loader's limits on `c.raw_limits`, but `c.data.raw_limits` keeps the general defaults, and
> that is what the `.cellpy` file stores. After reopening, `c.raw_limits` comes from `arbin_res`.
>
> With `testdata/data/pec.csv`: load, save, reopen, `make_step_table()`. Four of eight steps change from `rest` to
> `ocvrlx_up`, and `make_summary()` then loses `ir_charge` and `ir_discharge`. `batch.recalc()` makes the same calls.
>
> **Done when**
> - [ ] `from_raw` stores the loader's limits on `data.raw_limits`, and `load` puts them back on the cell.
> - [ ] Files already saved hold the general defaults, not the loader's limits. For these, `load` takes the limits from
>       the loader named in the stored provenance.
> - [ ] For each built-in loader with a test file: load, save, reopen, `make_step_table()` gives the same step types.

### S1

Filed: [jepegit/cellpy#1428](https://github.com/jepegit/cellpy/issues/1428)

**CellpyCell split 1: size guard, update tests, delete unused private methods**
Labels: `code improvements` · Depends on: B1, B2

> First step of the split (design: link). No change in behaviour.
>
> - [ ] A test counts the code lines in `CellpyCell` and fails above a limit. Start at today's number. Each later step lowers it.
> - [ ] Tests that record what `update()` and `append_raw()` keep today: metadata, name, cycle mode, counter resets.
> - [ ] Delete the 15 unused private methods and two unused attributes listed in the design, §7.

### S2

Filed: [jepegit/cellpy#1429](https://github.com/jepegit/cellpy/issues/1429)

**CellpyCell split 2: merge on native column names**
Labels: `code improvements` · Depends on: S1

> `merge` translates native frames to cellpy 1 names and back. Write `merger.py` and `_append` on native names, and move
> `_append` and `_continuation_time_shift` to `merger.py`. A `native_schema=False` cell is translated to native and
> back until X3.
>
> - [ ] Campaign and continuation merges give the same frames as today: values, columns, order, dtypes.
> - [ ] `CellpyCell.merge` no longer uses `cellpy.legacy` for a native cell; the table in `legacy.py` is updated.
> - [ ] A campaign merge of many files is not slower and does not use more memory.

### S3

Filed: [jepegit/cellpy#1430](https://github.com/jepegit/cellpy/issues/1430)

**CellpyCell split 3: move raw loading to `readers/raw_loading.py`**
Labels: `code improvements` · Depends on: S1, #1288

> Move `set_instrument`, `from_raw`, `_from_raw_native`, `_read_raw_tests` and their helpers. The old loop for loaders built
> on `BaseLoader` becomes one function marked for removal in 2.6.
>
> - [ ] Only this module writes `loader`, `loader_class`, `tester` and `raw_limits`, apart from the start values in `__init__`.
> - [ ] Loader goldens and parity tests pass unedited.

### S4

Filed: [jepegit/cellpy#1431](https://github.com/jepegit/cellpy/issues/1431)

**CellpyCell split 4: move steps and summary to `step_tables.py` and `summaries.py`**
Labels: `code improvements` · Depends on: S1

> Two pull requests, steps first. Includes one function for the absolute nominal capacity, which is worked out in three places today.
>
> - [ ] Steps, summary and refresh use the same function.
> - [ ] An unknown `nom_cap_specifics` gives the same `ValueError` everywhere (a behaviour change; own commit and changelog line).
> - [ ] Goldens and value parity tests pass unedited.

### S5

Filed: [jepegit/cellpy#1432](https://github.com/jepegit/cellpy/issues/1432)

**CellpyCell split 5: move `update` and `append_raw` to `readers/updating.py`**
Labels: `code improvements` · Depends on: S3, S4

> - [ ] Only this module writes `_load_marker`, apart from the start value in `__init__`.
> - [ ] `streaming.py` imports functions from here and from `summaries.py`, and calls no private method of `CellpyCell`.
> - [ ] `test_cell_update.py`, `test_append_raw.py`, `test_incremental_*.py` and the streaming tests pass.

### S6

Filed: [jepegit/cellpy#1433](https://github.com/jepegit/cellpy/issues/1433)

**`update()` keeps SOC, energy and IR columns, external links and the test uuid**
Labels: `bug` · Depends on: S5

> `update()` drops the columns from `add_soc()` and `add_energy_columns()` without a message. A full reload also drops
> `external_links` and gives the test a new `uuid`.
>
> The cell remembers which optional columns were asked for, with their options, and makes them again after `update()`,
> `append_raw()` and `refresh_after()` (design §5, S6).
>
> - [ ] For each optional addition: add it, let the file grow, `update()`. The result equals a fresh load with the same addition.
> - [ ] Links and uuid survive a full reload.
> - [ ] `make_summary(calculate_ir=True)` and `make_summary(calculate_energy=True)` are remembered in the same way.
> - [ ] A plain `make_summary()` still gives a plain summary, and forgets the additions.

### S7

Filed: [jepegit/cellpy#1434](https://github.com/jepegit/cellpy/issues/1434)

**CellpyCell split 6: move queries, file handling and metadata**
Labels: `code improvements`, `good first issue` · Depends on: S4

> Three small pull requests: `queries.py`, `cell_files.py`, `cell_metadata.py`. Short properties such as `mass` stay on the class.
>
> - [ ] No change in behaviour or signatures; the size limit is lowered to its final value.

### S8

Filed: [jepegit/cellpy#1435](https://github.com/jepegit/cellpy/issues/1435)

**CellpyCell split 7: move `cellpy.get` to `readers/opening.py`**
Labels: `code improvements` · Depends on: S3

> Move `get` and its helpers. `cellpy.get` and `cellpy.readers.cellreader.get` keep working.
>
> - [ ] cellpy-mcp's `search_api` still finds `get` and `CellpyCell.get_cap`.

### C1

Filed: [jepegit/cellpy#1436](https://github.com/jepegit/cellpy/issues/1436)

**Clean raw data without losing the original, in memory (#206, phase 1)**
Labels: `new feature` · Depends on: S6

> Design: `active/cellpy2-data-curation-provenance.md`. `c.clean.<step>(...)` returns a new cell and adds one entry to a
> recipe. `c.history()`, `c.is_original()`, `c.revert_to_original()`.
>
> First steps: remove spikes, interpolate, downsample.
>
> - [ ] The same recipe on the same raw data gives the same result.
> - [ ] `update()` adds new rows to the original data and applies the recipe again; the result equals loading everything
>       and then cleaning.
> - [ ] Until the recipe can be saved, `save()` on a cleaned cell raises and names the two choices: revert, or save the
>       cleaned data as its own file with `only_processed=True`.
> - [ ] A cell opened with `load_raw=False` cannot be cleaned, and says so.

### F1 (cellpy-core)

Filed: [cellpy/cellpy-core#164](https://github.com/cellpy/cellpy-core/issues/164)

**Column headers that carry unit and dtype**
Repo: `cellpy/cellpy-core` · Depends on: nothing

> Each column name in `RawCols`, `StepCols` and `CycleCols` also gives its unit kind and dtype. It stays a `str`, so
> code that uses it as a column name does not change. `RawCols.dtype_map()` is built from it.
>
> - [ ] All existing core tests pass unedited; `schema.raw.potential == "potential"` still holds.
> - [ ] Units are described as kinds (charge, voltage, time), not fixed units, because the unit differs between cells.
> - [ ] The `Schema` docstring, which says units are left out on purpose, is updated with the new reasoning.

### F2

Filed: [jepegit/cellpy#1437](https://github.com/jepegit/cellpy/issues/1437)

**`units_label()` and `c.schema` read units from the core headers**
Labels: `code improvements` · Depends on: F1 and a core release

> - [ ] No separate table of column units is left in cellpy.
> - [ ] Axis labels and exports are unchanged.

### 312-core (cellpy-core)

Filed: [cellpy/cellpy-core#163](https://github.com/cellpy/cellpy-core/issues/163)

**Split a combined CCCV step into two substeps, and fill `cv_share`**
Repo: `cellpy/cellpy-core` · Depends on: nothing · Part of jepegit/cellpy#312

> The substep column exists but is always 1, and `cv_share` is a reserved name that nothing fills. Follow the plan agreed in
> #312: find where the current starts to fall at constant voltage, give the rows after it substep 2, and keep the tester's step number.
>
> - [ ] `cccv_split=False` (default), `True`, or a list of step numbers.
> - [ ] Tests with noise around the voltage limit, a step without a CV part, and a discharge.
> - [ ] Decide in the issue what chunked reading does. Its step statistics also set the substep to 1.

The cellpy part stays in #312: pass the option through `make_step_table` and `cellpy.get`, after S4.

### M3

Filed: [jepegit/cellpy#1438](https://github.com/jepegit/cellpy/issues/1438)

**Send a record to a metadata source on request**
Labels: `new feature` · Depends on: nothing in cellpy · Also needs an issue in cellpy-connectors

> `SupportsMetadataPush.register(record)` is declared, and nothing calls it. Add `c.push_meta("batbase", ...)`, and the
> same for a batch. First content: which files cellpy loaded.
>
> - [ ] Only on an explicit call, never as part of loading or saving.
> - [ ] `dry_run=True` shows what would be sent.
> - [ ] A source without push support gives a clear error.

### X2

Filed: [jepegit/cellpy#1439](https://github.com/jepegit/cellpy/issues/1439)

**Decide the end of direct v8 (HDF5) reading and writing**
Labels: `code improvements` · Depends on: nothing

> PyTables is already optional, and older files already need `cellpy convert`. Left: v8.
>
> - [ ] Opening or saving v8 gives a `DeprecationWarning` that names `cellpy convert`.
> - [ ] An entry in `DEPRECATIONS.md` with removal at X3. `cellpy convert` keeps reading v8.

### H

Filed: [jepegit/cellpy#1440](https://github.com/jepegit/cellpy/issues/1440)

**Remove the names due in 2.5**
Labels: `code improvements` · Depends on: 2.4.0

> `cellpy.collect.IcaOptions`; `cellpy.utils.collectors`; `cellpy.utils.ica`; `cellpy.utils.helpers.concat_summaries`; and six private names in
> `cellpy.parameters.prms` (`_date_time_format`, `_odbc`, `_search_for_odbc_driver`, `_sort_if_subprocess`,
> `_sub_process_path`, `_use_local_fastnda`).
>
> - [ ] The templates in `cellpy_cookies` use `cellpy.ica` first.
> - [ ] The released cellpy-simple-gui no longer imports `IcaOptions` from `cellpy.collect` (true from 0.3.0; 0.2.1 does, with no upper limit on cellpy).
> - [ ] `DEPRECATIONS.md` is regenerated and the migration page lists the removals.
