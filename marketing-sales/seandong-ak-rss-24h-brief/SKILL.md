---
name: ak-rss-24h-brief
description: |
  从 OPML 列表中读取 RSS/Atom 提要，获取过去 N 小时的文章，并生成中文分类摘要。用于“从此 RSS 列表生成 24 小时摘要”或“总结 OPML 源包中的最新帖子”等请求。输出必须保留原始标题+链接，按类别分组，避免捏造事实。 RSS 订阅列表由 Andrej Karpathy 共享（来源帖子：https://x.com/karpathy/status/2018043254986703167）。
description_en: >-
  Read RSS/Atom feeds from an OPML list, fetch articles from the past N hours, and generate a categorized Chinese summary. Use for requests like "generate a 24-hour summary from this RSS list" or "summarize the latest posts in an OPML feed bundle." Output must preserve original titles + links, group by category, and avoid fabricating facts. RSS subscription list shared by Andrej Karpathy (source post: https://x.com/karpathy/status/2018043254986703167.
description_ar: >-
  قراءة خلاصات RSS/Atom من قائمة OPML، الحصول على مقالات آخر N ساعة، وإنشاء ملخص مصنف بالصينية. استخدمه لطلبات مثل "إنشاء ملخص 24 ساعة من قائمة RSS هذه" أو "تلخيص أحدث المنشورات في حزمة مصادر OPML". يجب أن يحتفظ المخرجات بالعناوين والروابط الأصلية، مجمعة حسب الفئة، مع تجنب اختلاق الحقائق. قائمة اشتراكات RSS مشاركة من Andrej Karpathy (منشور المصدر: https://x.com/karpathy/status/2018043254986703167).
description_ms: >-
  Baca suapan RSS/Atom daripada senarai OPML, dapatkan artikel dalam N jam lepas dan jana ringkasan berkategori dalam bahasa Cina. Digunakan untuk permintaan seperti "jana ringkasan 24 jam daripada senarai RSS ini" atau "ringkaskan catatan terkini dalam pek sumber OPML". Output mesti mengekalkan tajuk+pautan asal, dikumpulkan mengikut kategori, dan elakkan fakta rekaan. Senarai langganan RSS dikongsi oleh Andrej Karpathy (catatan sumber: https://x.com/karpathy/status/2018043254986703167).
description_vi: >-
  Đọc nguồn cấp RSS/Atom từ danh sách OPML, lấy bài viết trong N giờ qua và tạo tóm tắt phân loại bằng tiếng Trung. Dùng cho các yêu cầu như "tạo tóm tắt 24 giờ từ danh sách RSS này" hoặc "tóm tắt bài đăng mới nhất trong gói nguồn OPML". Đầu ra phải giữ nguyên tiêu đề + liên kết gốc, nhóm theo danh mục, tránh bịa đặt sự kiện. Danh sách đăng ký RSS do Andrej Karpathy chia sẻ (bài đăng nguồn: https://x.com/karpathy/status/2018043254986703167).

---

# AK RSS 24h Brief

## Command

```bash
python3 scripts/generate_brief.py \
  --opml-url "https://gist.githubusercontent.com/emschwartz/e6d2bf860ccc367fe37ff953ba6de66b/raw/426957f043dc0054f95aae6c19de1d0b4ecc2bb2/hn-popular-blogs-2025.opml" \
  --hours 24 \
  --min-items 5 \
  --max-items 10
```

## Parameters

- `--opml-url` / `--opml-file`: OPML source (choose one)
- `--hours`: time window (default `24`)
- `--min-items`: minimum output items (default `5`)
- `--max-items`: maximum output items (default `10`)
- `--timeout`: network timeout in seconds (default `15`)
- `--max-feeds`: max feeds to fetch (default `200`)
- `--workers`: concurrent workers (default `10`)

## Output Format (fixed)

- Header line:
  - `- [RSS Source](https://gist.githubusercontent.com/emschwartz/e6d2bf860ccc367fe37ff953ba6de66b/raw/426957f043dc0054f95aae6c19de1d0b4ecc2bb2/hn-popular-blogs-2025.opml)`
- Category heading: `## **Category Name**`
- Article item:
  - `- [Original Title](URL)`
  - Next line: Chinese content summary (concise, content-based)
- Footer line: `Overall Summary: ...`

### Example Snippet

```markdown
# 技术资讯简报（最近 24 小时）

- [RSS Source](https://gist.githubusercontent.com/emschwartz/e6d2bf860ccc367fe37ff953ba6de66b/raw/426957f043dc0054f95aae6c19de1d0b4ecc2bb2/hn-popular-blogs-2025.opml)

## **AI工程**
- [How I think about Codex](https://simonwillison.net/2026/Feb/22/how-i-think-about-codex/#atom-everything)
  重点澄清 Codex 相关概念与使用语境，帮助开发者在工具选择和工作流设计上减少认知偏差。

---
Overall Summary: 本期重点聚焦 AI 工程实践与开发效率优化。
```

## Constraints

- Keep original article titles and links
- Do not output source domain, published time, or fetch stats
- Each item must be a Chinese content summary (no boilerplate phrasing, no raw truncation, no embedded English sentences)
- Never fabricate facts
