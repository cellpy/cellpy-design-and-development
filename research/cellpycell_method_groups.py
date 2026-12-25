"""Count the methods and lines of ``CellpyCell`` per responsibility.

Evidence for ``active/cellpy2-cellpycell-split.md``. Standard library only:

    python research/cellpycell_method_groups.py ../cellpy/src/cellpy/readers/cellreader.py

Blank lines and comment-only lines are not counted. "body" is the code left
when the signature and the docstring are taken away. The script fails if a
method is missing from ``GROUPS``, so a new method must be given a home.
"""

import ast
import sys
from dataclasses import dataclass
from pathlib import Path

GROUPS = {
    "identity": """
        __repr__ _repr_html_ __str__ __bool__ __len__ __init__ initialize schema
        cell_name data empty vacant from_source""",
    "metadata and units": """
        _invent_a_cell_name mass active_mass tot_mass active_electrode_area nom_cap
        nominal_capacity _dump_cellpy_unit nom_cap_specifics raw_units cycle_mode
        cycle_opening _guard_mixed_cycle_modes external_links fetch_meta
        _apply_meta_record _ref_points_at get_mass nominal_capacity_as_absolute
        with_cellpy_unit to_cellpy_unit unit_scaler_from_raw get_converter_to_specific
        _resolve_nom_cap_abs inspect_nominal_capacity""",
    "raw loading": """
        __register_external_readers register_instrument_readers _set_raw_units
        _route_loader_meta_to_boxes _set_instrument set_instrument
        _parse_instrument_str set_raw_datadir set_cellpy_datadir from_raw
        _from_raw_native _read_raw_tests _try_harmonized_raw_frame
        _maybe_use_harmonized_raw _sort_data""",
    "cellpy files": """
        load save check_file_ids _check_raw _check_HDFStore_available
        _check_cellpy_file _compare_ids _parse_ids _validate_cell _partial_load _link
        _convert2fid_table _convert2fid_list _fix_dtype_step_table""",
    "update and append": """
        update _raw_sources_changed _source_file_hint _ensure_loader_for_update
        _marker_from_raw _update_incremental _update_from_raw_rows _summary_has_ir
        _refresh_fid _reread_counter_resets _restore_counter_resets
        _update_full_reload append_raw _append_raw_file _raw_file_recorded
        _continuation_raw _union_raw_columns _widen_raw_for _fold_continuation_raw
        _summarize_step_stats""",
    "merge": "merge _continuation_time_shift _append",
    "steps": """
        _validate_step_table print_steps load_step_specifications make_step_table
        _renumber_cycles _ustep""",
    "summary": """
        set_col_first _is_empty_array _is_listtype _bounds _roundup _rounddown
        _reverse _select_y _select_last refresh_after _refresh_scaled_summary_columns
        _refresh_step_ir_if_present _refresh_soc_columns_if_present _refresh_c_rates
        make_summary _make_summary add_step_ir _step_ir_scales add_energy_columns
        _energy_frames reset_counters_at apply_counter_resets _apply_cuts add_soc
        _soc_rpt_pairs add_to_summary filtered_summary get_cycle_summary""",
    "queries": """
        get_step_numbers _select_usteps _select_step sget_voltage sget_current get_raw
        get_voltage get_current get_datetime get_timestamp sget_steptime _sget
        sget_timestamp sget_step_numbers _using_usteps get_number_of_cycles get_rates
        get_cycle_numbers get_ir has_data_point_as_index has_data_point_as_column
        has_no_full_duplicates has_no_partial_duplicates total_time_at_voltage_level""",
    "already moved out": """
        mod_raw_split_cycle _mod_raw_split_cycle split drop_from drop_to from_cycle
        to_cycle drop_edges split_many with_cycles _export_cycles _export_normal
        _export_stats _export_steptable to_excel to_csv to_bdf _cap_mod_summary
        _cap_mod_normal get_dcap get_ccap get_cap _get_cap get_ocv get_first_rest""",
}


@dataclass
class Count:
    methods: int = 0
    public: int = 0
    signature: int = 0
    docstring: int = 0
    body: int = 0

    def add(self, other: "Count") -> None:
        for name in vars(self):
            setattr(self, name, getattr(self, name) + getattr(other, name))


def count_code_lines(lines: list[str], first: int, last: int) -> int:
    """Lines ``first``..``last`` (1-based, inclusive) that are not blank or comments."""
    stripped = (line.strip() for line in lines[first - 1 : last])
    return sum(1 for line in stripped if line and not line.startswith("#"))


def count_method(node: ast.FunctionDef, lines: list[str]) -> Count:
    has_docstring = ast.get_docstring(node, clean=False) is not None
    first = node.body[0]
    count = Count(signature=count_code_lines(lines, node.lineno, first.lineno - 1))
    body_start = first.lineno
    if has_docstring:
        count.docstring = count_code_lines(lines, first.lineno, first.end_lineno)
        body_start = first.end_lineno + 1
    count.body = count_code_lines(lines, body_start, node.end_lineno)
    return count


def count_groups(source: str) -> dict[str, Count]:
    group_of = {method: group for group, methods in GROUPS.items() for method in methods.split()}
    lines = source.splitlines()
    cell_class = next(
        node for node in ast.parse(source).body if isinstance(node, ast.ClassDef) and node.name == "CellpyCell"
    )
    counts = {group: Count() for group in GROUPS}
    seen = set()
    for node in cell_class.body:
        if not isinstance(node, ast.FunctionDef):
            continue
        if node.name not in group_of:
            raise SystemExit(f"{node.name} has no group; add it to GROUPS")
        count = count_method(node, lines)
        if node.name not in seen:  # a property setter shares the getter's name
            count.methods = 1
            count.public = int(not node.name.startswith("_"))
            seen.add(node.name)
        counts[group_of[node.name]].add(count)
    return counts


def main() -> None:
    counts = count_groups(Path(sys.argv[1]).read_text(encoding="utf-8"))
    total = Count()
    for count in counts.values():
        total.add(count)
    print(f"{'group':20}{'methods':>9}{'public':>9}{'signature':>11}{'docstring':>11}{'body':>7}")
    for group, count in [*counts.items(), ("total", total)]:
        print(
            f"{group:20}{count.methods:>9}{count.public:>9}{count.signature:>11}{count.docstring:>11}{count.body:>7}"
        )


if __name__ == "__main__":
    main()
