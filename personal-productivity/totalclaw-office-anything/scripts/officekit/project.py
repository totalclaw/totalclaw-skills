"""Project files: one JSON document per Word / Excel / PowerPoint deliverable.

    {"kind": "doc",   "version": 1, "title": ..., "page": {...}, "styles": {...}, "blocks": [...]}
    {"kind": "sheet", "version": 1, "title": ..., "sheets": [...]}
    {"kind": "deck",  "version": 1, "title": ..., "size": [960, 540], "theme": ..., "slides": [...]}

Every mutating CLI command stores the previous state in a sidecar
`<project>.history.json` (bounded), which is what `undo` restores.
"""

from __future__ import annotations

import copy
import json
import os
import tempfile
from datetime import datetime, timezone
from typing import Any, Dict, List

FORMAT_VERSION = 1
KINDS = ("doc", "sheet", "deck")
HISTORY_LIMIT = 30

PAGE_SIZES = {  # width x height in points, portrait
    "a4": (595.3, 841.9),
    "a3": (841.9, 1190.6),
    "a5": (419.5, 595.3),
    "letter": (612.0, 792.0),
    "legal": (612.0, 1008.0),
}
DECK_SIZES = {"16:9": (960, 540), "4:3": (720, 540), "16:10": (960, 600)}


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def new_project(kind: str, title: str = "", **opts) -> Dict[str, Any]:
    if kind not in KINDS:
        raise ValueError(f"kind 只能是 {', '.join(KINDS)}，收到: {kind!r}")
    base: Dict[str, Any] = {
        "kind": kind,
        "version": FORMAT_VERSION,
        "title": title or "未命名",
        "meta": {"author": opts.get("author", ""), "created": now_iso(), "modified": now_iso()},
    }
    if kind == "doc":
        page = str(opts.get("page") or "a4").lower()
        if page not in PAGE_SIZES:
            raise ValueError(f"纸张只能是 {', '.join(PAGE_SIZES)}，收到: {page!r}")
        base["page"] = {
            "size": page,
            "orientation": "landscape" if opts.get("landscape") else "portrait",
            "margins": opts.get("margins") or "2.54cm",
        }
        base["styles"] = {}
        base["blocks"] = []
    elif kind == "sheet":
        base["sheets"] = [{"name": "Sheet1", "cells": {}}]
    else:
        size = str(opts.get("size") or "16:9")
        if size not in DECK_SIZES:
            raise ValueError(f"幻灯片比例只能是 {', '.join(DECK_SIZES)}，收到: {size!r}")
        base["size"] = list(DECK_SIZES[size])
        base["theme"] = opts.get("theme") or "business"
        base["slides"] = []
    return base


def validate(project: Dict[str, Any], path: str = "") -> Dict[str, Any]:
    where = f"（{path}）" if path else ""
    if not isinstance(project, dict):
        raise ValueError(f"项目文件必须是 JSON 对象{where}")
    kind = project.get("kind")
    if kind not in KINDS:
        raise ValueError(f"项目缺少有效的 kind（doc/sheet/deck）{where}")
    if kind == "doc" and not isinstance(project.get("blocks", []), list):
        raise ValueError(f"doc 的 blocks 必须是数组{where}")
    if kind == "sheet":
        sheets = project.get("sheets")
        if not isinstance(sheets, list) or not sheets:
            raise ValueError(f"sheet 至少要有一个工作表{where}")
        names = [s.get("name") for s in sheets]
        if len(set(names)) != len(names):
            raise ValueError(f"工作表重名: {names}{where}")
    if kind == "deck":
        if not isinstance(project.get("slides", []), list):
            raise ValueError(f"deck 的 slides 必须是数组{where}")
        size = project.get("size")
        if isinstance(size, str):  # "16:9" -> [960, 540]
            if size not in DECK_SIZES:
                raise ValueError(f"幻灯片比例只能是 {', '.join(DECK_SIZES)} 或 [宽, 高]，收到: {size!r}{where}")
            project["size"] = list(DECK_SIZES[size])
        elif size is not None and not (isinstance(size, list) and len(size) == 2):
            raise ValueError(f"size 必须是 [宽, 高]（单位 pt，如 [960, 540]）或 \"16:9\"，收到: {size!r}{where}")
    if str(project.get("direction", "auto")).lower() not in ("auto", "ltr", "rtl"):
        raise ValueError(f"direction 只能是 auto / ltr / rtl，收到: {project.get('direction')!r}{where}")
    project.setdefault("version", FORMAT_VERSION)
    return project


def load(path: str) -> Dict[str, Any]:
    if not os.path.isfile(path):
        raise FileNotFoundError(f"项目文件不存在: {path}")
    with open(path, "r", encoding="utf-8") as fh:
        try:
            data = json.load(fh)
        except json.JSONDecodeError as exc:
            raise ValueError(f"项目文件不是合法 JSON: {path}: 第 {exc.lineno} 行 {exc.msg}") from exc
    return validate(data, path)


def _atomic_write_json(path: str, data: Any) -> None:
    folder = os.path.dirname(os.path.abspath(path)) or "."
    os.makedirs(folder, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".tmp-", suffix=".json", dir=folder)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def save(path: str, project: Dict[str, Any]) -> str:
    validate(project, path)
    project.setdefault("meta", {})["modified"] = now_iso()
    _atomic_write_json(path, project)
    return os.path.abspath(path)


def history_path(path: str) -> str:
    return path + ".history.json"


def _read_history(path: str) -> List[Dict[str, Any]]:
    hp = history_path(path)
    if not os.path.isfile(hp):
        return []
    try:
        with open(hp, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        return data if isinstance(data, list) else []
    except (OSError, json.JSONDecodeError):
        return []


def save_with_history(path: str, before: Dict[str, Any], after: Dict[str, Any], action: str) -> str:
    """Persist `after`, remembering `before` so that `undo` can bring it back."""
    hist = _read_history(path)
    hist.append({"action": action, "at": now_iso(), "project": before})
    _atomic_write_json(history_path(path), hist[-HISTORY_LIMIT:])
    return save(path, after)


def undo(path: str) -> Dict[str, Any]:
    hist = _read_history(path)
    if not hist:
        raise RuntimeError("没有可撤销的操作")
    last = hist.pop()
    save(path, last["project"])
    _atomic_write_json(history_path(path), hist)
    return {"undone": last.get("action", ""), "remaining": len(hist)}


def list_history(path: str) -> List[Dict[str, str]]:
    return [{"index": i, "action": h.get("action", ""), "at": h.get("at", "")}
            for i, h in enumerate(reversed(_read_history(path)))]


def mutate(path: str, action: str, fn) -> Any:
    """Load -> fn(project) -> save with history. Returns fn's result."""
    project = load(path)
    before = copy.deepcopy(project)
    result = fn(project)
    save_with_history(path, before, project, action)
    return result


def summary(project: Dict[str, Any]) -> Dict[str, Any]:
    kind = project["kind"]
    out: Dict[str, Any] = {"kind": kind, "title": project.get("title", "")}
    if kind == "doc":
        blocks = project.get("blocks", [])
        out["blocks"] = len(blocks)
        out["outline"] = [
            {"index": i, "type": b.get("type"), "preview": preview_block(b)} for i, b in enumerate(blocks)
        ]
        out["styles"] = sorted(project.get("styles", {}))
    elif kind == "sheet":
        out["sheets"] = [
            {"index": i, "name": s.get("name"), "cells": len(s.get("cells", {})), "charts": len(s.get("charts", []))}
            for i, s in enumerate(project["sheets"])
        ]
    else:
        out["size"] = project.get("size")
        out["theme"] = project.get("theme") if isinstance(project.get("theme"), str) else "custom"
        out["slides"] = [
            {
                "index": i,
                "layout": s.get("layout", "free"),
                "title": str(s.get("title", ""))[:60],
                "elements": len(s.get("elements", [])),
            }
            for i, s in enumerate(project.get("slides", []))
        ]
    return out


def preview_block(b: Dict[str, Any]) -> str:
    t = b.get("type")
    if t in ("heading", "paragraph", "quote"):
        text = b.get("text")
        if text is None:
            text = "".join(r.get("text", "") for r in b.get("runs", []))
        prefix = f"H{b.get('level', 1)} " if t == "heading" else ""
        return prefix + str(text)[:80]
    if t == "list":
        return f"{'编号' if b.get('ordered') else '项目符号'}列表 {len(b.get('items', []))} 项"
    if t == "table":
        rows = b.get("rows", [])
        return f"表格 {len(rows)}x{max((len(r) for r in rows), default=0)}"
    if t == "image":
        return f"图片 {os.path.basename(str(b.get('path', '')))}"
    if t == "page_break":
        return "—— 分页 ——"
    if t == "toc":
        return "目录"
    return t or "?"
