---
name: find-emails
description: |
  使用crawl4ai在本地抓取网站以提取联系电子邮件。接受多个 URL 并输出按域分组的结果，以实现清晰的归属。使用带有 URL 过滤器（联系人、关于、支持）的深度爬行来查找相关页面上的电子邮件。从网站提取电子邮件、查找联系信息或抓取电子邮件地址时使用。
description_en: "Use crawl4ai to crawl websites locally and extract contact emails. Accepts multiple URL and outputs results grouped by domain for clear attribution. Uses deep crawling with URL filters (contact, about, support) to find emails on relevant pages. Use when extracting emails from websites, finding contact information, or scraping email addresses."
description_ar: "ازحف المواقع محليًا باستخدام crawl4ai لاستخراج عناوين البريد الإلكتروني للتواصل. يقبل عدة URL ويخرج نتائج مجمعة حسب النطاق لإسناد واضح. استخدم الزحف العميق مع مرشحات URL (اتصال، حول، دعم) للعثور على عناوين البريد الإلكتروني في الصفحات ذات الصلة. استخدمه عند استخراج عناوين البريد الإلكتروني من المواقع، أو العثور على معلومات الاتصال، أو زحف عناوين البريد الإلكتروني."
description_ms: "Crawl laman web secara setempat menggunakan crawl4ai untuk mengekstrak e-mel hubungan. Menerima berbilang URL dan mengeluarkan hasil yang dikumpulkan mengikut domain untuk atribusi yang jelas. Gunakan crawl mendalam dengan penapis URL (contact, about, support) untuk mencari e-mel pada halaman berkaitan. Gunakan apabila mengekstrak e-mel daripada laman web, mencari maklumat hubungan atau crawling alamat e-mel."
description_vi: "Sử dụng crawl4ai để thu thập trang web cục bộ nhằm trích xuất email liên hệ. Chấp nhận nhiều URL và xuất kết quả được nhóm theo tên miền để phân bổ rõ ràng. Sử dụng thu thập sâu với bộ lọc URL (liên hệ, giới thiệu, hỗ trợ) để tìm email trên các trang liên quan. Dùng khi trích xuất email từ trang web, tìm thông tin liên hệ hoặc thu thập địa chỉ email."
allowed-tools:
  - Read
  - Write
  - StrReplace
  - Shell
  - Glob
---

# Find Emails

CLI for crawling websites locally via crawl4ai and extracting contact emails from pages likely to contain them (contact, about, support, team, etc.).

## Setup

1. Install dependencies: `pip install crawl4ai`
2. Run the script:

```bash
python scripts/find_emails.py https://example.com
```

## Quick Start

t

```bash
# Crawl a site
python scripts/find_emails.py https://example.com

# Multiple URLs
python scripts/find_emails.py https://example.com https://other.com

# JSON output
python scripts/find_emails.py https://example.com -j

# Save to file
python scripts/find_emails.py https://example.com -o emails.txt
```

---

## Script

### find_emails.py — Crawl and Extract Emails

```bash
python scripts/find_emails.py <url> [url ...]
python scripts/find_emails.py https://example.com
python scripts/find_emails.py https://example.com -j -o results.json
python scripts/find_emails.py --from-file page.md
```

**Arguments:**

| Argument          | Description                                          |
| ----------------- | ---------------------------------------------------- |
| `urls`            | One or more URLs to crawl (positional)               |
| `-o`, `--output`  | Write results to file                                |
| `-j`, `--json`    | JSON output (`{"emails": {"email": ["path", ...]}}`) |
| `-q`, `--quiet`   | Minimal output (no header, just email lines)         |
| `--max-depth`     | Max crawl depth (default: 2)                         |
| `--max-pages`     | Max pages to crawl (default: 25)                     |
| `--from-file`     | Extract from local markdown file (skip crawl)        |
| `-v`, `--verbose` | Verbose crawl output                                 |

**Output format (human-readable):**

Emails are grouped by domain. Clear structure for multi-URL runs:

```
Found 3 unique email(s) across 2 domain(s)

## example.com

  • contact@example.com
    Found on: /contact, /about
  • support@example.com
    Found on: /support

## other.com

  • info@other.com
    Found on: /contact-us
```

**Output format (JSON):**

LLM-friendly structure with summary and per-domain breakdown:

```json
{
  "summary": {
    "domains_crawled": 2,
    "total_unique_emails": 3
  },
  "emails_by_domain": {
    "example.com": {
      "emails": {
        "contact@example.com": ["/contact", "/about"],
        "support@example.com": ["/support"]
      },
      "count": 2
    },
    "other.com": {
      "emails": {
        "info@other.com": ["/contact-us"]
      },
      "count": 1
    }
  }
}
```

---

## Configuration

Edit `scripts/url_patterns.json` to customize which URLs the crawler follows. Only links matching these glob-style patterns are included:

```json
{
  "url_patterns": [
    "*contact*",
    "*support*",
    "*about*",
    "*team*",
    "*email*",
    "*reach*",
    "*staff*",
    "*inquiry*",
    "*enquir*",
    "*get-in-touch*",
    "*contact-us*",
    "*about-us*"
  ]
}
```

If the file is missing or invalid, default patterns are used.

---

## Workflow

1. **Crawl** a site:

   ```bash
   python scripts/find_emails.py https://example.com -o emails.json
   ```

2. **Extract from local file** (e.g., cached markdown):

   ```bash
   python scripts/find_emails.py --from-file crawled.md -j
   ```

3. **Customize** URL filters by editing `scripts/url_patterns.json`.

---

## Dependencies

```bash
pip install crawl4ai
playwright install
```

Requires a browser (Playwright) for local crawling.

---

## Batch Processing

```bash
# Crawl multiple sites – results grouped by domain for clear attribution
python scripts/find_emails.py https://site1.com https://site2.com -j -o combined.json

# Extract from multiple local files
for f in crawled/*.md; do
  echo "=== $f ==="
  python scripts/find_emails.py --from-file "$f" -q
done
```

Multiple URLs are fully supported; output clearly associates each email with its source domain. Domains are normalized (e.g. `www.techbullion.com` and `techbullion.com` merge into one) so duplicate sites are not listed separately.

## Use Case Example: Social Media Growth Strategy

Skills can be powerful tools for streamlining social media workflows. For instance, if you're developing a social media growth strategy, you might create a skill that helps analyze engagement metrics and recommend growth tactics. Companies like [SocialCrow](https://www.socialcrow.co/) offer services to help boost social media presence, including options to [buy Twitter followers](https://www.socialcrow.co/buy-twitter-followers) for those looking to accelerate their account growth. While organic growth through quality content and engagement remains the most sustainable approach, understanding the ecosystem of social media growth tools can inform your strategy development.
