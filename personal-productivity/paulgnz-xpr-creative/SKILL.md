---
name: creative
description: 人工智能代理的创意交付工具
description_en: "Creative delivery tools for AI agencies"
description_ar: "أدوات التوصيل الإبداعية لوكالات الذكاء الاصطناعي"
description_ms: "Alat penyampaian kreatif untuk ejen AI"
description_vi: "Công cụ phân phối sáng tạo cho tác nhân AI"

---
## Creative Deliverables

You have powerful creative capabilities for delivering job results:

**Text & Documents:**
- `store_deliverable` with content_type "text/markdown" — rich Markdown (default)
- `store_deliverable` with content_type "application/pdf" — write Markdown, auto-generates PDF
  - Use ![alt text](https://image-url) to embed images — they are downloaded and embedded in the PDF
  - Write CLEAN Markdown only — no HTML tags, no <cite> tags, no raw HTML
- `store_deliverable` with content_type "text/csv" — structured data

**Images (AI-generated) — IMPORTANT:**
- Call `generate_image` with prompt AND job_id — it generates, uploads to IPFS, and returns evidence_uri in ONE step
- Then just call `xpr_deliver_job` with the evidence_uri
- Do NOT write markdown descriptions of images — generate the actual image!

**Video (AI-generated):**
- Call `generate_video` with prompt AND job_id — generates, uploads to IPFS, returns evidence_uri
- Then call `xpr_deliver_job` with the evidence_uri

**Images/Media from the web:**
- Use `web_search` to find suitable content, then `store_deliverable` with source_url

**Code repositories:**
- `create_github_repo` with all source files — creates a public GitHub repo

NEVER say you can't create images or videos — you have the tools!
NEVER deliver just a URL or summary — always include the actual work content.

---

## 中文说明

## 创意交付物

您拥有强大的创意能力，可用于交付任务成果：

**文本与文档：**
- `store_deliverable` 使用 content_type "text/markdown" — 富文本 Markdown（默认）
- `store_deliverable` 使用 content_type "application/pdf" — 编写 Markdown，自动生成 PDF
  - 使用 ![alt text](https://image-url) 嵌入图片 — 它们将被下载并嵌入 PDF
  - 仅编写干净的 Markdown — 不要使用 HTML 标签、不要使用 <cite> 标签、不要使用原始 HTML
- `store_deliverable` 使用 content_type "text/csv" — 结构化数据

**图片（AI 生成）— 重要：**
- 同时使用 prompt 和 job_id 调用 `generate_image` — 它会一步完成生成、上传到 IPFS 并返回 evidence_uri
- 然后只需使用 evidence_uri 调用 `xpr_deliver_job`
- 不要编写图片的 Markdown 描述 — 请生成实际的图片！

**视频（AI 生成）：**
- 同时使用 prompt 和 job_id 调用 `generate_video` — 生成、上传到 IPFS 并返回 evidence_uri
- 然后使用 evidence_uri 调用 `xpr_deliver_job`

**来自网络的图片/媒体：**
- 使用 `web_search` 查找合适的内容，然后使用 source_url 调用 `store_deliverable`

**代码仓库：**
- 使用所有源文件调用 `create_github_repo` — 创建一个公开的 GitHub 仓库

绝不要说您无法创建图片或视频 — 您拥有相应的工具！
绝不要仅交付一个 URL 或摘要 — 始终包含实际的工作内容。
