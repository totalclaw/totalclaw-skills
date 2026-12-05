---
name: cheapest-image
description: 可能是最便宜的 AI 图像生成（~0.0036 美元/图像）。通过 EvoLink API 进行文本到图像转换。
description_en: "Probably the cheapest AI image generation (~$0.0036/image). Text to image conversion via EvoLink API."
description_ar: "ربما يكون أرخص جيل من صور الذكاء الاصطناعي (~ 0.0036 دولار/صورة). تحويل النص إلى صورة عبر EvoLink API."
description_ms: "Mungkin penjanaan imej AI paling murah (~0.0036 USD/imej). Penukaran teks ke imej melalui EvoLink API."
description_vi: "Có thể là tính năng tạo ảnh AI rẻ nhất (~0,0036 USD/ảnh). Chuyển văn bản thành ảnh qua EvoLink API."
homepage: https://evolink.ai
metadata: {"openclaw": {"emoji": "🖼️", "requires": {"env": ["EVOLINK_API_KEY"]}, "primaryEnv": "EVOLINK_API_KEY"}}
---

# EvoLink Cheapest Image

Generate images via the EvoLink z-image-turbo API.

## Run

Try Python first (zero dependencies, all platforms):

```bash
python3 {baseDir}/scripts/generate.py --prompt "a cute cat" --size "1:1"
```

Options: `--size` (1:1, 2:3, 3:2, 3:4, 4:3, 9:16, 16:9, 1:2, 2:1), `--seed INT`, `--nsfw-check true`

If Python is unavailable:

- **Windows**: see PowerShell fallback in `{baseDir}/references/powershell.md`
- **Unix/macOS**: use the curl fallback in `{baseDir}/references/curl_heredoc.md`

## API key

- `EVOLINK_API_KEY` env var (required)
- Get key: https://evolink.ai

## Triggers

- Chinese: "生图：xxx" / "出图：xxx" / "生成图片：xxx"
- English: "generate image: xxx" / "generate a picture: xxx"

Treat the text after the colon as `prompt`, use default size `1:1`, generate immediately.

## Notes

- Script prints `MEDIA:<path>` for OC auto-attach — no extra delivery logic needed.
- Image saved locally (format auto-detected from URL). URL expires ~24h but local file persists.
