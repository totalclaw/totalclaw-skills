"""Sheet project -> .xlsx (openpyxl).

    {"name": "销售", "cells": {"A1": {"v": "地区", "bold": true}, "B2": {"v": 12.5, "fmt": "0.0"},
                               "B9": {"f": "=SUM(B2:B8)"}},
     "merges": ["A1:C1"], "widths": {"A": 18}, "heights": {"1": 28}, "freeze": "A2",
     "filter": "A1:D20", "charts": [{"chart": "column", "data": "B1:C8", "categories": "A2:A8",
                                      "anchor": "E2", "title": "..."}]}

A cell may also be a bare value ("A1": "地区"). Formulas are stored as text that
starts with "=" and are evaluated by Excel / WPS / LibreOffice when opened.
"""

from __future__ import annotations

import os
from typing import Any, Dict

from .units import collect_text, parse_color, resolve_direction, split_range, to_pt

CELL_KEYS = {"v", "f", "fmt", "bold", "italic", "color", "fill", "align", "valign", "wrap", "size", "font", "border"}


def _lib():
    try:
        import openpyxl  # noqa: F401
    except ImportError as exc:  # pragma: no cover
        raise RuntimeError("缺少 openpyxl：pip install -r requirements.txt") from exc
    from openpyxl import Workbook
    from openpyxl.chart import AreaChart, BarChart, LineChart, PieChart, Reference
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

    return locals()


def cell_spec(raw) -> Dict[str, Any]:
    if isinstance(raw, dict):
        unknown = set(raw) - CELL_KEYS
        if unknown:
            raise ValueError(f"单元格属性未知: {sorted(unknown)}；可用: {sorted(CELL_KEYS)}")
        return raw
    if isinstance(raw, str) and raw.startswith("="):
        return {"f": raw}
    return {"v": raw}


def render(project: Dict[str, Any], out_path: str, base_dir: str = ".") -> Dict[str, Any]:
    L = _lib()
    wb = L["Workbook"]()
    wb.remove(wb.active)
    thin = L["Side"](style="thin", color="BFBFBF")
    warnings = []
    total_cells = 0
    for sh in project["sheets"]:
        ws = wb.create_sheet(title=str(sh.get("name", "Sheet"))[:31])
        # sheet "direction" overrides the project's; auto = right-to-left when Arabic / Hebrew dominate
        direction = resolve_direction(sh.get("direction", project.get("direction")),
                                      [str(v) for v in collect_text([sh.get("name"), sh.get("cells")])])
        if direction == "rtl":
            ws.sheet_view.rightToLeft = True
        for ref, raw in (sh.get("cells") or {}).items():
            spec = cell_spec(raw)
            c = ws[ref]
            if spec.get("f"):
                c.value = spec["f"] if str(spec["f"]).startswith("=") else "=" + str(spec["f"])
            else:
                c.value = spec.get("v")
            if spec.get("fmt"):
                c.number_format = spec["fmt"]
            font_kw = {}
            for k in ("bold", "italic"):
                if spec.get(k) is not None:
                    font_kw[k] = bool(spec[k])
            if spec.get("size"):
                font_kw["size"] = to_pt(spec["size"])
            if spec.get("color"):
                font_kw["color"] = "%02X%02X%02X" % parse_color(spec["color"])
            if spec.get("font"):
                font_kw["name"] = spec["font"]
            if font_kw:
                c.font = L["Font"](**font_kw)
            if spec.get("fill"):
                hexv = "%02X%02X%02X" % parse_color(spec["fill"])
                c.fill = L["PatternFill"](start_color=hexv, end_color=hexv, fill_type="solid")
            if spec.get("align") or spec.get("valign") or spec.get("wrap"):
                c.alignment = L["Alignment"](horizontal=spec.get("align"), vertical=spec.get("valign"),
                                             wrap_text=bool(spec.get("wrap")))
            if spec.get("border"):
                c.border = L["Border"](left=thin, right=thin, top=thin, bottom=thin)
            total_cells += 1
        for rng in sh.get("merges", []):
            ws.merge_cells(rng)
        for col, width in (sh.get("widths") or {}).items():
            ws.column_dimensions[col.upper()].width = float(width)
        for row, height in (sh.get("heights") or {}).items():
            ws.row_dimensions[int(row)].height = float(height)
        if sh.get("freeze"):
            ws.freeze_panes = sh["freeze"]
        if sh.get("filter"):
            ws.auto_filter.ref = sh["filter"]
        for ch in sh.get("charts", []):
            try:
                _add_chart(L, ws, ch)
            except ValueError as exc:
                warnings.append(f"工作表 {ws.title} 图表跳过: {exc}")
    wb.properties.title = project.get("title", "")
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    wb.save(out_path)
    return {"sheets": len(project["sheets"]), "cells": total_cells, "warnings": warnings}


def _add_chart(L, ws, ch):
    kind = ch.get("chart", "column")
    classes = {"column": "BarChart", "bar": "BarChart", "line": "LineChart", "pie": "PieChart", "area": "AreaChart"}
    if kind not in classes:
        raise ValueError(f"未知图表类型 {kind!r}；可用: {', '.join(classes)}")
    chart = L[classes[kind]]()
    if kind == "bar":
        chart.type = "bar"
    elif kind == "column":
        chart.type = "col"
    r1, c1, r2, c2 = split_range(ch["data"])
    data = L["Reference"](ws, min_col=c1, min_row=r1, max_col=c2, max_row=r2)
    chart.add_data(data, titles_from_data=bool(ch.get("titles_from_data", True)))
    if ch.get("categories"):
        q1, d1, q2, d2 = split_range(ch["categories"])
        chart.set_categories(L["Reference"](ws, min_col=d1, min_row=q1, max_col=d2, max_row=q2))
    if ch.get("title"):
        chart.title = ch["title"]
    chart.width = float(ch.get("width", 16))
    chart.height = float(ch.get("height", 8))
    ws.add_chart(chart, ch.get("anchor", "H2"))
