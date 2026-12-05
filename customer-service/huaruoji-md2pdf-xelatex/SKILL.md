---
name: md2pdf
description: |
  使用完整的 LaTeX 数学公式渲染和 CJK（中文/日文/韩文）支持将 Markdown 文件转换为 PDF。当用户要求将 Markdown 转换为 PDF、将报告渲染为 PDF、将注释导出为 PDF 或从 Markdown 生成可打印文档时使用。处理 $...$ 内联和 $$...$$ 显示数学、代码块、表格和混合 CJK/拉丁文本。需要 pandoc + texlive-xetex。
description_en: "Convert Markdown files to PDF with full LaTeX math formula rendering and CJK (Chinese/Japanese/Korean) support. Use when the user asks to convert Markdown to PDF, render reports as PDF, export notes as PDF, or generate printable documents from Markdown. Handles $...$ inline and $$...$$ display math, code blocks, tables, and mixed CJK/Latin text. Requires pandoc + texlive-xetex."
description_ar: "حوّل ملفات Markdown إلى PDF مع عرض كامل لصيغ LaTeX الرياضية ودعم CJK (الصينية/اليابانية/الكورية). استخدمه عندما يطلب المستخدم تحويل Markdown إلى PDF أو عرض تقرير كـ PDF أو تصدير ملاحظات كـ PDF أو إنشاء مستند قابل للطباعة من Markdown. يتعامل مع الرياضيات المضمنة $...$ والمعروضة $$...$$ وكتل الشيفرة والجداول والنصوص المختلطة CJK/اللاتينية. يتطلب pandoc + texlive-xetex."
description_ms: "Tukar fail Markdown kepada PDF menggunakan pemaparan formula matematik LaTeX penuh dan sokongan CJK (Cina/Jepun/Korea). Gunakan apabila pengguna meminta untuk menukar Markdown kepada PDF, memaparkan laporan sebagai PDF, mengeksport nota sebagai PDF atau menjana dokumen boleh cetak daripada Markdown. Mengendalikan matematik sebaris $...$ dan paparan $$...$$, blok kod, jadual dan teks CJK/Latin bercampur. Memerlukan pandoc + texlive-xetex."
description_vi: "Chuyển đổi tệp Markdown sang PDF với kết xuất công thức toán học LaTeX đầy đủ và hỗ trợ CJK (tiếng Trung/Nhật/Hàn). Sử dụng khi người dùng yêu cầu chuyển đổi Markdown sang PDF, kết xuất báo cáo thành PDF, xuất ghi chú sang PDF hoặc tạo tài liệu có thể in từ Markdown. Xử lý toán nội tuyến $...$ và hiển thị $$...$$, khối mã, bảng và văn bản hỗn hợp CJK/Latin. Yêu cầu pandoc + texlive-xetex."

---

# md2pdf

Convert Markdown → PDF via Pandoc + XeLaTeX. Full LaTeX math + CJK support.

## Prerequisites

System packages (apt):

```
pandoc texlive-xetex texlive-fonts-recommended texlive-fonts-extra texlive-latex-extra texlive-lang-chinese
```

## Quick Convert

```bash
bash <skill_dir>/scripts/md2pdf.sh input.md output.pdf
```

The script auto-detects CJK content, picks suitable fonts, sanitizes emoji, adds TOC, and configures XeLaTeX.

## Manual Pandoc Command

For fine-grained control, run pandoc directly:

```bash
pandoc input.md -o output.pdf \
  --pdf-engine=xelatex \
  -f markdown-smart \
  -H header.tex \
  -V mainfont="DejaVu Sans" \
  -V monofont="DejaVu Sans Mono" \
  -V geometry:margin=20mm \
  -V fontsize=10pt \
  -V colorlinks=true \
  --highlight-style=tango \
  --toc -V toc-title="Table of Contents"
```

Where `header.tex` contains:

```latex
\usepackage{xeCJK}
\setCJKmainfont{<CJK font name>}
```

## Key Details

- **Math**: Pandoc natively converts `$...$` (inline) and `$$...$$` (display) to LaTeX math. No MathJax/KaTeX needed.
- **CJK fonts**: Script auto-detects from: Noto Sans CJK SC > WenQuanYi Micro Hei > Droid Sans Fallback > AR PL UMing CN.
- **Emoji**: Replaced with text equivalents (`✅` → `[Y]`, `❌` → `[N]`, `⭐` → `*`) since most LaTeX fonts lack emoji glyphs.
- **Smart quotes**: Use `-f markdown-smart` to avoid curly quote rendering issues.
- **Long tables**: Pandoc may struggle with complex tables; keep tables simple or use `longtable` LaTeX package.

## Troubleshooting

| Problem | Fix |
|---------|-----|
| Missing character warnings | Check `fc-list :lang=zh` for available CJK fonts; install `fonts-noto-cjk` if needed |
| `xelatex not found` | Install `texlive-xetex` |
| PDF has no math rendering | Ensure markdown uses `$...$` / `$$...$$` (not HTML math tags) |
| Broken table layout | Simplify table or add `-V geometry:margin=15mm` for more width |
