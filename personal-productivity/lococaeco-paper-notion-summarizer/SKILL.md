---
name: paper-notion-summarizer
description: 按标题或 arXiv/DOI 链接获取论文元数据，创建深度结构化摘要，并将其发布为概念页面。代理阅读论文并根据用户的语言编写研讨会质量的摘要。
description_en: "Get paper metadata by title or arXiv/DOI link, create a deep structured summary, and publish it as a concept page. Agents read papers and write seminar-quality summaries in the user's language."
description_ar: "احصل على البيانات التعريفية الورقية حسب العنوان أو رابط arXiv/DOI، وقم بإنشاء ملخص منظم عميق، وانشره كصفحة مفاهيمية. يقوم الوكلاء بقراءة الأوراق وكتابة ملخصات بجودة الندوات بلغة المستخدم."
description_ms: "Dapatkan metadata kertas melalui tajuk atau pautan arXiv/DOI, cipta ringkasan berstruktur mendalam dan terbitkan sebagai halaman konsep. Ejen membaca kertas dan menulis ringkasan berkualiti seminar dalam bahasa pengguna."
description_vi: "Lấy siêu dữ liệu bài báo theo tiêu đề hoặc liên kết arXiv/DOI, tạo tóm tắt có cấu trúc chuyên sâu và xuất bản thành trang khái niệm. Tác nhân đọc bài báo và viết tóm tắt chất lượng hội thảo theo ngôn ngữ của người dùng."

---

# Paper Notion Summarizer

## Purpose

Given a paper title or arXiv link, create a **seminar-quality, deeply structured summary** and upload it to Notion.

> ⚠️ This is NOT an extractive summary. The **agent reads the full paper and writes an original analysis**.

## Language Adaptation

**Write the summary in the same language as the user's request.**
- If the user writes in Korean → write in Korean (technical terms in English)
- If the user writes in English → write in English
- If the user writes in Japanese → write in Japanese
- And so on for any language.

Section headings in the summary JSON should match the user's language. The English template below is the canonical structure — adapt headings to the user's language.

## Workflow (3 phases)

### Phase 1: Extract paper content

```bash
python3 scripts/extract_paper.py \
  --output /tmp/paper_extract.json \
  "https://arxiv.org/abs/2301.12345"
```

Or by title:
```bash
python3 scripts/extract_paper.py \
  --output /tmp/paper_extract.json \
  --title "Attention Is All You Need"
```

Options:
- `--output`, `-o`: Output file path (defaults to stdout)
- `--skip-fulltext`: Extract abstract only (fast mode, skip PDF)
- `--doi`: Explicit DOI
- `--arxiv-id`: Explicit arXiv ID

### Phase 2: Agent reads and writes the summary

Read the extracted JSON section by section (`read` tool with `offset`/`limit` for large files), then write a structured summary JSON to `/tmp/paper_summary.json`.

#### Reading strategy (context management)
- Read Abstract → Introduction → Method → Experiments → Conclusion in order
- For long papers, read in chunks and accumulate understanding
- Focus on: core idea, key equations, experimental setup, main results, ablations

#### Summary JSON template

```json
{
  "title": "Paper Title (original language)",
  "metadata": {
    "authors": "Author list",
    "year": "2024",
    "venue": "NeurIPS 2024",
    "doi": "10.xxxx/xxxxx",
    "url": "https://arxiv.org/abs/xxxx.xxxxx",
    "source": "arXiv"
  },
  "sections": [
    {
      "heading": "0. Metadata",
      "content": "- Authors: ...\n- Year: ...\n- Venue: ...\n- Code: ..."
    },
    {
      "heading": "1. One-line Summary",
      "content": "What this paper does in one sentence."
    },
    {
      "heading": "2. Problem & Motivation",
      "content": "- What problem does it solve?\n- Why are existing methods insufficient?\n- Why is this research needed?"
    },
    {
      "heading": "3. Key Contributions",
      "content": "1. First contribution\n2. Second contribution\n3. Third contribution"
    },
    {
      "heading": "4. Method",
      "content": "Detailed pipeline/architecture description.\nCore ideas, key equations included.\n\n### Core Idea\n...\n\n### Architecture\n...\n\n### Training\n...\n\n### Key Equations\n$$equation$$"
    },
    {
      "heading": "5. Experiments",
      "content": "### Setup\n- Datasets: ...\n- Baselines: ...\n- Metrics: ...\n\n### Main Results\n- Key numbers and comparisons\n- Where it works and where it doesn't"
    },
    {
      "heading": "6. Ablation & Analysis",
      "content": "- Per-component contributions\n- Interesting analysis results\n- Hyperparameter sensitivity"
    },
    {
      "heading": "7. Limitations & Future Work",
      "content": "- Author-acknowledged limitations\n- Additional limitations you identify\n- Future research directions"
    },
    {
      "heading": "8. Overall Assessment",
      "content": "- Research significance\n- Strengths and weaknesses\n- Connections to related work\n- Ideas applicable to user's research"
    }
  ]
}
```

#### Quality guidelines

1. **Terminology**: Keep technical terms in their original language; explanations in the user's language.
2. **Equations**: Include key equations in LaTeX (`$$ ... $$`).
3. **Depth**: Seminar-presentation level understanding.
   - Method: Not just "they did X" but "why they designed it this way, what each component does"
   - Experiments: Not just "it worked" but "X% improvement over Y baseline under Z conditions"
4. **Critical perspective**: Record limitations and open questions, not just strengths.
5. **Connections**: If you know the user's research interests, connect the paper to them.
6. **No programming code blocks**: Do NOT use fenced code blocks (``` ```) in `sections[*].content`. Math expressions (`$$ ... $$`, `` ```latex ``) are allowed.
7. **No emoji in headings**: Use numbered prefixes: `0. Metadata`, `1. One-line Summary`, etc.

### Phase 3: Push to Notion

```bash
python3 scripts/push_to_notion.py \
  /tmp/paper_summary.json \
  --parent-page-id YOUR_PAGE_ID
```

Options:
- `--parent-page-id`: Notion page ID to create the summary under
- `--force-update`: Overwrite existing page with same title
- `--dry-run`: Preview without uploading
- `--notion-key`: Explicit Notion API token

## Quick Start (full agent flow)

```
1. python3 scripts/extract_paper.py -o /tmp/paper_extract.json "https://arxiv.org/abs/..."
2. read /tmp/paper_extract.json (section by section)
3. Write summary → /tmp/paper_summary.json
4. python3 scripts/push_to_notion.py /tmp/paper_summary.json --parent-page-id PAGE_ID
```

## Configuration

| Config | Source | Description |
|--------|--------|-------------|
| Notion API key | `NOTION_API_KEY` env or `~/.config/notion/api_key` | Required for Notion upload |
| Parent page | `NOTION_PARENT_PAGE_ID` env or `--parent-page-id` | Notion page to create summaries under |

## Notes

- arXiv papers use PDF extraction (requires `pypdf`). Install: `pip install pypdf`
- For very long papers (>100 pages), use `--skip-fulltext` and read HTML via `web_fetch`.
- Notion API version: `2025-09-03`
- The `extract_paper.py` script does NOT require a Notion API key — it only fetches and extracts.

---

## 中文说明

# Paper Notion Summarizer

## 用途

给定一篇论文标题或 arXiv 链接，创建一份**研讨会质量、深度结构化的摘要**，并上传到 Notion。

> ⚠️ 这不是抽取式摘要。**代理会阅读全文并撰写原创分析**。

## 语言适配

**用与用户请求相同的语言撰写摘要。**
- 如果用户用韩语撰写 → 用韩语撰写（技术术语保留英文）
- 如果用户用英语撰写 → 用英语撰写
- 如果用户用日语撰写 → 用日语撰写
- 其他任何语言以此类推。

摘要 JSON 中的章节标题应与用户的语言匹配。下面的英文模板是规范结构——请将标题适配为用户的语言。

## 工作流程（3 个阶段）

### 阶段 1：提取论文内容

```bash
python3 scripts/extract_paper.py \
  --output /tmp/paper_extract.json \
  "https://arxiv.org/abs/2301.12345"
```

或按标题：
```bash
python3 scripts/extract_paper.py \
  --output /tmp/paper_extract.json \
  --title "Attention Is All You Need"
```

选项：
- `--output`、`-o`：输出文件路径（默认为标准输出）
- `--skip-fulltext`：仅提取摘要（快速模式，跳过 PDF）
- `--doi`：显式指定 DOI
- `--arxiv-id`：显式指定 arXiv ID

### 阶段 2：代理阅读并撰写摘要

逐节阅读提取出的 JSON（对大文件使用带 `offset`/`limit` 的 `read` 工具），然后将一份结构化摘要 JSON 写入 `/tmp/paper_summary.json`。

#### 阅读策略（上下文管理）
- 按顺序阅读 Abstract → Introduction → Method → Experiments → Conclusion
- 对于长论文，分块阅读并逐步积累理解
- 关注：核心思想、关键公式、实验设置、主要结果、消融实验

#### 摘要 JSON 模板

```json
{
  "title": "Paper Title (original language)",
  "metadata": {
    "authors": "Author list",
    "year": "2024",
    "venue": "NeurIPS 2024",
    "doi": "10.xxxx/xxxxx",
    "url": "https://arxiv.org/abs/xxxx.xxxxx",
    "source": "arXiv"
  },
  "sections": [
    {
      "heading": "0. Metadata",
      "content": "- Authors: ...\n- Year: ...\n- Venue: ...\n- Code: ..."
    },
    {
      "heading": "1. One-line Summary",
      "content": "What this paper does in one sentence."
    },
    {
      "heading": "2. Problem & Motivation",
      "content": "- What problem does it solve?\n- Why are existing methods insufficient?\n- Why is this research needed?"
    },
    {
      "heading": "3. Key Contributions",
      "content": "1. First contribution\n2. Second contribution\n3. Third contribution"
    },
    {
      "heading": "4. Method",
      "content": "Detailed pipeline/architecture description.\nCore ideas, key equations included.\n\n### Core Idea\n...\n\n### Architecture\n...\n\n### Training\n...\n\n### Key Equations\n$$equation$$"
    },
    {
      "heading": "5. Experiments",
      "content": "### Setup\n- Datasets: ...\n- Baselines: ...\n- Metrics: ...\n\n### Main Results\n- Key numbers and comparisons\n- Where it works and where it doesn't"
    },
    {
      "heading": "6. Ablation & Analysis",
      "content": "- Per-component contributions\n- Interesting analysis results\n- Hyperparameter sensitivity"
    },
    {
      "heading": "7. Limitations & Future Work",
      "content": "- Author-acknowledged limitations\n- Additional limitations you identify\n- Future research directions"
    },
    {
      "heading": "8. Overall Assessment",
      "content": "- Research significance\n- Strengths and weaknesses\n- Connections to related work\n- Ideas applicable to user's research"
    }
  ]
}
```

#### 质量指南

1. **术语**：技术术语保留原文语言；解释用用户的语言。
2. **公式**：用 LaTeX（`$$ ... $$`）包含关键公式。
3. **深度**：达到研讨会演讲级别的理解。
   - 方法：不只是"他们做了 X"，而是"为什么这样设计、每个组件的作用是什么"
   - 实验：不只是"它有效"，而是"在 Z 条件下相比 Y 基线提升了 X%"
4. **批判视角**：记录局限性和开放问题，而不只是优点。
5. **关联**：如果你了解用户的研究兴趣，把论文与之关联起来。
6. **不使用编程代码块**：不要在 `sections[*].content` 中使用围栏代码块（``` ```）。数学表达式（`$$ ... $$`、`` ```latex ``）是允许的。
7. **标题中不使用 emoji**：使用编号前缀：`0. Metadata`、`1. One-line Summary` 等。

### 阶段 3：推送到 Notion

```bash
python3 scripts/push_to_notion.py \
  /tmp/paper_summary.json \
  --parent-page-id YOUR_PAGE_ID
```

选项：
- `--parent-page-id`：在其下创建摘要的 Notion 页面 ID
- `--force-update`：覆盖同名的现有页面
- `--dry-run`：预览而不上传
- `--notion-key`：显式指定 Notion API 令牌

## 快速开始（完整代理流程）

```
1. python3 scripts/extract_paper.py -o /tmp/paper_extract.json "https://arxiv.org/abs/..."
2. read /tmp/paper_extract.json (section by section)
3. Write summary → /tmp/paper_summary.json
4. python3 scripts/push_to_notion.py /tmp/paper_summary.json --parent-page-id PAGE_ID
```

## 配置

| 配置项 | 来源 | 说明 |
|--------|--------|-------------|
| Notion API key | `NOTION_API_KEY` 环境变量或 `~/.config/notion/api_key` | Notion 上传必需 |
| Parent page | `NOTION_PARENT_PAGE_ID` 环境变量或 `--parent-page-id` | 在其下创建摘要的 Notion 页面 |

## 注意事项

- arXiv 论文使用 PDF 提取（需要 `pypdf`）。安装：`pip install pypdf`
- 对于超长论文（>100 页），使用 `--skip-fulltext` 并通过 `web_fetch` 阅读 HTML。
- Notion API 版本：`2025-09-03`
- `extract_paper.py` 脚本不需要 Notion API key——它只负责抓取和提取。
