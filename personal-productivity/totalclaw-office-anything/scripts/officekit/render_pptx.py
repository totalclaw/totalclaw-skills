"""Deck project -> .pptx (python-pptx). Works without any office suite installed."""

from __future__ import annotations

import os
from typing import Any, Dict

from . import deck as deckmod
from .units import text_direction

ALIGN = {"left": 1, "center": 2, "right": 3, "justify": 4}
VALIGN = {"top": 1, "middle": 3, "bottom": 4}


def _lib():
    try:
        import pptx  # noqa: F401
    except ImportError as exc:  # pragma: no cover - environment dependent
        raise RuntimeError("缺少 python-pptx：pip install -r requirements.txt") from exc
    from pptx import Presentation
    from pptx.chart.data import CategoryChartData
    from pptx.dml.color import RGBColor
    from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
    from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
    from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
    from pptx.oxml.ns import qn
    from pptx.util import Pt

    return locals()


class _Renderer:
    def __init__(self, prepared: Dict[str, Any], base_dir: str):
        self.L = _lib()
        self.theme = prepared["theme"]
        self.cv = prepared["canvas"]
        self.prepared = prepared
        self.base_dir = base_dir
        self.warnings = []

    # colours / fonts ---------------------------------------------------------
    def rgb(self, value, default=None):
        c = deckmod.resolve_color(self.theme, value, default)
        return self.L["RGBColor"](*c) if c else None

    def font_name(self, role):
        fonts = self.theme["fonts"]
        return fonts.get(role or "body", role or fonts["body"])

    def style_run(self, run, el, size, color, bold=None, italic=None, font=None):
        f = run.font
        f.size = self.L["Pt"](size)
        rgb = self.rgb(color)
        if rgb is not None:
            f.color.rgb = rgb
        if bold:
            f.bold = True
        if italic:
            f.italic = True
        if el.get("underline"):
            f.underline = True
        name = self.font_name(font or el.get("font", "body"))
        f.name = name
        # East-Asian and complex-script slots too, otherwise CJK falls back to the theme font.
        rpr = run._r.get_or_add_rPr()
        qn = self.L["qn"]
        anchor = rpr.find(qn("a:latin"))
        complex_font = self.theme["fonts"].get("complex") or name
        for tag in ("a:ea", "a:cs"):
            node = rpr.find(qn(tag))
            if node is None:
                from lxml import etree

                node = etree.SubElement(rpr, qn(tag))
                if anchor is not None:
                    anchor.addnext(node)
                anchor = node
            node.set("typeface", complex_font if tag == "a:cs" else name)

    @staticmethod
    def para_direction(p, text, el, align):
        """Mark a paragraph right-to-left when its own text is (or, in an RTL deck, when it has no
        letters at all); an Arabic paragraph in a left-to-right deck is also right-aligned."""
        d = text_direction(text)
        rtl = d == "rtl" or (d is None and el.get("dir") == "rtl")
        if rtl:
            p._p.get_or_add_pPr().set("rtl", "1")
            if el.get("dir") != "rtl":  # deck alignment was not mirrored for this element
                align = {"left": "right", "right": "left"}.get(align, align)
        return align

    # text --------------------------------------------------------------------
    def fill_text(self, tf, el, default_color="ink"):
        L = self.L
        tf.word_wrap = el.get("wrap", True)
        tf.auto_size = L["MSO_AUTO_SIZE"].NONE
        m = float(el.get("padding", 0 if el.get("type") == "text" else 6))
        tf.margin_left = tf.margin_right = L["Pt"](m)
        tf.margin_top = tf.margin_bottom = L["Pt"](min(m, 4))
        tf.vertical_anchor = VALIGN.get(el.get("valign", "top"), 1)
        size = float(el.get("size", self.theme["scale"]["body"]))
        color = el.get("color", default_color)
        spacing = el.get("line_spacing")
        runs = el.get("runs")
        paragraphs = []
        if runs:  # [{"text", "color", "bold", ...}] ; "\n" inside text starts a new paragraph
            cur = []
            for r in runs:
                pieces = str(r.get("text", "")).split("\n")
                for k, piece in enumerate(pieces):
                    if k > 0:
                        paragraphs.append(cur)
                        cur = []
                    cur.append(dict(r, text=piece))
            paragraphs.append(cur)
        else:
            paragraphs = [[{"text": line}] for line in str(el.get("text", "")).split("\n")]
        for pi, para_runs in enumerate(paragraphs):
            p = tf.paragraphs[0] if pi == 0 else tf.add_paragraph()
            align = self.para_direction(p, "".join(str(r.get("text", "")) for r in para_runs), el,
                                        el.get("align", "left"))
            p.alignment = ALIGN.get(align, 1)
            if spacing:
                p.line_spacing = float(spacing)
            for r in para_runs:
                if r.get("text", "") == "" and len(para_runs) > 1:
                    continue
                run = p.add_run()
                run.text = str(r.get("text", ""))
                self.style_run(run, el, float(r.get("size", size)), r.get("color", color),
                               bold=r.get("bold", el.get("bold")), italic=r.get("italic", el.get("italic")),
                               font=r.get("font"))

    # primitives --------------------------------------------------------------
    def emu(self, v):
        return self.L["Pt"](v)

    def draw_text(self, slide, el):
        x, y, w, h = el["box"]
        tb = slide.shapes.add_textbox(self.emu(x), self.emu(y), self.emu(w), self.emu(h))
        if el.get("fill"):
            tb.fill.solid()
            tb.fill.fore_color.rgb = self.rgb(el["fill"])
        self.fill_text(tb.text_frame, el)
        return tb

    def draw_shape(self, slide, el):
        L = self.L
        x, y, w, h = el["box"]
        kind = el.get("shape", "rect")
        if kind == "line":
            x0, x1 = (x + w, x) if el.get("flip_h") else (x, x + w)
            conn = slide.shapes.add_connector(L["MSO_CONNECTOR"].STRAIGHT, self.emu(x0), self.emu(y),
                                              self.emu(x1), self.emu(y + h))
            conn.line.color.rgb = self.rgb(el.get("line") or el.get("fill") or "line")
            conn.line.width = self.emu(float(el.get("line_width", 1.5)))
            return conn
        shapes = {
            "rect": L["MSO_SHAPE"].RECTANGLE, "round": L["MSO_SHAPE"].ROUNDED_RECTANGLE,
            "ellipse": L["MSO_SHAPE"].OVAL, "arrow": L["MSO_SHAPE"].RIGHT_ARROW,
            "chevron": L["MSO_SHAPE"].CHEVRON, "triangle": L["MSO_SHAPE"].ISOSCELES_TRIANGLE,
            "pentagon": L["MSO_SHAPE"].PENTAGON,
        }
        if kind not in shapes:
            raise deckmod.DeckError(f"未知形状: {kind!r}；可用: line, {', '.join(shapes)}")
        sp = slide.shapes.add_shape(shapes[kind], self.emu(x), self.emu(y), self.emu(w), self.emu(h))
        if el.get("flip_h"):  # right-to-left deck: arrows / chevrons point left
            sp._element.spPr.get_or_add_xfrm().set("flipH", "1")
        if kind == "round":
            try:
                sp.adjustments[0] = max(0.0, min(0.5, float(el.get("radius", 0.1))))
            except (IndexError, ValueError):
                pass
        if el.get("fill"):
            sp.fill.solid()
            sp.fill.fore_color.rgb = self.rgb(el["fill"])
        else:
            sp.fill.background()
        if el.get("line"):
            sp.line.color.rgb = self.rgb(el["line"])
            sp.line.width = self.emu(float(el.get("line_width", 1)))
        else:
            sp.line.fill.background()
        sp.shadow.inherit = False
        # Drop the default <p:style> (theme shadow / outline / white font refs) so the shape
        # looks the same in PowerPoint, WPS, Keynote and LibreOffice.
        style = sp._element.find(self.L["qn"]("p:style"))
        if style is not None:
            sp._element.remove(style)
        if el.get("text"):
            self.fill_text(sp.text_frame, dict(el, valign=el.get("valign", "middle"), align=el.get("align", "center")),
                           default_color="on_primary" if el.get("fill") else "ink")
        return sp

    def draw_image(self, slide, el):
        x, y, w, h = el["box"]
        path = el.get("path", "")
        full = path if os.path.isabs(path) else os.path.join(self.base_dir, path)
        if not os.path.isfile(full):
            self.warnings.append(f"图片不存在，已跳过: {path}")
            return None
        fit = el.get("fit", "contain")
        try:
            from PIL import Image

            with Image.open(full) as im:
                iw, ih = im.size
        except Exception:  # noqa: BLE001 - unreadable image -> stretch into the box
            iw = ih = 0
            fit = "stretch"
        if fit == "contain" and iw and ih:
            scale = min(w / iw, h / ih)
            nw, nh = iw * scale, ih * scale
            pic = slide.shapes.add_picture(full, self.emu(x + (w - nw) / 2), self.emu(y + (h - nh) / 2),
                                           self.emu(nw), self.emu(nh))
        else:
            pic = slide.shapes.add_picture(full, self.emu(x), self.emu(y), self.emu(w), self.emu(h))
            if fit == "cover" and iw and ih:
                box_r, img_r = w / h, iw / ih
                if img_r > box_r:  # too wide: crop left/right
                    cut = (1 - box_r / img_r) / 2
                    pic.crop_left = pic.crop_right = cut
                else:
                    cut = (1 - img_r / box_r) / 2
                    pic.crop_top = pic.crop_bottom = cut
        return pic

    def draw_table(self, slide, el):
        rows = el.get("rows") or []
        if not rows:
            self.warnings.append("空表格，已跳过")
            return None
        ncols = max(len(r) for r in rows)
        x, y, w, h = el["box"]
        size = float(el.get("size", min(self.theme["scale"]["body"] - 2, 16)))
        row_h = float(el.get("row_height", max(size * 2.0, min(h / len(rows), size * 3))))
        frame = slide.shapes.add_table(len(rows), ncols, self.emu(x), self.emu(y), self.emu(w),
                                       self.emu(row_h * len(rows)))
        table = frame.table
        rtl_table = el.get("dir") == "rtl"
        if rtl_table:  # first column on the right
            frame._element.graphic.graphicData.tbl.tblPr.set("rtl", "1")
        header = el.get("header", True)
        table.first_row = bool(header)
        table.horz_banding = False
        widths = el.get("col_widths")
        if widths and len(widths) == ncols:
            total = float(sum(widths))
            for i, cw in enumerate(widths):
                table.columns[i].width = self.emu(w * float(cw) / total)
        for r in range(len(rows)):
            table.rows[r].height = self.emu(row_h)
        head_fill = el.get("header_fill", "primary")
        zebra = el.get("zebra", True)
        aligns = el.get("align")
        for r, row in enumerate(rows):
            for c in range(ncols):
                val = row[c] if c < len(row) else ""
                cell = table.cell(r, c)
                is_head = header and r == 0
                cell.fill.solid()
                if is_head:
                    cell.fill.fore_color.rgb = self.rgb(head_fill)
                elif zebra and r % 2 == 0:
                    cell.fill.fore_color.rgb = self.rgb("surface")
                else:
                    cell.fill.fore_color.rgb = self.rgb("background")
                cell.margin_left = cell.margin_right = self.emu(6)
                cell.margin_top = cell.margin_bottom = self.emu(2)
                cell.vertical_anchor = 3
                align = (aligns[c] if isinstance(aligns, list) and c < len(aligns)
                         else (("right" if rtl_table else "left") if c == 0 else "center"))
                cell.text_frame.word_wrap = True
                cell_el = {"type": "table", "text": "" if val is None else str(val), "align": align,
                           "font": "heading" if is_head else "body"}
                p = cell.text_frame.paragraphs[0]
                cell_el["dir"] = el.get("dir")
                align = self.para_direction(p, cell_el["text"], cell_el, align)
                p.alignment = ALIGN.get(align, 1)
                run = p.add_run()
                run.text = cell_el["text"]
                self.style_run(run, cell_el, size, "on_primary" if is_head else "ink", bold=is_head)
        return frame

    def draw_chart(self, slide, el):
        L = self.L
        kind = el.get("chart", "column")
        types = {
            "column": L["XL_CHART_TYPE"].COLUMN_CLUSTERED, "bar": L["XL_CHART_TYPE"].BAR_CLUSTERED,
            "stacked": L["XL_CHART_TYPE"].COLUMN_STACKED, "line": L["XL_CHART_TYPE"].LINE_MARKERS,
            "area": L["XL_CHART_TYPE"].AREA, "pie": L["XL_CHART_TYPE"].PIE,
            "doughnut": L["XL_CHART_TYPE"].DOUGHNUT,
        }
        if kind not in types:
            raise deckmod.DeckError(f"未知图表类型: {kind!r}；可用: {', '.join(types)}")
        cats = [str(c) for c in el.get("categories", [])]
        series = el.get("series") or []
        if not cats or not series:
            raise deckmod.DeckError("chart 需要 categories 和 series")
        data = L["CategoryChartData"]()
        data.categories = cats
        for s in series:
            vals = list(s.get("values", []))
            if len(vals) != len(cats):
                raise deckmod.DeckError(f"系列 {s.get('name')!r} 的数据个数({len(vals)}) 与分类个数({len(cats)}) 不一致")
            data.add_series(str(s.get("name", "")), [float(v) if v is not None else None for v in vals])
        x, y, w, h = el["box"]
        frame = slide.shapes.add_chart(types[kind], self.emu(x), self.emu(y), self.emu(w), self.emu(h), data)
        chart = frame.chart
        chart.font.size = self.L["Pt"](float(el.get("size", 12)))
        chart.font.name = self.font_name("body")
        rgb_ink = self.rgb("ink")
        chart.font.color.rgb = rgb_ink
        if el.get("title"):
            chart.has_title = True
            chart.chart_title.text_frame.text = str(el["title"])
        else:
            chart.has_title = False
        palette = [self.rgb(c) for c in el.get("colors", ["primary", "secondary", "accent", "muted"])]
        pie_like = kind in ("pie", "doughnut")
        chart.has_legend = bool(el.get("legend", pie_like or len(series) > 1))
        if chart.has_legend:
            chart.legend.position = L["XL_LEGEND_POSITION"].BOTTOM
            chart.legend.include_in_layout = False
        plot = chart.plots[0]
        if el.get("labels", True):
            plot.has_data_labels = True
            dl = plot.data_labels
            dl.font.size = self.L["Pt"](float(el.get("size", 12)) - 1)
            if el.get("number_format"):
                dl.number_format = el["number_format"]
                dl.number_format_is_linked = False
            if pie_like:
                dl.show_percentage = bool(el.get("percent", True))
                dl.show_value = not dl.show_percentage
        if pie_like:
            pts = plot.series[0].points
            for i in range(len(cats)):
                pts[i].format.fill.solid()
                pts[i].format.fill.fore_color.rgb = palette[i % len(palette)]
        else:
            for i, s in enumerate(plot.series):
                col = palette[i % len(palette)]
                if kind == "line":
                    s.format.line.color.rgb = col
                    s.format.line.width = self.L["Pt"](2.25)
                    s.smooth = False
                else:
                    s.format.fill.solid()
                    s.format.fill.fore_color.rgb = col
            try:
                va = chart.value_axis
                va.has_major_gridlines = True
                va.major_gridlines.format.line.color.rgb = self.rgb("line")
                va.format.line.fill.background()
                chart.category_axis.format.line.color.rgb = self.rgb("line")
            except (AttributeError, ValueError):
                pass
        return frame

    # slides ------------------------------------------------------------------
    def background(self, slide, bg):
        cv = self.cv
        if isinstance(bg, str):
            bg = {"color": bg}
        if bg.get("image"):
            el = {"type": "image", "box": [0, 0, cv.W, cv.H], "path": bg["image"], "fit": bg.get("fit", "cover")}
            self.draw_image(slide, el)
            return
        fill = slide.background.fill
        fill.solid()
        fill.fore_color.rgb = self.rgb(bg.get("color", "background"))

    def render(self, out_path: str) -> Dict[str, Any]:
        L = self.L
        prs = L["Presentation"]()
        prs.slide_width = self.emu(self.cv.W)
        prs.slide_height = self.emu(self.cv.H)
        blank = prs.slide_layouts[6]
        draw = {"text": self.draw_text, "shape": self.draw_shape, "image": self.draw_image,
                "table": self.draw_table, "chart": self.draw_chart}
        total = len(self.prepared["slides"])
        for s in self.prepared["slides"]:
            slide = prs.slides.add_slide(blank)
            self.background(slide, s["background"] or {})
            for prim in s["primitives"]:
                try:
                    draw[prim["type"]](slide, prim)
                except deckmod.DeckError as exc:
                    raise deckmod.DeckError(f"第 {s['index'] + 1} 页: {exc}") from exc
            if self.prepared["page_numbers"] and s.get("layout") not in ("cover", "closing"):
                cv = self.cv
                rtl = self.prepared.get("direction") == "rtl"
                self.draw_text(slide, {"box": [cv.M if rtl else cv.W - cv.M - 80, cv.H - 28, 80, 18],
                                       "text": f"{s['index'] + 1} / {total}", "size": 10, "color": "muted",
                                       "align": "left" if rtl else "right"})
            if s.get("notes"):
                slide.notes_slide.notes_text_frame.text = str(s["notes"])
        prs.core_properties.title = self.prepared.get("title", "")
        out_dir = os.path.dirname(os.path.abspath(out_path))
        os.makedirs(out_dir, exist_ok=True)
        prs.save(out_path)
        return {"slides": total, "warnings": self.warnings}


def render(project: Dict[str, Any], out_path: str, base_dir: str = ".") -> Dict[str, Any]:
    prepared = deckmod.prepare(project)
    prepared["title"] = project.get("title", "")
    return _Renderer(prepared, base_dir).render(out_path)

