"""Windows backend: Microsoft Office or WPS Office through COM automation (pywin32).

Rules this module keeps, because the user is usually working in the same suite:

* Word / Excel (and WPS Writer / Spreadsheets) are started as a *separate*
  instance with DispatchEx, so the user's open windows are never reused, and
  only that private instance is quit afterwards.
* PowerPoint (and WPS Presentation) is single-instance. If it was already
  running it is reused and left running; only the presentation opened here is
  closed. It is quit only when this module started it and nothing else is open.
* Source files are opened read-only. No process is ever killed.
* Office is not driven from Session 0 (services, SSH logons): there it can
  block forever on dialogs nobody can see, so the backend refuses and the
  chain moves on to LibreOffice.
"""

from __future__ import annotations

import os
from contextlib import contextmanager
from typing import Dict, List

# (Microsoft ProgID, WPS ProgID)
PROGIDS = {
    "word": ("Word.Application", "KWPS.Application"),
    "excel": ("Excel.Application", "KET.Application"),
    "powerpoint": ("PowerPoint.Application", "KWPP.Application"),
}
SUITE_INDEX = {"office": 0, "wps": 1}

# SaveAs format codes, shared by Microsoft Office and WPS
WORD_FORMATS = {"docx": 16, "doc": 0, "pdf": 17, "rtf": 6, "txt": 7, "html": 10, "odt": 23, "xps": 18}
EXCEL_FORMATS = {"xlsx": 51, "xls": 56, "csv": 62, "pdf": None, "ods": 60, "html": 44}
PPT_FORMATS = {"pptx": 24, "ppt": 1, "pdf": 32, "odp": 35, "png": 18, "jpg": 17, "ppsx": 28}

APP_FOR_EXT = {
    ".docx": "word", ".doc": "word", ".rtf": "word", ".odt": "word", ".wps": "word", ".txt": "word",
    ".dotx": "word", ".docm": "word",
    ".xlsx": "excel", ".xls": "excel", ".csv": "excel", ".ods": "excel", ".et": "excel", ".xlsm": "excel",
    ".pptx": "powerpoint", ".ppt": "powerpoint", ".odp": "powerpoint", ".dps": "powerpoint", ".pptm": "powerpoint",
    ".ppsx": "powerpoint",
}


def _registered(progid: str) -> bool:
    try:
        import winreg
    except ImportError:
        return False
    try:
        with winreg.OpenKey(winreg.HKEY_CLASSES_ROOT, progid + "\\CLSID"):
            return True
    except OSError:
        return False


def detect() -> Dict[str, object]:
    suites: Dict[str, List[str]] = {"office": [], "wps": []}
    for app, (ms, wps) in PROGIDS.items():
        if _registered(ms):
            suites["office"].append(app)
        if _registered(wps):
            suites["wps"].append(app)
    try:
        import win32com.client  # noqa: F401

        pywin32 = True
    except ImportError:
        pywin32 = False
    sid = session_id()
    return {"suites": suites, "pywin32": pywin32, "session": sid, "desktop_session": sid not in (0, None)}


def _com():
    try:
        import pythoncom
        import win32com.client
    except ImportError as exc:
        raise RuntimeError("缺少 pywin32：pip install pywin32") from exc
    return pythoncom, win32com.client


def _running(progid: str):
    _, client = _com()
    try:
        return client.GetActiveObject(progid)
    except Exception:  # noqa: BLE001 - "not running" surfaces as a COM error
        return None


def session_id() -> int | None:
    """Terminal-services session of this process; 0 means a service session without a desktop."""
    try:
        import ctypes

        sid = ctypes.c_ulong()
        if ctypes.windll.kernel32.ProcessIdToSessionId(os.getpid(), ctypes.byref(sid)):  # type: ignore[attr-defined]
            return int(sid.value)
    except (AttributeError, OSError):
        pass
    return None


def _need(obj, what: str):
    if obj is None:
        raise RuntimeError(f"{what} 没有返回对象（文件可能在受保护视图中打开，或 Office 正弹出对话框等待处理）")
    return obj


@contextmanager
def _session(app_kind: str, suite: str):
    pythoncom, client = _com()
    progid = PROGIDS[app_kind][SUITE_INDEX[suite]]
    if not _registered(progid):
        raise RuntimeError(f"本机未注册 {progid}（{suite} 的 {app_kind} 未安装）")
    if session_id() == 0:
        raise RuntimeError("当前进程运行在 Session 0（服务或 SSH 登录，没有桌面），Office/WPS 在这里会卡在看不见的对话框上；"
                           "请在已登录的桌面会话里运行，或用 --via libreoffice")
    pythoncom.CoInitialize()
    app = None
    owned = False
    try:
        if app_kind == "powerpoint":
            app = _running(progid)
            if app is None:
                app = client.Dispatch(progid)
                owned = True
        else:
            app = client.DispatchEx(progid)  # private instance, never the user's window
            owned = True
            try:
                app.Visible = False
            except Exception:  # noqa: BLE001
                pass
        try:
            app.DisplayAlerts = 0
        except Exception:  # noqa: BLE001
            pass
        yield app
    finally:
        if app is not None and owned:
            try:
                busy = app.Presentations.Count if app_kind == "powerpoint" else 0
            except Exception:  # noqa: BLE001
                busy = 0
            if not busy:
                try:
                    app.Quit()
                except Exception:  # noqa: BLE001
                    pass
        app = None
        pythoncom.CoUninitialize()


def convert(src: str, dst: str, suite: str) -> str:
    src, dst = os.path.abspath(src), os.path.abspath(dst)
    app_kind = APP_FOR_EXT.get(os.path.splitext(src)[1].lower())
    if not app_kind:
        raise ValueError(f"不支持的源格式: {src}")
    fmt = os.path.splitext(dst)[1].lower().lstrip(".")
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with _session(app_kind, suite) as app:
        if app_kind == "word":
            if fmt not in WORD_FORMATS:
                raise ValueError(f"Word 不能导出为 .{fmt}；可用: {', '.join(WORD_FORMATS)}")
            doc = _need(app.Documents.Open(src, ConfirmConversions=False, ReadOnly=True, AddToRecentFiles=False,
                                           Visible=False), "Word 打开文件")
            try:
                if fmt == "pdf":
                    doc.ExportAsFixedFormat(dst, 17)
                else:
                    doc.SaveAs2(dst, WORD_FORMATS[fmt])
            finally:
                doc.Close(0)
        elif app_kind == "excel":
            if fmt not in EXCEL_FORMATS:
                raise ValueError(f"Excel 不能导出为 .{fmt}；可用: {', '.join(EXCEL_FORMATS)}")
            wb = _need(app.Workbooks.Open(src, UpdateLinks=0, ReadOnly=True, AddToMru=False), "Excel 打开文件")
            try:
                if fmt == "pdf":
                    wb.ExportAsFixedFormat(0, dst)
                else:
                    wb.SaveAs(dst, EXCEL_FORMATS[fmt])
            finally:
                wb.Close(False)
        else:
            if fmt not in PPT_FORMATS:
                raise ValueError(f"PowerPoint 不能导出为 .{fmt}；可用: {', '.join(PPT_FORMATS)}")
            pres = _need(app.Presentations.Open(src, True, False, False), "PowerPoint 打开文件")  # ReadOnly, Untitled, WithWindow
            try:
                pres.SaveAs(dst, PPT_FORMATS[fmt])
            finally:
                pres.Close()
    if not os.path.exists(dst):
        raise RuntimeError(f"{suite} 报告成功但没有生成文件: {dst}")
    return dst


def open_file(path: str, app: str | None = None) -> None:
    os.startfile(os.path.abspath(path))  # type: ignore[attr-defined]  # default associated app
