---
name: create-dxf
description: 根据源自自然语言设计提示的严格、经过验证的 JSON 规范创建 RFQ 就绪的 2D DXF（和可选的 SVG 预览）文件。用于板材/板材零件（水刀/激光/铣机），如安装板、角撑板、支架、孔图案和槽。
description_en: "Create RFQ-ready 2D DXF (and optional SVG preview) files based on strict, proven JSON specifications derived from natural language design prompts. For use on board/board parts (waterjet/laser/router) such as mounting plates, gussets, brackets, hole patterns and slots."
description_ar: "قم بإنشاء ملفات 2D DXF (ومعاينة SVG اختيارية) جاهزة لطلب عرض الأسعار (RFQ) استنادًا إلى مواصفات JSON الصارمة والمثبتة المستمدة من مطالبات تصميم اللغة الطبيعية. للاستخدام على أجزاء اللوحة/اللوحة (نفث الماء/الليزر/جهاز التوجيه) مثل ألواح التثبيت، وألواح التقوية، والأقواس، وأنماط الفتحات والفتحات."
description_ms: "Cipta fail DXF 2D sedia RFQ (dan pratonton SVG pilihan) berdasarkan spesifikasi JSON yang ketat dan disahkan daripada gesaan reka bentuk bahasa semula jadi. Untuk bahagian plat/lembaran (waterjet/laser/pengisar), seperti plat pelekap, gusset, pendakap, corak lubang dan slot."
description_vi: "Tạo tệp DXF 2D sẵn sàng cho RFQ (và bản xem trước SVG tùy chọn) theo đặc tả JSON nghiêm ngặt, đã được xác thực, bắt nguồn từ gợi ý thiết kế ngôn ngữ tự nhiên. Dùng cho chi tiết tấm/bản (cắt bằng tia nước/laser/phay), như tấm lắp, gân gia cường, giá đỡ, mẫu lỗ và rãnh."

---

# create-dxf

Deterministically generate a **manufacturing-friendly DXF** from a small JSON spec (center-origin, explicit units). Also emits an SVG preview.

## Quick start

1) Convert prompt → JSON (see `references/spec_schema.md`).
2) Validate:

```bash
python3 scripts/create_dxf.py validate spec.json
```

3) Render:

```bash
python3 scripts/create_dxf.py render spec.json --outdir out
```

Outputs:
- `out/<name>.dxf`
- `out/<name>.svg`

## Notes

- DXF uses simple entities for compatibility: closed `LWPOLYLINE` outer profile + `CIRCLE` holes.
- Default layers are manufacturing-oriented:
  - `CUT_OUTER` (outer perimeter)
  - `CUT_INNER` (holes/slots)
  - `NOTES` (optional)

## Resources

- `scripts/create_dxf.py`
- `references/spec_schema.md`
- `references/test_prompts.md`
