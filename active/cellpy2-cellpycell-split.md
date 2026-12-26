# Splitting up `CellpyCell` (design for 2.5)

**Date:** 2026-12-26 · **Status:** 🟢 approach confirmed 2026-12-26, not started. **Tree read:** jepegit/cellpy master
`a173a219` (= `v2.4.0rc2`).
**Order of the work and issues:** [stage7-github-issues.md](../roadmap/stages/stage7-github-issues.md).
**Tracking:** [jepegit/cellpy#1420](https://github.com/jepegit/cellpy/issues/1420), "Split of `CellpyCell`".

## 1. Summary

- Keep `CellpyCell` as the public class, with every public name, signature and docstring.
- Move the code behind the methods into modules of plain functions that take the cell as their
  first argument. `capacity_curves.py`, `slicing.py` and `exporters/tabular.py` already work this way.
- Give each piece of shared state one module that writes it. The bugs found while writing this plan
  (§3) come from state that several methods write or forget.
- Do it in small pull requests. Each one moves code with unchanged output; behaviour fixes get their own.

About 2,800 lines of code in the class become roughly 600 (an estimate). The file itself stays long, because
the docstrings of 88 public names stay where users and tools look for them.

## 2. What is in the class today

| Responsibility | Methods | Public | Code lines | Moves to |
|---|---:|---:|---:|---|
| Summary: `make_summary`, `refresh_after`, SOC, IR, energy, counter resets | 28 | 11 | 597 | `readers/summaries.py` (new) |
| Raw loading: `set_instrument`, `from_raw` | 15 | 5 | 384 | `readers/raw_loading.py` (new) |
| `update` and `append_raw` | 20 | 2 | 354 | `readers/updating.py` (new) |
| Queries: `get_raw`, `get_step_numbers`, `sget_*` | 24 | 20 | 345 | `readers/queries.py` (new) |
| Metadata and units: `mass`, `nom_cap`, `fetch_meta`, converters | 25 | 19 | 262 | `readers/cell_metadata.py` (new); short properties stay |
| Cellpy files: `load`, `save`, `check_file_ids` | 14 | 3 | 249 | `readers/cell_files.py` (new) |
| Identity: `__init__`, `schema`, `data`, repr | 13 | 7 | 170 | stays |
| Merge: `merge`, `_append` | 3 | 1 | 151 | `readers/merger.py` (exists) |
| Already moved out: curves, slicing, export | 25 | 17 | 145 | done; the thin methods stay |
| Steps: `make_step_table`, `_renumber_cycles` | 6 | 3 | 142 | `readers/step_tables.py` (new) |
| **Total** | **173** | **88** | **2,799** | |

"Code lines" leaves out signatures, docstrings, blanks and comments. Reproduce the table with
[`research/cellpycell_method_groups.py`](../research/cellpycell_method_groups.py).

The class is still growing. In `v2.0.0` it had 135 methods and 1,944 code lines, so it has grown by
44 % since then, although curves, slicing and export had been moved out. A split without a guard
against new growth will not last (§5, S1).

**What makes the split safe now**

- X1 (#1371) gave `from_raw` and `append_raw` one shared way to read a file.
- Nothing subclasses `CellpyCell` in cellpy, connectors, simple-gui, mcp or cellpy-figure.
- None of those four companion packages calls a private method of `CellpyCell`. Inside cellpy, the main outside user is `streaming.py`, with
  seven methods: `_append_raw_file`, `_ensure_loader_for_update`, `_raw_file_recorded`,
  `_summarize_step_stats`, `_summary_has_ir`, `_union_raw_columns`, `_widen_raw_for`.

**What does not move out of the way in 2.5**

- `native_schema=False` stays until the gate on 2027-07-26 (X3).
- The old file loop in `from_raw` now runs only for loaders built on the deprecated `BaseLoader` shell,
  and only with `native_schema=False` or `use_harmonized_raw = False`. No built-in loader uses it. It goes
  with the shell in 2.6 (P4b), so it moves as one separate function.

## 3. Bugs that show where the seams are wrong

I ran small scripts against master and against 2.3.1 from PyPI. Bugs 1 and 2 are in **both**, so
2.4 did not introduce them. Bug 3 was run on master; for 2.3.1 only the loss of the SOC columns was checked.

### Bug 1. `update()` fails after `add_step_ir()`, and a retry can lose rows

After `c.add_step_ir()` (or `make_summary(calculate_ir=True)`), an incremental `c.update()` and
`c.append_raw()` stop with a polars `ShapeError`. The stored steps have four more columns than the new ones.

It gets worse on a retry. `_update_incremental` stores the new load position **before** the new rows
are in the cell. If the user then runs `make_step_table()` and `update()` again, the rows in between
are skipped without a message. In one test the cell ended with 5,348 of 9,065 raw rows. The raw file
is not touched, but a `save()` at that point stores the incomplete cell.

### Bug 2. A reopened PEC cell gets another tester's limits

The current and voltage limits used to classify steps belong to the loader. They are written to
`c.raw_limits` when the loader is set, but never to `c.data.raw_limits`, which is what the file stores.
A reopened cell therefore uses the limits of the default instrument (`arbin_res`).

For the PEC test file, `make_step_table()` on the reopened cell changes 4 of 8 steps from `rest` to
`ocvrlx_up`. (An earlier version of this text also blamed this for missing IR columns after `make_summary()`.
That has another cause: `find_ir=False` is the default and drops them on a fresh cell too, see jepegit/cellpy#1426.)
`batch.recalc()` makes the same two calls on each cell it opens. The Neware and Maccor test
files are not affected, because their limits are the same as the default ones.

### Bug 3. `update()` drops what the user added

Every `update()` that reads new rows drops the SOC columns (`add_soc`) and the energy columns
(`add_energy_columns`) without a message. A full reload also drops `external_links` and gives the test a new `uuid`.
`_refresh_soc_columns_if_present` is meant to rebuild the SOC columns, but by then the
summary has been replaced and there is nothing left to detect.

### What they have in common

| Shared state | Written by | Consequence |
|---|---|---|
| `_load_marker` | `__init__`, `_update_incremental`, `_append_raw_file`, `_update_full_reload` | Bug 1: stored too early |
| `raw_limits` | `_set_instrument` only; `data.raw_limits` never | Bug 2: lost on reopen |
| Which optional columns the user asked for | nobody; guessed from the columns present | Bugs 1 and 3 |
| Absolute nominal capacity | worked out in three places: `make_step_table`, `_make_summary`, `_resolve_nom_cap_abs` | An unknown `nom_cap_specifics` is accepted by the first, raises `UnboundLocalError` in the second and `ValueError` in the third |

## 4. Approaches considered

| | Approach | For | Against |
|---|---|---|---|
| **A** | **Functions that take the cell, with thin methods on the class** (recommended) | Known pattern here; public API, docs and mcp search unchanged; one module per pull request | The class keeps 88 public names |
| B | Component objects: `c.summaries.make()`, `c.reader.update()` | A smaller surface in the long run | Two ways to do everything until the old names are removed; large documentation change; the state must be moved at the same time |
| C | Mixins: `class CellpyCell(ReadMixin, SummaryMixin)` | Quick | Moves lines only; every mixin still sees and changes everything |

A does not rule out B later. Epic C already plans one accessor, `c.clean.*`, and it can be judged
there before the idea is used more widely.

## 5. Steps

The labels are those of the draft issues in the
[stage plan](../roadmap/stages/stage7-github-issues.md), which also has the order against the other 2.5 work.

| Issue | Content | Size |
|---|---|---|
| B1, B2 | Fix bugs 1 and 2 in 2.4.1, with small changes before anything moves, so that they can be backported | S |
| S1 | Guard and clean-up: a test that fails when the class grows past a set number of code lines, lowered in every later step; tests of what `update` keeps; delete 15 private methods that nothing calls (§7) | S |
| S2 | Merge on native column names, and move `_append` to `merger.py` | M |
| S3 | `raw_loading.py`; it becomes the only writer of `loader`, `loader_class`, `tester` and `raw_limits` | M |
| S4 | `step_tables.py` and `summaries.py`; one function for the absolute nominal capacity | L |
| S5 | `updating.py`; the only writer of `_load_marker`; `streaming.py` imports its functions instead of calling private methods | M |
| S6 | Remember the optional columns and rebuild them after an update (fixes bug 3) | M |
| S7 | `queries.py`, `cell_files.py`, `cell_metadata.py`, as three small pull requests | M |
| S8 | Move `cellpy.get` and its helpers to `readers/opening.py`; `cellreader.get` stays importable | S |

**S2, merge.** On a normal cell, `merge` translates every frame to cellpy 1 names, merges, and
translates back. `cellpycore.merge.merge_data` works on native names but cannot simply replace it: it
returns a bare `Data` without metadata, and it carries cumulative summary columns forward when cycles are
renumbered, which campaign merge deliberately does not. So the change is to write cellpy's own merge on
native names and turn the translation around: a `native_schema=False` cell is translated to native and
back until X3. The oracle is today's output; I checked that a campaign merge of two Neware cells keeps
column names, order and dtypes through the current round trip.

**S6, optional columns.** Store what was asked for, not what is present:

```python
@dataclass(frozen=True)
class SummaryExtra:
    """One optional addition to the steps/summary, and how to make it again."""

    name: str      # "step_ir", "energy", "soc"
    options: dict  # the keyword arguments the user gave
```

`add_soc`, `add_step_ir` and `add_energy_columns` record one of these on the cell, and so do
`make_summary(calculate_ir=True)` and `make_summary(calculate_energy=True)`. `update`,
`append_raw` and `refresh_after` remove the extra columns, do their work, and apply the list again.
Counter resets already behave like this (`Data.counter_resets`). The curation recipe in Epic C needs
the same "apply again after new rows" step, so this comes before C1.

The list lives in memory in 2.5. For a reopened file, today's detection from the columns stays as the fallback.

**S8, `get`.** `get` is about 480 lines with 33 keywords. This step only moves it. An options object
is still not proposed (coupling review §4).

## 6. Rules for every step

1. **Move or change, never both.** A move has no behaviour change; a fix is another pull request.
2. **The public method keeps its signature and full docstring.** Its body becomes one call. Docs and
   cellpy-mcp's `search_api` read them from the class.
3. **Calls between modules go through the cell** when the target is a public method
   (`cell.make_step_table()`), as in `slicing.py`. Tests replace such methods.
4. **Column names come from `cell.schema`**, except in the parts that are still legacy.
5. **No new attribute on the class** without naming the module that writes it.

**Oracles that must stay green, unedited:** `test_goldens.py`, `test_loader_goldens.py`, `test_curve_goldens.py`,
`test_value_parity.py`, `test_slim.py`, `test_merge_campaign*.py`, `test_cell_update.py`,
`test_append_raw.py`, and the full suite. One test names a private method that moves
(`_from_raw_native`, in `test_from_raw_contract.py`), and `incremental_support.py` calls `_update_from_raw_rows`;
those are edited in the step that moves them.

## 7. Private methods to delete in S1

A search of `src`, `tests` and `docs` finds no caller outside this list:

`_link`, `_partial_load`, `_check_HDFStore_available`, `__register_external_readers`, `_bounds`,
`_roundup`, `_rounddown`, `_reverse`, `_select_y`, `_select_last`, `_ustep`,
`_maybe_use_harmonized_raw`, `_try_harmonized_raw_frame`, `_convert2fid_list`, `_fix_dtype_step_table`.

The attributes `_initial_cells` and `minimum_selection` are set and never read.
`_cap_mod_normal` and `_cap_mod_summary` are used only by tests; #520 chose to keep them, so they stay.

## 8. Not part of this

- Splitting `data_structures.py` (coupling review item 2). It is separate and can be done at any time.
- Fewer public methods. That needs a decision on approach B and a deprecation round.
- Changing `Data`, or keeping frames as polars inside the cell.
- Removing `native_schema=False` (X3).

## 9. Risks

| Risk | What limits it |
|---|---|
| Moves conflict with open feature branches | Steps are short-lived; merge #1288 before S3, because both edit `from_raw` and `_continuation_raw` |
| 2.3.N and 2.4.N backports no longer apply cleanly | Fix bugs 1 and 2 before the moves. Later fixes are written on master and ported by hand |
| Circular imports | New modules import `CellpyCell` only under `TYPE_CHECKING`, as `slicing.py` does |
| A notebook uses a private method | Named in the 2.5 migration page; no alias is kept |
