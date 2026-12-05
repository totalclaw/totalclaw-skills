---
name: content-repurposer
description: |
  将任何博客文章或文章重新调整为多种社交媒体格式。输入 URL 或文本，获取 X/Twitter 线程、LinkedIn 帖子、Instagram 标题、电子邮件片段和摘要。当被要求重新调整内容用途、从文章创建社交帖子、将博客转换为推文或生成多平台内容时使用。
description_en: "Repurpose any blog post or article into multiple social media formats. Input URL or text, get X/Twitter threads, LinkedIn posts, Instagram captions, email snippets, and summaries. Use when asked to repurpose content, create social posts from an article, convert a blog to tweets, or generate multi-platform content."
description_ar: "إعادة توظيف أي مقال مدونة أو مقالة في تنسيقات متعددة لوسائل التواصل الاجتماعي. أدخل URL أو نصًا، واحصل على سلسلة X/Twitter، ومنشور LinkedIn، وتعليق Instagram، ومقتطف بريد إلكتروني، وملخصات. استخدمها عند الطلب لإعادة توظيف المحتوى، أو إنشاء منشورات اجتماعية من مقالة، أو تحويل مدونة إلى تغريدات، أو إنشاء محتوى متعدد المنصات."
description_ms: "Sesuaikan semula mana-mana catatan blog atau artikel kepada pelbagai format media sosial. Masukkan URL atau teks, dapatkan benang X/Twitter, catatan LinkedIn, kapsyen Instagram, coretan e-mel dan ringkasan. Gunakan apabila diminta menyesuaikan semula kandungan, mencipta catatan sosial daripada artikel, menukar blog kepada tweet atau menjana kandungan berbilang platform."
description_vi: "Tái cấu trúc bất kỳ bài blog hoặc bài viết nào thành nhiều định dạng mạng xã hội. Nhập URL hoặc văn bản, nhận chuỗi X/Twitter, bài đăng LinkedIn, chú thích Instagram, đoạn email và tóm tắt. Dùng khi được yêu cầu tái sử dụng nội dung, tạo bài đăng xã hội từ bài viết, chuyển blog thành tweet hoặc tạo nội dung đa nền tảng."

---

# Content Repurposer

Turn any article or blog post into ready-to-post content for multiple platforms.

## Quick Start

```bash
# Repurpose from URL — generates all formats
uv run --with beautifulsoup4 python scripts/repurpose.py url "https://example.com/blog-post"

# Repurpose from text file
python scripts/repurpose.py file article.txt

# Generate only specific formats
uv run --with beautifulsoup4 python scripts/repurpose.py url "https://example.com/post" --formats twitter,linkedin

# Output as JSON (for automation)
uv run --with beautifulsoup4 python scripts/repurpose.py url "https://example.com/post" -f json

# Save all outputs to files
uv run --with beautifulsoup4 python scripts/repurpose.py url "https://example.com/post" -o output/

# Repurpose from clipboard/stdin
echo "Your article text here..." | python scripts/repurpose.py stdin
```

## Commands

| Command | Args | Description |
|---------|------|-------------|
| `url` | `<url> [--formats LIST] [-f FORMAT] [-o DIR]` | Extract article from URL and repurpose |
| `file` | `<path> [--formats LIST] [-f FORMAT] [-o DIR]` | Repurpose from text/markdown file |
| `stdin` | `[--formats LIST] [-f FORMAT]` | Repurpose from piped input |

## Output Formats

| Platform | What You Get |
|----------|-------------|
| **Twitter/X** | Thread of 5-8 tweets, each ≤280 chars, with hooks and hashtags |
| **LinkedIn** | Professional post (1300 chars), insight-driven, with CTA |
| **Instagram** | Caption (2200 chars max), storytelling style, 20-30 hashtags |
| **Email** | Newsletter snippet with subject line, preview text, and body |
| **Summary** | 3-sentence TL;DR for quick sharing |

## Examples

### From URL
```bash
uv run --with beautifulsoup4 python scripts/repurpose.py url "https://blog.example.com/ai-trends-2026"
```

### Only Twitter + LinkedIn
```bash
uv run --with beautifulsoup4 python scripts/repurpose.py url "https://example.com/post" --formats twitter,linkedin
```

### Save to directory
```bash
uv run --with beautifulsoup4 python scripts/repurpose.py url "https://example.com/post" -o ./social-posts/
# Creates: twitter.txt, linkedin.txt, instagram.txt, email.txt, summary.txt
```

## Notes

- Uses beautifulsoup4 for URL extraction (optional for file/stdin input)
- Content extraction focuses on article body (removes nav, sidebar, footer)
- All generated content is original repurposing, not copy-paste
- Character limits are enforced per platform
