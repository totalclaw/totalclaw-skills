---
name: add-watermark-to-pdf
description: 将文本水印添加到一个或多个 PDF，方法是将它们上传到解决方案 API，轮询直至完成，然后返回带水印的 PDF 的下载 URL（如果有多个，则返回 ZIP）。
description_en: "Add a text watermark to one or more PDFs by uploading them to the resolver Solution API, polling until completion, and then returning a download of the watermarked PDFs URL (or a ZIP if there are more than one)."
description_ar: "أضف علامة مائية نصية إلى ملف PDF واحد أو أكثر عن طريق تحميلها إلى واجهة API الخاصة بالحل، والاستقصاء حتى الاكتمال، ثم إرجاع عنوان URL لتنزيل ملفات PDF ذات العلامة المائية (أو ملف ZIP إذا كان هناك أكثر من ملف)."
description_ms: "Tambah tera air teks pada satu atau lebih PDF dengan memuat naiknya ke Penyelesaian API untuk diselesaikan, tinjau sehingga selesai, kemudian kembalikan URL muat turun PDF bertera air (atau ZIP jika terdapat berbilang)."
description_vi: "Thêm hình mờ văn bản vào một hoặc nhiều PDF bằng cách tải chúng lên dịch vụ Giải pháp API, thăm dò cho đến khi hoàn tất, rồi trả về URL tải xuống của PDF có hình mờ (hoặc ZIP nếu có nhiều tệp)."
license: MIT
compatibility:
  agentskills: ">=0.1.0"
metadata:
  category: document-processing
  tags:
    - pdf
    - watermark
    - batch
    - cross-service-solutions
  provider: Cross-Service-Solutions (Solutions API)
allowed-tools:
  - http
  - files
---

# add-watermark-to-pdf

## Purpose
This skill adds a text watermark to one or multiple PDFs by:
1) accepting one or multiple PDF files from the user,
2) accepting a watermark text string,
3) uploading them to the Solutions API,
4) polling the job status until it is finished,
5) returning download URL(s) for the resulting file(s).
If multiple PDFs are processed, the output may include multiple PDFs and/or a ZIP for download.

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

Create watermark job:
- `POST /api/61`
- `multipart/form-data` parameters:
  - `files` — required — multiple PDF files (multiple_files)
  - `text` — required — string (watermark text)

Get result by ID:
- `GET /api/<ID>`

When done, the response contains:
- `output.files[]` with `{ name, path }` where `path` is a downloadable URL (PDFs and/or ZIP).

## Inputs
### Required
- One or more PDF files (binary)
- Watermark text (`text`, string)
- API key (string)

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
- `watermark_text` (string) — returned only if safe; do not return if user considers it sensitive

Example output:
```json
{
  "job_id": 6101,
  "status": "done",
  "outputs": [
    { "name": "watermarked.pdf", "path": "https://.../watermarked.pdf" }
  ],
  "download_url": "https://.../watermarked.pdf",
  "download_urls": ["https://.../watermarked.pdf"],
  "input_files": ["input.pdf"]
}
