---
name: podcast-to-substack
description: |
  通过可靠的 Apple 播客嵌入和图像提取，将播客剧集从 RSS + Notion 发布到 Substack，然后生成 LinkedIn 就绪的配套帖子。当被要求运行或改进播客到子堆栈的工作流程、修复 Notion 图像获取失败、防止 Substack 嵌入为文本问题或将剧集摘要交叉发布到 LinkedIn 时使用。
description_en: "Publish podcast episodes from RSS + Notion to Substack with reliable Apple Podcasts embeds and image extraction, then generate LinkedIn-ready companion posts. Use when asked to run or improve the podcast-to-Substack workflow, fix Notion image fetch failures, prevent Substack embeds from rendering as text, or cross-post episode summaries to LinkedIn."
description_ar: "ينشر حلقات البودكاست من RSS + Notion إلى Substack عبر تضمين موثوق لبودكاست Apple واستخراج الصور، ثم ينشئ منشورات مرافقة جاهزة لـ LinkedIn. استخدمه عند طلب تشغيل أو تحسين سير عمل البودكاست إلى Substack أو إصلاح فشل جلب صور Notion أو منع تحول تضمين Substack إلى نص أو نشر ملخصات الحلقات على LinkedIn."
description_ms: "Terbitkan episod podcast daripada RSS + Notion ke Substack melalui pembenaman Apple Podcasts yang boleh dipercayai dan pengekstrakan imej, kemudian jana siaran iringan sedia LinkedIn. Gunakan apabila diminta menjalankan atau menambah baik aliran kerja podcast ke Substack, membaiki kegagalan pengambilan imej Notion, menghalang pembenaman Substack menjadi teks atau menyiarkan silang ringkasan episod ke LinkedIn."
description_vi: "Xuất bản tập podcast từ RSS + Notion lên Substack thông qua nhúng Apple Podcasts đáng tin cậy và trích xuất hình ảnh, sau đó tạo bài đăng đồng hành sẵn sàng cho LinkedIn. Sử dụng khi được yêu cầu chạy hoặc cải thiện Quy trình trình podcast lên Substack, khắc phục lỗi tải hình ảnh từ Notion, ngăn Substack nhúng thành văn bản hoặc đăng chéo tóm tắt tập lên LinkedIn."

---

# Podcast Substack + LinkedIn

Run this workflow when handling Realist podcast episode publishing.

## Inputs
- RSS feed URL
- Notion data source/database ID with episode scripts
- Notion API key (`NOTION_API_KEY` or `~/.config/notion/api_key`)
- Substack publish access

## Workflow
1. Fetch recent episodes:
```bash
python3 scripts/fetch_rss.py "$RSS_URL" 3
```
2. Fetch episode script + images from Notion (recursive block traversal, image downloads included):
```bash
python3 scripts/fetch_notion_episode.py "EPISODE_NUMBER"
```
3. Build Substack draft content from script text.
4. Publish with stable embed behavior using the playbook in `references/substack-embed-playbook.md`.
5. Generate LinkedIn post copy from the same content:
```bash
python3 scripts/render_linkedin_post.py --json-file episode.json
```
6. Post or queue the LinkedIn copy.

## Non-negotiable rules
- Do not use iframe code or markdown links for podcast embeds in Substack.
- Prefer duplicating the existing Substack draft template that already has a working embed block.
- If creating a fresh post, use `/embed` and confirm the player card renders before publishing.
- Use top-level Apple Podcasts show URL for reliable fallback.

## References
- Substack embed behavior: `references/substack-embed-playbook.md`
- LinkedIn formatting: `references/linkedin-playbook.md`
