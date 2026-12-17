"""Read existing .docx / .xlsx / .pptx files, and fill {{placeholders}} in them.

Pure Python, nothing is opened in an office application, and source files are
never modified in place: `fill` always writes to a new output path.
"""

from __future__ import annotations

import os
import re
from typing import Any, Dict, List

PLACEHOLDER = re.compile(r"\{\{\s*([^{}\s]+)\s*\}\}")


def kind_of(path: str) -> str:
    ext = os.path.splitext(path)[1].lower()
    if ext in (".docx", ".docm", ".dotx"):
        return "docx"
    if ext in (".xlsx", ".xlsm", ".xltx"):
        return "xlsx"
    if ext in (".pptx", ".pptm", ".potx"):
        return "pptx"
    raise ValueError(f"只支持 .docx / .xlsx / .pptx，收到 {ext or '无扩展名'}；"
                     "旧格式(.doc/.xls/.ppt/.wps/.et/.dps)请先 export 成新格式")


LEGACY = {".doc": ".docx", ".wps": ".docx", ".rtf": ".docx", ".odt": ".docx",
          ".xls": ".xlsx", ".et": ".xlsx", ".ods": ".xlsx", ".csv": ".xlsx",
          ".ppt": ".pptx", ".dps": ".pptx", ".odp": ".pptx"}


def inspect(path: str, max_rows: int = 50, via: str = "auto") -> Dict[str, Any]:
    if not os.path.isfile(path):
        raise FileNotFoundError(path)
    ext = os.path.splitext(path)[1].lower()
    if ext in LEGACY:
        # old / WPS-native format: convert a temporary copy first, the original stays untouched
        import tempfile

        from . import platforms

        with tempfile.TemporaryDirectory(prefix="officekit-inspect-") as tmp:
            modern = os.path.join(tmp, "converted" + LEGACY[ext])
            conv = platforms.convert(path, modern, "libreoffice" if via == "auto" else via)
            info = inspect(modern, max_rows)
            info["converted_from"] = ext
            info["converted_via"] = conv["via"]
            return info
    k = kind_of(path)
    if k == "docx":
        return _inspect_docx(path)
    if k == "xlsx":
        return _inspect_xlsx(path, max_rows)
    return _inspect_pptx(path)


def _inspect_docx(path):
    from docx import Document

    doc = Document(path)
    blocks: List[Dict[str, Any]] = []
    body = doc.element.body
    tables = iter(doc.tables)
    paras = iter(doc.paragraphs)
    for child in body.iterchildren():
        tag = child.tag.rsplit("}", 1)[-1]
        if tag == "p":
            p = next(paras)
            text = p.text
            style = p.style.name if p.style is not None else ""
            if not text.strip():
                continue
            item = {"type": "paragraph", "text": text}
            m = re.match(r"Heading (\d)", style or "")
            if m:
                item = {"type": "heading", "level": int(m.group(1)), "text": text}
            elif style and style.startswith("List"):
                item["type"] = "list_item"
            if style and style not in ("Normal",):
                item["style"] = style
            blocks.append(item)
        elif tag == "tbl":
            t = next(tables)
            blocks.append({"type": "table", "rows": [[c.text for c in row.cells] for row in t.rows]})
    return {
        "kind": "docx",
        "title": doc.core_properties.title,
        "paragraphs": sum(1 for b in blocks if b["type"] != "table"),
        "tables": len(doc.tables),
        "images": len(doc.inline_shapes),
        "placeholders": sorted(set(PLACEHOLDER.findall("\n".join(_docx_texts(doc))))),
        "blocks": blocks,
    }


def _inspect_xlsx(path, max_rows):
    from openpyxl import load_workbook

    wb = load_workbook(path, data_only=False)
    sheets = []
    placeholders = set()
    for ws in wb.worksheets:
        rows = []
        for r, row in enumerate(ws.iter_rows(values_only=True)):
            if r >= max_rows:
                break
            vals = ["" if v is None else v for v in row]
            rows.append(vals)
            for v in vals:
                if isinstance(v, str):
                    placeholders.update(PLACEHOLDER.findall(v))
        sheets.append({
            "name": ws.title, "dimensions": ws.dimensions, "max_row": ws.max_row, "max_column": ws.max_column,
            "merged": [str(m) for m in ws.merged_cells.ranges], "rows": rows,
            "truncated": ws.max_row > max_rows,
        })
    return {"kind": "xlsx", "sheets": sheets, "placeholders": sorted(placeholders)}


def _inspect_pptx(path):
    from pptx import Presentation
    from pptx.util import Emu

    prs = Presentation(path)
    slides = []
    placeholders = set()
    for i, slide in enumerate(prs.slides):
        shapes = []
        for sh in slide.shapes:
            info = {"name": sh.name, "kind": str(sh.shape_type).split(".")[-1].split(" ")[0] if sh.shape_type else "?",
                    "box": [round(Emu(v).pt, 1) if v is not None else None
                            for v in (sh.left, sh.top, sh.width, sh.height)]}
            if sh.has_text_frame and sh.text_frame.text.strip():
                info["text"] = sh.text_frame.text
                placeholders.update(PLACEHOLDER.findall(sh.text_frame.text))
            if getattr(sh, "has_table", False) and sh.has_table:
                info["table"] = [[c.text for c in row.cells] for row in sh.table.rows]
            if getattr(sh, "has_chart", False) and sh.has_chart:
                info["chart"] = str(sh.chart.chart_type).split(".")[-1].split(" ")[0]
            shapes.append(info)
        notes = slide.notes_slide.notes_text_frame.text if slide.has_notes_slide else ""
        slides.append({"index": i + 1, "shapes": shapes, "notes": notes})
    return {"kind": "pptx", "size": [round(Emu(prs.slide_width).pt), round(Emu(prs.slide_height).pt)],
            "slides": slides, "placeholders": sorted(placeholders)}


def _docx_texts(doc):
    for p in _docx_paragraphs(doc):
        yield p.text


def _docx_paragraphs(doc):
    yield from doc.paragraphs
    for t in doc.tables:
        for row in t.rows:
            for cell in row.cells:
                yield from cell.paragraphs
    for sec in doc.sections:
        for part in (sec.header, sec.footer):
            yield from part.paragraphs


# ── fill ────────────────────────────────────────────────────────────────────
def _replace_in_runs(runs, data, missing) -> int:
    """Replace placeholders that may be split across runs; keeps the first run's formatting."""
    texts = [r.text for r in runs]
    joined = "".join(texts)
    if "{{" not in joined:
        return 0
    count = 0
    # character -> run index
    owner = [i for i, t in enumerate(texts) for _ in t]
    pieces = list(texts)
    for m in reversed(list(PLACEHOLDER.finditer(joined))):
        key = m.group(1)
        if key not in data:
            missing.add(key)
            continue
        start, end = m.span()
        first, last = owner[start], owner[end - 1]
        # offsets inside first / last run
        off_first = start - sum(len(t) for t in texts[:first])
        off_last = end - sum(len(t) for t in texts[:last])
        value = str(data[key])
        if first == last:
            pieces[first] = pieces[first][:off_first] + value + pieces[first][off_last:]
        else:
            pieces[first] = pieces[first][:off_first] + value
            for k in range(first + 1, last):
                pieces[k] = ""
            pieces[last] = pieces[last][off_last:]
        texts = [t for t in pieces]  # keep offsets consistent for earlier matches
        joined = "".join(texts)
        owner = [i for i, t in enumerate(texts) for _ in t]
        count += 1
    for r, t in zip(runs, pieces):
        if r.text != t:
            r.text = t
    return count


def fill(src: str, out: str, data: Dict[str, Any], overwrite: bool = False) -> Dict[str, Any]:
    if os.path.abspath(src) == os.path.abspath(out):
        raise ValueError("输出路径不能与模板相同（模板不做原地修改）")
    if os.path.exists(out) and not overwrite:
        raise FileExistsError(f"输出已存在: {out}（加 --overwrite 覆盖）")
    k = kind_of(src)
    if kind_of(out) != k:
        raise ValueError("输出扩展名必须与模板一致")
    missing: set = set()
    count = 0
    if k == "docx":
        from docx import Document

        doc = Document(src)
        for p in _docx_paragraphs(doc):
            count += _replace_in_runs(p.runs, data, missing)
        doc.save(out)
    elif k == "pptx":
        from pptx import Presentation

        prs = Presentation(src)
        for slide in prs.slides:
            for sh in slide.shapes:
                frames = []
                if sh.has_text_frame:
                    frames.append(sh.text_frame)
                if getattr(sh, "has_table", False) and sh.has_table:
                    frames.extend(c.text_frame for row in sh.table.rows for c in row.cells)
                for tf in frames:
                    for p in tf.paragraphs:
                        count += _replace_in_runs(p.runs, data, missing)
        prs.save(out)
    else:
        from openpyxl import load_workbook

        wb = load_workbook(src)
        for ws in wb.worksheets:
            for row in ws.iter_rows():
                for c in row:
                    if isinstance(c.value, str) and "{{" in c.value:
                        whole = PLACEHOLDER.fullmatch(c.value.strip())
                        if whole and whole.group(1) in data:
                            c.value = data[whole.group(1)]  # keep numbers numeric
                            count += 1
                            continue

                        def sub(m):
                            nonlocal count
                            if m.group(1) in data:
                                count += 1
                                return str(data[m.group(1)])
                            missing.add(m.group(1))
                            return m.group(0)

                        c.value = PLACEHOLDER.sub(sub, c.value)
        wb.save(out)
    return {"output": os.path.abspath(out), "replaced": count, "missing": sorted(missing)}
