"""Offline tests: build / edit / inspect / fill / lint. No office suite needed.

Run:  python -m pytest -q tests
Set OFFICEKIT_NATIVE=1 to also exercise the installed office suite (export to PDF).
"""

import json
import os
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(HERE, "..", "scripts")
EXAMPLES = os.path.join(HERE, "..", "examples")
sys.path.insert(0, SCRIPTS)

from officekit import cli, deck, edit, inspect_files, lint, project, units  # noqa: E402


def run(*args):
    """Run the real entry point in a subprocess, return (exit code, parsed JSON)."""
    proc = subprocess.run([sys.executable, os.path.join(SCRIPTS, "office.py"), *args],
                          capture_output=True, timeout=600)
    out = proc.stdout.decode("utf-8")
    return proc.returncode, json.loads(out)


# ── units ───────────────────────────────────────────────────────────────────
def test_units():
    assert units.to_pt("1in") == 72
    assert round(units.to_pt("2.54cm"), 3) == 72
    assert units.parse_color("#abc") == (0xAA, 0xBB, 0xCC)
    assert units.parse_color("primary", {"primary": "#010203"}) == (1, 2, 3)
    assert units.split_range("C4:A1") == (1, 1, 4, 3)
    assert units.index_to_col(28) == "AB" and units.col_to_index("AB") == 28
    assert units.coerce_scalar("=SUM(A1:A3)") == "=SUM(A1:A3)"
    assert units.coerce_scalar("3.5") == 3.5 and units.coerce_scalar("007") == 7
    with pytest.raises(ValueError):
        units.parse_color("nope")
    assert round(units.contrast_ratio((0, 0, 0), (255, 255, 255)), 1) == 21.0


# ── doc ─────────────────────────────────────────────────────────────────────
def test_doc_roundtrip(tmp_path):
    path = str(tmp_path / "r.json")
    code, res = run("new", "doc", path, "--title", "测试报告")
    assert code == 0 and res["ok"]
    assert run("doc", "heading", path, "第一章 概述")[0] == 0
    assert run("doc", "paragraph", path, "正文{{name}}内容", "-p", "bold=true", "-p", "align=center")[0] == 0
    assert run("doc", "list", path, "甲", "乙", "--ordered")[0] == 0
    assert run("doc", "table", path, "--rows", '[["地区","销量"],["华东",120]]')[0] == 0
    assert run("doc", "toc", path, "--at", "0")[0] == 0
    assert run("doc", "replace", path, "正文", "这是正文")[1]["replaced"] == 1
    code, res = run("show", path)
    assert [b["type"] for b in res["outline"]] == ["toc", "heading", "paragraph", "list", "table"]
    out = str(tmp_path / "r.docx")
    code, res = run("build", path, "-o", out)
    assert code == 0, res
    info = inspect_files.inspect(out)
    texts = [b.get("text") for b in info["blocks"]]
    assert "第一章 概述" in texts and info["tables"] == 1
    assert info["placeholders"] == ["name"]
    heading = [b for b in info["blocks"] if b["type"] == "heading"][0]
    assert heading["level"] == 1
    # refuses to overwrite without --overwrite
    code, res = run("build", path, "-o", out)
    assert code == 1 and "已存在" in res["error"]


def test_undo(tmp_path):
    path = str(tmp_path / "u.json")
    run("new", "doc", path)
    run("doc", "paragraph", path, "一")
    run("doc", "paragraph", path, "二")
    assert len(project.load(path)["blocks"]) == 2
    code, res = run("undo", path)
    assert code == 0 and res["remaining"] == 1
    assert [b["text"] for b in project.load(path)["blocks"]] == ["一"]


def test_doc_styles(tmp_path):
    p = project.new_project("doc", "x")
    edit.style_set(p, "强调", {"bold": True, "color": "#C00000", "size": 14})
    edit.doc_add(p, {"type": "paragraph", "text": "警示", "style": "强调"})
    with pytest.raises(ValueError):
        edit.style_set(p, "坏", {"blink": True})
    with pytest.raises(ValueError):
        edit.style_remove(p, "强调")  # still used
    from officekit import render_docx

    out = str(tmp_path / "s.docx")
    assert render_docx.render(p, out)["warnings"] == []
    from docx import Document

    run0 = Document(out).paragraphs[0].runs[0]
    assert run0.bold and run0.font.size.pt == 14 and str(run0.font.color.rgb) == "C00000"


# ── sheet ───────────────────────────────────────────────────────────────────
def test_sheet(tmp_path):
    path = str(tmp_path / "s.json")
    run("new", "sheet", path, "--title", "销售")
    run("sheet", "rename", path, "销售明细")
    run("sheet", "fill", path, "A1", "--rows", '[["地区","Q1","Q2"],["华东",10,12],["华南",8,9.5]]')
    run("sheet", "set", path, "D2", "=SUM(B2:C2)", "-p", "fmt=0.0")
    run("sheet", "format", path, "A1:C1", "-p", "bold=true", "-p", "fill=#DDEBF7")
    run("sheet", "merge", path, "E1:F1")
    run("sheet", "layout", path, "--width", "A=16", "--freeze", "A2", "--filter", "A1:D3")
    run("sheet", "chart", path, "--json", '{"chart":"column","data":"B1:C3","categories":"A2:A3","anchor":"H2"}')
    code, res = run("sheet", "get", path, "D2", "-s", "销售明细")
    assert res["cell"] == {"f": "=SUM(B2:C2)", "fmt": "0.0"}
    out = str(tmp_path / "s.xlsx")
    code, res = run("build", path, "-o", out)
    assert code == 0, res
    from openpyxl import load_workbook

    ws = load_workbook(out)["销售明细"]
    assert ws["B2"].value == 10 and ws["D2"].value == "=SUM(B2:C2)" and ws["A1"].font.bold
    assert ws.freeze_panes == "A2" and "E1:F1" in [str(r) for r in ws.merged_cells.ranges]
    assert len(ws._charts) == 1
    code, res = run("sheet", "set", path, "ZZZZ1", "x")
    assert code == 1


# ── deck ────────────────────────────────────────────────────────────────────
def test_demo_deck_builds_clean(tmp_path):
    src = os.path.join(EXAMPLES, "deck-demo.json")
    report = lint.lint_project(project.load(src))
    assert report["counts"]["error"] == 0 and report["counts"]["warn"] == 0, report
    out = str(tmp_path / "d.pptx")
    code, res = run("build", src, "-o", out)
    assert code == 0 and res["slides"] == 13
    info = inspect_files.inspect(out)
    assert info["size"] == [960, 540] and len(info["slides"]) == 13
    all_text = json.dumps(info, ensure_ascii=False)
    for needle in ("2026 年度工作汇报", "18.6万", "办公室"):
        assert needle in all_text
    kinds = {s.get("chart") for sl in info["slides"] for s in sl["shapes"]}
    assert any(k and "COLUMN" in k for k in kinds)


def test_deck_edit_and_lint(tmp_path):
    path = str(tmp_path / "k.json")
    run("new", "deck", path, "--theme", "government")
    run("deck", "add", path, "--layout", "cover", "--title", "专题汇报")
    run("deck", "add", path, "--layout", "bullets", "--json", '{"title":"要点","items":["一","二"]}')
    run("deck", "element", path, "1", "--json", '{"type":"pill","box":[820,470,90,28],"text":"重点"}')
    run("deck", "duplicate", path, "1")
    run("deck", "move", path, "2", "0")
    run("deck", "set", path, "0", "--json", '{"title":"改过的", "notes":"讲稿"}')
    p = project.load(path)
    assert [s.get("layout") for s in p["slides"]] == ["bullets", "cover", "bullets"]
    assert p["slides"][0]["title"] == "改过的"
    # a deliberately broken slide is reported
    edit.element_add(p, 0, {"type": "text", "box": [900, 500, 200, 100], "text": "出界" * 40, "size": 9,
                            "color": "#EEEEEE"})
    rep = lint.lint_project(p)
    msgs = " ".join(f["message"] for f in rep["slides"][0]["findings"])
    assert "超出画布" in msgs and "小于下限" in msgs and "对比度" in msgs
    code, res = run("lint", path, "--min-score", "99")
    assert code == 0
    with pytest.raises(deck.DeckError):
        deck.prepare({"kind": "deck", "slides": [{"layout": "nope"}]})


def test_dark_theme_and_custom(tmp_path):
    p = project.load(os.path.join(EXAMPLES, "deck-demo.json"))
    for theme in ("tech", {"base": "academic", "colors": {"primary": "#8B0012"}}):
        p["theme"] = theme
        rep = lint.lint_project(p)
        assert rep["counts"]["error"] == 0
        from officekit import render_pptx

        render_pptx.render(p, str(tmp_path / "t.pptx"))


def test_image_fit(tmp_path):
    from PIL import Image

    img = tmp_path / "wide.png"
    Image.new("RGB", (400, 100), (200, 30, 30)).save(img)
    p = project.new_project("deck", "img")
    p["slides"] = [{"elements": [{"type": "image", "box": [100, 100, 200, 200], "path": str(img)},
                                 {"type": "image", "box": [400, 100, 200, 200], "path": str(img), "fit": "cover"},
                                 {"type": "image", "box": [0, 0, 10, 10], "path": "missing.png"}]}]
    from officekit import render_pptx

    res = render_pptx.render(p, str(tmp_path / "i.pptx"))
    assert any("missing.png" in w for w in res["warnings"])
    shapes = inspect_files.inspect(str(tmp_path / "i.pptx"))["slides"][0]["shapes"]
    contain, cover = shapes[0]["box"], shapes[1]["box"]
    assert contain[2] == 200 and contain[3] == 50 and contain[1] == 175  # letterboxed, centred
    assert cover[2] == 200 and cover[3] == 200


# ── fill ────────────────────────────────────────────────────────────────────
def test_fill_split_runs(tmp_path):
    from docx import Document

    tpl = tmp_path / "tpl.docx"
    d = Document()
    para = d.add_paragraph()
    for piece in ("尊敬的{{", "na", "me}}，您的编号是 {{id}}。{{unknown}}"):
        r = para.add_run(piece)
    r.bold = True
    d.add_table(rows=1, cols=1).cell(0, 0).text = "{{id}}"
    d.save(tpl)
    out = tmp_path / "out.docx"
    code, res = run("fill", str(tpl), "-o", str(out), "--data", '{"name":"张三","id":"A-7"}')
    assert code == 0 and res["replaced"] == 3 and res["missing"] == ["unknown"]
    doc = Document(out)
    assert doc.paragraphs[0].text == "尊敬的张三，您的编号是 A-7。{{unknown}}"
    assert doc.tables[0].cell(0, 0).text == "A-7"
    code, res = run("fill", str(tpl), "-o", str(tpl), "--data", "{}")
    assert code == 1  # never in place


def test_fill_xlsx_keeps_numbers(tmp_path):
    from openpyxl import Workbook, load_workbook

    tpl = tmp_path / "t.xlsx"
    wb = Workbook()
    wb.active["A1"] = "{{amount}}"
    wb.active["A2"] = "合计 {{amount}} 元"
    wb.save(tpl)
    out = tmp_path / "o.xlsx"
    inspect_files.fill(str(tpl), str(out), {"amount": 1200})
    ws = load_workbook(out).active
    assert ws["A1"].value == 1200 and ws["A2"].value == "合计 1200 元"


# ── cli contract ────────────────────────────────────────────────────────────
def test_cli_errors_are_json(tmp_path):
    code, res = run("show", str(tmp_path / "missing.json"))
    assert code == 1 and res["ok"] is False and "不存在" in res["error"]
    code, res = run("doc", "table", str(tmp_path / "x.json"), "--rows", "[oops")
    assert code in (1, 2) and res["ok"] is False
    code, res = run("layouts")
    assert {"cover", "cards", "chart"} <= {x["name"] for x in res["layouts"]}
    code, res = run("doctor")
    assert code == 0 and res["os"] in ("windows", "macos", "linux")


# ── languages / right-to-left ───────────────────────────────────────────────
AR = "تم ربط 12 نظامًا، بزيادة 42٪ مقارنة بالعام الماضي."


def test_direction_detection():
    assert units.text_direction(AR) == "rtl"
    assert units.text_direction("Báo cáo quý") == "ltr"
    assert units.text_direction("12 / 3") is None
    assert units.dominant_direction([AR, "Q1"]) == "rtl"
    assert units.dominant_direction(["季度报告", "Laporan suku tahun"]) == "ltr"
    assert units.resolve_direction("rtl", ["English"]) == "rtl"
    with pytest.raises(ValueError):
        units.resolve_direction("up", [])


def test_rtl_doc(tmp_path):
    from docx import Document
    from docx.oxml.ns import qn

    proj = {"kind": "doc", "title": "t", "blocks": [
        {"type": "heading", "level": 1, "text": "التقرير الفصلي"},
        {"type": "paragraph", "text": AR, "size": 14, "bold": True},
        {"type": "paragraph", "text": "English line"},
        {"type": "table", "rows": [["القسم", "النسبة"], ["المكتب", "100٪"]]}]}
    path = tmp_path / "a.json"
    path.write_text(json.dumps(proj, ensure_ascii=False), encoding="utf-8")
    code, out = run("build", str(path), "-o", str(tmp_path / "a.docx"))
    assert code == 0 and out["ok"], out
    doc = Document(str(tmp_path / "a.docx"))
    paras = doc.paragraphs
    assert paras[0]._p.pPr.find(qn("w:bidi")) is not None          # Arabic heading
    assert paras[1]._p.pPr.find(qn("w:bidi")) is not None          # Arabic paragraph
    assert paras[2]._p.pPr is None or paras[2]._p.pPr.find(qn("w:bidi")) is None  # English stays LTR
    rpr = paras[1].runs[0]._r.rPr
    assert rpr.find(qn("w:rtl")) is not None
    assert rpr.find(qn("w:szCs")) is not None and rpr.find(qn("w:bCs")) is not None  # Arabic honours size/bold
    assert rpr.find(qn("w:rFonts")).get(qn("w:cs")) == "Arial"
    assert doc.tables[0]._tbl.tblPr.find(qn("w:bidiVisual")) is not None


def test_rtl_deck_mirrors(tmp_path):
    proj = {"kind": "deck", "title": "t", "size": "16:9", "slides": [
        {"layout": "bullets", "title": "نظرة عامة", "items": [AR]},
        {"layout": "timeline", "title": "خطة", "items": [{"label": "Q1", "title": "أ"}, {"label": "Q2", "title": "ب"}]}]}
    prep = deck.prepare(project.validate(json.loads(json.dumps(proj))))
    assert prep["direction"] == "rtl"
    ltr = deck.prepare(project.validate(dict(json.loads(json.dumps(proj)), direction="ltr")))
    W = prep["canvas"].W
    for a, b in zip(prep["slides"][0]["primitives"], ltr["slides"][0]["primitives"]):
        assert abs(a["box"][0] - (W - b["box"][0] - b["box"][2])) < 1e-6   # mirrored across the centre
    path = tmp_path / "k.json"
    path.write_text(json.dumps(proj, ensure_ascii=False), encoding="utf-8")
    code, out = run("build", str(path), "-o", str(tmp_path / "k.pptx"))
    assert code == 0 and out["ok"], out
    from pptx import Presentation

    prs = Presentation(str(tmp_path / "k.pptx"))
    rtl = [p for sh in prs.slides[0].shapes if sh.has_text_frame for p in sh.text_frame.paragraphs
           if p._p.pPr is not None and p._p.pPr.get("rtl") == "1"]
    assert len(rtl) >= 2


def test_rtl_sheet(tmp_path):
    import openpyxl

    p = str(tmp_path / "s.json")
    assert run("new", "sheet", p)[0] == 0
    assert run("sheet", "fill", p, "A1", "--rows", json.dumps([["المنطقة", "الربع الأول"], ["الرياض", 120]]))[0] == 0
    code, out = run("build", p, "-o", str(tmp_path / "s.xlsx"))
    assert code == 0, out
    assert openpyxl.load_workbook(str(tmp_path / "s.xlsx")).active.sheet_view.rightToLeft


def test_latin_scripts_stay_ltr():
    proj = {"kind": "deck", "title": "t", "slides": [
        {"layout": "bullets", "title": "Tổng quan năm 2026", "items": ["Hoàn thành 12 hệ thống", "Laporan suku tahun"]}]}
    assert deck.prepare(project.validate(proj))["direction"] == "ltr"


def test_slide_key_check():
    bad = {"kind": "deck", "title": "t", "slides": [{"layout": "cards", "title": "x", "cards": [{"title": "a"}]}]}
    with pytest.raises(deck.DeckError, match="不认识字段 cards"):
        deck.prepare(project.validate(bad))
    empty = {"kind": "deck", "title": "t", "slides": [{"layout": "timeline", "title": "x"}]}
    with pytest.raises(deck.DeckError, match="缺少 items"):
        deck.prepare(project.validate(empty))
    with pytest.raises(ValueError):
        project.validate({"kind": "deck", "size": "21:9", "slides": []})
    assert project.validate({"kind": "deck", "size": "4:3", "slides": []})["size"] == [720, 540]


@pytest.mark.skipif(os.environ.get("OFFICEKIT_NATIVE") != "1", reason="set OFFICEKIT_NATIVE=1 to use the office suite")
@pytest.mark.parametrize("kind", ["deck", "doc", "sheet"])
def test_native_pdf(tmp_path, kind):
    path = str(tmp_path / f"{kind}.json")
    if kind == "deck":
        src = os.path.join(EXAMPLES, "deck-demo.json")
    else:
        run("new", kind, path, "--title", "原生导出")
        if kind == "doc":
            run("doc", "heading", path, "原生导出测试")
            run("doc", "paragraph", path, "这一段由本机办公软件转成 PDF。")
        else:
            run("sheet", "fill", path, "A1", "--rows", '[["项目","数量"],["甲",1],["乙",2]]')
        src = path
    ext = cli.RENDER_EXT[kind]
    code, res = run("build", src, "-o", str(tmp_path / f"out{ext}"), "--pdf", "--verify",
                    "--via", os.environ.get("OFFICEKIT_VIA", "auto"))
    assert code == 0, res
    assert os.path.getsize(res["pdf"]["output"]) > 1000
    assert res["verify"].get("ok", True), res["verify"]
