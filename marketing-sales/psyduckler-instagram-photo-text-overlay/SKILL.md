---
name: instagram-photo-text-overlay
description: |
  在 Instagram 帖子的照片上叠加文字。生成带有渐变叠加、标题和可选编号列表的肖像 (4:5) 图像。在创建需要在照片上添加文字的 Instagram 内容时使用 - 目的地行程、前 5 名列表、旅行亮点或任何带有文字叠加的品牌社交图像。
description_en: "Overlay text on photos for Instagram posts. Generates portrait (4:5) images with gradient overlays, headlines, and optional numbered lists. Use when creating Instagram content that needs text on photos — destination itineraries, top 5 lists, travel highlights, or any branded social image with text overlay."
description_ar: "أضف نصًا فوق صور منشورات Instagram. أنشئ صورًا عمودية (4:5) بتراكب متدرج وعنوان وقائمة مرقمة اختيارية. استخدمه عند إنشاء محتوى Instagram يتطلب نصًا فوق الصور — مسارات الوجهات، قوائم أفضل 5، أبرز لحظات السفر، أو أي صورة اجتماعية للعلامة التجارية بتراكب نصي."
description_ms: "Tindih teks pada foto siaran Instagram. Hasilkan imej potret (4:5) dengan tindihan gradien, tajuk dan senarai bernombor pilihan. Gunakan semasa mencipta kandungan Instagram yang memerlukan teks pada foto - itinerari destinasi, senarai 5 teratas, sorotan perjalanan atau mana-mana imej sosial berjenama dengan tindihan teks."
description_vi: "Chèn văn bản lên ảnh trong bài đăng Instagram. Tạo ảnh dọc (4:5) với lớp phủ gradient, tiêu đề và danh sách đánh số tùy chọn. Dùng khi tạo nội dung Instagram cần chèn văn bản lên ảnh - lịch trình điểm đến, danh sách top 5, điểm nổi bật chuyến đi hoặc bất kỳ ảnh mạng xã hội có thương hiệu nào có lớp phủ văn bản."

---

# Instagram Photo Text Overlay

Overlay text onto photos for Instagram-ready images. Two styles: **list** (title + numbered items) and **clean** (title only).

## Quick Start

```bash
python3 scripts/overlay.py \
  --input photo.jpg \
  --output result.jpg \
  --title "TAORMINA" \
  --subtitle "3-Day Trip Itinerary" \
  --items '["Teatro Greco|Ancient theatre with Etna views", "Isola Bella|Crystal-clear beach"]' \
  --style list
```

## Options

| Flag | Default | Description |
|------|---------|-------------|
| `--input` | (required) | Source photo path |
| `--output` | (required) | Output image path |
| `--title` | (required) | Main title (auto-uppercased) |
| `--subtitle` | `"3-Day Trip Itinerary"` | Subtitle below title |
| `--items` | `[]` | JSON array of `"Name\|Reason"` strings (list style) |
| `--watermark` | `"tabiji.ai"` | Top-left watermark (empty string to disable) |
| `--accent` | `255,220,150` | Accent color for numbers/tags (R,G,B) |
| `--quote` | `""` | Quote text (for quote style) |
| `--style` | `list` | `list` / `clean` / `quote` |
| `--quality` | `95` | JPEG output quality |

## Styles

- **clean**: Cover slide. Big title = destination + category + count (e.g. "7 unique cheap eats in barcelona spain"). Subtitle = credibility/source line (e.g. "Insider takes from r/barcelona"). Best as carousel first slide.
- **list**: Content slides. Title + subtitle + divider + numbered items with reasons. Best for top-5 / itinerary posts.
- **quote**: Title with accent bar on the left + blockquote text below. No subtitle or divider. Best for travel quotes, testimonials, or key takeaways.

## Workflow

1. Receive photo + destination/topic + list of items from user
2. Run `scripts/overlay.py` with appropriate args
3. Output is auto-cropped to 4:5 portrait (Instagram optimal)
4. Review output and adjust if needed (font sizes scale with image width)

## Requirements

- Python 3 + Pillow (`pip install Pillow`)
- Works on macOS (Helvetica) and Linux (DejaVu/Liberation fallback)

## Tips

- Items format: `"Name|Short reason"` — the pipe separates bold name from description
- For destinations, pull top picks from existing itineraries when available
- Gradient + white text ensures readability on any photo
- All font sizes are proportional to image width — works at any resolution
