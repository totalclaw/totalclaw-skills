"""Deck engine: turns a deck project into positioned primitives.

Three levels, each optional:

1. slide layouts  - `{"layout": "cards", "title": ..., "items": [...]}` builds a whole slide
2. components     - `{"type": "cards" | "stats" | "steps" | "agenda" | "bullets" | ...}`
3. primitives     - `text`, `shape`, `image`, `table`, `chart` with an explicit box

Everything is expanded down to primitives here, so the renderer (render_pptx)
and the checker (lint) both work on the same flat list. Coordinates are points
on the deck canvas (default 960 x 540); every primitive keeps `_src` (index of
the element it came from) and `_role` so lint can tell decoration from content.
"""

from __future__ import annotations

import copy
from typing import Any, Callable, Dict, List, Tuple

from . import textfit, themes
from .units import box_of, collect_text, parse_color, resolve_direction, to_pt

Box = Tuple[float, float, float, float]
PRIMITIVES = ("text", "shape", "image", "table", "chart")


class DeckError(ValueError):
    pass


# ── geometry helpers ────────────────────────────────────────────────────────
class Canvas:
    def __init__(self, width: float, height: float):
        self.W = float(width)
        self.H = float(height)
        self.M = round(self.W * 0.05, 1)  # side margin

    def content_box(self) -> Box:
        top = round(self.H * 0.2, 1)
        return (self.M, top, self.W - 2 * self.M, self.H - top - self.H * 0.08)


def grid(box: Box, n: int, cols: int, gap: float) -> List[Box]:
    x, y, w, h = box
    cols = max(1, min(cols, n)) if n else 1
    rows = max(1, -(-n // cols))
    cw = (w - gap * (cols - 1)) / cols
    ch = (h - gap * (rows - 1)) / rows
    out = []
    for i in range(n):
        r, c = divmod(i, cols)
        out.append((x + c * (cw + gap), y + r * (ch + gap), cw, ch))
    return out


def _text(box: Box, text: str, size: float, color, **kw) -> Dict[str, Any]:
    el = {"type": "text", "box": list(box), "text": text, "size": size, "color": color}
    el.update(kw)
    return el


def _shape(kind: str, box: Box, fill=None, **kw) -> Dict[str, Any]:
    el = {"type": "shape", "shape": kind, "box": list(box), "fill": fill}
    el.update(kw)
    return el


def on_color(theme, fill) -> str:
    """Text colour for labels drawn on `fill`: on_primary or ink, whichever contrasts more."""
    from .units import contrast_ratio

    bg = parse_color(fill, theme["colors"])
    light = parse_color("on_primary", theme["colors"])
    dark = parse_color("ink", theme["colors"])
    if bg is None:
        return "ink"
    return "on_primary" if contrast_ratio(light, bg) >= contrast_ratio(dark, bg) else "ink"


def _fit(text: str, size: float, box: Box, theme, spacing: float = 1.2) -> float:
    return textfit.shrink_to_fit(text, size, box[2], box[3], theme["scale"]["min"], spacing)


def _items(el: Dict[str, Any], key: str = "items") -> List[Any]:
    items = el.get(key) or []
    if not isinstance(items, list):
        raise DeckError(f"{el.get('type')}.{key} 必须是数组")
    return items


def _as_item(it: Any, main: str = "title") -> Dict[str, Any]:
    return it if isinstance(it, dict) else {main: str(it)}


# ── components ──────────────────────────────────────────────────────────────
def comp_title(el, theme, cv: Canvas) -> List[dict]:
    sc, c = theme["scale"], theme["colors"]
    x, y, w, h = box_of(el) if ("box" in el or "w" in el) else (cv.M, cv.H * 0.05, cv.W - 2 * cv.M, cv.H * 0.1)
    text = str(el.get("text", ""))
    align = el.get("align", "left")
    out: List[dict] = []
    tx = x
    if align == "left" and el.get("accent", True):
        out.append(_shape("rect", (x, y + h * 0.18, 6, h * 0.64), "primary", _role="decor"))
        tx = x + 16
    size = _fit(text, el.get("size", sc["title"]), (0, 0, w - (tx - x), h), theme, 1.1)
    out.append(_text((tx, y, w - (tx - x), h), text, size, el.get("color", "primary"), bold=True,
                     font="heading", align=align, valign="middle", _role="title"))
    if el.get("subtitle"):
        sub = str(el["subtitle"])
        out.append(_text((tx, y + h, w - (tx - x), h * 0.45), sub, sc["caption"] + 2, "muted",
                         font="body", align=align, valign="top", _role="subtitle"))
    return out


def comp_bullets(el, theme, cv) -> List[dict]:
    sc = theme["scale"]
    box = box_of(el)
    ordered = bool(el.get("ordered"))
    lines = []
    n = 0
    for it in _items(el):
        it = it if isinstance(it, dict) else {"text": str(it)}
        level = int(it.get("level", 0))
        if level == 0:
            n += 1
        marker = f"{n}." if ordered and level == 0 else ("•" if level == 0 else "–")
        lines.append("    " * level + f"{marker} {it.get('text', '')}")
    text = "\n".join(lines)
    spacing = float(el.get("line_spacing", 1.35))
    size = _fit(text, el.get("size", sc["body"]), box, theme, spacing)
    return [_text(box, text, size, el.get("color", "ink"), font="body", line_spacing=spacing,
                  valign=el.get("valign", "top"), _role="body")]


def comp_cards(el, theme, cv) -> List[dict]:
    sc = theme["scale"]
    items = [_as_item(i) for i in _items(el)]
    if not items:
        return []
    box = box_of(el)
    cols = int(el.get("cols") or (3 if len(items) in (3, 5, 6, 9) else min(4, len(items))))
    gap = to_pt(el.get("gap", 16))
    style = el.get("style", "bar")
    palette = ["primary", "secondary", "accent"]
    out: List[dict] = []
    for i, (it, cb) in enumerate(zip(items, grid(box, len(items), cols, gap))):
        x, y, w, h = cb
        accent = it.get("color") or palette[i % len(palette)]
        pad = min(16.0, w * 0.08)
        if style == "filled":
            out.append(_shape("round", cb, accent, radius=0.06, _role="decor"))
            tcol = bcol = on_color(theme, accent)
        elif style == "outline":
            out.append(_shape("round", cb, "background", line=accent, line_width=1.25, radius=0.06, _role="decor"))
            tcol, bcol = accent, "ink"
        else:
            out.append(_shape("rect", cb, "surface", _role="decor"))
            out.append(_shape("rect", (x, y, w, 4), accent, _role="decor"))
            tcol, bcol = "ink", "ink"
        title_h = min(h * 0.32, sc["heading"] * 2.0)
        cursor = y + pad
        if it.get("icon"):
            out.append(_text((x + pad, cursor, w - 2 * pad, sc["heading"] * 1.3), str(it["icon"]),
                             sc["heading"], tcol, align="left", _role="decor"))
            cursor += sc["heading"] * 1.4
        title = str(it.get("title", ""))
        tbox = (x + pad, cursor, w - 2 * pad, title_h)
        out.append(_text(tbox, title, _fit(title, el.get("title_size", sc["heading"] - 2), tbox, theme, 1.1),
                         tcol, bold=True, font="heading", valign="top", _role="body"))
        body = str(it.get("body", it.get("desc", "")))
        if body:
            by = cursor + title_h + 4
            bbox = (x + pad, by, w - 2 * pad, y + h - pad - by)
            out.append(_text(bbox, body, _fit(body, el.get("size", sc["body"] - 2), bbox, theme, 1.3), bcol,
                             font="body", line_spacing=1.3, valign="top", _role="body"))
    return out


def comp_stats(el, theme, cv) -> List[dict]:
    sc = theme["scale"]
    items = [_as_item(i, "value") for i in _items(el)]
    if not items:
        return []
    box = box_of(el)
    cols = int(el.get("cols") or len(items))
    gap = to_pt(el.get("gap", 16))
    out: List[dict] = []
    for i, (it, (x, y, w, h)) in enumerate(zip(items, grid(box, len(items), cols, gap))):
        color = it.get("color") or "primary"
        if el.get("style", "plain") == "tile":
            out.append(_shape("round", (x, y, w, h), "surface", radius=0.08, _role="decor"))
        value = str(it.get("value", ""))
        vbox = (x + 6, y + h * 0.08, w - 12, h * 0.5)
        out.append(_text(vbox, value, _fit(value, el.get("size", sc["number"]), vbox, theme, 1.0), color,
                         bold=True, font="number", align="center", valign="bottom", _role="body"))
        label = str(it.get("label", ""))
        lbox = (x + 6, y + h * 0.6, w - 12, h * 0.36)
        out.append(_text(lbox, label, _fit(label, el.get("label_size", sc["caption"] + 2), lbox, theme), "muted",
                         font="body", align="center", valign="top", _role="body"))
    return out


def comp_steps(el, theme, cv) -> List[dict]:
    """Process / timeline. horizontal: nodes on a line with text below; vertical: rail on the left."""
    sc = theme["scale"]
    items = [_as_item(i) for i in _items(el)]
    if not items:
        return []
    x, y, w, h = box_of(el)
    out: List[dict] = []
    n = len(items)
    dot = 30.0
    if el.get("direction", "horizontal") == "horizontal":
        col_w = w / n
        line_y = y + dot / 2
        out.append(_shape("line", (x + col_w / 2, line_y, w - col_w, 0), None, line="line", line_width=2, _role="decor"))
        for i, it in enumerate(items):
            cx = x + col_w * i + col_w / 2
            accent = it.get("color") or "primary"
            out.append(_shape("ellipse", (cx - dot / 2, y, dot, dot), accent, _role="decor"))
            label = str(it.get("label", i + 1))
            out.append(_text((cx - dot / 2, y, dot, dot), label, 13 if len(label) <= 2 else 12, on_color(theme, accent),
                             bold=True, align="center", valign="middle", font="number", _role="decor"))
            ty = y + dot + 10
            title = str(it.get("title", ""))
            tb = (cx - col_w / 2 + 4, ty, col_w - 8, sc["body"] * 2.6)
            out.append(_text(tb, title, _fit(title, sc["body"], tb, theme, 1.15), accent, bold=True,
                             align="center", font="heading", _role="body"))
            body = str(it.get("body", ""))
            if body:
                bb = (cx - col_w / 2 + 4, ty + tb[3] + 2, col_w - 8, y + h - (ty + tb[3] + 2))
                out.append(_text(bb, body, _fit(body, sc["body"] - 3, bb, theme, 1.3), "ink", align="center",
                                 line_spacing=1.3, _role="body"))
    else:
        row_h = h / n
        rail_x = x + dot / 2
        out.append(_shape("line", (rail_x, y + dot / 2, 0, h - row_h), None, line="line", line_width=2, _role="decor"))
        for i, it in enumerate(items):
            ry = y + row_h * i
            accent = it.get("color") or "primary"
            out.append(_shape("ellipse", (x, ry, dot, dot), accent, _role="decor"))
            label_w = to_pt(el.get("label_width", 110))
            if it.get("label") is not None:
                lb = (x + dot + 10, ry - 2, label_w, dot + 4)
                out.append(_text(lb, str(it["label"]), sc["body"] - 2, accent, bold=True, font="number",
                                 valign="middle", _role="body"))
                tx = x + dot + 14 + label_w
            else:
                tx = x + dot + 14
            text = str(it.get("title", ""))
            if it.get("body"):
                text += "  " + str(it["body"])
            tb = (tx, ry - 2, x + w - tx, row_h - 4)
            out.append(_text(tb, text, _fit(text, sc["body"] - 1, tb, theme, 1.25), "ink", line_spacing=1.25,
                             _role="body"))
    return out


def comp_agenda(el, theme, cv) -> List[dict]:
    sc = theme["scale"]
    items = [_as_item(i) for i in _items(el)]
    if not items:
        return []
    x, y, w, h = box_of(el)
    cols = int(el.get("cols", 1 if len(items) <= 5 else 2))
    out: List[dict] = []
    for i, (it, (bx, by, bw, bh)) in enumerate(zip(items, grid((x, y, w, h), len(items), cols, 12))):
        d = min(bh * 0.8, 44.0)
        accent = it.get("color") or ("primary" if i % 2 == 0 else "secondary")
        out.append(_shape("ellipse", (bx, by + (bh - d) / 2, d, d), accent, _role="decor"))
        num = str(it.get("num", f"{i + 1:02d}"))
        out.append(_text((bx, by + (bh - d) / 2, d, d), num, d * 0.36, on_color(theme, accent), bold=True, align="center",
                         valign="middle", font="number", _role="decor"))
        tx = bx + d + 14
        title = str(it.get("title", ""))
        desc = str(it.get("desc", it.get("body", "")))
        th = bh * (0.55 if desc else 1.0)
        tb = (tx, by + (0 if desc else 0), bx + bw - tx, th)
        out.append(_text(tb, title, _fit(title, sc["heading"], tb, theme, 1.1), "ink", bold=True,
                         font="heading", valign="bottom" if desc else "middle", _role="body"))
        if desc:
            db = (tx, by + th, bx + bw - tx, bh - th)
            out.append(_text(db, desc, _fit(desc, sc["caption"] + 1, db, theme), "muted", valign="top",
                             _role="body"))
    return out


def comp_banner(el, theme, cv) -> List[dict]:
    sc = theme["scale"]
    box = box_of(el) if ("box" in el or "w" in el) else (cv.M, cv.H - cv.H * 0.13, cv.W - 2 * cv.M, cv.H * 0.075)
    text = str(el.get("text", ""))
    fill = el.get("fill", "primary")
    pad = 12
    inner = (box[0] + pad, box[1], box[2] - 2 * pad, box[3])
    return [
        _shape("round", box, fill, radius=0.2, _role="decor"),
        _text(inner, text, _fit(text, el.get("size", sc["body"] - 2), inner, theme, 1.1),
              el.get("color", on_color(theme, fill)), bold=bool(el.get("bold", True)), align=el.get("align", "center"),
              valign="middle", _role="body"),
    ]


def comp_pill(el, theme, cv) -> List[dict]:
    box = box_of(el)
    text = str(el.get("text", ""))
    fill = el.get("fill", "accent")
    return [
        _shape("round", box, fill, radius=0.5, _role="decor"),
        _text(box, text, _fit(text, el.get("size", 12), box, theme, 1.0), el.get("color", on_color(theme, fill)),
              bold=True, align="center", valign="middle", _role="body"),
    ]


def comp_quote(el, theme, cv) -> List[dict]:
    sc = theme["scale"]
    x, y, w, h = box_of(el)
    text = str(el.get("text", ""))
    out = [_shape("rect", (x, y, 6, h), "accent", _role="decor")]
    qb = (x + 24, y, w - 24, h * (0.75 if el.get("by") else 1.0))
    out.append(_text(qb, text, _fit(text, el.get("size", sc["heading"]), qb, theme, 1.35), "primary",
                     bold=True, line_spacing=1.35, valign="middle", font="heading", _role="body"))
    if el.get("by"):
        out.append(_text((x + 24, y + h * 0.78, w - 24, h * 0.2), "—— " + str(el["by"]), sc["body"] - 2,
                         "muted", align="right", _role="body"))
    return out


COMPONENTS: Dict[str, Callable[[dict, dict, Canvas], List[dict]]] = {
    "title": comp_title,
    "bullets": comp_bullets,
    "cards": comp_cards,
    "stats": comp_stats,
    "steps": comp_steps,
    "agenda": comp_agenda,
    "banner": comp_banner,
    "pill": comp_pill,
    "quote": comp_quote,
}


# ── slide layouts ───────────────────────────────────────────────────────────
def _title_el(slide, cv) -> dict:
    return {"type": "title", "text": slide.get("title", ""), "subtitle": slide.get("subtitle")}


def lay_cover(s, theme, cv):
    W, H, M = cv.W, cv.H, cv.M
    sc = theme["scale"]
    out = [
        _shape("rect", (0, 0, W, H), "primary", _role="decor"),
        _shape("rect", (M, H * 0.62, W * 0.12, 5), "accent", _role="decor"),
    ]
    title = str(s.get("title", ""))
    tb = (M, H * 0.24, W - 2 * M, H * 0.36)
    out.append(_text(tb, title, _fit(title, s.get("size", sc["title"] + 12), tb, theme, 1.15), "on_primary",
                     bold=True, font="heading", valign="bottom", line_spacing=1.15, _role="title"))
    if s.get("subtitle"):
        sb = (M, H * 0.66, W - 2 * M, H * 0.12)
        out.append(_text(sb, str(s["subtitle"]), _fit(str(s["subtitle"]), sc["subtitle"], sb, theme), "on_primary",
                         font="body", valign="top", _role="subtitle"))
    meta = " · ".join(str(v) for v in (s.get("author"), s.get("date"), s.get("org")) if v)
    if meta:
        out.append(_text((M, H * 0.84, W - 2 * M, H * 0.07), meta, sc["caption"] + 1, "on_primary",
                         font="body", _role="subtitle"))
    return out


def lay_section(s, theme, cv):
    W, H, M = cv.W, cv.H, cv.M
    sc = theme["scale"]
    out = [_shape("rect", (0, 0, W * 0.36, H), "primary", _role="decor")]
    num = str(s.get("number", ""))
    if num:
        out.append(_text((M, H * 0.3, W * 0.36 - 2 * M, H * 0.4), num, sc["number"] * 2.2, "on_primary",
                         bold=True, font="number", align="center", valign="middle", _role="decor"))
    title = str(s.get("title", ""))
    tb = (W * 0.36 + M, H * 0.3, W * 0.64 - 2 * M, H * 0.25)
    out.append(_text(tb, title, _fit(title, sc["title"], tb, theme, 1.1), "primary", bold=True, font="heading",
                     valign="bottom", _role="title"))
    if s.get("subtitle"):
        sb = (W * 0.36 + M, H * 0.57, W * 0.64 - 2 * M, H * 0.2)
        out.append(_text(sb, str(s["subtitle"]), _fit(str(s["subtitle"]), sc["subtitle"], sb, theme), "muted",
                         valign="top", _role="subtitle"))
    return out


def _with_title(s, theme, cv, body: List[dict]) -> List[dict]:
    return [_title_el(s, cv)] + body


def lay_bullets(s, theme, cv):
    return _with_title(s, theme, cv, [{"type": "bullets", "box": list(cv.content_box()), "items": s.get("items", []),
                                       "ordered": s.get("ordered", False)}])


def lay_two_column(s, theme, cv):
    x, y, w, h = cv.content_box()
    gap = 28
    cw = (w - gap) / 2
    out = []
    for i, key in enumerate(("left", "right")):
        col = s.get(key) or {}
        bx = x + i * (cw + gap)
        top = y
        if col.get("heading"):
            out.append({"type": "text", "box": [bx, y, cw, 32], "text": col["heading"], "size": theme["scale"]["heading"],
                        "color": "primary" if i == 0 else "secondary", "bold": True, "font": "heading"})
            top = y + 40
        out.append({"type": "bullets", "box": [bx, top, cw, y + h - top], "items": col.get("items", [])})
    if s.get("divider", True):
        out.append({"type": "shape", "shape": "line", "box": [x + cw + gap / 2, y, 0, h], "line": "line"})
    return _with_title(s, theme, cv, out)


def lay_image_text(s, theme, cv):
    x, y, w, h = cv.content_box()
    img_w = w * float(s.get("image_ratio", 0.48))
    gap = 28
    left_img = s.get("image_side", "left") == "left"
    ib = (x, y, img_w, h) if left_img else (x + w - img_w, y, img_w, h)
    tb = (x + img_w + gap, y, w - img_w - gap, h) if left_img else (x, y, w - img_w - gap, h)
    body = []
    if s.get("image"):
        body.append({"type": "image", "box": list(ib), "path": s["image"], "fit": s.get("fit", "contain")})
    else:
        body.append({"type": "shape", "shape": "rect", "box": list(ib), "fill": "surface",
                     "text": "（图片占位）", "color": "muted", "size": 14})
    if s.get("items"):
        body.append({"type": "bullets", "box": list(tb), "items": s["items"]})
    elif s.get("text"):
        body.append({"type": "text", "box": list(tb), "text": s["text"], "size": theme["scale"]["body"],
                     "line_spacing": 1.4, "autofit": True})
    return _with_title(s, theme, cv, body)


def _content_with_banner(s, cv) -> Box:
    x, y, w, h = cv.content_box()
    if s.get("banner"):
        h -= cv.H * 0.1
    return (x, y, w, h)


def _banner(s) -> List[dict]:
    return [{"type": "banner", "text": s["banner"]}] if s.get("banner") else []


def lay_cards(s, theme, cv):
    return _with_title(s, theme, cv, [{"type": "cards", "box": list(_content_with_banner(s, cv)),
                                       "items": s.get("items", []), "cols": s.get("cols"),
                                       "style": s.get("style", "bar")}] + _banner(s))


def lay_stats(s, theme, cv):
    x, y, w, h = _content_with_banner(s, cv)
    body = []
    if s.get("text"):
        stats_h = h * 0.5
        body.append({"type": "stats", "box": [x, y, w, stats_h], "items": s.get("items", []), "style": "tile"})
        body.append({"type": "text", "box": [x, y + stats_h + 20, w, h - stats_h - 20], "text": s["text"],
                     "size": theme["scale"]["body"], "line_spacing": 1.4, "autofit": True})
    else:
        body.append({"type": "stats", "box": [x, y + h * 0.15, w, h * 0.6], "items": s.get("items", []),
                     "style": "tile"})
    return _with_title(s, theme, cv, body + _banner(s))


def lay_timeline(s, theme, cv):
    x, y, w, h = _content_with_banner(s, cv)
    direction = s.get("direction") or ("vertical" if len(s.get("items", [])) > 6 else "horizontal")
    box = [x, y + (h * 0.12 if direction == "horizontal" else 0), w, h * (0.8 if direction == "horizontal" else 1)]
    return _with_title(s, theme, cv, [{"type": "steps", "box": box, "items": s.get("items", []),
                                       "direction": direction}] + _banner(s))


def lay_agenda(s, theme, cv):
    s = dict(s)
    s.setdefault("title", "目录")
    return _with_title(s, theme, cv, [{"type": "agenda", "box": list(cv.content_box()), "items": s.get("items", [])}])


def lay_table(s, theme, cv):
    x, y, w, h = _content_with_banner(s, cv)
    body = []
    if s.get("text"):
        tw = w * 0.6
        body.append({"type": "table", "box": [x, y, tw, h], "rows": s.get("rows", []), "header": s.get("header", True)})
        body.append({"type": "shape", "shape": "rect", "box": [x + tw + 24, y, w - tw - 24, h], "fill": "surface"})
        body.append({"type": "text", "box": [x + tw + 40, y + 16, w - tw - 56, h - 32], "text": s["text"],
                     "size": theme["scale"]["body"] - 1, "line_spacing": 1.4, "autofit": True})
    else:
        body.append({"type": "table", "box": [x, y, w, h], "rows": s.get("rows", []), "header": s.get("header", True)})
    return _with_title(s, theme, cv, body + _banner(s))


def lay_chart(s, theme, cv):
    x, y, w, h = _content_with_banner(s, cv)
    chart = dict(s.get("chart") or {})
    chart["type"] = "chart"
    if s.get("text"):
        cw = w * 0.62
        chart["box"] = [x, y, cw, h]
        body = [chart, {"type": "text", "box": [x + cw + 24, y, w - cw - 24, h], "text": s["text"],
                        "size": theme["scale"]["body"] - 1, "line_spacing": 1.4, "valign": "middle", "autofit": True}]
    else:
        chart["box"] = [x, y, w, h]
        body = [chart]
    return _with_title(s, theme, cv, body + _banner(s))


def lay_quote(s, theme, cv):
    W, H, M = cv.W, cv.H, cv.M
    out = []
    if s.get("title"):
        out.append(_title_el(s, cv))
    out.append({"type": "quote", "box": [M * 2, H * 0.3, W - 4 * M, H * 0.45], "text": s.get("text", ""),
                "by": s.get("by")})
    return out


def lay_closing(s, theme, cv):
    W, H, M = cv.W, cv.H, cv.M
    sc = theme["scale"]
    title = str(s.get("title", "谢谢"))
    out = [_shape("rect", (0, 0, W, H), "primary", _role="decor")]
    tb = (M, H * 0.3, W - 2 * M, H * 0.24)
    out.append(_text(tb, title, _fit(title, sc["title"] + 8, tb, theme, 1.1), "on_primary", bold=True,
                     font="heading", align="center", valign="middle", _role="title"))
    out.append(_shape("rect", (W / 2 - 40, H * 0.57, 80, 4), "accent", _role="decor"))
    if s.get("subtitle"):
        sb = (M, H * 0.62, W - 2 * M, H * 0.2)
        out.append(_text(sb, str(s["subtitle"]), _fit(str(s["subtitle"]), sc["subtitle"], sb, theme), "on_primary",
                         align="center", valign="top", _role="subtitle"))
    return out


def lay_blank(s, theme, cv):
    return [_title_el(s, cv)] if s.get("title") else []


LAYOUTS: Dict[str, Tuple[Callable, str, str]] = {
    "cover": (lay_cover, "封面", "title, subtitle, author, date, org, size"),
    "section": (lay_section, "章节页", "number, title, subtitle"),
    "agenda": (lay_agenda, "目录", "title, items[{title, desc}]"),
    "bullets": (lay_bullets, "要点列表", "title, items[text | {text, level}], ordered"),
    "two_column": (lay_two_column, "左右两栏", "title, left{heading, items}, right{heading, items}, divider"),
    "image_text": (lay_image_text, "图文", "title, image, items | text, image_side, image_ratio, fit"),
    "cards": (lay_cards, "卡片网格", "title, items[{title, body, color, icon}], cols, style(bar|filled|outline), banner"),
    "stats": (lay_stats, "数字统计", "title, items[{value, label}], text, banner"),
    "timeline": (lay_timeline, "时间轴 / 流程", "title, items[{label, title, body}], direction, banner"),
    "table": (lay_table, "表格", "title, rows[[...]], header, text, banner"),
    "chart": (lay_chart, "图表", "title, chart{chart, categories, series}, text, banner"),
    "quote": (lay_quote, "引言", "text, by, title"),
    "closing": (lay_closing, "结束页", "title, subtitle"),
    "blank": (lay_blank, "空白（只放 elements）", "title"),
}


def list_layouts():
    return [{"name": k, "label": v[1], "fields": v[2]} for k, v in LAYOUTS.items()]


# ── expansion ───────────────────────────────────────────────────────────────
def _expand_one(el: dict, theme, cv, src: int, depth: int = 0) -> List[dict]:
    if depth > 4:
        raise DeckError("组件嵌套过深")
    t = el.get("type", "text")
    if t in PRIMITIVES:
        prim = copy.deepcopy(el)
        prim["box"] = list(box_of(el))
        prim.setdefault("_role", "body" if t in ("text", "table", "chart", "image") else "decor")
        prim["_src"] = src
        if t == "text" and prim.get("autofit") and isinstance(prim.get("text"), str):
            x, y, w, h = prim["box"]
            prim["size"] = textfit.shrink_to_fit(prim["text"], float(prim.get("size", theme["scale"]["body"])), w, h,
                                                 theme["scale"]["min"], float(prim.get("line_spacing", 1.2)))
        return [prim]
    fn = COMPONENTS.get(t)
    if not fn:
        raise DeckError(f"未知元素类型: {t!r}；可用: {', '.join(PRIMITIVES + tuple(COMPONENTS))}")
    out = []
    for sub in fn(el, theme, cv):
        out.extend(_expand_one(sub, theme, cv, src, depth + 1))
    return out


_COMMON_SLIDE_KEYS = {"layout", "elements", "background", "notes", "title"}
_REQUIRED = {"agenda": "items", "bullets": "items", "cards": "items", "stats": "items",
             "timeline": "items", "table": "rows", "chart": "chart"}


def layout_keys(layout: str) -> set:
    """Top-level field names of a layout, read from its LAYOUTS description."""
    spec, depth, name, keys = LAYOUTS[layout][2], 0, "", set()
    for ch in spec + ",":
        if ch in "[{(":
            depth += 1
        elif ch in "]})":
            depth -= 1
        elif depth == 0:
            if ch == ",":
                if name.strip():
                    keys.add(name.strip().split(" ")[0])
                name = ""
            elif ch == "|":
                if name.strip():
                    keys.add(name.strip().split(" ")[0])
                name = ""
            else:
                name += ch
    return keys | _COMMON_SLIDE_KEYS


def check_slide(slide: dict, layout: str) -> None:
    """Wrong or missing keys would otherwise give an empty slide that still passes lint."""
    allowed = layout_keys(layout)
    unknown = sorted(k for k in slide if k not in allowed)
    if unknown:
        raise DeckError(f"{layout} 版式不认识字段 {', '.join(unknown)}；可用字段: {LAYOUTS[layout][2]}")
    need = _REQUIRED.get(layout)
    if need and not slide.get(need):
        raise DeckError(f"{layout} 版式缺少 {need}（{LAYOUTS[layout][2]}）")


def expand_slide(slide: dict, theme: dict, cv: Canvas) -> List[dict]:
    layout = slide.get("layout") or ("blank" if not slide.get("elements") else None)
    els: List[dict] = []
    if layout:
        if layout not in LAYOUTS:
            raise DeckError(f"未知版式: {layout!r}；可用: {', '.join(LAYOUTS)}")
        check_slide(slide, layout)
        els.extend(LAYOUTS[layout][0](slide, theme, cv))
    els.extend(slide.get("elements") or [])
    out: List[dict] = []
    for i, el in enumerate(els):
        if not isinstance(el, dict):
            raise DeckError(f"元素必须是对象: {el!r}")
        out.extend(_expand_one(el, theme, cv, i))
    return out


def prepare(project: dict) -> Dict[str, Any]:
    """Resolve theme + canvas and expand every slide. Used by renderer and lint."""
    theme = themes.resolve(project.get("theme"))
    size = project.get("size") or [960, 540]
    cv = Canvas(to_pt(size[0]), to_pt(size[1]))
    bg_default = project.get("background") or {}
    slides = []
    for idx, s in enumerate(project.get("slides", [])):
        try:
            prims = expand_slide(s, theme, cv)
        except (DeckError, ValueError) as exc:
            raise DeckError(f"第 {idx + 1} 页: {exc}") from exc
        bg = s.get("background") or bg_default
        slides.append({"index": idx, "primitives": prims, "background": bg, "notes": s.get("notes"),
                       "layout": s.get("layout")})
    direction = resolve_direction(project.get("direction"), collect_text(project.get("slides", [])))
    if direction == "rtl":
        for s in slides:
            for prim in s["primitives"]:
                mirror(prim, cv)
    return {"theme": theme, "canvas": cv, "slides": slides, "page_numbers": bool(project.get("page_numbers")),
            "direction": direction}


_FLIP_ALIGN = {"left": "right", "right": "left"}
_POINTING = ("arrow", "chevron", "pentagon")


def mirror(prim: Dict[str, Any], cv: "Canvas") -> None:
    """Right-to-left deck: reflect an element across the vertical centre line of the slide.

    Positions mirror (title bars, cards and timelines read right to left), text alignment swaps
    left/right, tables reverse their column order, right-pointing shapes point left. Text itself
    is not reversed: the renderer marks each paragraph right-to-left by its own letters.
    """
    x, y, w, h = prim["box"]
    prim["box"] = [cv.W - x - w, y, w, h]
    prim["dir"] = "rtl"
    if prim.get("type") in ("text", "shape"):
        prim["align"] = _FLIP_ALIGN.get(prim.get("align", "left"), prim.get("align", "left"))
    if prim.get("type") == "table" and isinstance(prim.get("align"), list):
        prim["align"] = [_FLIP_ALIGN.get(a, a) for a in prim["align"]]
    if prim.get("type") == "shape" and (prim.get("shape") in _POINTING or (prim.get("shape") == "line" and w and h)):
        prim["flip_h"] = not prim.get("flip_h", False)


def resolve_color(theme, value, default=None):
    if value is None and default is None:
        return None
    return parse_color(value if value is not None else default, theme["colors"])
