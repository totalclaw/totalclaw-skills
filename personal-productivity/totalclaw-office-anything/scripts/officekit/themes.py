"""Visual themes for decks (and heading colours for documents).

A theme is plain data: a palette, font roles and a type scale. Decks pick one by
name (`"theme": "business"`) or pass an object that overrides parts of a named
theme (`"theme": {"base": "business", "colors": {"primary": "#8B0012"}}`).

Font families default to what ships with the operating system that builds the
file: Microsoft YaHei on Windows, PingFang SC on macOS. Override with
`"fonts": {...}` in the theme when the file must look identical on both.
"""

from __future__ import annotations

import copy
import sys
from typing import Any, Dict

from .units import parse_color


def system_fonts() -> Dict[str, str]:
    # "complex" is the font Office uses for Arabic / Hebrew (the complex-script slot). The CJK fonts
    # have no Arabic letters; Arial does in Microsoft Office on both systems, WPS and LibreOffice,
    # and every renderer falls back per character when a glyph is missing.
    if sys.platform == "darwin":
        return {"heading": "PingFang SC", "body": "PingFang SC", "number": "Helvetica Neue", "complex": "Arial"}
    if sys.platform.startswith("win"):
        return {"heading": "Microsoft YaHei", "body": "Microsoft YaHei", "number": "Arial", "complex": "Arial"}
    return {"heading": "Noto Sans CJK SC", "body": "Noto Sans CJK SC", "number": "DejaVu Sans",
            "complex": "Noto Sans Arabic"}


_SCALE = {"title": 40, "subtitle": 22, "heading": 24, "body": 18, "caption": 13, "number": 36, "min": 12}

THEMES: Dict[str, Dict[str, Any]] = {
    "business": {
        "label": "商务汇报",
        "colors": {
            "primary": "#1F4E8C", "secondary": "#2E86C1", "accent": "#E67E22",
            "ink": "#222831", "muted": "#5C6672", "surface": "#F2F5F9",
            "background": "#FFFFFF", "on_primary": "#FFFFFF", "line": "#D5DCE5",
        },
        "scale": dict(_SCALE),
    },
    "academic": {
        "label": "学术答辩",
        "colors": {
            "primary": "#1A3C8B", "secondary": "#3A7BD5", "accent": "#C0392B",
            "ink": "#1E1E1E", "muted": "#555F6D", "surface": "#F4F6FB",
            "background": "#FFFFFF", "on_primary": "#FFFFFF", "line": "#CBD3E1",
        },
        "scale": dict(_SCALE, body=20, title=38),
    },
    "consulting": {
        "label": "咨询报告",
        "colors": {
            "primary": "#0B2545", "secondary": "#13A89E", "accent": "#F2A541",
            "ink": "#1B1B1B", "muted": "#606770", "surface": "#EEF2F5",
            "background": "#FFFFFF", "on_primary": "#FFFFFF", "line": "#D0D7DE",
        },
        "scale": dict(_SCALE, title=34, body=16, heading=22),
    },
    "government": {
        "label": "政务公文",
        "colors": {
            "primary": "#B71C1C", "secondary": "#D84315", "accent": "#C9A227",
            "ink": "#212121", "muted": "#5F5F5F", "surface": "#FBF3F1",
            "background": "#FFFFFF", "on_primary": "#FFFFFF", "line": "#E3CFCB",
        },
        "scale": dict(_SCALE),
    },
    "tech": {
        "label": "科技深色",
        "colors": {
            "primary": "#38BDF8", "secondary": "#818CF8", "accent": "#F472B6",
            "ink": "#E5E7EB", "muted": "#9CA3AF", "surface": "#1E293B",
            "background": "#0F172A", "on_primary": "#0F172A", "line": "#334155",
        },
        "scale": dict(_SCALE, title=42),
    },
    "minimal": {
        "label": "极简黑白",
        "colors": {
            "primary": "#111111", "secondary": "#444444", "accent": "#D7263D",
            "ink": "#111111", "muted": "#6B6B6B", "surface": "#F3F3F3",
            "background": "#FFFFFF", "on_primary": "#FFFFFF", "line": "#DDDDDD",
        },
        "scale": dict(_SCALE),
    },
}

DEFAULT_THEME = "business"


def list_themes():
    return [
        {"name": k, "label": v["label"], "primary": v["colors"]["primary"], "background": v["colors"]["background"]}
        for k, v in THEMES.items()
    ]


def resolve(spec: Any = None) -> Dict[str, Any]:
    """Name or override-object -> full theme with fonts filled in and colours validated."""
    if spec is None or spec == "":
        spec = DEFAULT_THEME
    if isinstance(spec, str):
        if spec not in THEMES:
            raise ValueError(f"未知主题: {spec!r}；可用: {', '.join(THEMES)}")
        theme = copy.deepcopy(THEMES[spec])
        theme["name"] = spec
    elif isinstance(spec, dict):
        base = spec.get("base", DEFAULT_THEME)
        theme = resolve(base)
        theme["name"] = f"{base}+custom"
        for key in ("colors", "scale", "fonts"):
            if isinstance(spec.get(key), dict):
                theme.setdefault(key, {}).update(spec[key])
    else:
        raise ValueError("theme 必须是主题名或对象")
    fonts = system_fonts()
    fonts.update(theme.get("fonts", {}))
    theme["fonts"] = fonts
    # validate early so a typo fails before rendering starts
    for k, v in theme["colors"].items():
        parse_color(v)
    return theme


def color(theme: Dict[str, Any], value, default: str | None = None):
    """Theme-aware colour: accepts palette names ('primary') or hex."""
    if value is None:
        value = default
    return parse_color(value, theme["colors"])
