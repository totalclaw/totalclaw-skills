---
name: wps-word-automation
description: 通过 COM 在 Windows 上自动执行常见的 Word/WPS 文档操作（读取文本、替换、插入、标题、页眉/页脚、分页符、合并、拆分、导出到 PDF/TXT、添加/替换图像）。用于单文档操作（无批处理）。
description_en: "Automate common Word/WPS document operations (read text, replace, insert, header, header/footer, page breaks, merge, split, export to PDF/TXT, add/replace images) on Windows via COM. For single document operations (no batch processing)."
description_ar: "أتمتة عمليات مستند Word/WPS الشائعة (قراءة النص، الاستبدال، الإدراج، الرأس، الرأس/التذييل، فواصل الصفحات، الدمج، الانقسام، التصدير إلى PDF/TXT، إضافة/استبدال الصور) على Windows عبر COM. لعمليات مستند واحد (بدون معالجة الدفعات)."
description_ms: "Automasi operasi dokumen Word/WPS biasa pada Windows melalui COM (baca teks, ganti, sisip, tajuk, pengepala/kaki, pemisah halaman, gabung, pisah, eksport ke PDF/TXT, tambah/ganti imej). Untuk operasi dokumen tunggal (tanpa kelompok)."
description_vi: "Tự động thực hiện các thao tác tài liệu Word/WPS phổ biến trên Windows qua COM (đọc văn bản, thay thế, chèn, tiêu đề, đầu trang/chân trang, ngắt trang, hợp nhất, tách, xuất sang PDF/TXT, thêm/thay thế hình ảnh). Dùng cho thao tác một tài liệu (không xử lý hàng loạt)."

---

# WPS/Word Automation (Windows)

Use the bundled Python script to control Word or WPS via COM.

## Requirements

- Windows with **Microsoft Word** or **WPS Writer** installed.
- Python + **pywin32** (`python -m pip install pywin32`).

## Quick start

```bash
python {baseDir}/scripts/wps_word_automation.py read --input "C:\path\file.docx"
python {baseDir}/scripts/wps_word_automation.py replace --input "C:\path\file.docx" --find "旧" --replace "新" --save "C:\path\out.docx"
python {baseDir}/scripts/wps_word_automation.py export --input "C:\path\file.docx" --format pdf --output "C:\path\out.pdf"
```

## Commands

### read
Extract plain text.

```bash
python {baseDir}/scripts/wps_word_automation.py read --input "C:\path\file.docx" --output "C:\path\out.txt"
```

### replace
Find/replace text.

```bash
python {baseDir}/scripts/wps_word_automation.py replace --input "C:\path\file.docx" --find "old" --replace "new" --save "C:\path\out.docx"
```

### insert
Insert text at start/end.

```bash
python {baseDir}/scripts/wps_word_automation.py insert --input "C:\path\file.docx" --text "Hello" --where start --save "C:\path\out.docx"
```

### headings
Apply Heading 1/2/3 to matching lines.

```bash
python {baseDir}/scripts/wps_word_automation.py headings --input "C:\path\file.docx" --level 1 --prefix "# " --save "C:\path\out.docx"
```

### header-footer
Set header/footer text.

```bash
python {baseDir}/scripts/wps_word_automation.py header-footer --input "C:\path\file.docx" --header "标题" --footer "页脚" --save "C:\path\out.docx"
```

### page-break
Insert a page break at the end.

```bash
python {baseDir}/scripts/wps_word_automation.py page-break --input "C:\path\file.docx" --save "C:\path\out.docx"
```

### merge
Merge multiple docs into one.

```bash
python {baseDir}/scripts/wps_word_automation.py merge --inputs "a.docx" "b.docx" --output "merged.docx"
```

### split
Split by page ranges (e.g., "1-3,4-6").

```bash
python {baseDir}/scripts/wps_word_automation.py split --input "C:\path\file.docx" --pages "1-3,4-6" --outdir "C:\out"
```

### export
Export to PDF or TXT.

```bash
python {baseDir}/scripts/wps_word_automation.py export --input "C:\path\file.docx" --format pdf --output "C:\path\out.pdf"
python {baseDir}/scripts/wps_word_automation.py export --input "C:\path\file.docx" --format txt --output "C:\path\out.txt"
```

### image
Add or replace image at the end.

```bash
python {baseDir}/scripts/wps_word_automation.py image --input "C:\path\file.docx" --image "C:\path\img.png" --save "C:\path\out.docx"
```

## Notes

- If WPS is installed, try `--app wps`; otherwise default uses Word.
- Use `--visible true` if you need to watch the UI.
- Avoid batch usage; this skill is for single-document operations.
