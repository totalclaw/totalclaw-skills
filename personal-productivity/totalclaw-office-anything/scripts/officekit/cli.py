"""Command line: `python office.py <command> ...`. Every command prints one JSON object.

Success: {"ok": true, ...}. Failure: {"ok": false, "error": "..."} with exit code 1
(2 for usage errors). Output is UTF-8 on every platform.
"""

from __future__ import annotations

import argparse
import importlib
import json
import os
import sys
from typing import Any, Dict, List

from . import __version__, edit, inspect_files, lint, platforms, project, themes, verify
from . import deck as deckmod

RENDER_EXT = {"doc": ".docx", "sheet": ".xlsx", "deck": ".pptx"}


class UsageError(Exception):
    pass


def emit(data: Dict[str, Any], code: int = 0) -> int:
    out = {"ok": code == 0}
    out.update(data)
    text = json.dumps(out, ensure_ascii=False, indent=2, default=str)
    try:
        sys.stdout.buffer.write((text + "\n").encode("utf-8"))
        sys.stdout.flush()
    except AttributeError:  # pragma: no cover - stdout replaced in tests
        print(text)
    return code


def jarg(text: str, what: str) -> Any:
    """JSON from an argument; `@file.json` reads the file (handy for long payloads)."""
    if text is None:
        return None
    if text.startswith("@"):
        with open(text[1:], "r", encoding="utf-8") as fh:
            text = fh.read()
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise UsageError(f"{what} 不是合法 JSON: {exc.msg}（第 {exc.pos} 个字符）") from exc


# values that must stay text even when they look like numbers ("fmt=0.00", "color=000000")
TEXT_KEYS = {"fmt", "color", "fill", "font", "text", "name", "style", "parent", "highlight", "align", "valign"}


def kv_pairs(pairs: List[str]) -> Dict[str, Any]:
    out = {}
    for p in pairs or []:
        if "=" not in p:
            raise UsageError(f"属性格式应为 key=value: {p}")
        k, v = p.split("=", 1)
        k = k.strip()
        if k in TEXT_KEYS:
            out[k] = v
            continue
        try:
            out[k] = json.loads(v)
        except json.JSONDecodeError:
            out[k] = v
    return out


def check_out(path: str, overwrite: bool) -> str:
    if os.path.exists(path) and not overwrite:
        raise FileExistsError(f"输出已存在: {path}（加 --overwrite 覆盖）")
    return path


# ── command handlers ────────────────────────────────────────────────────────
def c_doctor(a):
    info = platforms.detect()
    libs = {}
    for mod, pip in (("docx", "python-docx"), ("openpyxl", "openpyxl"), ("pptx", "python-pptx"),
                     ("PIL", "Pillow"), ("pymupdf", "pymupdf (可选，用于 verify)")):
        try:
            m = importlib.import_module(mod)
            libs[pip] = getattr(m, "__version__", "ok")
        except ImportError:
            libs[pip] = None
    info["python_libs"] = libs
    info["officekit"] = __version__
    missing = [k for k, v in libs.items() if v is None and "可选" not in k]
    info["ready_to_build"] = not missing
    if missing:
        info["hint"] = "pip install -r requirements.txt"
    return emit(info)


def c_new(a):
    if os.path.exists(a.path) and not a.overwrite:
        raise FileExistsError(f"已存在: {a.path}（加 --overwrite 覆盖）")
    p = project.new_project(a.kind, a.title or "", page=a.page, landscape=a.landscape, size=a.size,
                            theme=a.theme, author=a.author or "")
    return emit({"path": project.save(a.path, p), "project": project.summary(p)})


def c_show(a):
    p = project.load(a.path)
    out = project.summary(p)
    if a.full:
        out["project"] = p
    out["history"] = project.list_history(a.path)[:5]
    return emit(out)


def c_undo(a):
    return emit(project.undo(a.path))


def _mut(path, action, fn):
    return emit(project.mutate(path, action, fn))


def c_doc(a):
    op = a.op
    if op == "heading":
        blk = {"type": "heading", "level": a.level, "text": a.text}
    elif op == "paragraph":
        blk = {"type": "paragraph", "text": a.text}
        blk.update(kv_pairs(a.prop))
        if a.style:
            blk["style"] = a.style
    elif op == "list":
        blk = {"type": "list", "ordered": a.ordered, "items": list(a.items)}
    elif op == "table":
        rows = jarg(a.rows, "--rows")
        blk = {"type": "table", "rows": rows, "header": not a.no_header}
        if a.caption:
            blk["caption"] = a.caption
    elif op == "image":
        blk = {"type": "image", "path": a.image}
        if a.width:
            blk["width"] = a.width
        if a.caption:
            blk["caption"] = a.caption
    elif op == "page-break":
        blk = {"type": "page_break"}
    elif op == "toc":
        blk = {"type": "toc", "levels": a.levels}
    elif op == "block":
        blk = jarg(a.json, "--json")
    elif op == "remove":
        return _mut(a.path, f"doc remove {a.index}", lambda p: edit.doc_remove(p, a.index))
    elif op == "move":
        return _mut(a.path, f"doc move {a.index}->{a.to}", lambda p: edit.doc_move(p, a.index, a.to))
    elif op == "set":
        patch = kv_pairs(a.prop)
        if a.text is not None:
            patch["text"] = a.text
        return _mut(a.path, f"doc set {a.index}", lambda p: edit.doc_set(p, a.index, patch))
    elif op == "replace":
        return _mut(a.path, f"doc replace {a.find}", lambda p: edit.doc_replace(p, a.find, a.repl))
    elif op == "style":
        return _mut(a.path, f"style {a.name}", lambda p: edit.style_set(p, a.name, kv_pairs(a.prop)))
    elif op == "style-remove":
        return _mut(a.path, f"style remove {a.name}", lambda p: edit.style_remove(p, a.name))
    else:  # pragma: no cover
        raise UsageError(op)
    return _mut(a.path, f"doc add {blk.get('type')}", lambda p: edit.doc_add(p, blk, a.at))


def c_sheet(a):
    op = a.op
    if op == "add":
        return _mut(a.path, f"sheet add {a.name}", lambda p: edit.sheet_add(p, a.name, a.at))
    if op == "remove":
        return _mut(a.path, f"sheet remove {a.sheet}", lambda p: edit.sheet_remove(p, a.sheet))
    if op == "rename":
        return _mut(a.path, f"sheet rename {a.sheet}", lambda p: edit.sheet_rename(p, a.sheet, a.name))
    if op == "set":
        return _mut(a.path, f"set {a.ref}",
                    lambda p: edit.cell_set(p, a.sheet, a.ref, a.value, kv_pairs(a.prop)))
    if op == "get":
        return emit(edit.cell_get(project.load(a.path), a.sheet, a.ref))
    if op == "fill":
        rows = jarg(a.rows, "--rows")
        return _mut(a.path, f"fill {a.start}", lambda p: edit.range_set(p, a.sheet, a.start, rows))
    if op == "format":
        return _mut(a.path, f"format {a.range}", lambda p: edit.range_format(p, a.sheet, a.range, kv_pairs(a.prop)))
    if op == "merge":
        return _mut(a.path, f"merge {a.range}", lambda p: edit.sheet_merge(p, a.sheet, a.range))
    if op == "layout":
        return _mut(a.path, "layout", lambda p: edit.sheet_layout(
            p, a.sheet, kv_pairs(a.width), kv_pairs(a.height), a.freeze, a.filter))
    if op == "chart":
        chart = jarg(a.json, "--json")
        return _mut(a.path, "chart", lambda p: edit.sheet_chart(p, a.sheet, chart))
    raise UsageError(op)  # pragma: no cover


def c_deck(a):
    op = a.op
    if op == "add":
        slide = jarg(a.json, "--json") if a.json else {}
        if a.layout:
            slide["layout"] = a.layout
        if a.title is not None:
            slide["title"] = a.title
        return _mut(a.path, f"slide add {slide.get('layout', '')}", lambda p: edit.slide_add(p, slide, a.at))
    if op == "remove":
        return _mut(a.path, f"slide remove {a.index}", lambda p: edit.slide_remove(p, a.index))
    if op == "move":
        return _mut(a.path, f"slide move {a.index}->{a.to}", lambda p: edit.slide_move(p, a.index, a.to))
    if op == "duplicate":
        return _mut(a.path, f"slide duplicate {a.index}", lambda p: edit.slide_duplicate(p, a.index))
    if op == "set":
        patch = jarg(a.json, "--json")
        return _mut(a.path, f"slide set {a.index}", lambda p: edit.slide_set(p, a.index, patch))
    if op == "element":
        el = jarg(a.json, "--json")
        return _mut(a.path, f"element add {a.index}", lambda p: edit.element_add(p, a.index, el))
    if op == "element-remove":
        return _mut(a.path, f"element remove {a.index}.{a.element}",
                    lambda p: edit.element_remove(p, a.index, a.element))
    if op == "theme":
        theme = jarg(a.theme, "theme") if a.theme.strip().startswith("{") else a.theme
        themes.resolve(theme)

        def setter(p):
            edit._need(p, "deck")
            p["theme"] = theme
            return {"theme": theme}

        return _mut(a.path, "theme", setter)
    raise UsageError(op)  # pragma: no cover


def c_themes(a):
    return emit({"themes": themes.list_themes(), "fonts_on_this_machine": themes.system_fonts()})


def c_layouts(a):
    return emit({"layouts": deckmod.list_layouts(),
                 "components": sorted(deckmod.COMPONENTS), "primitives": list(deckmod.PRIMITIVES)})


def c_lint(a):
    p = project.load(a.path)
    if p["kind"] != "deck":
        raise UsageError("lint 只用于 deck 项目")
    res = lint.lint_project(p)
    code = 1 if a.min_score is not None and res["score"] < a.min_score else 0
    return emit(res, code)


def _render(p, out, base_dir):
    kind = p["kind"]
    if kind == "doc":
        from . import render_docx as r
    elif kind == "sheet":
        from . import render_xlsx as r
    else:
        from . import render_pptx as r
    return r.render(p, out, base_dir)


def c_build(a):
    p = project.load(a.path)
    ext = RENDER_EXT[p["kind"]]
    out = a.output or os.path.splitext(a.path)[0] + ext
    if os.path.splitext(out)[1].lower() != ext:
        raise UsageError(f"{p['kind']} 项目只能生成 {ext}；要其它格式请先 build 再 export")
    check_out(out, a.overwrite)
    result: Dict[str, Any] = {"output": os.path.abspath(out), "kind": p["kind"]}
    if p["kind"] == "deck":
        report = lint.lint_project(p)
        result["lint"] = {"score": report["score"], "counts": report["counts"]}
    result.update(_render(p, out, os.path.dirname(os.path.abspath(a.path))))
    if a.pdf:
        pdf = os.path.splitext(out)[0] + ".pdf"
        check_out(pdf, a.overwrite)
        result["pdf"] = platforms.convert(out, pdf, a.via)
        if a.verify:
            result["verify"] = verify.check_pdf(pdf)
    return emit(result)


def c_export(a):
    if os.path.abspath(a.src) == os.path.abspath(a.output):
        raise UsageError("输出不能覆盖源文件")
    check_out(a.output, a.overwrite)
    return emit(platforms.convert(a.src, a.output, a.via))


def c_inspect(a):
    return emit(inspect_files.inspect(a.file, a.max_rows))


def c_fill(a):
    data = jarg(a.data, "--data")
    if not isinstance(data, dict):
        raise UsageError("--data 必须是 JSON 对象，如 {\"name\": \"张三\"}")
    return emit(inspect_files.fill(a.template, a.output, data, a.overwrite))


def c_verify(a):
    res = verify.check_pdf(a.pdf, preview_dir=a.preview)
    return emit(res, 0 if res.get("ok", True) else 1)


def c_open(a):
    platforms.open_file(a.file, a.app)
    return emit({"opened": os.path.abspath(a.file)})


# ── parser ──────────────────────────────────────────────────────────────────
def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="office.py", description="TotalClaw Office Anything：生成 / 读取 / 转换 Word、Excel、PowerPoint")
    ap.add_argument("--version", action="version", version=__version__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("doctor", help="检查本机系统、办公软件和 Python 依赖").set_defaults(fn=c_doctor)

    p = sub.add_parser("new", help="新建项目文件（doc / sheet / deck）")
    p.add_argument("kind", choices=project.KINDS)
    p.add_argument("path")
    p.add_argument("--title")
    p.add_argument("--author")
    p.add_argument("--page", default="a4", help="doc 纸张: a4/a3/a5/letter/legal")
    p.add_argument("--landscape", action="store_true")
    p.add_argument("--size", default="16:9", help="deck 比例: 16:9 / 4:3 / 16:10")
    p.add_argument("--theme", default="business")
    p.add_argument("--overwrite", action="store_true")
    p.set_defaults(fn=c_new)

    p = sub.add_parser("show", help="查看项目大纲")
    p.add_argument("path")
    p.add_argument("--full", action="store_true", help="同时输出完整 JSON")
    p.set_defaults(fn=c_show)

    p = sub.add_parser("undo", help="撤销项目的上一步修改")
    p.add_argument("path")
    p.set_defaults(fn=c_undo)

    # doc
    d = sub.add_parser("doc", help="编辑 Word 项目").add_subparsers(dest="op", required=True)

    def dp(name, help_):
        q = d.add_parser(name, help=help_)
        q.add_argument("path")
        return q

    q = dp("heading", "加标题")
    q.add_argument("text")
    q.add_argument("--level", "-l", type=int, default=1)
    q.add_argument("--at", type=int)
    q = dp("paragraph", "加段落")
    q.add_argument("text")
    q.add_argument("--style")
    q.add_argument("--prop", "-p", action="append", help="key=value，如 bold=true align=center size=12")
    q.add_argument("--at", type=int)
    q = dp("list", "加列表")
    q.add_argument("items", nargs="+")
    q.add_argument("--ordered", action="store_true")
    q.add_argument("--at", type=int)
    q = dp("table", "加表格")
    q.add_argument("--rows", required=True, help='JSON 二维数组或 @file.json')
    q.add_argument("--no-header", action="store_true")
    q.add_argument("--caption")
    q.add_argument("--at", type=int)
    q = dp("image", "加图片")
    q.add_argument("image")
    q.add_argument("--width", help="如 12cm")
    q.add_argument("--caption")
    q.add_argument("--at", type=int)
    q = dp("page-break", "加分页符")
    q.add_argument("--at", type=int)
    q = dp("toc", "加目录域")
    q.add_argument("--levels", type=int, default=3)
    q.add_argument("--at", type=int)
    q = dp("block", "加任意块（JSON）")
    q.add_argument("--json", required=True)
    q.add_argument("--at", type=int)
    q = dp("remove", "删除块")
    q.add_argument("index", type=int)
    q = dp("move", "移动块")
    q.add_argument("index", type=int)
    q.add_argument("to", type=int)
    q = dp("set", "修改块")
    q.add_argument("index", type=int)
    q.add_argument("--text")
    q.add_argument("--prop", "-p", action="append")
    q = dp("replace", "全文查找替换")
    q.add_argument("find")
    q.add_argument("repl")
    q = dp("style", "新建或修改命名样式")
    q.add_argument("name")
    q.add_argument("--prop", "-p", action="append", required=True)
    q = dp("style-remove", "删除命名样式")
    q.add_argument("name")
    for name, parser in d.choices.items():
        parser.set_defaults(fn=c_doc)

    # sheet
    s = sub.add_parser("sheet", help="编辑 Excel 项目").add_subparsers(dest="op", required=True)

    def sp(name, help_, sheet=True):
        q = s.add_parser(name, help=help_)
        q.add_argument("path")
        if sheet:
            q.add_argument("--sheet", "-s", default="0", help="工作表序号或名称，默认第一个")
        return q

    q = sp("add", "加工作表", sheet=False)
    q.add_argument("name")
    q.add_argument("--at", type=int)
    sp("remove", "删工作表")
    q = sp("rename", "重命名工作表")
    q.add_argument("name")
    q = sp("set", "写单元格（值以 = 开头即公式）")
    q.add_argument("ref")
    q.add_argument("value", nargs="?")
    q.add_argument("--prop", "-p", action="append", help="fmt=0.00 bold=true fill=#FFF2CC ...")
    q = sp("get", "读单元格")
    q.add_argument("ref")
    q = sp("fill", "从某格起批量写二维数据")
    q.add_argument("start")
    q.add_argument("--rows", required=True)
    q = sp("format", "批量设置区域格式")
    q.add_argument("range")
    q.add_argument("--prop", "-p", action="append", required=True)
    q = sp("merge", "合并单元格")
    q.add_argument("range")
    q = sp("layout", "列宽 / 行高 / 冻结 / 筛选")
    q.add_argument("--width", action="append", help="A=18")
    q.add_argument("--height", action="append", help="1=28")
    q.add_argument("--freeze", help="如 A2 冻结首行")
    q.add_argument("--filter", help="如 A1:D20")
    q = sp("chart", "加图表")
    q.add_argument("--json", required=True, help='{"chart":"column","data":"B1:C8","categories":"A2:A8","anchor":"E2"}')
    for name, parser in s.choices.items():
        parser.set_defaults(fn=c_sheet)

    # deck
    k = sub.add_parser("deck", help="编辑 PPT 项目").add_subparsers(dest="op", required=True)

    def kp(name, help_):
        q = k.add_parser(name, help=help_)
        q.add_argument("path")
        return q

    q = kp("add", "加一页")
    q.add_argument("--layout", choices=sorted(deckmod.LAYOUTS))
    q.add_argument("--title")
    q.add_argument("--json", help="整页 JSON（可用 @file.json）")
    q.add_argument("--at", type=int)
    for name in ("remove", "duplicate"):
        q = kp(name, {"remove": "删一页", "duplicate": "复制一页"}[name])
        q.add_argument("index", type=int)
    q = kp("move", "移动页")
    q.add_argument("index", type=int)
    q.add_argument("to", type=int)
    q = kp("set", "修改页字段（值为 null 即删除该字段）")
    q.add_argument("index", type=int)
    q.add_argument("--json", required=True)
    q = kp("element", "往页里加元素")
    q.add_argument("index", type=int)
    q.add_argument("--json", required=True)
    q = kp("element-remove", "删页内元素")
    q.add_argument("index", type=int)
    q.add_argument("element", type=int)
    q = kp("theme", "换主题（名称或 JSON）")
    q.add_argument("theme")
    for name, parser in k.choices.items():
        parser.set_defaults(fn=c_deck)

    sub.add_parser("themes", help="列出主题").set_defaults(fn=c_themes)
    sub.add_parser("layouts", help="列出版式和组件").set_defaults(fn=c_layouts)

    p = sub.add_parser("lint", help="检查 deck 排版问题")
    p.add_argument("path")
    p.add_argument("--min-score", type=float, help="低于此分数时退出码为 1")
    p.set_defaults(fn=c_lint)

    p = sub.add_parser("build", help="项目 -> .docx/.xlsx/.pptx（可选同时导出 PDF）")
    p.add_argument("path")
    p.add_argument("-o", "--output")
    p.add_argument("--pdf", action="store_true", help="再用本机办公软件导出 PDF")
    p.add_argument("--verify", action="store_true", help="导出 PDF 后检查文字出界")
    p.add_argument("--via", default="auto", help="auto / office / wps / iwork / libreoffice")
    p.add_argument("--overwrite", action="store_true")
    p.set_defaults(fn=c_build)

    p = sub.add_parser("export", help="格式转换 / 导出 PDF（用本机办公软件）")
    p.add_argument("src")
    p.add_argument("-o", "--output", required=True, help="目标文件，按扩展名决定格式")
    p.add_argument("--via", default="auto")
    p.add_argument("--overwrite", action="store_true")
    p.set_defaults(fn=c_export)

    p = sub.add_parser("inspect", help="读取现有 .docx/.xlsx/.pptx 的结构和文字")
    p.add_argument("file")
    p.add_argument("--max-rows", type=int, default=50)
    p.set_defaults(fn=c_inspect)

    p = sub.add_parser("fill", help="把模板里的 {{占位符}} 替换成数据，另存新文件")
    p.add_argument("template")
    p.add_argument("-o", "--output", required=True)
    p.add_argument("--data", required=True, help="JSON 对象或 @data.json")
    p.add_argument("--overwrite", action="store_true")
    p.set_defaults(fn=c_fill)

    p = sub.add_parser("verify", help="检查 PDF：页数、文字出界，可选输出预览图")
    p.add_argument("pdf")
    p.add_argument("--preview", help="把每页渲染成 PNG 放到此目录")
    p.set_defaults(fn=c_verify)

    p = sub.add_parser("open", help="用本机办公软件打开文件给用户看")
    p.add_argument("file")
    p.add_argument("--app", help="macOS 可指定: keynote/pages/numbers/powerpoint/word/excel/wps/libreoffice")
    p.set_defaults(fn=c_open)
    return ap


def main(argv: List[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.fn(args)
    except UsageError as exc:
        return emit({"error": str(exc)}, 2)
    except (ValueError, KeyError, IndexError, FileNotFoundError, FileExistsError, RuntimeError,
            deckmod.DeckError, OSError) as exc:
        msg = str(exc)
        if isinstance(exc, KeyError) and exc.args:
            msg = str(exc.args[0])
        return emit({"error": msg, "type": type(exc).__name__}, 1)
