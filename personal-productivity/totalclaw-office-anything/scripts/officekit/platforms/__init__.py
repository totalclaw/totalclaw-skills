"""Picks the office backend for the machine this runs on.

    Windows : Microsoft Office (COM) -> WPS Office (COM) -> LibreOffice
    macOS   : WPS Office (menu automation, PDF) -> Microsoft Office (AppleScript)
              -> Keynote/Pages/Numbers -> LibreOffice
    Linux   : LibreOffice

`via` narrows the chain: auto | office | wps | iwork | libreoffice.
"""

from __future__ import annotations

import os
import platform
import subprocess
import sys
from typing import Dict, List

from . import libreoffice

IS_WINDOWS = sys.platform.startswith("win")
IS_MAC = sys.platform == "darwin"


def os_name() -> str:
    return "windows" if IS_WINDOWS else "macos" if IS_MAC else "linux"


def chain(via: str = "auto") -> List[str]:
    if IS_WINDOWS:
        order = ["office", "wps", "libreoffice"]
    elif IS_MAC:
        order = ["wps", "office", "iwork", "libreoffice"]
    else:
        order = ["libreoffice"]
    if via in (None, "", "auto"):
        return order
    if via not in order:
        raise ValueError(f"本机（{os_name()}）不支持 --via {via}；可选: auto, {', '.join(order)}")
    return [via]


def detect() -> Dict[str, object]:
    info: Dict[str, object] = {
        "os": os_name(),
        "os_version": platform.platform(),
        "python": sys.version.split()[0],
        "libreoffice": libreoffice.find_soffice(),
    }
    if IS_WINDOWS:
        from . import windows

        info["windows"] = windows.detect()
    elif IS_MAC:
        from . import macos

        info["macos"] = macos.detect()
    info["chain"] = chain()
    return info


def convert(src: str, dst: str, via: str = "auto") -> Dict[str, object]:
    """Try each backend in order; report which one produced the file."""
    if not os.path.isfile(src):
        raise FileNotFoundError(src)
    errors = []
    for suite in chain(via):
        try:
            if suite == "libreoffice":
                out = libreoffice.convert(src, dst)
            elif IS_WINDOWS:
                from . import windows

                out = windows.convert(src, dst, suite)
            else:
                from . import macos

                macos.WPS_NOTES.clear()
                out = macos.convert(src, dst, suite)
                if macos.WPS_NOTES:
                    return {"output": os.path.abspath(out), "via": suite, "skipped": errors,
                            "notes": list(macos.WPS_NOTES)}
            return {"output": os.path.abspath(out), "via": suite, "skipped": errors}
        except Exception as exc:  # noqa: BLE001 - collect and try the next backend
            errors.append({"via": suite, "error": str(exc)[:500]})
    raise RuntimeError("所有后端都失败: " + "; ".join(f"{e['via']}: {e['error']}" for e in errors))


def open_file(path: str, app: str | None = None) -> None:
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    if IS_WINDOWS:
        from . import windows

        windows.open_file(path, app)
    elif IS_MAC:
        from . import macos

        macos.open_file(path, app)
    else:
        subprocess.run(["xdg-open", os.path.abspath(path)], check=True, timeout=60)
