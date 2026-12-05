---
name: url-to-markdown
description: 获取 URL 并将网页转换为干净的 Markdown，用于 AI 处理或知识库。在以下情况下使用：(1) 研究网页内容，(2) 构建知识库，(3) 提取文章，(4) 将页面转换为文档。
description_en: "Gets URL and converts the web page into a clean Markdown for use in AI processing or knowledge bases. Use when: (1) studying web page content, (2) building a knowledge base, (3) extracting articles, (4) converting pages into documents."
description_ar: "يحصل على URL ويحول صفحة الويب إلى Markdown نظيف للاستخدام في معالجة الذكاء الاصطناعي أو قواعد المعرفة. يُستخدم عندما: (1) دراسة محتوى صفحة الويب، (2) بناء قاعدة معرفية، (3) استخراج المقالات، (4) تحويل الصفحات إلى مستندات."
description_ms: "Dapatkan URL dan tukar halaman web kepada Markdown bersih untuk pemprosesan AI atau pangkalan pengetahuan. Gunakan apabila: (1) meneliti kandungan web, (2) membina pangkalan pengetahuan, (3) mengekstrak artikel, (4) menukar halaman kepada dokumen."
description_vi: "Lấy URL và chuyển trang web thành Markdown sạch để xử lý AI hoặc cơ sở tri thức. Dùng khi: (1) nghiên cứu nội dung trang web, (2) xây dựng cơ sở tri thức, (3) trích xuất bài viết, (4) chuyển trang thành tài liệu."

---

# URL to Markdown Converter

Fetches URLs and converts web pages to clean Markdown.

## Quick Start

### Python Method (`markdownify`)
```bash
pip install requests beautifulsoup4 markdownify

python3 -c "... fetching and converting URL ..."
```

### CLI Tools (`html2text`, `pandoc`)
```bash
curl -s URL | html2text
wget -q -O - URL | pandoc -f html -t markdown
```

## Full Extraction Script
```python
import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as md

def url_to_markdown(url, output_file=None):
    # ... fetch, parse, convert logic ...
    pass
```

## Content Extraction Patterns

### Extract Article Body
```python
def extract_article(html):
    soup = BeautifulSoup(html, 'html.parser')
    article = soup.find('article') or soup.find('main')
    return md(str(article)) if article else None
```

### Preserve Code Blocks
```python
def preserve_code(html):
    # ... logic to wrap code in ``` ...
    pass
```

## CLI Usage

```bash
python url_to_markdown.py URL -o output.md
```

## Error Handling

```python
def safe_fetch(url, retries=3):
    # ... retry logic ...
    pass
```
