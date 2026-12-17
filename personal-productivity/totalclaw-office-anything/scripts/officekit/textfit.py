"""Rough text measuring, good enough to warn about overflow and to shrink text to fit.

No font files are read: widths are estimated per character class. CJK and other
full-width glyphs are one em wide; Latin letters a bit over half an em.
"""

from __future__ import annotations

import math
import unicodedata


def char_em(ch: str) -> float:
    if ch == "\t":
        return 2.0
    if ch == " ":
        return 0.28
    if unicodedata.east_asian_width(ch) in ("W", "F"):
        return 1.0
    if ch.isdigit():
        return 0.56
    if ch.isupper():
        return 0.66
    if ch in "il.,:;'|!":
        return 0.28
    if ch in "mwMW":
        return 0.85
    return 0.52


def line_width(text: str, size: float) -> float:
    return sum(char_em(c) for c in text) * size


def count_lines(text: str, size: float, width: float) -> int:
    if width <= 0:
        return 10_000
    total = 0
    for para in str(text).split("\n"):
        w = line_width(para, size)
        total += max(1, math.ceil(w / width - 1e-9))
    return total


def text_height(text: str, size: float, width: float, line_spacing: float = 1.2) -> float:
    return count_lines(text, size, width) * size * line_spacing


def fits(text: str, size: float, width: float, height: float, line_spacing: float = 1.2) -> bool:
    return text_height(text, size, width, line_spacing) <= height + 0.5


def shrink_to_fit(text: str, size: float, width: float, height: float, min_size: float,
                  line_spacing: float = 1.2) -> float:
    """Largest size <= `size` (0.5pt steps) whose estimate fits; never below min_size."""
    s = float(size)
    while s > min_size and not fits(text, s, width, height, line_spacing):
        s -= 0.5
    return max(s, float(min_size))
