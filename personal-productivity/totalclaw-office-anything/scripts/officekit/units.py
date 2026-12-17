"""Small value parsers shared by every module: lengths, colours, cell references."""

from __future__ import annotations

import re
from typing import Iterable, Sequence, Tuple, Union

Number = Union[int, float]

_LEN_RE = re.compile(r"^\s*(-?\d+(?:\.\d+)?)\s*(pt|cm|mm|in|px|emu)?\s*$", re.I)
_PT_PER = {"pt": 1.0, "cm": 72 / 2.54, "mm": 72 / 25.4, "in": 72.0, "px": 0.75, "emu": 1 / 12700}


def to_pt(value: Union[str, Number, None], default: float = 0.0) -> float:
    """'2cm' / '12pt' / '1in' / 14 -> points. Bare numbers are points."""
    if value is None or value == "":
        return float(default)
    if isinstance(value, (int, float)):
        return float(value)
    m = _LEN_RE.match(str(value))
    if not m:
        raise ValueError(f"无法识别的长度: {value!r}（示例: 12pt, 2cm, 1in, 30mm）")
    num, unit = float(m.group(1)), (m.group(2) or "pt").lower()
    return num * _PT_PER[unit]


RGB = Tuple[int, int, int]
_HEX_RE = re.compile(r"^#?([0-9a-fA-F]{6})$")
_SHORT_HEX_RE = re.compile(r"^#?([0-9a-fA-F]{3})$")


def parse_color(value, palette: dict | None = None) -> RGB | None:
    """'#1F4E79' / '1F4E79' / '#abc' / [31, 78, 121] / palette token -> (r, g, b)."""
    if value is None or value == "" or value is False:
        return None
    if isinstance(value, (list, tuple)) and len(value) == 3:
        r, g, b = (int(v) for v in value)
        for c in (r, g, b):
            if not 0 <= c <= 255:
                raise ValueError(f"颜色分量越界: {value!r}")
        return (r, g, b)
    s = str(value).strip()
    if palette and s in palette:
        return parse_color(palette[s], None)
    m = _HEX_RE.match(s)
    if m:
        h = m.group(1)
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))
    m = _SHORT_HEX_RE.match(s)
    if m:
        h = "".join(ch * 2 for ch in m.group(1))
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))
    known = sorted(palette) if palette else []
    hint = f"；主题色名可用: {', '.join(known)}" if known else ""
    raise ValueError(f"无法识别的颜色: {value!r}（用 #RRGGBB{hint}）")


def hex_of(rgb: RGB) -> str:
    return "#%02X%02X%02X" % rgb


def relative_luminance(rgb: RGB) -> float:
    def chan(c: int) -> float:
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (chan(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(a: RGB, b: RGB) -> float:
    la, lb = relative_luminance(a), relative_luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def mix(a: RGB, b: RGB, t: float) -> RGB:
    """Linear blend: t=0 -> a, t=1 -> b."""
    return tuple(int(round(x + (y - x) * t)) for x, y in zip(a, b))  # type: ignore[return-value]


# ── cell references ─────────────────────────────────────────────────────────
_CELL_RE = re.compile(r"^\s*([A-Za-z]{1,3})(\d{1,7})\s*$")


def col_to_index(col: str) -> int:
    n = 0
    for ch in col.upper():
        if not "A" <= ch <= "Z":
            raise ValueError(f"无效列名: {col!r}")
        n = n * 26 + (ord(ch) - 64)
    return n


def index_to_col(n: int) -> str:
    if n < 1:
        raise ValueError(f"列序号必须 >= 1: {n}")
    out = ""
    while n:
        n, rem = divmod(n - 1, 26)
        out = chr(65 + rem) + out
    return out


def split_cell(ref: str) -> Tuple[int, int]:
    """'B3' -> (row=3, col=2)."""
    m = _CELL_RE.match(str(ref))
    if not m:
        raise ValueError(f"无效单元格引用: {ref!r}（示例: A1、C12、AA3）")
    row = int(m.group(2))
    if row < 1:
        raise ValueError(f"行号必须 >= 1: {ref!r}")
    return row, col_to_index(m.group(1))


def cell_name(row: int, col: int) -> str:
    return f"{index_to_col(col)}{row}"


def normalize_cell(ref: str) -> str:
    r, c = split_cell(ref)
    return cell_name(r, c)


def split_range(ref: str) -> Tuple[int, int, int, int]:
    """'A1:C4' -> (r1, c1, r2, c2) normalised so r1<=r2, c1<=c2. A single cell is allowed."""
    parts = str(ref).split(":")
    if len(parts) == 1:
        r, c = split_cell(parts[0])
        return r, c, r, c
    if len(parts) != 2:
        raise ValueError(f"无效区域: {ref!r}（示例: A1:C4）")
    r1, c1 = split_cell(parts[0])
    r2, c2 = split_cell(parts[1])
    return min(r1, r2), min(c1, c2), max(r1, r2), max(c1, c2)


def iter_range(ref: str) -> Iterable[str]:
    r1, c1, r2, c2 = split_range(ref)
    for r in range(r1, r2 + 1):
        for c in range(c1, c2 + 1):
            yield cell_name(r, c)


def coerce_scalar(text: str):
    """CLI value -> bool / int / float / str. Formulas stay strings."""
    if not isinstance(text, str):
        return text
    s = text.strip()
    if s.startswith("="):
        return s
    low = s.lower()
    if low in ("true", "false"):
        return low == "true"
    try:
        if re.fullmatch(r"-?\d+", s):
            return int(s)
        if re.fullmatch(r"-?(\d+\.\d*|\.\d+|\d+)([eE][-+]?\d+)?", s):
            return float(s)
    except ValueError:
        pass
    return text


def box_of(el: dict) -> Tuple[float, float, float, float]:
    """Element geometry: accepts "box": [x, y, w, h] or x/y/w/h keys (points or units)."""
    if "box" in el:
        b = el["box"]
        if not isinstance(b, Sequence) or len(b) != 4:
            raise ValueError(f"box 必须是 [x, y, w, h]: {b!r}")
        return tuple(to_pt(v) for v in b)  # type: ignore[return-value]
    return (to_pt(el.get("x", 0)), to_pt(el.get("y", 0)), to_pt(el.get("w", 0)), to_pt(el.get("h", 0)))


# ── writing direction ───────────────────────────────────────────────────────
DIRECTIONS = ("auto", "ltr", "rtl")


def _strong(ch: str) -> str | None:
    """'rtl' for Arabic/Hebrew/Syriac/Thaana letters, 'ltr' for other letters, None for digits/punctuation."""
    import unicodedata

    bidi = unicodedata.bidirectional(ch)
    if bidi in ("R", "AL"):
        return "rtl"
    if bidi == "L":
        return "ltr"
    return None


def text_direction(text: str) -> str | None:
    """Direction of a paragraph by its first strong character (Unicode bidi rule P2); None if it has none."""
    for ch in str(text or ""):
        d = _strong(ch)
        if d:
            return d
    return None


def has_rtl(text: str) -> bool:
    return any(_strong(ch) == "rtl" for ch in str(text or ""))


def dominant_direction(texts: Iterable[str]) -> str:
    """'rtl' when right-to-left letters outnumber left-to-right ones across all texts, else 'ltr'."""
    rtl = ltr = 0
    for t in texts:
        for ch in str(t or ""):
            d = _strong(ch)
            if d == "rtl":
                rtl += 1
            elif d == "ltr":
                ltr += 1
    return "rtl" if rtl > ltr else "ltr"


def resolve_direction(value, texts: Iterable[str]) -> str:
    """Project 'direction' (auto | ltr | rtl) -> 'ltr' or 'rtl'."""
    v = str(value or "auto").lower()
    if v not in DIRECTIONS:
        raise ValueError(f"direction 只能是 auto / ltr / rtl，收到: {value!r}")
    return dominant_direction(texts) if v == "auto" else v


def collect_text(obj) -> list:
    """Every string value inside a project structure (keys ignored) - used for direction detection."""
    out: list = []

    def walk(o):
        if isinstance(o, str):
            out.append(o)
        elif isinstance(o, dict):
            for k, v in o.items():
                if k not in ("box", "src", "path", "image", "font", "fonts", "color", "fill", "theme",
                             "layout", "type", "style", "kind", "shape", "chart", "fmt", "f", "align",
                             "valign", "direction", "fit", "image_side", "icon", "legend", "position",
                             "line", "header_fill", "table_style", "parent", "highlight", "orientation"):
                    walk(v)
        elif isinstance(o, (list, tuple)):
            for v in o:
                walk(v)

    walk(obj)
    return out
