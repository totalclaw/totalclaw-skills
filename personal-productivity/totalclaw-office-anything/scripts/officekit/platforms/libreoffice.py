"""LibreOffice headless conversion (Windows, macOS, Linux).

Runs `soffice --headless --convert-to` with a throw-away user profile, so it
works even while the user has LibreOffice open and never touches their settings.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Optional

FILTERS = {  # output ext -> convert-to argument
    "pdf": "pdf", "docx": "docx", "doc": "doc", "odt": "odt", "rtf": "rtf", "txt": "txt:Text",
    "xlsx": "xlsx", "xls": "xls", "ods": "ods", "csv": "csv",
    "pptx": "pptx", "ppt": "ppt", "odp": "odp", "html": "html", "png": "png",
}


def find_soffice() -> Optional[str]:
    for name in ("soffice", "libreoffice"):
        p = shutil.which(name)
        if p:
            return p
    if sys.platform == "darwin":
        for base in ("/Applications", os.path.expanduser("~/Applications")):
            p = os.path.join(base, "LibreOffice.app/Contents/MacOS/soffice")
            if os.path.isfile(p):
                return p
    if sys.platform.startswith("win"):
        for env in ("PROGRAMFILES", "PROGRAMFILES(X86)"):
            base = os.environ.get(env)
            if base:
                p = os.path.join(base, "LibreOffice", "program", "soffice.exe")
                if os.path.isfile(p):
                    return p
    return None


# WPS native formats are stored in the Office 97-2003 binary formats (Kingsoft keeps them
# compatible), so they are read and written through the matching Microsoft extension.
WPS_ALIAS = {".wps": ".doc", ".wpt": ".dot", ".et": ".xls", ".ett": ".xlt", ".dps": ".ppt", ".dpt": ".pot"}


def convert(src: str, dst: str, timeout: int = 300) -> str:
    soffice = find_soffice()
    if not soffice:
        raise RuntimeError("未找到 LibreOffice（soffice）")
    src, dst = os.path.abspath(src), os.path.abspath(dst)
    dst_ext = os.path.splitext(dst)[1].lower()
    ext = WPS_ALIAS.get(dst_ext, dst_ext).lstrip(".")
    if ext not in FILTERS:
        raise ValueError(f"LibreOffice 不支持导出 {dst_ext}；可用: {', '.join(sorted(FILTERS))}, wps, et, dps")
    with tempfile.TemporaryDirectory(prefix="officekit-lo-") as work:
        src_ext = os.path.splitext(src)[1].lower()
        if src_ext in WPS_ALIAS:  # hand LibreOffice the extension it recognises
            alias = os.path.join(work, "source" + WPS_ALIAS[src_ext])
            shutil.copy2(src, alias)
            src = alias
        profile = Path(work, "profile").as_uri()
        outdir = os.path.join(work, "out")
        os.makedirs(outdir)
        cmd = [soffice, f"-env:UserInstallation={profile}", "--headless", "--norestore", "--nolockcheck",
               "--convert-to", FILTERS[ext], "--outdir", outdir, src]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, check=False)
        produced = [f for f in os.listdir(outdir) if not f.startswith(".")]
        if proc.returncode != 0 or not produced:
            raise RuntimeError(f"LibreOffice 转换失败: {(proc.stderr or proc.stdout).strip()[:400]}")
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.move(os.path.join(outdir, produced[0]), dst)
    return dst
