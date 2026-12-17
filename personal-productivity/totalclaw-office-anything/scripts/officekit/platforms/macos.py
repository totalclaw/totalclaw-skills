"""macOS backend: Microsoft Office for Mac, or Keynote / Pages / Numbers, via AppleScript.

* Scripts are fixed text; file paths reach them only as `on run argv` arguments,
  so a path can never change what the script does.
* An app that was not running is quit again afterwards; an app the user already
  had open is left open. A document the user already has open is exported
  without being closed.
* The first run triggers macOS's "allow Terminal to control Keynote" prompt
  (System Settings > Privacy & Security > Automation). That prompt is the OS,
  not this tool; refusing it simply makes this backend fail.
* WPS Office for Mac has no AppleScript dictionary, so PDF export drives its own
  menu (文件 › 输出为PDF格式) through macOS accessibility. WPS is sandboxed and
  may only write without asking inside ~/Downloads, so the source is copied into
  a private hidden folder there, exported, moved to the destination and the
  folder removed. Only the window opened for the job is closed. This needs
  System Settings > Privacy & Security > Accessibility for the terminal; the
  sandbox's own folder-permission prompt is never clicked by this code.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import time
import uuid
from typing import Dict, List, Optional

APP_BUNDLES = {
    "word": "Microsoft Word.app",
    "excel": "Microsoft Excel.app",
    "powerpoint": "Microsoft PowerPoint.app",
    "pages": "Pages.app",
    "numbers": "Numbers.app",
    "keynote": "Keynote.app",
    "wps": "wpsoffice.app",
    "libreoffice": "LibreOffice.app",
}
APP_NAMES = {"word": "Microsoft Word", "excel": "Microsoft Excel", "powerpoint": "Microsoft PowerPoint",
             "pages": "Pages", "numbers": "Numbers", "keynote": "Keynote", "wps": "wpsoffice",
             "libreoffice": "LibreOffice"}

FAMILY = {
    ".docx": "doc", ".doc": "doc", ".rtf": "doc", ".odt": "doc", ".txt": "doc", ".wps": "doc", ".pages": "doc",
    ".xlsx": "sheet", ".xls": "sheet", ".csv": "sheet", ".ods": "sheet", ".et": "sheet", ".numbers": "sheet",
    ".pptx": "deck", ".ppt": "deck", ".odp": "deck", ".dps": "deck", ".key": "deck",
}
WPS_BUNDLE_ID = "com.kingsoft.wpsoffice.mac"
WPS_OPENS = {".doc", ".docx", ".dot", ".dotx", ".docm", ".rtf", ".wps", ".wpt", ".txt",
             ".xls", ".xlsx", ".xlt", ".xltx", ".xlsm", ".csv", ".et", ".ett",
             ".ppt", ".pptx", ".pot", ".potx", ".pptm", ".pps", ".ppsx", ".dps", ".dpt"}


def app_path(key: str) -> Optional[str]:
    for base in ("/Applications", os.path.expanduser("~/Applications")):
        p = os.path.join(base, APP_BUNDLES[key])
        if os.path.isdir(p):
            return p
    return None


# ── WPS Office for Mac ──────────────────────────────────────────────────────
# Menu / dialog labels in the Chinese and English UI.
_WPS_EXPORT = r'''
on run argv
  set docName to item 1 of argv
  set waitMax to (item 2 of argv) as integer
  tell application "System Events"
    set p to first process whose bundle identifier is "com.kingsoft.wpsoffice.mac"
    set found to false
    repeat (waitMax * 2) times
      if exists window docName of p then
        set found to true
        exit repeat
      end if
      delay 0.5
    end repeat
    if not found then error "WPS 没有打开文档窗口: " & docName
    set frontmost of p to true
    perform action "AXRaise" of window docName of p
    delay 0.5
    set fileMenu to missing value
    repeat with mb in menu bar items of menu bar 1 of p
      if name of mb is "文件" or name of mb is "File" then
        set fileMenu to menu 1 of mb
        exit repeat
      end if
    end repeat
    if fileMenu is missing value then error "找不到 WPS 的“文件”菜单"
    set target to missing value
    repeat with mi in menu items of fileMenu
      set nm to name of mi
      if nm is not missing value then
        if nm starts with "输出为PDF" or nm starts with "Export to PDF" or nm starts with "Export as PDF" then
          set target to mi
          exit repeat
        end if
      end if
    end repeat
    if target is missing value then error "WPS 文件菜单里没有“输出为PDF”"
    click target
    set dlg to missing value
    repeat (waitMax * 2) times
      set names to {}
      try
        set names to name of windows of p
      end try
      repeat with wn in names
        set wn to contents of wn
        if wn is not missing value and (wn is "输出为PDF" or wn contains "PDF") and wn is not docName then
          set dlg to window wn of p
          exit repeat
        end if
      end repeat
      if dlg is not missing value then
        try
          set g to group 1 of dlg
          if exists (first button of g whose name is "开始输出" or name is "Start Export" or name is "Export") then exit repeat
        end try
      end if
      delay 0.5
    end repeat
    if dlg is missing value then error "没有出现“输出为PDF”对话框"
    set g to group 1 of dlg
    if not (exists (first pop up button of g whose name is "源文件夹" or name is "Source Folder")) then
      error "WPS 的“输出位置”不是“源文件夹”，请在 WPS 里改回后重试"
    end if
    click (first button of g whose name is "开始输出" or name is "Start Export" or name is "Export")
  end tell
end run
'''

_WPS_CLOSE = r'''
on run argv
  set docName to item 1 of argv
  set quitAfter to item 2 of argv
  tell application "System Events"
    set p to first process whose bundle identifier is "com.kingsoft.wpsoffice.mac"
    -- 1) close the export dialog; it can stay busy for a moment after the PDF is written
    repeat 20 times
      set dialogOpen to false
      set names to {}
      try
        set names to name of windows of p
      end try
      repeat with wn in names
        set wn to contents of wn
        if wn is not missing value and wn is not docName and wn contains "PDF" then
          set dialogOpen to true
          try
            click (first button of window wn of p whose description is "关闭按钮" or description is "close button")
          end try
        end if
      end repeat
      if not dialogOpen then exit repeat
      delay 0.5
    end repeat
    -- 2) close only the document this job opened, via WPS's own File > Close
    repeat 20 times
      if not (exists window docName of p) then exit repeat
      try
        perform action "AXRaise" of window docName of p
        delay 0.3
        repeat with mb in menu bar items of menu bar 1 of p
          if name of mb is "文件" or name of mb is "File" then
            repeat with mi in menu items of menu 1 of mb
              set nm to name of mi
              if nm is "关闭" or nm is "Close" then
                click mi
                exit repeat
              end if
            end repeat
            exit repeat
          end if
        end repeat
      end try
      delay 0.5
    end repeat
    set stillOpen to exists window docName of p
  end tell
  if stillOpen then error "WPS 文档窗口未能关闭: " & docName
  if quitAfter is "1" then
    delay 0.5
    tell application id "com.kingsoft.wpsoffice.mac" to quit
  end if
end run
'''


WPS_NOTES: List[str] = []  # non-fatal messages from the last WPS export


def _wps_running() -> bool:
    return _run(f'application id "{WPS_BUNDLE_ID}" is running', []).strip() == "true"


def wps_export_pdf(src: str, dst: str, timeout: int = 180) -> str:
    """Export with WPS for Mac via its 输出为PDF menu. Source is never opened in place."""
    app = app_path("wps")
    if not app:
        raise RuntimeError("未安装 WPS Office for Mac")
    ext = os.path.splitext(src)[1].lower()
    if ext not in WPS_OPENS:
        raise ValueError(f"WPS 不能打开 {ext}")
    if os.path.splitext(dst)[1].lower() != ".pdf":
        raise ValueError("WPS for Mac 只用于导出 PDF；其它格式会交给下一个后端")
    was_running = _wps_running()
    stem = os.path.splitext(os.path.basename(dst))[0] or "output"
    work = os.path.join(os.path.expanduser("~/Downloads"), f".officekit-{uuid.uuid4().hex[:12]}")
    os.makedirs(work)
    try:
        doc_name = stem + ext
        work_src = os.path.join(work, doc_name)
        shutil.copy2(src, work_src)
        produced = os.path.join(work, stem + ".pdf")
        close_error: List[str] = []
        subprocess.run(["open", "-g", "-a", app, work_src], check=True, timeout=60)
        try:
            _run(_WPS_EXPORT, [doc_name, "40"], timeout=120)
            deadline = time.time() + timeout
            last = -1
            while time.time() < deadline:
                if os.path.exists(produced):
                    size = os.path.getsize(produced)
                    if size > 0 and size == last:
                        break
                    last = size
                time.sleep(1)
            else:
                raise RuntimeError("WPS 在限定时间内没有生成 PDF")
        finally:
            try:
                _run(_WPS_CLOSE, [doc_name, "0" if was_running else "1"], timeout=60)
            except (RuntimeError, subprocess.TimeoutExpired) as exc:
                close_error.append(str(exc))
        os.makedirs(os.path.dirname(os.path.abspath(dst)), exist_ok=True)
        shutil.move(produced, dst)
        if close_error:  # the PDF is fine; tell the caller a WPS window was left open
            WPS_NOTES.append(close_error[0])
        return dst
    finally:
        shutil.rmtree(work, ignore_errors=True)


def detect() -> Dict[str, object]:
    found = {k: bool(app_path(k)) for k in APP_BUNDLES}
    return {
        "office": [k for k in ("word", "excel", "powerpoint") if found[k]],
        "iwork": [k for k in ("pages", "numbers", "keynote") if found[k]],
        "wps": found["wps"],
        "libreoffice_app": found["libreoffice"],
        "osascript": bool(shutil.which("osascript")),
    }


def _run(script: str, args: List[str], timeout: int = 300) -> str:
    proc = subprocess.run(["osascript", "-"] + args, input=script, capture_output=True, text=True,
                          timeout=timeout, check=False)
    if proc.returncode != 0:
        msg = (proc.stderr or proc.stdout).strip()
        if "-1743" in msg or "Not authorized" in msg:
            msg += "（需在 系统设置 > 隐私与安全性 > 自动化 中允许终端控制该应用）"
        elif "-25211" in msg or "assistive" in msg.lower() or "辅助访问" in msg:
            msg += "（需在 系统设置 > 隐私与安全性 > 辅助功能 中允许终端）"
        raise RuntimeError(f"AppleScript 失败: {msg}")
    return proc.stdout.strip()


# Shared preamble: remembers whether the app was running and whether the file was already open.
_IWORK = r'''
on run argv
  set srcPath to item 1 of argv
  set dstPath to item 2 of argv
  set fmtName to item 3 of argv
  set appName to item 4 of argv
  set wasRunning to application appName is running
  set srcFile to POSIX file srcPath
  set dstFile to POSIX file dstPath
  using terms from application "Keynote"
    tell application appName
      set userHadIt to false
      set theDoc to missing value
      repeat with d in documents
        try
          if POSIX path of ((file of d) as alias) is srcPath then
            set theDoc to d
            set userHadIt to true
          end if
        end try
      end repeat
      if theDoc is missing value then set theDoc to open srcFile
      if fmtName is "PDF" then
        export theDoc to dstFile as PDF
      else if fmtName is "Microsoft PowerPoint" then
        export theDoc to dstFile as Microsoft PowerPoint
      else
        error "unsupported format " & fmtName
      end if
      if not userHadIt then close theDoc saving no
      if not wasRunning then quit
    end tell
  end using terms from
end run
'''

_PAGES = _IWORK.replace('"Keynote"', '"Pages"').replace(
    'else if fmtName is "Microsoft PowerPoint" then\n        export theDoc to dstFile as Microsoft PowerPoint',
    'else if fmtName is "Microsoft Word" then\n        export theDoc to dstFile as Microsoft Word')
_NUMBERS = _IWORK.replace('"Keynote"', '"Numbers"').replace(
    'else if fmtName is "Microsoft PowerPoint" then\n        export theDoc to dstFile as Microsoft PowerPoint',
    'else if fmtName is "Microsoft Excel" then\n        export theDoc to dstFile as Microsoft Excel\n'
    '      else if fmtName is "CSV" then\n        export theDoc to dstFile as CSV')

_MS_WORD = r'''
on run argv
  set srcPath to item 1 of argv
  set dstPath to item 2 of argv
  set fmtName to item 3 of argv
  set wasRunning to application "Microsoft Word" is running
  tell application "Microsoft Word"
    set before to count of documents
    open (POSIX file srcPath) with read only
    set theDoc to active document
    if fmtName is "PDF" then
      save as theDoc file name dstPath file format format PDF
    else
      save as theDoc file name dstPath file format format document
    end if
    if (count of documents) > before then close theDoc saving no
    if not wasRunning then quit saving no
  end tell
end run
'''

_MS_PPT = r'''
on run argv
  set srcPath to item 1 of argv
  set dstPath to item 2 of argv
  set fmtName to item 3 of argv
  set wasRunning to application "Microsoft PowerPoint" is running
  tell application "Microsoft PowerPoint"
    set before to count of presentations
    open (POSIX file srcPath)
    set thePres to active presentation
    if fmtName is "PDF" then
      save thePres in (POSIX file dstPath) as save as PDF
    else
      save thePres in (POSIX file dstPath) as save as Open XML presentation
    end if
    if (count of presentations) > before then close thePres saving no
    if not wasRunning then quit saving no
  end tell
end run
'''

_MS_EXCEL = r'''
on run argv
  set srcPath to item 1 of argv
  set dstPath to item 2 of argv
  set fmtName to item 3 of argv
  set wasRunning to application "Microsoft Excel" is running
  tell application "Microsoft Excel"
    set before to count of workbooks
    open workbook workbook file name srcPath read only true
    set theBook to active workbook
    if fmtName is "PDF" then
      save as theBook filename dstPath file format PDF file format
    else
      save as theBook filename dstPath file format Excel XML file format
    end if
    if (count of workbooks) > before then close theBook saving no
    if not wasRunning then quit saving no
  end tell
end run
'''

# family -> output ext -> ordered (app key, script, format name)
ROUTES = {
    "doc": {"pdf": [("word", _MS_WORD, "PDF"), ("pages", _PAGES, "PDF")],
            "docx": [("word", _MS_WORD, "DOCX"), ("pages", _PAGES, "Microsoft Word")]},
    "sheet": {"pdf": [("excel", _MS_EXCEL, "PDF"), ("numbers", _NUMBERS, "PDF")],
              "xlsx": [("excel", _MS_EXCEL, "XLSX"), ("numbers", _NUMBERS, "Microsoft Excel")],
              "csv": [("numbers", _NUMBERS, "CSV")]},
    "deck": {"pdf": [("powerpoint", _MS_PPT, "PDF"), ("keynote", _IWORK, "PDF")],
             "pptx": [("powerpoint", _MS_PPT, "PPTX"), ("keynote", _IWORK, "Microsoft PowerPoint")]},
}
SUITE_APPS = {"office": {"word", "excel", "powerpoint"}, "iwork": {"pages", "numbers", "keynote"}}


def candidates(src: str, dst: str, suite: str) -> List[tuple]:
    fam = FAMILY.get(os.path.splitext(src)[1].lower())
    fmt = os.path.splitext(dst)[1].lower().lstrip(".")
    if not fam:
        return []
    return [r for r in ROUTES.get(fam, {}).get(fmt, []) if r[0] in SUITE_APPS.get(suite, set()) and app_path(r[0])]


def convert(src: str, dst: str, suite: str) -> str:
    src, dst = os.path.abspath(src), os.path.abspath(dst)
    if suite == "wps":
        return wps_export_pdf(src, dst)
    routes = candidates(src, dst, suite)
    if not routes:
        raise RuntimeError(f"{suite} 中没有能把 {os.path.basename(src)} 转成 {os.path.splitext(dst)[1]} 的已安装应用")
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    errors = []
    for key, script, fmt in routes:
        try:
            _run(script, [src, dst, fmt, APP_NAMES[key]])
            if os.path.exists(dst):
                return dst
            errors.append(f"{APP_NAMES[key]}: 未生成文件")
        except (RuntimeError, subprocess.TimeoutExpired) as exc:
            errors.append(f"{APP_NAMES[key]}: {exc}")
    raise RuntimeError("；".join(errors))


def open_file(path: str, app: str | None = None) -> None:
    cmd = ["open"]
    if app is None and app_path("wps") and os.path.splitext(path)[1].lower() in WPS_OPENS:
        app = "wps"
    if app:
        if app not in APP_NAMES:
            raise ValueError(f"未知应用: {app}；可用: {', '.join(APP_NAMES)}")
        cmd += ["-a", app_path(app) or APP_NAMES[app]]
    subprocess.run(cmd + [os.path.abspath(path)], check=True, timeout=60)
