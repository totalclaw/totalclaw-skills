---
name: sfsymbol-generator
description: 从 SVG 生成 Xcode SF Symbol 资源目录 .symbolset。当您需要通过创建符号集文件夹、Contents.json 和 SVG 文件来添加自定义 SF 符号（构建时）时使用。
description_en: "Generate Xcode SF Symbol resource directory .symbolset from SVG. Used when you need to add custom SF symbols (build time) by creating a symbol set folder, Contents.json, and SVG file."
description_ar: "قم بإنشاء دليل موارد رمز Xcode SF .symbolset من SVG. يُستخدم عندما تحتاج إلى إضافة رموز SF مخصصة (وقت الإنشاء) عن طريق إنشاء مجلد مجموعة الرموز وContents.json وملف SVG."
description_ms: "Jana katalog aset SF Symbol Xcode .symbolset daripada SVG. Gunakan apabila anda perlu menambah SF Symbol tersuai (semasa pembinaan) dengan mencipta folder set simbol, Contents.json dan fail SVG."
description_vi: "Tạo danh mục tài nguyên biểu tượng SF Symbol .symbolset của Xcode từ SVG. Dùng khi bạn cần thêm biểu tượng SF tùy chỉnh (tại thời điểm build) bằng cách tạo thư mục bộ biểu tượng, Contents.json và tệp SVG."

---

# SF Symbol Generator

## Usage

You can override the default asset catalog location with `SFSYMBOL_ASSETS_DIR`.

### Raw symbolset (no template injection)

```bash
./scripts/generate.sh <symbol-name> <svg-path> [assets-dir]
```

- `symbol-name`: Full symbol name (e.g., `custom.logo`, `brand.icon.fill`).
- `svg-path`: Path to the source SVG file.
- `assets-dir` (optional): Path to `Assets.xcassets/Symbols` (defaults to `Assets.xcassets/Symbols` or `SFSYMBOL_ASSETS_DIR`).

### Template-based symbolset (recommended)

```bash
./scripts/generate-from-template.js <symbol-name> <svg-path> [template-svg] [assets-dir]
```

- `template-svg` (optional): SF Symbols template SVG to inject into (defaults to the first `.symbolset` SVG found in `Assets.xcassets/Symbols`, otherwise uses the bundled skill template).

## Example

```bash
./scripts/generate-from-template.js pi.logo /Users/admin/Desktop/pi-logo.svg
```

## Requirements

- SVG must include a `viewBox`.
- Use **path-based** shapes (paths are required; rects are supported and converted, but other shapes should be converted to paths).
- Prefer **filled** shapes (no strokes) to avoid thin artifacts.

## Workflow

1. Validates the SVG path and viewBox.
2. Computes path bounds and centers within the SF Symbols template margins.
3. Injects the paths into the SF Symbols template (Ultralight/Regular/Black).
4. Creates `<symbol-name>.symbolset` inside the asset catalog Symbols folder.
5. Writes a matching `Contents.json`.
