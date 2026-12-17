"""Editing operations on project dicts. The CLI wraps each one in load / save-with-history."""

from __future__ import annotations

import copy
from typing import Any, Dict, List, Optional

from . import deck as deckmod
from .render_docx import STYLE_KEYS
from .render_xlsx import CELL_KEYS, cell_spec
from .units import coerce_scalar, index_to_col, iter_range, normalize_cell, split_cell, split_range


def _need(project, kind):
    if project.get("kind") != kind:
        raise ValueError(f"这个命令只用于 {kind} 项目，当前是 {project.get('kind')}")


def _index(seq: List[Any], i: int, what: str) -> int:
    n = len(seq)
    j = i + n if i < 0 else i
    if not 0 <= j < n:
        raise IndexError(f"{what}索引越界: {i}（共 {n} 个，从 0 开始）")
    return j


def _insert(seq: List[Any], item: Any, at: Optional[int]) -> int:
    if at is None or at >= len(seq):
        seq.append(item)
        return len(seq) - 1
    at = max(0, at if at >= 0 else len(seq) + at)
    seq.insert(at, item)
    return at


# ── doc ─────────────────────────────────────────────────────────────────────
def doc_add(project, block: Dict[str, Any], at: Optional[int] = None) -> Dict[str, Any]:
    _need(project, "doc")
    if not isinstance(block, dict) or "type" not in block:
        raise ValueError("块必须是带 type 的对象")
    idx = _insert(project.setdefault("blocks", []), block, at)
    return {"index": idx, "block": block}


def doc_remove(project, index: int):
    _need(project, "doc")
    blocks = project["blocks"]
    return {"removed": blocks.pop(_index(blocks, index, "块"))}


def doc_move(project, src: int, dst: int):
    _need(project, "doc")
    blocks = project["blocks"]
    item = blocks.pop(_index(blocks, src, "块"))
    pos = _insert(blocks, item, dst)
    return {"moved_to": pos}


def doc_set(project, index: int, patch: Dict[str, Any]):
    _need(project, "doc")
    blocks = project["blocks"]
    b = blocks[_index(blocks, index, "块")]
    b.update(patch)
    if "text" in patch:
        b.pop("runs", None)
    return {"index": index, "block": b}


def doc_replace(project, find: str, repl: str) -> Dict[str, Any]:
    _need(project, "doc")
    if not find:
        raise ValueError("查找内容不能为空")
    hits = []

    def sub(obj, path):
        n = 0
        if isinstance(obj, dict):
            for k in ("text",):
                if isinstance(obj.get(k), str) and find in obj[k]:
                    n += obj[k].count(find)
                    obj[k] = obj[k].replace(find, repl)
            for k in ("runs", "items", "rows"):
                if isinstance(obj.get(k), list):
                    n += sub(obj[k], path + [k])
        elif isinstance(obj, list):
            for i, v in enumerate(obj):
                if isinstance(v, str) and find in v:
                    n += v.count(find)
                    obj[i] = v.replace(find, repl)
                else:
                    n += sub(v, path + [i])
        return n

    for i, b in enumerate(project["blocks"]):
        n = sub(b, [i])
        if n:
            hits.append({"index": i, "count": n})
    return {"replaced": sum(h["count"] for h in hits), "blocks": hits}


def style_set(project, name: str, props: Dict[str, Any]):
    _need(project, "doc")
    bad = set(props) - STYLE_KEYS - {"parent"}
    if bad:
        raise ValueError(f"样式属性未知: {sorted(bad)}；可用: {sorted(STYLE_KEYS | {'parent'})}")
    st = project.setdefault("styles", {}).setdefault(name, {})
    st.update(props)
    return {"style": name, "props": st}


def style_remove(project, name: str):
    _need(project, "doc")
    styles = project.get("styles", {})
    if name not in styles:
        raise KeyError(f"样式不存在: {name}")
    users = [i for i, b in enumerate(project["blocks"]) if b.get("style") == name]
    if users:
        raise ValueError(f"样式 {name} 仍被第 {users} 个块使用")
    return {"removed": name, "props": styles.pop(name)}


# ── sheet ───────────────────────────────────────────────────────────────────
def _sheet(project, ref) -> Dict[str, Any]:
    _need(project, "sheet")
    sheets = project["sheets"]
    if isinstance(ref, int) or (isinstance(ref, str) and ref.lstrip("-").isdigit()):
        return sheets[_index(sheets, int(ref), "工作表")]
    for s in sheets:
        if s.get("name") == ref:
            return s
    raise KeyError(f"工作表不存在: {ref}；现有: {[s.get('name') for s in sheets]}")


def sheet_add(project, name: str, at: Optional[int] = None):
    _need(project, "sheet")
    if any(s.get("name") == name for s in project["sheets"]):
        raise ValueError(f"工作表已存在: {name}")
    if len(name) > 31 or any(ch in name for ch in "[]:*?/\\"):
        raise ValueError("工作表名最长 31 字，且不能含 [ ] : * ? / \\")
    idx = _insert(project["sheets"], {"name": name, "cells": {}}, at)
    return {"index": idx, "name": name}


def sheet_remove(project, ref):
    s = _sheet(project, ref)
    if len(project["sheets"]) == 1:
        raise ValueError("至少要保留一个工作表")
    project["sheets"].remove(s)
    return {"removed": s.get("name")}


def sheet_rename(project, ref, name):
    s = _sheet(project, ref)
    if any(o.get("name") == name for o in project["sheets"] if o is not s):
        raise ValueError(f"工作表已存在: {name}")
    old, s["name"] = s.get("name"), name
    return {"from": old, "to": name}


def cell_set(project, sheet, ref: str, value: Any, props: Dict[str, Any] | None = None):
    s = _sheet(project, sheet)
    ref = normalize_cell(ref)
    cells = s.setdefault("cells", {})
    spec = dict(cell_spec(cells.get(ref, {})) if ref in cells else {})
    if value is not None:
        v = coerce_scalar(value)
        spec.pop("v", None)
        spec.pop("f", None)
        if isinstance(v, str) and v.startswith("="):
            spec["f"] = v
        else:
            spec["v"] = v
    for k, v in (props or {}).items():
        if k not in CELL_KEYS:
            raise ValueError(f"单元格属性未知: {k}；可用: {sorted(CELL_KEYS)}")
        spec[k] = coerce_scalar(v) if isinstance(v, str) and k not in ("fmt", "color", "fill", "font") else v
    cells[ref] = spec
    return {"sheet": s["name"], "ref": ref, "cell": spec}


def cell_get(project, sheet, ref: str):
    s = _sheet(project, sheet)
    ref = normalize_cell(ref)
    raw = s.get("cells", {}).get(ref)
    return {"sheet": s["name"], "ref": ref, "cell": cell_spec(raw) if raw is not None else None}


def range_set(project, sheet, start: str, rows: List[List[Any]]):
    s = _sheet(project, sheet)
    if not isinstance(rows, list) or not all(isinstance(r, list) for r in rows):
        raise ValueError("数据必须是二维数组，如 [[\"地区\",\"销量\"],[\"华东\",120]]")
    r0, c0 = split_cell(start)
    cells = s.setdefault("cells", {})
    n = 0
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            ref = f"{index_to_col(c0 + j)}{r0 + i}"
            if v is None:
                cells.pop(ref, None)
                continue
            cells[ref] = {"f": v} if isinstance(v, str) and v.startswith("=") else {"v": v}
            n += 1
    end = f"{index_to_col(c0 + max(len(r) for r in rows) - 1)}{r0 + len(rows) - 1}" if rows else start
    return {"sheet": s["name"], "range": f"{normalize_cell(start)}:{end}", "cells": n}


def range_format(project, sheet, rng: str, props: Dict[str, Any]):
    s = _sheet(project, sheet)
    bad = set(props) - (CELL_KEYS - {"v", "f"})
    if bad:
        raise ValueError(f"格式属性未知: {sorted(bad)}")
    cells = s.setdefault("cells", {})
    n = 0
    for ref in iter_range(rng):
        spec = dict(cell_spec(cells[ref])) if ref in cells else {}
        spec.update(props)
        cells[ref] = spec
        n += 1
    return {"sheet": s["name"], "range": rng, "cells": n}


def sheet_merge(project, sheet, rng: str):
    s = _sheet(project, sheet)
    split_range(rng)
    s.setdefault("merges", []).append(rng.upper())
    return {"sheet": s["name"], "merged": rng.upper()}


def sheet_layout(project, sheet, widths=None, heights=None, freeze=None, filt=None):
    s = _sheet(project, sheet)
    if widths:
        s.setdefault("widths", {}).update({k.upper(): float(v) for k, v in widths.items()})
    if heights:
        s.setdefault("heights", {}).update({str(k): float(v) for k, v in heights.items()})
    if freeze:
        s["freeze"] = normalize_cell(freeze)
    if filt:
        split_range(filt)
        s["filter"] = filt.upper()
    return {"sheet": s["name"], "widths": s.get("widths"), "heights": s.get("heights"),
            "freeze": s.get("freeze"), "filter": s.get("filter")}


def sheet_chart(project, sheet, chart: Dict[str, Any]):
    s = _sheet(project, sheet)
    if "data" not in chart:
        raise ValueError("图表需要 data 区域，如 B1:C8")
    split_range(chart["data"])
    s.setdefault("charts", []).append(chart)
    return {"sheet": s["name"], "charts": len(s["charts"])}


# ── deck ────────────────────────────────────────────────────────────────────
def slide_add(project, slide: Dict[str, Any], at: Optional[int] = None):
    _need(project, "deck")
    if slide.get("layout") and slide["layout"] not in deckmod.LAYOUTS:
        raise ValueError(f"未知版式: {slide['layout']}；可用: {', '.join(deckmod.LAYOUTS)}")
    idx = _insert(project.setdefault("slides", []), slide, at)
    return {"index": idx, "slide": slide}


def slide_remove(project, index: int):
    _need(project, "deck")
    return {"removed": project["slides"].pop(_index(project["slides"], index, "幻灯片"))}


def slide_move(project, src: int, dst: int):
    _need(project, "deck")
    slides = project["slides"]
    item = slides.pop(_index(slides, src, "幻灯片"))
    return {"moved_to": _insert(slides, item, dst)}


def slide_duplicate(project, index: int):
    _need(project, "deck")
    slides = project["slides"]
    i = _index(slides, index, "幻灯片")
    slides.insert(i + 1, copy.deepcopy(slides[i]))
    return {"index": i + 1}


def slide_set(project, index: int, patch: Dict[str, Any]):
    _need(project, "deck")
    slides = project["slides"]
    s = slides[_index(slides, index, "幻灯片")]
    for k, v in patch.items():
        if v is None:
            s.pop(k, None)
        else:
            s[k] = v
    return {"index": index, "slide": s}


def element_add(project, index: int, element: Dict[str, Any]):
    _need(project, "deck")
    slides = project["slides"]
    s = slides[_index(slides, index, "幻灯片")]
    t = element.get("type", "text")
    if t not in deckmod.PRIMITIVES and t not in deckmod.COMPONENTS:
        raise ValueError(f"未知元素类型: {t}")
    s.setdefault("elements", []).append(element)
    return {"slide": index, "element_index": len(s["elements"]) - 1}


def element_remove(project, index: int, element_index: int):
    _need(project, "deck")
    slides = project["slides"]
    s = slides[_index(slides, index, "幻灯片")]
    els = s.get("elements", [])
    return {"removed": els.pop(_index(els, element_index, "元素"))}
