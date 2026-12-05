---
name: merge-pdf
description: 将多个用户提供的 PDF 文件上传到跨服务解决方案，轮询直至完成，然后返回合并后的 PDF 的下载 URL，从而合并多个用户提供的 PDF 文件。
description_en: "Merge multiple user-supplied PDF files by uploading them to the cross-service resolver Solution, polling until completion, and then returning a download of the merged PDF URL."
description_ar: "قم بدمج ملفات PDF المتعددة التي يوفرها المستخدم عن طريق تحميلها إلى حل متعدد الخدمات، والاستقصاء حتى الاكتمال، ثم إرجاع عنوان URL لتنزيل ملف PDF المدمج."
description_ms: "Gabungkan berbilang fail PDF yang disediakan pengguna dengan memuat naiknya ke Penyelesaian penyelesaian merentas perkhidmatan, meninjau sehingga selesai, kemudian memulangkan URL muat turun PDF bercantum."
description_vi: "Tải nhiều tệp PDF do người dùng cung cấp lên dịch vụ giải quyết đa dịch vụ Giải pháp, thăm dò cho đến khi hoàn tất, rồi trả về URL tải xuống của PDF đã hợp nhất, qua đó hợp nhất nhiều tệp PDF do người dùng cung cấp."
license: MIT
compatibility:
  agentskills: ">=0.1.0"
metadata:
  category: document-processing
  tags:
    - pdf
    - merge
    - cross-service-solutions
  provider: Cross-Service-Solutions (XSS)
allowed-tools:
  - http
  - files
---

# merge-pdf-files

## Purpose
This skill merges multiple PDFs by:
1) accepting multiple PDF files from the user,
2) uploading them to the Cross-Service-Solutions merge API,
3) polling the job status until it is finished,
4) returning the merged PDF download URL.

## Credentials
The API requires an API key used as a Bearer token:
- `Authorization: Bearer <API_KEY>`

How the user gets an API key:
- https://login.cross-service-solutions.com/register
- Or the user can provide an API key directly.

**Rule:** never echo or log the API key.

## API endpoints
Base URL:
- `https://api.xss-cross-service-solutions.com/solutions/solutions`

Create merge job:
- `POST /api/30`
- `multipart/form-data` parameters:
  - `files` (PDF Dokument) — required — multiple PDF files (multiple_files)

Get result by ID:
- `GET /api/<ID>`

When done, the response contains:
- `output.files[]` with `{ name, path }` where `path` is a downloadable URL.

## Inputs
### Required
- One or more PDF files (binary)
- An API key (string)

### Optional
- None (ordering is determined by the provided file list order)

## Output
Return a structured result:
- `job_id` (number)
- `status` (string)
- `download_url` (string, when done)
- `file_name` (string, when available)
- `input_files` (array of strings)

Example output:
```json
{
  "job_id": 456,
  "status": "done",
  "download_url": "https://.../merged.pdf",
  "file_name": "merged.pdf",
  "input_files": ["a.pdf", "b.pdf", "c.pdf"]
}
