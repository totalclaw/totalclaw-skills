---
name: nanobanana-pro-fallback
description: |
  Nano Banana Pro 具有自动模型回退功能 - 通过 Gemini Image API 生成/编辑图像。运行方式：uv run {baseDir}/scripts/generate_image.py --prompt 'desc' --filename 'out.png' [--分辨率 1K|2K|4K] [-i input.png]。支持文本转图像+图像转图像（最多14个）； 1K/2K/4K。后备链：gemini-2.5-flash-image→gemini-2.0-flash-exp。必须使用 uv run，而不是 python3。
description_en: "Nano Banana Pro with automatic model fallback — generate/edit images via Gemini Image API. Run: uv run {baseDir}/scripts/generate_image.py --prompt 'desc' --filename 'out.png' [--resolution 1K|2K|4K] [-i input.png]. Supports text-to-image + image-to-image (up to 14); 1K/2K/4K. Fallback chain: gemini-2.5-flash-image→gemini-2.0-flash-exp. Must use uv run, not python3."
description_ar: "Nano Banana Pro مع رجوع تلقائي للنموذج - إنشاء/تحرير الصور عبر Gemini Image API. طريقة التشغيل: uv run {baseDir}/scripts/generate_image.py --prompt 'desc' --filename 'out.png' [--الدقة 1K|2K|4K] [-i input.png]. يدعم تحويل النص إلى صورة + تحويل الصورة إلى صورة (حتى 14)؛ 1K/2K/4K. سلسلة الرجوع: gemini-2.5-flash-image→gemini-2.0-flash-exp. يجب استخدام uv run وليس python3."
description_ms: "Nano Banana Pro mempunyai ciri fallback model automatik - menjana/mengedit imej melalui Gemini Image API. Cara menjalankan: uv run {baseDir}/scripts/generate_image.py --prompt 'desc' --filename 'out.png' [--resolusi 1K|2K|4K] [-i input.png]. Menyokong teks-ke-imej + imej-ke-imej (maksimum 14); 1K/2K/4K. Rantaian fallback: gemini-2.5-flash-image→gemini-2.0-flash-exp. Mesti guna uv run, bukan python3."
description_vi: "Nano Banana Pro có tính năng tự động chuyển đổi mô hình dự phòng - tạo/chỉnh sửa hình ảnh qua Gemini Image API. Cách chạy: uv run {baseDir}/scripts/generate_image.py --prompt 'desc' --filename 'out.png' [--độ phân giải 1K|2K|4K] [-i input.png]. Hỗ trợ chuyển văn bản thành hình ảnh + chuyển hình ảnh thành hình ảnh (tối đa 14); 1K/2K/4K. Chuỗi dự phòng: gemini-2.5-flash-image→gemini-2.0-flash-exp. Phải dùng uv run, không dùng python3."
version: 0.4.4
license: MIT
homepage: https://github.com/yazelin/nanobanana-pro
author: yazelin
compatibility:
  platforms:
    - openclaw
    - ching-tech-os
metadata:
  openclaw:
    emoji: "🍌"
    requires:
      bins: ["uv"]
      env: ["GEMINI_API_KEY"]
    primaryEnv: GEMINI_API_KEY
    install:
      - id: uv-brew
        kind: brew
        formula: uv
        bins: ["uv"]
        label: "Install uv (brew)"
  ctos:
    requires_app: ""
    mcp_servers: ""
---

# Nano Banana Pro with Fallback

Use the bundled script to generate or edit images. Automatically falls back through multiple Gemini models if one fails.

⚠️ **IMPORTANT: MUST use `uv run` or the `generate` wrapper. Do NOT use `python3` directly — dependencies won't be available.**

Generate (option A: wrapper script)

```bash
{baseDir}/scripts/generate --prompt "your image description" --filename "output.png" --resolution 1K
```

Generate (option B: uv run)

```bash
uv run {baseDir}/scripts/generate_image.py --prompt "your image description" --filename "output.png" --resolution 1K
```

Edit (single image)

```bash
uv run {baseDir}/scripts/generate_image.py --prompt "edit instructions" --filename "output.png" -i "/path/in.png" --resolution 2K
```

Multi-image composition (up to 14 images)

```bash
uv run {baseDir}/scripts/generate_image.py --prompt "combine these into one scene" --filename "output.png" -i img1.png -i img2.png -i img3.png
```

API key

- `GEMINI_API_KEY` env var
- Or set `skills."nanobanana-pro-fallback".apiKey` / `skills."nanobanana-pro-fallback".env.GEMINI_API_KEY` in `~/.openclaw/openclaw.json`

Notes

- Resolutions: `1K` (default), `2K`, `4K`.
- Models tried in order: `gemini-2.5-flash-image` → `gemini-2.0-flash-exp-image-generation` (configurable via `NANOBANANA_FALLBACK_MODELS` env var).
- Use timestamps in filenames: `yyyy-mm-dd-hh-mm-ss-name.png`.
- The script prints a `MEDIA:` line for OpenClaw to auto-attach on supported chat providers.
- Do not read the image back; report the saved path only.
