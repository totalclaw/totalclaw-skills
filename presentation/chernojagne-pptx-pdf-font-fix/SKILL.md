---
name: pptx-pdf-font-fix
description: |
  通过修补 PPTX 文件中的文本透明度来修复 PDF 导出中的 PowerPoint 字体嵌入问题。当用户的 PPTX 文件中导出的 PDF 显示错误/默认字体而不是预期的下载/自定义字体时使用，即使启用了字体嵌入也是如此。通过对完全不透明的文本运行应用最小 (1%) 透明度来工作，这会强制 PowerPoint 在 PDF 导出期间正确嵌入字体。
description_en: "Fix PowerPoint font embedding issues in PDF exports by patching text transparency in PPTX files. Use when a user's PPTX file exports a PDF that shows the wrong/default font instead of the intended downloaded/custom font, even with font embedding enabled. Works by applying minimal (1%) transparency to fully opaque text runs, which forces PowerPoint to embed fonts correctly during PDF export."
description_ar: "إصلاح مشكلات تضمين الخطوط في PowerPoint عند تصدير PDF عبر تعديل شفافية النص في ملفات PPTX. استخدمها عندما تعرض ملفات PDF المصدّرة من ملفات PPTX للمستخدم خطوطًا خاطئة/افتراضية بدلًا من الخطوط المطلوبة التي تم تنزيلها/المخصصة، حتى مع تفعيل تضمين الخطوط. تعمل عبر تطبيق شفافية دنيا (1%) على نطاقات النص المعتمة تمامًا، مما يفرض على PowerPoint تضمين الخطوط بشكل صحيح أثناء تصدير PDF."
description_ms: "Betulkan isu pembenaman fon PowerPoint dalam eksport PDF dengan menampal ketelusan teks dalam fail PPTX. Digunakan apabila PDF yang dieksport daripada fail PPTX pengguna menunjukkan fon salah/lalai dan bukannya fon yang dimuat turun/tersuai yang dijangka, walaupun pembenaman fon didayakan. Berfungsi dengan menggunakan ketelusan minimum (1%) pada jajaran teks yang tidak telus sepenuhnya, yang memaksa PowerPoint membenamkan fon dengan betul semasa eksport PDF."
description_vi: "Khắc phục sự cố nhúng phông chữ PowerPoint trong bản xuất PDF bằng cách vá độ trong suốt của văn bản trong tệp PPTX. Dùng khi PDF xuất từ tệp PPTX của người dùng hiển thị phông chữ sai/mặc định thay vì phông chữ tải xuống/tùy chỉnh mong muốn, ngay cả khi đã bật nhúng phông chữ. Hoạt động bằng cách áp dụng độ trong suốt tối thiểu (1%) cho các đoạn văn bản hoàn toàn không trong suốt, điều này buộc PowerPoint nhúng phông chữ đúng cách trong quá trình xuất PDF."

---

# PPT Font Fix

## Problem

PowerPoint's "Export to PDF" can fail to embed downloaded/custom fonts, substituting built-in defaults, even when:
- Fonts are properly installed and embeddable
- "Embed fonts in the file" is checked in PowerPoint options

## Workaround

Applying a tiny transparency (1%) to text with 0% transparency forces PowerPoint to correctly embed fonts in PDF output. This is visually imperceptible but changes how PowerPoint processes the font during export.

## Usage

```bash
python3 scripts/fix_font_transparency.py input.pptx [output.pptx] [--transparency 1]
```

### Options

- `output` -- Output PPTX path (default: `input_fixed.pptx`)
- `--transparency, -t` -- Transparency % to apply (default: 1)

## Behavior

- Only patches text runs that are fully opaque (0% transparency)
- Leaves text that already has any transparency untouched
- Safe to run multiple times
- Only modifies slide XML (`ppt/slides/slideN.xml`), not layouts/masters

## Workflow

1. Receive PPTX file from user
2. Run the fix script: `python3 scripts/fix_font_transparency.py input.pptx`
3. Return the patched PPTX to the user
4. User opens patched file in PowerPoint and exports to PDF -- fonts now embed correctly

## Note

PDF export must be done from PowerPoint desktop. Server-side converters (LibreOffice, Graph API) do not reproduce the same font embedding behavior.
