---
name: convert-to-pdf
description: 将一个或多个文档上传到跨服务解决方案，轮询直至完成，然后返回转换后的 PDF 的下载 URL（如果有多个文档，则返回 ZIP），将其转换为 PDF。
description_en: "Uploads one or more documents to the cross-service resolver Solution, polls until complete, then returns a download of the converted PDF URL (or ZIP if there are multiple documents), converts it to PDF."
description_ar: "يقوم بتحميل مستند واحد أو أكثر إلى حل متعدد الخدمات، والاستقصاء حتى الاكتمال، ثم إرجاع عنوان URL لتنزيل ملف PDF المحوَّل (أو ملف ZIP إذا كانت هناك مستندات متعددة)، وذلك لتحويلها إلى PDF."
description_ms: "Muat naik satu atau lebih dokumen ke Penyelesaian penyelesaian merentas perkhidmatan, tinjau sehingga selesai, kemudian kembalikan URL muat turun PDF yang ditukar (atau ZIP jika terdapat berbilang dokumen), tukarkannya kepada PDF."
description_vi: "Tải một hoặc nhiều tài liệu lên giải pháp liên dịch vụ, thăm dò cho đến khi hoàn tất, sau đó trả về URL tải xuống của PDF đã chuyển đổi (hoặc ZIP nếu có nhiều tài liệu), chuyển đổi chúng thành PDF."
license: MIT
compatibility:
  agentskills: ">=0.1.0"
metadata:
  category: document-processing
  tags:
    - pdf
    - convert
    - doc-to-pdf
    - cross-service-solutions
  provider: Cross-Service-Solutions (Solutions API)
allowed-tools:
  - http
  - files
---

# convert-to-pdf

## Purpose
This skill converts one or multiple documents to PDF by:
1) accepting one or multiple input files from the user,
2) uploading them to the Solutions API convert endpoint,
3) polling the job status until it is finished,
4) returning download URL(s) for the resulting file(s).
If multiple files are converted, the output may contain multiple PDFs and/or a ZIP for download.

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

Create convert job:
- `POST /api/31`
- `multipart/form-data` parameters:
  - `files` (Dokument) — required — multiple files (multiple_files)
    - You can convert multiple files and different types into multiple PDFs.
    - Multiple files can be downloadable as a zip-file.

Get result by ID:
- `GET /api/<ID>`

When done, the response contains:
- `output.files[]` with `{ name, path }` where `path` is a downloadable URL (PDFs and/or ZIP).

## Inputs
### Required
- One or more input files (binary)
- An API key (string)

### Optional
- None

## Output
Return a structured result:
- `job_id` (number)
- `status` (string)
- `outputs` (array) containing `{ name, path }` for each output file
- Convenience fields:
  - `download_url` (string) if exactly one output exists
  - `download_urls` (array of strings) for all outputs
- `input_files` (array of strings)

Example output:
```json
{
  "job_id": 789,
  "status": "done",
  "outputs": [
    { "name": "file1.pdf", "path": "https://.../file1.pdf" },
    { "name": "file2.pdf", "path": "https://.../file2.pdf" },
    { "name": "converted.zip", "path": "https://.../converted.zip" }
  ],
  "download_urls": [
    "https://.../file1.pdf",
    "https://.../file2.pdf",
    "https://.../converted.zip"
  ],
  "input_files": ["file1.docx", "file2.pptx"]
}
