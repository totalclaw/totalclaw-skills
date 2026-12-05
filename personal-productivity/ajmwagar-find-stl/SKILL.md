---
name: find-stl
description: 通过查询 Printables（首先）搜索并下载概念或特定零件的可打印 3D 模型文件 (STL/3MF/ZIP)。当代理需要查找现有模型、捕获许可证/属性、下载源文件以及输出本地文件夹 + 清单以供引用/打印时使用。
description_en: "Search and download printable 3D model files (STL/3MF/ZIP) for concepts or specific parts by querying Printables (First). Used when an agent needs to find an existing model, capture licenses/properties, download source files, and export a local folder + manifest for reference/printing."
description_ar: "ابحث عن ملفات النماذج ثلاثية الأبعاد القابلة للطباعة (STL/3MF/ZIP) وقم بتنزيلها للحصول على مفاهيم أو أجزاء محددة عن طريق الاستعلام عن المواد القابلة للطباعة (أولاً). يُستخدم عندما يحتاج الوكيل إلى العثور على نموذج موجود، والتقاط التراخيص/الخصائص، وتنزيل الملفات المصدر، وتصدير مجلد محلي + بيان للرجوع إليه/الطباعة."
description_ms: "Cari dan muat turun fail model 3D boleh cetak (STL/3MF/ZIP) untuk konsep atau bahagian tertentu dengan menanyakan Printables (dahulu). Gunakan apabila ejen perlu mencari model sedia ada, merakam lesen/atribusi, memuat turun fail sumber dan mengeluarkan folder tempatan + manifes untuk rujukan/cetakan."
description_vi: "Tìm kiếm và tải tệp mô hình 3D có thể in (STL/3MF/ZIP) của khái niệm hoặc bộ phận cụ thể bằng cách truy vấn Printables (trước tiên). Dùng khi tác nhân cần tìm mô hình hiện có, ghi lại giấy phép/thuộc tính, tải tệp nguồn và xuất thư mục cục bộ + danh mục để tham chiếu/in."

---

# find-stl

This skill provides a deterministic pipeline:
- search Printables for models
- select a candidate
- download model files
- write a `manifest.json` (source URL, author, license id, files, hashes)

## Quick start

### Search

```bash
python3 scripts/find_stl.py search "iphone 15 pro dock" --limit 10
```

### Fetch

```bash
python3 scripts/find_stl.py fetch 1059554 --outdir out/models
```

By default, fetch downloads **all model files** (a ZIP pack) when available.

## Notes

- Printables download links are time-limited; this script resolves them via Printables GraphQL (`getDownloadLink`).
- Always preserve license + attribution in the manifest.

## Resources

- `scripts/find_stl.py`
