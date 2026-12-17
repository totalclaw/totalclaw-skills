"""Checks on the exported PDF: page count, text that runs off the page, page previews.

Needs PyMuPDF (`pip install pymupdf`). It is optional: without it `verify`
reports that it was skipped instead of failing the build.
"""

from __future__ import annotations

import os
from typing import Any, Dict, List


def _pymupdf():
    try:
        import pymupdf as mod
    except ImportError:
        try:
            import fitz as mod  # older releases only ship the fitz name
        except ImportError:
            return None
    return mod


def available() -> bool:
    return _pymupdf() is not None


def check_pdf(pdf: str, tolerance: float = 1.0, preview_dir: str | None = None, dpi: int = 80) -> Dict[str, Any]:
    if not os.path.isfile(pdf):
        raise FileNotFoundError(pdf)
    if not available():
        return {"skipped": True, "reason": "未安装 PyMuPDF（pip install pymupdf）"}
    doc = _pymupdf().open(pdf)
    off_page: List[Dict[str, Any]] = []
    empty_pages = []
    previews = []
    for no, page in enumerate(doc, start=1):
        rect = page.rect
        spans = 0
        for block in page.get_text("dict").get("blocks", []):
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    text = (span.get("text") or "").strip()
                    if not text:
                        continue
                    spans += 1
                    x0, y0, x1, y1 = span["bbox"]
                    if x0 < -tolerance or y0 < -tolerance or x1 > rect.width + tolerance \
                            or y1 > rect.height + tolerance:
                        off_page.append({"page": no, "text": text[:40], "bbox": [round(v, 1) for v in span["bbox"]]})
        if spans == 0 and not page.get_images():
            empty_pages.append(no)
        if preview_dir:
            os.makedirs(preview_dir, exist_ok=True)
            out = os.path.join(preview_dir, f"page-{no:03d}.png")
            page.get_pixmap(dpi=dpi).save(out)
            previews.append(out)
    result = {"pages": doc.page_count, "off_page_text": off_page, "empty_pages": empty_pages,
              "ok": not off_page}
    if preview_dir:
        result["previews"] = previews
    doc.close()
    return result
