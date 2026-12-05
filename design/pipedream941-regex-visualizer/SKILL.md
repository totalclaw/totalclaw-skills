---
name: regex-visualizer
description: |
  使用 JavaScript 正则表达式渲染 Regulex 风格的铁路图，并导出与 Regulex-Plus Web UI (docs/index.html)“导出图像”功能完全相同的 SVG/PNG。当用户提供正则表达式并需要图像用于文档、共享、调试或嵌入时使用；输出应该与 Web UI 渲染匹配，而不是重新实现的图表。支持 i/m/g 标志。
description_en: >-
  Render Regulex-style railroad diagrams using JavaScript regex, and export SVG/PNG identical to the Regulex-Plus Web UI (docs/index.html) "Export Image" feature. Use when users provide a regex and need an image for documentation, sharing, debugging, or embedding; output should match the Web UI rendering, not a reimplemented diagram. Supports i/m/g flags.
description_ar: >-
  عرض مخططات سكك حديدية بنمط Regulex باستخدام تعبيرات JavaScript النمطية، وتصدير SVG/PNG مطابق تمامًا لميزة "تصدير الصورة" في واجهة Regulex-Plus Web UI (docs/index.html). يُستخدم عندما يقدم المستخدم تعبيرًا نمطيًا ويحتاج إلى صورة للتوثيق أو المشاركة أو التصحيح أو التضمين؛ يجب أن يطابق الناتج عرض Web UI، لا مخططًا معاد تنفيذه. يدعم الأعلام i/m/g.
description_ms: >-
  Render gambar rajah rel gaya Regulex menggunakan regex JavaScript dan eksport SVG/PNG yang sama tepat dengan ciri "Eksport Imej" UI Web Regulex-Plus (docs/index.html). Gunakan apabila pengguna memberikan regex dan memerlukan imej untuk dokumentasi, perkongsian, penyahpepijatan atau pembenaman; output harus sepadan dengan render UI Web, bukan gambar rajah yang dilaksanakan semula. Menyokong bendera i/m/g.
description_vi: >-
  Kết xuất biểu đồ đường sắt kiểu Regulex bằng biểu thức chính quy JavaScript và xuất SVG/PNG giống hệt tính năng "Xuất hình ảnh" của giao diện web Regulex-Plus (docs/index.html). Dùng khi người dùng cung cấp biểu thức chính quy và cần hình ảnh cho tài liệu, chia sẻ, gỡ lỗi hoặc nhúng; đầu ra phải khớp với kết xuất của giao diện web, không phải biểu đồ được triển khai lại. Hỗ trợ cờ i/m/g.

---

# Regex Visualizer

## Overview

Export the Regulex-Plus web visualizer output to `*.svg` and/or `*.png` in a single command, using the built-in web UI export logic (no re-drawing).

## Quick Start

Render both SVG and PNG:

```powershell
cd "$env:USERPROFILE\.codex\skills\regex-visualizer"
node scripts/render.mjs `
  --re "hello\\s+world" `
  --flags "i" `
  --out "out/hello-world"
```

```bash
cd ~/.codex/skills/regex-visualizer
node scripts/render.mjs \
  --re 'hello\\s+world' \
  --flags 'i' \
  --out 'out/hello-world'
```

SVG only:

```powershell
cd ~/.codex/skills/regex-visualizer
node scripts/render.mjs `
  --re "^(a|b)*?$" `
  --out "out/re" `
  --svg-only
```

PNG only:

```powershell
cd ~/.codex/skills/regex-visualizer
node scripts/render.mjs `
  --re "^(a|b)*?$" `
  --out "out/re" `
  --png-only
```

## Install Dependencies

This skill uses `puppeteer-core` (does not bundle Chromium). Install once:

```bash
cd ~/.codex/skills/regex-visualizer
npm install
```

## Screenshot

An example export generated using the built-in web UI rendering:
- `assets/example.png`
- `assets/example.svg`

## Behavior

- Uses `assets/regulex.html` (a copy of the Regulex-Plus web UI) and loads it with `#!cmd=export&flags=...&re=...`.
- Waits for the page to produce the exported canvas (`canvas.exportCanvas`) and then writes:
  - `<out>.png` from the same canvas as the web UI "Export Image" button
  - `<out>.svg` from the same `<svg>` element used by the web UI

## Notes

- Flags are limited to what the web UI supports by default: `i`, `m`, `g`.
- If the regex fails to parse, the script surfaces the same error text shown in the UI.

## Resources

### scripts/
- `scripts/render.mjs`: Headless export to SVG/PNG via the built-in `cmd=export` mode.

### references/
None.

### assets/
- `assets/regulex.html`: Copy of `Regulex-Plus/docs/index.html` used for rendering/export.

---
