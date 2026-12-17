"""Doc project -> .docx (python-docx).

Block types: heading, paragraph, list, table, image, page_break, quote, toc.
Paragraph text may be plain `text` or styled `runs`. Named styles from
project["styles"] are applied on top of the built-in Word styles, so headings
stay real headings (navigation pane, TOC) in Word, WPS and LibreOffice.
"""

from __future__ import annotations

import os
from typing import Any, Dict

from . import themes
from .project import PAGE_SIZES
from .units import collect_text, has_rtl, parse_color, resolve_direction, text_direction, to_pt

STYLE_KEYS = {"font", "size", "bold", "italic", "underline", "color", "align", "space_before", "space_after",
              "line_spacing", "indent", "highlight"}


def _lib():
    try:
        import docx  # noqa: F401
    except ImportError as exc:  # pragma: no cover
        raise RuntimeError("缺少 python-docx：pip install -r requirements.txt") from exc
    from docx import Document
    from docx.enum.section import WD_ORIENT
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Pt, RGBColor

    return locals()


class _DocRenderer:
    def __init__(self, project: Dict[str, Any], base_dir: str):
        self.L = _lib()
        self.p = project
        self.base_dir = base_dir
        self.warnings = []
        self.styles = project.get("styles", {})
        self.fonts = themes.system_fonts()
        self.fonts.update(project.get("fonts", {}))
        theme_name = project.get("theme")
        self.theme = themes.resolve(theme_name) if theme_name else None
        # auto: right-to-left when Arabic / Hebrew letters dominate the document
        self.direction = resolve_direction(project.get("direction"), collect_text(project.get("blocks", [])))

    def set_font(self, font_obj, rpr_owner, name):
        font_obj.name = name
        rpr = rpr_owner.get_or_add_rPr()
        rfonts = rpr.find(self.L["qn"]("w:rFonts"))
        if rfonts is None:
            rfonts = self.L["OxmlElement"]("w:rFonts")
            rpr.insert(0, rfonts)
        for attr in ("w:eastAsia", "w:ascii", "w:hAnsi"):
            rfonts.set(self.L["qn"](attr), name)
        # complex-script slot (Arabic / Hebrew): the CJK body fonts have no such letters
        rfonts.set(self.L["qn"]("w:cs"), self.fonts.get("complex") or name)

    # right-to-left -------------------------------------------------------------
    _PPR_AFTER_BIDI = ("w:adjustRightInd", "w:snapToGrid", "w:spacing", "w:ind", "w:contextualSpacing",
                       "w:mirrorIndents", "w:suppressOverlap", "w:jc", "w:textDirection", "w:textAlignment",
                       "w:textboxTightWrap", "w:outlineLvl", "w:divId", "w:cnfStyle", "w:rPr", "w:sectPr",
                       "w:pPrChange")
    _RPR_AFTER_RTL = ("w:cs", "w:em", "w:lang", "w:eastAsianLayout", "w:specVanish", "w:oMath")

    def complex_twins(self, rpr):
        """Word sizes / bolds Arabic and Hebrew with bCs / iCs / szCs, not b / i / sz: copy them over."""
        qn, El = self.L["qn"], self.L["OxmlElement"]
        for base, twin in (("w:b", "w:bCs"), ("w:i", "w:iCs"), ("w:sz", "w:szCs")):
            node = rpr.find(qn(base))
            if node is None or rpr.find(qn(twin)) is not None:
                continue
            copy = El(twin)
            val = node.get(qn("w:val"))
            if val is not None:
                copy.set(qn("w:val"), val)
            node.addnext(copy)

    def mark_direction(self, para):
        """Right-to-left paragraph when its text starts with Arabic / Hebrew letters (or has no letters in
        a right-to-left document): <w:bidi/> on the paragraph, <w:rtl/> on runs holding such letters."""
        qn, El = self.L["qn"], self.L["OxmlElement"]
        text = "".join(r.text for r in para.runs)
        d = text_direction(text)
        if not (d == "rtl" or (d is None and self.direction == "rtl")):
            return
        ppr = para._p.get_or_add_pPr()
        if ppr.find(qn("w:bidi")) is None:
            ppr.insert_element_before(El("w:bidi"), *self._PPR_AFTER_BIDI)
        for run in para.runs:
            if has_rtl(run.text):
                rpr = run._r.get_or_add_rPr()
                if rpr.find(qn("w:rtl")) is None:
                    rpr.insert_element_before(El("w:rtl"), *self._RPR_AFTER_RTL)

    def merged_style(self, block):
        props = {}
        name = block.get("style")
        seen = set()
        chain = []
        while name and name not in seen:
            seen.add(name)
            st = self.styles.get(name)
            if st is None:
                self.warnings.append(f"样式不存在: {name}")
                break
            chain.append(st)
            name = st.get("parent")
        for st in reversed(chain):
            props.update({k: v for k, v in st.items() if k in STYLE_KEYS})
        props.update({k: v for k, v in block.items() if k in STYLE_KEYS})
        return props

    def style_run(self, run, props):
        f = run.font
        if props.get("size"):
            f.size = self.L["Pt"](to_pt(props["size"]))
        if props.get("bold") is not None:
            f.bold = bool(props["bold"])
        if props.get("italic") is not None:
            f.italic = bool(props["italic"])
        if props.get("underline"):
            f.underline = True
        if props.get("color"):
            c = parse_color(props["color"], self.theme["colors"] if self.theme else None)
            f.color.rgb = self.L["RGBColor"](*c)
        if props.get("font"):
            name = self.fonts.get(props["font"], props["font"])
            self.set_font(f, run._r, name)
        rpr = run._r.rPr
        if rpr is not None:
            self.complex_twins(rpr)

    def style_paragraph(self, para, props):
        fmt = para.paragraph_format
        self.mark_direction(para)
        align = {"left": "LEFT", "center": "CENTER", "right": "RIGHT", "justify": "JUSTIFY"}.get(props.get("align"))
        if align:
            para.alignment = getattr(self.L["WD_ALIGN_PARAGRAPH"], align)
        if props.get("space_before") is not None:
            fmt.space_before = self.L["Pt"](to_pt(props["space_before"]))
        if props.get("space_after") is not None:
            fmt.space_after = self.L["Pt"](to_pt(props["space_after"]))
        if props.get("line_spacing"):
            fmt.line_spacing = float(props["line_spacing"])
        if props.get("indent"):
            fmt.first_line_indent = self.L["Pt"](to_pt(props["indent"]))

    def add_runs(self, para, block, props):
        runs = block.get("runs")
        if runs is None:
            runs = [{"text": block.get("text", "")}]
        for r in runs:
            text = str(r.get("text", ""))
            parts = text.split("\n")
            for k, part in enumerate(parts):
                run = para.add_run(part)
                rp = dict(props)
                rp.update({key: v for key, v in r.items() if key in STYLE_KEYS})
                self.style_run(run, rp)
                if k < len(parts) - 1:
                    run.add_break()

    # blocks ------------------------------------------------------------------
    def b_heading(self, doc, b):
        level = int(b.get("level", 1))
        if not 1 <= level <= 9:
            raise ValueError(f"标题级别需在 1-9: {level}")
        para = doc.add_heading("", level=level)
        props = self.merged_style(b)
        if self.theme and "color" not in props:
            props["color"] = "primary"
        props.setdefault("font", "heading")
        self.add_runs(para, b, props)
        self.style_paragraph(para, props)

    def b_paragraph(self, doc, b):
        para = doc.add_paragraph()
        props = self.merged_style(b)
        props.setdefault("font", "body")
        self.add_runs(para, b, props)
        self.style_paragraph(para, props)

    def b_quote(self, doc, b):
        try:
            para = doc.add_paragraph(style="Intense Quote")
        except KeyError:
            para = doc.add_paragraph()
        props = self.merged_style(b)
        props.setdefault("italic", True)
        props.setdefault("font", "body")
        self.add_runs(para, b, props)
        self.style_paragraph(para, props)

    def b_list(self, doc, b):
        ordered = bool(b.get("ordered"))
        props = self.merged_style(b)
        props.setdefault("font", "body")
        for it in b.get("items", []):
            it = it if isinstance(it, dict) else {"text": str(it)}
            level = max(0, min(2, int(it.get("level", 0))))
            base = "List Number" if ordered else "List Bullet"
            style = base if level == 0 else f"{base} {level + 1}"
            try:
                para = doc.add_paragraph(style=style)
            except KeyError:
                para = doc.add_paragraph(style=base)
            self.add_runs(para, it, props)
            self.style_paragraph(para, props)

    def b_table(self, doc, b):
        rows = b.get("rows") or []
        if not rows:
            self.warnings.append("空表格，已跳过")
            return
        ncols = max(len(r) for r in rows)
        table = doc.add_table(rows=len(rows), cols=ncols)
        try:
            table.style = b.get("table_style", "Table Grid")
        except (KeyError, ValueError):
            self.warnings.append(f"表格样式不存在: {b.get('table_style')}")
        table.alignment = self.L["WD_TABLE_ALIGNMENT"].CENTER
        if self.direction == "rtl":  # first column on the right
            tblpr = table._tbl.tblPr
            tblpr.insert_element_before(self.L["OxmlElement"]("w:bidiVisual"),
                                        "w:tblStyleRowBandSize", "w:tblStyleColBandSize", "w:tblW", "w:jc",
                                        "w:tblCellSpacing", "w:tblInd", "w:tblBorders", "w:shd", "w:tblLayout",
                                        "w:tblCellMar", "w:tblLook", "w:tblCaption", "w:tblDescription",
                                        "w:tblPrChange")
        header = b.get("header", True)
        size = b.get("size")
        head_fill = None
        if header:
            c = parse_color(b.get("header_fill", "primary" if self.theme else "#1F4E8C"),
                            self.theme["colors"] if self.theme else None)
            head_fill = "%02X%02X%02X" % c
        for r, row in enumerate(rows):
            for c in range(ncols):
                cell = table.cell(r, c)
                val = row[c] if c < len(row) else ""
                cell.text = ""
                para = cell.paragraphs[0]
                run = para.add_run("" if val is None else str(val))
                props = {"font": "body"}
                if size:
                    props["size"] = size
                if header and r == 0:
                    props.update(bold=True, color="#FFFFFF")
                    shd = self.L["OxmlElement"]("w:shd")
                    shd.set(self.L["qn"]("w:val"), "clear")
                    shd.set(self.L["qn"]("w:color"), "auto")
                    shd.set(self.L["qn"]("w:fill"), head_fill)
                    cell._tc.get_or_add_tcPr().append(shd)
                self.style_run(run, props)
                self.mark_direction(para)
        widths = b.get("col_widths")
        if widths and len(widths) == ncols:
            for c, wv in enumerate(widths):
                for r in range(len(rows)):
                    table.cell(r, c).width = self.L["Pt"](to_pt(wv))
        if b.get("caption"):
            cap = doc.add_paragraph()
            self.add_runs(cap, {"text": b["caption"]}, {"size": 9, "italic": True, "font": "body"})
            self.style_paragraph(cap, {"align": "center"})

    def b_image(self, doc, b):
        path = str(b.get("path", ""))
        full = path if os.path.isabs(path) else os.path.join(self.base_dir, path)
        if not os.path.isfile(full):
            self.warnings.append(f"图片不存在，已跳过: {path}")
            return
        width = b.get("width")
        doc.add_picture(full, width=self.L["Pt"](to_pt(width)) if width else None)
        doc.paragraphs[-1].alignment = self.L["WD_ALIGN_PARAGRAPH"].CENTER
        if b.get("caption"):
            cap = doc.add_paragraph()
            self.add_runs(cap, {"text": b["caption"]}, {"size": 9, "italic": True, "font": "body"})
            self.style_paragraph(cap, {"align": "center"})

    def b_page_break(self, doc, b):
        doc.add_paragraph().add_run().add_break(self.L["WD_BREAK"].PAGE)

    def b_toc(self, doc, b):
        """Inserts a TOC field; Word / WPS fill it on open (F9), LibreOffice via Tools > Update."""
        para = doc.add_paragraph()
        run = para.add_run()
        qn, El = self.L["qn"], self.L["OxmlElement"]
        begin = El("w:fldChar")
        begin.set(qn("w:fldCharType"), "begin")
        instr = El("w:instrText")
        instr.set(qn("xml:space"), "preserve")
        instr.text = f'TOC \\o "1-{int(b.get("levels", 3))}" \\h \\z \\u'
        sep = El("w:fldChar")
        sep.set(qn("w:fldCharType"), "separate")
        hint = El("w:t")
        hint.text = b.get("placeholder", "（打开文档后右键“更新域”生成目录）")
        end = El("w:fldChar")
        end.set(qn("w:fldCharType"), "end")
        for node in (begin, instr, sep, hint, end):
            run._r.append(node)

    def render(self, out_path):
        L = self.L
        doc = L["Document"]()
        page = self.p.get("page", {})
        size = PAGE_SIZES.get(str(page.get("size", "a4")).lower(), PAGE_SIZES["a4"])
        sec = doc.sections[0]
        w, h = size
        if page.get("orientation") == "landscape":
            sec.orientation = L["WD_ORIENT"].LANDSCAPE
            w, h = h, w
        sec.page_width, sec.page_height = L["Pt"](w), L["Pt"](h)
        m = page.get("margins", "2.54cm")
        margins = m if isinstance(m, list) else [m] * 4  # top right bottom left
        sec.top_margin, sec.right_margin, sec.bottom_margin, sec.left_margin = (L["Pt"](to_pt(v)) for v in margins)
        normal = doc.styles["Normal"]
        normal.font.size = L["Pt"](to_pt(self.p.get("base_size", 11)))
        self.set_font(normal.font, normal.element, self.fonts["body"])
        for lvl in range(1, 4):
            try:
                hs = doc.styles[f"Heading {lvl}"]
                self.set_font(hs.font, hs.element, self.fonts["heading"])
            except KeyError:
                pass
        for st in doc.styles.element.findall(L["qn"]("w:style")):
            rpr = st.find(L["qn"]("w:rPr"))
            if rpr is not None:
                self.complex_twins(rpr)
        handlers = {"heading": self.b_heading, "paragraph": self.b_paragraph, "list": self.b_list,
                    "table": self.b_table, "image": self.b_image, "page_break": self.b_page_break,
                    "quote": self.b_quote, "toc": self.b_toc}
        for i, b in enumerate(self.p.get("blocks", [])):
            t = b.get("type", "paragraph")
            if t not in handlers:
                raise ValueError(f"第 {i} 个块类型未知: {t!r}；可用: {', '.join(handlers)}")
            handlers[t](doc, b)
        core = doc.core_properties
        core.title = self.p.get("title", "")
        core.author = self.p.get("meta", {}).get("author", "")
        os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
        doc.save(out_path)
        return {"blocks": len(self.p.get("blocks", [])), "warnings": self.warnings}


def render(project, out_path, base_dir="."):
    return _DocRenderer(project, base_dir).render(out_path)
