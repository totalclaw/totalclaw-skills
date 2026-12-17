"""Static checks on a deck before it is rendered.

Each finding has a severity (error / warn / info), the slide number and a short
Chinese message. The score starts at 100 per slide and drops per finding, so a
deck can be gated with `--min-score`.
"""

from __future__ import annotations

from typing import Any, Dict, List

from . import deck as deckmod
from . import textfit
from .units import contrast_ratio

PENALTY = {"error": 15, "warn": 5, "info": 1}


def _inside(a, b, tol=0.5) -> bool:
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    return ax >= bx - tol and ay >= by - tol and ax + aw <= bx + bw + tol and ay + ah <= by + bh + tol


def _overlap(a, b) -> float:
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    w = min(ax + aw, bx + bw) - max(ax, bx)
    h = min(ay + ah, by + bh) - max(ay, by)
    return w * h if w > 0 and h > 0 else 0.0


def _ink_box(p, theme):
    """Area the text really covers inside its box (by align / valign), not the whole box."""
    if p["type"] != "text":
        return p["box"]
    x, y, w, h = p["box"]
    text = _text_of(p)
    size = float(p.get("size", theme["scale"]["body"]))
    used_h = min(h, textfit.text_height(text, size, w, float(p.get("line_spacing", 1.2))))
    used_w = min(w, max((textfit.line_width(line, size) for line in text.split("\n")), default=0))
    align, valign = p.get("align", "left"), p.get("valign", "top")
    nx = x + (w - used_w) / 2 if align == "center" else x + w - used_w if align == "right" else x
    ny = y + (h - used_h) / 2 if valign == "middle" else y + h - used_h if valign == "bottom" else y
    return (nx, ny, used_w, used_h)


def _text_of(p) -> str:
    if p.get("runs"):
        return "".join(str(r.get("text", "")) for r in p["runs"])
    return str(p.get("text", ""))


def _backdrop(prims, idx, slide_bg, theme):
    """Colour behind primitive idx: last filled shape drawn before it that contains it, else the slide."""
    box = prims[idx]["box"]
    for j in range(idx - 1, -1, -1):
        q = prims[j]
        if q["type"] in ("shape", "text") and q.get("fill") and q.get("shape", "rect") != "line" \
                and _inside(box, q["box"], tol=2):
            return deckmod.resolve_color(theme, q["fill"])
        if q["type"] == "image" and _inside(box, q["box"], tol=2):
            return None  # text on a picture: cannot judge
    if isinstance(slide_bg, str):
        slide_bg = {"color": slide_bg}
    if slide_bg.get("image"):
        return None
    return deckmod.resolve_color(theme, slide_bg.get("color", "background"))


def lint_project(project: Dict[str, Any]) -> Dict[str, Any]:
    prep = deckmod.prepare(project)
    theme, cv = prep["theme"], prep["canvas"]
    min_size = theme["scale"]["min"]
    slides_out = []
    for s in prep["slides"]:
        findings: List[Dict[str, Any]] = []

        def add(sev, msg):
            findings.append({"severity": sev, "message": msg})

        prims = s["primitives"]
        texts = [(i, p) for i, p in enumerate(prims) if p["type"] == "text" or (p["type"] == "shape" and p.get("text"))]
        titles = [p for p in prims if p.get("_role") == "title"]
        for i, p in enumerate(prims):
            x, y, w, h = p["box"]
            if p["type"] == "shape" and p.get("shape") == "line":
                continue
            if x < -0.5 or y < -0.5 or x + w > cv.W + 0.5 or y + h > cv.H + 0.5:
                add("error", f"{p['type']} 超出画布: [{x:.0f},{y:.0f},{w:.0f},{h:.0f}]")
            if w <= 0 or h <= 0:
                add("error", f"{p['type']} 尺寸为 0")
        for i, p in texts:
            text = _text_of(p)
            if not text.strip():
                continue
            size = float(p.get("size", theme["scale"]["body"]))
            x, y, w, h = p["box"]
            if size < min_size:
                add("warn", f"字号 {size:g}pt 小于下限 {min_size}pt：「{text[:16]}」")
            pad = 0 if p["type"] == "text" else 12
            need = textfit.text_height(text, size, w - pad, float(p.get("line_spacing", 1.2)))
            if need > h + 2:
                add("warn", f"文字可能溢出文本框（约需 {need:.0f}pt 高，框高 {h:.0f}pt）：「{text[:16]}」")
            fg = deckmod.resolve_color(theme, p.get("color", "on_primary" if p["type"] == "shape" else "ink"))
            bg = _backdrop(prims, i, s["background"] or project.get("background") or {}, theme) \
                if p["type"] == "text" else deckmod.resolve_color(theme, p.get("fill")) if p.get("fill") else None
            if fg and bg:
                ratio = contrast_ratio(fg, bg)
                need_ratio = 3.0 if size >= 18 or (size >= 14 and p.get("bold")) else 4.5
                if ratio < need_ratio:
                    add("warn", f"文字与背景对比度 {ratio:.1f}:1 低于 {need_ratio}:1：「{text[:16]}」")
        # overlap between different top-level elements (decor is allowed under content)
        content = [(i, p) for i, p in enumerate(prims) if p.get("_role") != "decor"
                   and p["type"] in ("text", "table", "chart", "image")]
        for a in range(len(content)):
            for b in range(a + 1, len(content)):
                (ia, pa), (ib, pb) = content[a], content[b]
                if pa["_src"] == pb["_src"]:
                    continue
                ba, bb = _ink_box(pa, theme), _ink_box(pb, theme)
                area = _overlap(ba, bb)
                smaller = min(ba[2] * ba[3], bb[2] * bb[3]) or 1
                if area / smaller > 0.15:
                    add("warn", f"元素重叠: {pa['type']}「{_text_of(pa)[:10]}」与 {pb['type']}「{_text_of(pb)[:10]}」")
        if len(titles) > 1:
            add("info", f"一页出现 {len(titles)} 个标题，建议一页只讲一件事")
        if titles and s.get("layout") not in ("cover", "closing", "section"):
            tb = titles[0]["box"]
            title_bottom = tb[1] + tb[3]
            # only content that starts below the title's middle line counts (a tag beside the title does not)
            body_tops = [p["box"][1] for p in prims if p.get("_role") == "body" and p["box"][1] >= tb[1] + tb[3] / 2]
            if body_tops and min(body_tops) - title_bottom < 12:
                add("warn", f"标题与正文间距只有 {min(body_tops) - title_bottom:.0f}pt，建议 ≥ 16pt")
        for p in prims:
            if p["type"] == "table":
                rows = p.get("rows") or []
                if len(rows) > 12:
                    add("warn", f"表格 {len(rows)} 行，超过 12 行建议拆页")
                if rows and max(len(r) for r in rows) > 6:
                    add("info", "表格超过 6 列，投影时不易阅读")
            if p["type"] == "text" and _text_of(p).count("\n") >= 8:
                add("info", "单个文本块超过 8 行，考虑拆分或改用卡片 / 表格")
        word_count = sum(len(_text_of(p)) for _, p in texts)
        if word_count > 350:
            add("info", f"本页文字约 {word_count} 字，信息偏密")
        score = max(0, 100 - sum(PENALTY[f["severity"]] for f in findings))
        slides_out.append({"slide": s["index"] + 1, "layout": s.get("layout"), "score": score, "findings": findings})
    overall = round(sum(x["score"] for x in slides_out) / len(slides_out), 1) if slides_out else 100.0
    counts = {k: sum(1 for x in slides_out for f in x["findings"] if f["severity"] == k) for k in PENALTY}
    return {"score": overall, "counts": counts, "slides": slides_out}
