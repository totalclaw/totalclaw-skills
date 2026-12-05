---
name: doc-process
description: |
  文档智能：分类、自动填写表格、分析合同、扫描收据/发票、
  分析银行对账单、解析简历、扫描身份证/护照 (MRZ)、汇总医疗记录、
  编辑 PII（轻型/标准/完整，50 多种规则类型，全球覆盖），提取会议纪要/操作
  项、将表格提取为 CSV/JSON、翻译文档、扫描/扭曲文档照片（边缘检测、
  透视校正、扫描质量输出）。
  触发：填写此表格、自动填写、审查合同、危险信号、扫描收据、记录费用、银行
  声明、订阅、解析简历、扫描护照、读取 ID、实验室报告、编辑、删除 PII、
  匿名、会议纪要、行动项目、提取表格、表格至 csv、翻译、扫描照片、
  进行扫描，扭曲，正确的透视，这是什么，分析一下。
description_en: "Document intelligence: classify, auto-fill forms, analyze contracts, scan receipts/invoices, analyze bank statements, parse resumes, scan IDs/passports (MRZ), summarize medical records, redact PII (light/standard/full, 50+ rule types, global coverage), extract meeting minutes/action items, extract tables to CSV/JSON, translate documents, scan/skew-correct document photos (edge detection, perspective correction, scan-quality output). Triggers: fill this form, auto-fill, review contract, red flags, scan receipt, log expense, bank statement, subscriptions, parse resume, scan passport, read ID, lab report, redact, remove PII, anonymize, meeting minutes, action items, extract table, table to csv, translate, scan photo, make a scan, skew, correct perspective, what is this, analyze this."
description_ar: "ذكاء المستندات: التصنيف، والتعبئة التلقائية للنماذج، وتحليل العقود، ومسح الإيصالات/الفواتير، وتحليل كشوف الحسابات البنكية، وتحليل السير الذاتية، ومسح بطاقات الهوية/جوازات السفر (MRZ)، وتلخيص السجلات الطبية، وتحرير PII (خفيف/قياسي/كامل، أكثر من 50 نوعًا من القواعد، تغطية عالمية)، واستخراج محاضر الاجتماعات/بنود العمل، واستخراج الجداول إلى CSV/JSON، وترجمة المستندات، ومسح صور المستندات/المشوهة (كشف الحواف، وتصحيح المنظور، وإخراج بجودة المسح). المحفزات: املأ هذا النموذج، تعبئة تلقائية، راجع العقد، إشارات خطر، امسح الإيصال، سجّل المصروف، كشف بنكي، اشتراكات، حلّل السيرة الذاتية، امسح جواز السفر، اقرأ الهوية، تقارير المختبر، تحرير، حذف PII، إخفاء الهوية، محضر اجتماع، بنود العمل، استخرج الجداول، الجداول إلى csv، ترجمة، امسح الصورة، أجرِ مسحًا، مشوه، صحّح المنظور، ما هذا، حلّل هذا."
description_ms: "Kecerdasan dokumen: pengelasan, pengisian borang automatik, analisis kontrak, imbasan resit/invois, analisis penyata bank, penghuraian resume, imbasan kad pengenalan/pasport (MRZ), ringkasan rekod perubatan, suntingan PII (ringan/standard/penuh, lebih 50 jenis peraturan, liputan global), pengekstrakan minit mesyuarat/item tindakan, pengekstrakan jadual ke CSV/JSON, terjemahan dokumen, imbasan foto dokumen condong (pengesanan tepi, pembetulan perspektif, output kualiti imbasan). Pencetus: isi borang ini, isi automatik, semak kontrak, tanda bahaya, imbas resit, rekod perbelanjaan, penyata bank, langganan, hurai resume, imbas pasport, baca ID, laporan makmal, sunting, padam PII, tanpa nama, minit mesyuarat, item tindakan, ekstrak jadual, jadual ke csv, terjemah, imbas foto, buat imbasan, condong, betulkan perspektif, apakah ini, analisis."
description_vi: "Tài liệu thông minh: phân loại, tự động điền biểu mẫu, phân tích hợp đồng, quét biên lai/hóa đơn, phân tích sao kê ngân hàng, phân tích CV, quét CMND/hộ chiếu (MRZ), tổng hợp hồ sơ y tế, chỉnh sửa PII (nhẹ/tiêu chuẩn/đầy đủ, hơn 50 loại quy tắc, phủ toàn cầu), trích xuất biên bản cuộc họp/mục hành động, trích xuất bảng thành CSV/JSON, dịch tài liệu, quét ảnh tài liệu bị nghiêng (phát hiện cạnh, hiệu chỉnh phối cảnh, kết xuất chất lượng quét). Kích hoạt: điền biểu mẫu này, tự động điền, rà soát hợp đồng, dấu hiệu rủi ro, quét biên lai, ghi chi phí, sao kê ngân hàng, đăng ký, phân tích CV, quét hộ chiếu, đọc ID, báo cáo xét nghiệm, chỉnh sửa, xóa PII, ẩn danh, biên bản cuộc họp, mục hành động, trích xuất bảng, bảng sang csv, dịch, quét ảnh, thực hiện quét, nghiêng, hiệu chỉnh phối cảnh, đây là gì, phân tích xem."
allowed-tools: [Read, Write, Edit, Bash, Glob]
---

# Doc-Process — Document Intelligence Skill

## Step 0 — Auto-Setup (run once on first use)

Before invoking any script for the first time in a session, check whether the script dependencies are available. If any are missing, run the setup script automatically — no prompting needed:

```bash
bash skills/doc-process/setup.sh
```

This installs all Python packages (`pymupdf`, `Pillow`, `pytesseract`, `opencv-python-headless`, `numpy`, `img2pdf`, `pdfplumber`, `openai-whisper`) and attempts to install system binaries (`tesseract`, `ffmpeg`) via `brew` or `apt` depending on the platform.

**When to run Step 0:**
- First time any script-assisted mode is used in a session
- After a fresh `clawhub install piyush-zinc/doc-process`
- If a script fails with `ModuleNotFoundError` or `ImportError`

To install Python packages only (no system packages):
```bash
bash skills/doc-process/setup.sh --light
```

Or install directly from the skill's requirements file:
```bash
pip install -r skills/doc-process/requirements.txt
```

> **Note:** `openai-whisper` downloads its model (~140 MB) on first audio transcription — not at install time.

---

## Overview

This skill handles all document-related tasks using Claude's native vision/language capabilities for reading and analysis, and Python scripts for file-output operations. Most modes require **no installation** — only the file-output scripts need third-party libraries.

---

## How Features Are Implemented

| Feature | Implementation | External libraries |
|---|---|---|
| OCR / reading images | Claude built-in vision | None |
| MRZ decoding (passport/ID) | Claude reads MRZ visually, applies ICAO algorithm | None |
| PDF reading | Claude reads PDF text layer or visually | None |
| Form autofill | Claude reads form fields, outputs fill table | None |
| Contract analysis | Claude applies reference rule set | None |
| Receipt / invoice scanning | Claude reads image or PDF | None |
| Bank statement (PDF) | Claude reads PDF pages | None |
| Bank statement (CSV) | `statement_parser.py` — pure stdlib | None |
| Expense logging | `expense_logger.py` — pure stdlib | None |
| Bank report generation | `report_generator.py` — pure stdlib | None |
| Resume / CV parsing | Claude reads document | None |
| Medical summarizer | Claude reads document | None |
| Legal redaction (display) | Claude marks up output | None |
| **Legal redaction (file output)** | `redactor.py` | **pymupdf** (PDF); **Pillow + pytesseract** (image) |
| Meeting minutes (text/PDF) | Claude reads document | None |
| Translation | Claude's multilingual capabilities | None |
| Document categorizer | Claude reads first 1–2 pages (with consent gate) | None |
| Timeline logging | `timeline_manager.py` — pure stdlib | None |
| **Table extraction (PDF)** | `table_extractor.py` | **pdfplumber** |
| **Audio transcription** | `audio_transcriber.py` | **openai-whisper + ffmpeg** |
| **Doc scan / perspective correction** | `doc_scanner.py` | **opencv-python-headless, numpy, Pillow**; img2pdf optional |

---

## Dependencies & Installation

### No installation required for core functionality
Reading, analysis, form filling, contract review, receipt scanning, bank statement analysis (PDF), resume parsing, ID scanning, medical summarising, redaction markup, meeting minutes, and translation all run on Claude's built-in capabilities.

### Optional — install only for file-output scripts

```bash
# PII redaction to PDF/image files  (redactor.py)
pip install pymupdf>=1.23          # required for PDF redaction
pip install Pillow>=10.0           # required for image redaction
pip install pytesseract>=0.3       # required for image redaction (also: brew install tesseract)

# Document scanning / perspective correction  (doc_scanner.py)
pip install opencv-python-headless>=4.9 numpy>=1.24 Pillow>=10.0
pip install img2pdf>=0.5           # optional — for PDF output; Pillow fallback used if absent

# Table extraction from PDFs  (table_extractor.py)
pip install pdfplumber>=0.11

# Audio transcription  (audio_transcriber.py)
# Also requires ffmpeg binary: brew install ffmpeg  /  apt install ffmpeg
pip install openai-whisper>=20231117
```

All dependencies are also listed in `requirements.txt` at the repository root.

### Binary dependencies

| Binary | Required by | Install |
|---|---|---|
| `tesseract` | `redactor.py` (image mode) | `brew install tesseract` / `apt install tesseract-ocr` |
| `ffmpeg` | `audio_transcriber.py` | `brew install ffmpeg` / `apt install ffmpeg` |

### Network access

`openai-whisper` downloads model files (~140 MB) from OpenAI/HuggingFace servers **on first run only**. Cached at `~/.cache/whisper/`. All other scripts are fully local after installation.

---

## Script Reference

| Script | Dependencies | Purpose | Example |
|---|---|---|---|
| `redactor.py` | pymupdf; Pillow + pytesseract (image mode) | PII redaction to file (PDF/image/text) | `python scripts/redactor.py --file doc.pdf --mode full --log` |
| `doc_scanner.py` | opencv-python-headless, numpy, Pillow; img2pdf optional | Document scanning: edge detection, perspective correction, scan-quality output | `python scripts/doc_scanner.py --input photo.jpg --output scanned.png --mode bw` |
| `expense_logger.py` | None | Add/list/edit/delete expense entries in CSV | `python scripts/expense_logger.py add --date 2024-03-15 --merchant "Starbucks" --amount 13.12 --file expenses.csv` |
| `statement_parser.py` | None | Parse bank CSV export, categorize transactions | `python scripts/statement_parser.py --file statement.csv --output categorized.json` |
| `report_generator.py` | None | Format categorized JSON into a markdown report | `python scripts/report_generator.py --file categorized.json --type bank` |
| `timeline_manager.py` | None | Manage opt-in document processing timeline | `python scripts/timeline_manager.py show` |
| `audio_transcriber.py` | openai-whisper, ffmpeg | Transcribe audio files to text | `python scripts/audio_transcriber.py --file meeting.mp3 --output transcript.txt` |
| `table_extractor.py` | pdfplumber | Extract tables from PDFs to CSV or JSON | `python scripts/table_extractor.py --file document.pdf --output data.csv` |

All scripts import only what they declare. Scripts with no declared deps use Python stdlib only. You can verify any script: "show me the source of [script name]".

---

## Script Import Verification

| Script | Stdlib imports | Third-party | Network |
|---|---|---|---|
| `timeline_manager.py` | argparse, json, sys, datetime, pathlib, uuid, collections | None | Never |
| `redactor.py` | argparse, re, sys, pathlib, dataclasses | pymupdf (PDF); Pillow + pytesseract (image) | Never |
| `doc_scanner.py` | argparse, json, sys, time, pathlib | opencv-python-headless, numpy, Pillow; img2pdf optional | Never |
| `expense_logger.py` | argparse, csv, json, sys, pathlib | None | Never |
| `statement_parser.py` | argparse, csv, json, re, sys, collections, datetime, pathlib | None | Never |
| `report_generator.py` | argparse, json, sys, collections, pathlib | None | Never |
| `utils.py` | re, unicodedata, datetime, pathlib | None | Never |
| `audio_transcriber.py` | argparse, sys, pathlib | openai-whisper | First-run model download only |
| `table_extractor.py` | argparse, csv, io, json, sys, pathlib | pdfplumber | Never |

---

## Privacy & Data Handling

| Aspect | Policy |
|---|---|
| Document content | Read locally within this session only. Not stored, indexed, or transmitted. |
| Personal data for form autofill | Used only to complete the current form. Not written to any file. Not retained after session. |
| Timeline log | Opt-in only. Confirmed by user before any entry is written. Contains no raw document content — only category-level summaries. |
| Redacted output files | Written only to a path the user explicitly confirms. |
| Audio transcripts | Written to a local file the user specifies. Model download on first Whisper use only. |
| No telemetry | This skill has no analytics, usage reporting, or network calls beyond what is listed above. |

---

## Step 1 — Identify the Mode

### Explicit intent → go directly to the matching mode

| Mode | User intent signals | Typical file types |
|---|---|---|
| **Document Categorizer** | "process this", "what is this?", "analyze this", "help with this", no clear intent | Any |
| Form Autofill | fill, autofill, fill out, complete this form | PDF form, image, screenshot |
| Contract Analyzer | review, summarize, contract, agreement, risks, red flags, NDA, lease | PDF, text |
| Receipt Scanner | receipt, invoice, log expense, scan this bill | Photo, image, PDF |
| Bank Statement Analyzer | bank statement, transactions, subscriptions, categorize spending | PDF, CSV |
| Resume / CV Parser | parse resume, extract cv, what's on this resume, scan resume | PDF, image, text |
| ID & Passport Scanner | scan id, read passport, extract from id card, scan my passport | Photo, image, PDF |
| Medical Summarizer | lab report, blood test, prescription, discharge summary, medical results | PDF, image, text |
| Legal Redactor | redact, remove pii, anonymize, censor sensitive info | PDF, text, image |
| Meeting Minutes | meeting minutes, action items, summarize meeting, transcribe meeting | Text, PDF, image, audio |
| Table Extractor | extract table, table to csv, get data from pdf, table to json | PDF, image, text |
| Document Translator | translate this, translate to [language], document translation | Any |
| Document Timeline | show my timeline, document history, what have I processed, save timeline | — |
| **Doc Scan** | scan this photo, make this look scanned, correct perspective, dewarp, clean this photo, digitize this, straighten this | Photo, image |

### Ambiguous intent → Document Categorizer (with consent gate)

If the user uploads a file without a clear mode signal, **do not read it yet**. Ask:

> "I can classify this document automatically to suggest the best mode — that requires me to read the first 1–2 pages. Or you can choose directly:
>
> | Option | Best for |
> |---|---|
> | Form Autofill | Forms with fill-in fields |
> | Contract Analyzer | Agreements, NDAs, leases |
> | Receipt Scanner | Receipts, invoices |
> | Bank Statement Analyzer | Bank/credit card statements |
> | Resume Parser | CVs, resumes |
> | ID Scanner | Passports, IDs, driver's licenses |
> | Medical Summarizer | Lab reports, prescriptions |
> | Legal Redactor | Any document with PII to remove |
> | Meeting Minutes | Notes or recordings |
> | Table Extractor | Documents with data tables |
> | Translator | Non-English documents |
> | Doc Scan | Document photo needing perspective correction |
>
> Shall I classify it, or which mode would you like?"

Only read the document after the user confirms.

---

## Step 2 — Read the Document

Use the `Read` tool on the uploaded file. For images, read them visually. For PDFs over 10 pages, read in page ranges.

**For audio files (Meeting Minutes mode only):** confirm before running — this requires `openai-whisper` and downloads a model on first run:

> "Transcribing this audio requires the `openai-whisper` library. On first use it downloads a model file (~140 MB). Is that OK?"

If yes:
```bash
python skills/doc-process/scripts/audio_transcriber.py --file <path> --output transcript.txt
```

If no: ask if the user can provide a text transcript.

**For document photos (Doc Scan mode):** read the image visually first to assess quality and detect the document type before running the scanner script.

---

## Step 3 — Execute the Mode

Load and follow the matching reference file in full:

| Mode | Reference file |
|---|---|
| Document Categorizer | `references/document-categorizer.md` |
| Form Autofill | `references/form-autofill.md` |
| Contract Analyzer | `references/contract-analyzer.md` |
| Receipt Scanner | `references/receipt-scanner.md` |
| Bank Statement Analyzer | `references/bank-statement-analyzer.md` |
| Resume / CV Parser | `references/resume-parser.md` |
| ID & Passport Scanner | `references/id-scanner.md` |
| Medical Summarizer | `references/medical-summarizer.md` |
| Legal Redactor | `references/legal-redactor.md` |
| Meeting Minutes | `references/meeting-minutes.md` |
| Table Extractor | `references/table-extractor.md` |
| Document Translator | `references/document-translator.md` |
| Document Timeline | `references/document-timeline.md` |
| **Doc Scan** | `references/doc-scan.md` |

---

## Step 4 — Redactor: PII Rule Coverage

The `redactor.py` script covers the following PII categories across **50+ rule types** for global document types (bank statements, contracts, medical records, invoices, share-purchase agreements, government forms, and more).

**Category 1 — Personal Identifiers** (standard + light mode)

| Rule | Examples |
|---|---|
| SSN (US) | 123-45-6789 |
| SIN (Canada) | 123-456-789 |
| UK National Insurance Number | AB 12 34 56 C |
| Australian TFN | 123 456 789 |
| Australian Medicare number | 1234 56789 1 |
| Indian Aadhaar | 1234 5678 9012 |
| Passport number | A12345678 |
| Driver's license | keyword-anchored |
| UK NHS number | 943 476 5919 |
| National / voter ID | keyword-anchored |
| Vehicle VIN | keyword-anchored 17-char code |
| NRIC (Singapore) | S1234567A |
| Medical record (MRN) | keyword-anchored |
| Indian PAN | AABCW6386P |
| Email address | any@domain.com |
| Phone number | all international formats; date/reference false-positives suppressed |
| Street address | BLK/BLOCK/FLAT/UNIT/APT prefix + number + street name + type (Street, Ave, Rd, Hill, Close, Quay, Park, etc.) |
| Unit / apartment number | #02-01, Unit 3B, Apt 4C, Flat 12 |
| P.O. Box | PO Box 1234 |
| US ZIP / CA postal | 10001, M5V 3A8 |
| UK postcode | SW1A 2AA |
| International 6-digit postal | Singapore 229572, Bangalore 560067 |
| IPv4 address | 192.168.1.1 |
| MAC address | AA:BB:CC:DD:EE:FF |
| Date of birth | keyword + numeric/month-name formats |
| Age | "Age: 34" |
| Labeled name (50+ field keywords) | Bill To, Shipper, Attention, Buyer, Seller, Patient, Employee, Plaintiff, Trustee, Shareholder, Director, Tenant, Lender, Beneficiary, etc. |
| Honorific prefix + name | Mr./Mrs./Ms./Dr./Prof./Rev./Hon./Mx. + name |

**Category 2 — Financial Data** (standard + full mode)

| Rule | Examples |
|---|---|
| Credit / debit card number | 4111 1111 1111 1111 |
| Card CVV | CVV: 123 |
| Card expiry | 03/26 |
| Bank account number | keyword-anchored |
| IBAN | IBAN country-code validated (GB, DE, FR, etc.) |
| ABA / routing number | "Routing No." and "ABA No." |
| UK Sort code | 20-00-00 |
| Australian BSB | 063-000 |
| Indian IFSC code | HDFC0000001 |
| SWIFT / BIC code | allows space in code (e.g. CHAS US33) |
| Salary / compensation | salary, CTC, gross/net pay, take-home, remuneration |
| Credit score | keyword-anchored |
| Loan / mortgage amount | keyword-anchored |
| Tax figures | AGI, taxable income, tax paid |
| Net worth / total assets | keyword-anchored |
| Cryptocurrency wallet | Bitcoin, Ethereum |

**Category 3 — Sensitive / Protected** (full mode only)

HIV/AIDS status, blood type, mental health diagnoses (expanded), reproductive health, substance use history, sexual orientation / gender identity, disability, criminal record, genetic information, immigration status, minor's name, attorney–client privilege, trade secrets.

### Redaction modes

| Flag | Categories | Use case |
|---|---|---|
| `--mode light` | Cat 1 only | Sharing docs where financial details can remain |
| `--mode standard` | Cat 1 + 2 (default) | General privacy protection |
| `--mode full` | Cat 1 + 2 + 3 | Legal filings, healthcare, immigration, HR |
| `--custom REGEX` | Cat 0 + selected mode | Domain-specific or proprietary terms |

### How PDF redaction works

1. Word bounding boxes are extracted from the PDF layout engine
2. PII is detected using a single-pass, non-overlapping regex engine
3. Matched spans are mapped back to word bounding boxes
4. PyMuPDF redaction annotations (solid black fill) are placed on the exact word rects
5. `apply_redactions()` burns the black fills in and removes the underlying text data from the content stream — redacted text cannot be copy-pasted or extracted
6. The file is saved incrementally — every non-redacted element (fonts, images, vector graphics, metadata) is left completely untouched
7. The original file is never modified; output is always a separate copy

---

## Step 5 — Doc Scan: How It Works

The `doc_scanner.py` script converts a document photo into a professional scan in 7 steps:

1. **Multi-strategy edge detection** — tries three approaches in order: (A) Canny on greyscale; (B) Morphological gradient; (C) Colour/brightness threshold. Stops at first success.
2. **Sub-pixel corner refinement** — `cv2.cornerSubPix` makes the four corner points accurate to sub-pixel level for the most precise warp.
3. **Perspective warp** — four-point transform using Lanczos interpolation flattens the document to a perfect rectangle.
4. **Shadow removal** — per-channel background estimation + normalisation removes cast shadows and uneven lighting without affecting text.
5. **Scan-quality enhancement** — mode-specific: BW = adaptive threshold (block size auto-scaled to resolution) + stroke repair + denoising; Gray = auto-levels + CLAHE + unsharp mask; Color = white-balance + CLAHE + sharpening.
6. **Scanner border** — 8 px white border simulates scanner bed edge.
7. **DPI-tagged output** — saved with embedded DPI metadata (default 300 DPI, print quality).

### When auto-detection fails

If the script reports `"corners_detected": false`:
1. Offer manual corner hints: ask the user where the four corners of the document are approximately
2. Use `--no-warp` to at least apply enhancement without perspective correction
3. Provide photography tips (see `references/doc-scan.md` Step 8)

---

## Step 6 — Document Timeline (Opt-In)

Off by default. After completing the first document task in a session, ask once:

> "Would you like me to keep a processing log for this session? It records document type, filename, and a category-level summary (no raw content, no personal data) to `~/.doc-process-timeline.json` on your local machine. Entirely optional — yes or no."

- **Yes** → confirm "Timeline logging is on." Log current and subsequent documents. Announce each with "Logged to your timeline."
- **No** → confirm "No log will be kept." Do not run any timeline script. Do not ask again this session.
- **No response / unsure** → treat as No.

**Summary rules (strictly enforced):** the `--summary` argument must never contain names, ID numbers, dates of birth, addresses, account numbers, card numbers, medical values, or any data that could identify a person. Category-level descriptions only.

---

## Step 7 — Deliver Output

Present output in clean tables with section headers as specified in each reference file. Always end with an action prompt relevant to the mode. For Doc Scan, always offer to continue processing the scanned output.

---

## General Principles

- **Never hallucinate field values.** Unknown values → `[MISSING]` or `[UNREADABLE]`.
- **Flag risks conservatively** — when in doubt, include it.
- **Keep summaries scannable** with tables and bullets.
- **Do not echo sensitive data** beyond what is necessary for the immediate task.
- **Always include relevant disclaimers** (medical, legal, privacy) where required by the reference guide.
- **Timeline is opt-in per session.** Never log without confirmed consent.
- **Personal data for form autofill is session-only.** Never write it to a file.
- **Before running any script with third-party deps**, run `bash skills/doc-process/setup.sh` automatically if deps are not yet installed (see Step 0). No need to ask — the setup script is safe and idempotent.
- **Categorize before asking** — but only after confirming the user wants auto-classification.
- **For Doc Scan:** always assess the image visually first; never process non-document images.

---

## 中文说明

# Doc-Process —— 文档智能技能

## 步骤 0 —— 自动设置（首次使用时运行一次）

在会话中首次调用任何脚本之前，检查脚本依赖是否可用。如果有任何缺失，自动运行设置脚本——无需提示：

```bash
bash skills/doc-process/setup.sh
```

这会安装所有 Python 包（`pymupdf`、`Pillow`、`pytesseract`、`opencv-python-headless`、`numpy`、`img2pdf`、`pdfplumber`、`openai-whisper`），并尝试根据平台通过 `brew` 或 `apt` 安装系统二进制文件（`tesseract`、`ffmpeg`）。

**何时运行步骤 0：**
- 会话中首次使用任何脚本辅助模式时
- 在全新执行 `clawhub install piyush-zinc/doc-process` 之后
- 如果脚本因 `ModuleNotFoundError` 或 `ImportError` 而失败

仅安装 Python 包（不含系统包）：
```bash
bash skills/doc-process/setup.sh --light
```

或直接从技能的 requirements 文件安装：
```bash
pip install -r skills/doc-process/requirements.txt
```

> **注意：** `openai-whisper` 在首次音频转录时下载其模型（约 140 MB）——而非在安装时。

---

## 概述

本技能使用 Claude 的原生视觉/语言能力进行读取和分析，并使用 Python 脚本进行文件输出操作，从而处理所有文档相关任务。大多数模式**无需安装**——只有文件输出脚本需要第三方库。

---

## 功能如何实现

| 功能 | 实现方式 | 外部库 |
|---|---|---|
| OCR / 读取图像 | Claude 内置视觉 | 无 |
| MRZ 解码（护照/身份证） | Claude 视觉读取 MRZ，应用 ICAO 算法 | 无 |
| PDF 读取 | Claude 读取 PDF 文本层或视觉读取 | 无 |
| 表单自动填写 | Claude 读取表单字段，输出填写表 | 无 |
| 合同分析 | Claude 应用参考规则集 | 无 |
| 收据/发票扫描 | Claude 读取图像或 PDF | 无 |
| 银行对账单（PDF） | Claude 读取 PDF 页面 | 无 |
| 银行对账单（CSV） | `statement_parser.py` —— 纯标准库 | 无 |
| 费用记录 | `expense_logger.py` —— 纯标准库 | 无 |
| 银行报告生成 | `report_generator.py` —— 纯标准库 | 无 |
| 简历 / CV 解析 | Claude 读取文档 | 无 |
| 医疗摘要 | Claude 读取文档 | 无 |
| 法律编辑（显示） | Claude 标注输出 | 无 |
| **法律编辑（文件输出）** | `redactor.py` | **pymupdf**（PDF）；**Pillow + pytesseract**（图像） |
| 会议纪要（文本/PDF） | Claude 读取文档 | 无 |
| 翻译 | Claude 的多语言能力 | 无 |
| 文档分类器 | Claude 读取前 1–2 页（带同意门槛） | 无 |
| 时间线记录 | `timeline_manager.py` —— 纯标准库 | 无 |
| **表格提取（PDF）** | `table_extractor.py` | **pdfplumber** |
| **音频转录** | `audio_transcriber.py` | **openai-whisper + ffmpeg** |
| **文档扫描 / 透视校正** | `doc_scanner.py` | **opencv-python-headless、numpy、Pillow**；img2pdf 可选 |

---

## 依赖与安装

### 核心功能无需安装
读取、分析、表单填写、合同审查、收据扫描、银行对账单分析（PDF）、简历解析、身份证扫描、医疗摘要、编辑标注、会议纪要和翻译均在 Claude 的内置能力上运行。

### 可选 —— 仅为文件输出脚本安装

```bash
# PII redaction to PDF/image files  (redactor.py)
pip install pymupdf>=1.23          # required for PDF redaction
pip install Pillow>=10.0           # required for image redaction
pip install pytesseract>=0.3       # required for image redaction (also: brew install tesseract)

# Document scanning / perspective correction  (doc_scanner.py)
pip install opencv-python-headless>=4.9 numpy>=1.24 Pillow>=10.0
pip install img2pdf>=0.5           # optional — for PDF output; Pillow fallback used if absent

# Table extraction from PDFs  (table_extractor.py)
pip install pdfplumber>=0.11

# Audio transcription  (audio_transcriber.py)
# Also requires ffmpeg binary: brew install ffmpeg  /  apt install ffmpeg
pip install openai-whisper>=20231117
```

所有依赖也都列在仓库根目录的 `requirements.txt` 中。

### 二进制依赖

| 二进制 | 被谁需要 | 安装 |
|---|---|---|
| `tesseract` | `redactor.py`（图像模式） | `brew install tesseract` / `apt install tesseract-ocr` |
| `ffmpeg` | `audio_transcriber.py` | `brew install ffmpeg` / `apt install ffmpeg` |

### 网络访问

`openai-whisper` **仅在首次运行时**从 OpenAI/HuggingFace 服务器下载模型文件（约 140 MB）。缓存在 `~/.cache/whisper/`。安装后所有其他脚本均完全本地运行。

---

## 脚本参考

| 脚本 | 依赖 | 用途 | 示例 |
|---|---|---|---|
| `redactor.py` | pymupdf；Pillow + pytesseract（图像模式） | PII 编辑到文件（PDF/图像/文本） | `python scripts/redactor.py --file doc.pdf --mode full --log` |
| `doc_scanner.py` | opencv-python-headless、numpy、Pillow；img2pdf 可选 | 文档扫描：边缘检测、透视校正、扫描质量输出 | `python scripts/doc_scanner.py --input photo.jpg --output scanned.png --mode bw` |
| `expense_logger.py` | 无 | 在 CSV 中添加/列出/编辑/删除费用条目 | `python scripts/expense_logger.py add --date 2024-03-15 --merchant "Starbucks" --amount 13.12 --file expenses.csv` |
| `statement_parser.py` | 无 | 解析银行 CSV 导出，对交易分类 | `python scripts/statement_parser.py --file statement.csv --output categorized.json` |
| `report_generator.py` | 无 | 将分类后的 JSON 格式化为 markdown 报告 | `python scripts/report_generator.py --file categorized.json --type bank` |
| `timeline_manager.py` | 无 | 管理选择加入的文档处理时间线 | `python scripts/timeline_manager.py show` |
| `audio_transcriber.py` | openai-whisper、ffmpeg | 将音频文件转录为文本 | `python scripts/audio_transcriber.py --file meeting.mp3 --output transcript.txt` |
| `table_extractor.py` | pdfplumber | 从 PDF 提取表格到 CSV 或 JSON | `python scripts/table_extractor.py --file document.pdf --output data.csv` |

所有脚本只导入它们声明的内容。未声明依赖的脚本仅使用 Python 标准库。你可以验证任何脚本："show me the source of [script name]"。

---

## 脚本导入验证

| 脚本 | 标准库导入 | 第三方 | 网络 |
|---|---|---|---|
| `timeline_manager.py` | argparse, json, sys, datetime, pathlib, uuid, collections | 无 | 从不 |
| `redactor.py` | argparse, re, sys, pathlib, dataclasses | pymupdf (PDF)；Pillow + pytesseract（图像） | 从不 |
| `doc_scanner.py` | argparse, json, sys, time, pathlib | opencv-python-headless, numpy, Pillow；img2pdf 可选 | 从不 |
| `expense_logger.py` | argparse, csv, json, sys, pathlib | 无 | 从不 |
| `statement_parser.py` | argparse, csv, json, re, sys, collections, datetime, pathlib | 无 | 从不 |
| `report_generator.py` | argparse, json, sys, collections, pathlib | 无 | 从不 |
| `utils.py` | re, unicodedata, datetime, pathlib | 无 | 从不 |
| `audio_transcriber.py` | argparse, sys, pathlib | openai-whisper | 仅首次运行模型下载 |
| `table_extractor.py` | argparse, csv, io, json, sys, pathlib | pdfplumber | 从不 |

---

## 隐私与数据处理

| 方面 | 策略 |
|---|---|
| 文档内容 | 仅在本会话内本地读取。不存储、不索引、不传输。 |
| 用于表单自动填写的个人数据 | 仅用于完成当前表单。不写入任何文件。会话结束后不保留。 |
| 时间线日志 | 仅选择加入。在写入任何条目前由用户确认。不含原始文档内容——仅类别级摘要。 |
| 编辑后的输出文件 | 仅写入用户明确确认的路径。 |
| 音频转录 | 写入用户指定的本地文件。仅首次使用 Whisper 时下载模型。 |
| 无遥测 | 本技能没有分析、使用上报或上述所列以外的网络调用。 |

---

## 步骤 1 —— 识别模式

### 明确意图 → 直接进入匹配的模式

| 模式 | 用户意图信号 | 典型文件类型 |
|---|---|---|
| **文档分类器** | "process this"、"what is this?"、"analyze this"、"help with this"、无明确意图 | 任意 |
| 表单自动填写 | fill、autofill、fill out、complete this form | PDF 表单、图像、截图 |
| 合同分析器 | review、summarize、contract、agreement、risks、red flags、NDA、lease | PDF、文本 |
| 收据扫描器 | receipt、invoice、log expense、scan this bill | 照片、图像、PDF |
| 银行对账单分析器 | bank statement、transactions、subscriptions、categorize spending | PDF、CSV |
| 简历 / CV 解析器 | parse resume、extract cv、what's on this resume、scan resume | PDF、图像、文本 |
| 身份证与护照扫描器 | scan id、read passport、extract from id card、scan my passport | 照片、图像、PDF |
| 医疗摘要器 | lab report、blood test、prescription、discharge summary、medical results | PDF、图像、文本 |
| 法律编辑器 | redact、remove pii、anonymize、censor sensitive info | PDF、文本、图像 |
| 会议纪要 | meeting minutes、action items、summarize meeting、transcribe meeting | 文本、PDF、图像、音频 |
| 表格提取器 | extract table、table to csv、get data from pdf、table to json | PDF、图像、文本 |
| 文档翻译器 | translate this、translate to [language]、document translation | 任意 |
| 文档时间线 | show my timeline、document history、what have I processed、save timeline | — |
| **文档扫描** | scan this photo、make this look scanned、correct perspective、dewarp、clean this photo、digitize this、straighten this | 照片、图像 |

### 意图不明确 → 文档分类器（带同意门槛）

如果用户上传文件但没有明确的模式信号，**先不要读取它**。询问：

> "我可以自动对此文档分类以建议最佳模式——这需要我读取前 1–2 页。或者你可以直接选择：
>
> | 选项 | 最适合 |
> |---|---|
> | 表单自动填写 | 带填写字段的表单 |
> | 合同分析器 | 协议、NDA、租约 |
> | 收据扫描器 | 收据、发票 |
> | 银行对账单分析器 | 银行/信用卡对账单 |
> | 简历解析器 | CV、简历 |
> | 身份证扫描器 | 护照、身份证、驾照 |
> | 医疗摘要器 | 化验报告、处方 |
> | 法律编辑器 | 任何需移除 PII 的文档 |
> | 会议纪要 | 笔记或录音 |
> | 表格提取器 | 含数据表格的文档 |
> | 翻译器 | 非英文文档 |
> | 文档扫描 | 需透视校正的文档照片 |
>
> 我来分类，还是你想要哪个模式？"

只有在用户确认后才读取文档。

---

## 步骤 2 —— 读取文档

对上传的文件使用 `Read` 工具。对于图像，视觉读取它们。对于超过 10 页的 PDF，按页范围读取。

**对于音频文件（仅会议纪要模式）：** 运行前确认——这需要 `openai-whisper` 并在首次运行时下载模型：

> "转录此音频需要 `openai-whisper` 库。首次使用时它会下载一个模型文件（约 140 MB）。可以吗？"

如果可以：
```bash
python skills/doc-process/scripts/audio_transcriber.py --file <path> --output transcript.txt
```

如果不行：询问用户是否能提供文本转录稿。

**对于文档照片（文档扫描模式）：** 在运行扫描脚本之前，先视觉读取图像以评估质量并检测文档类型。

---

## 步骤 3 —— 执行模式

完整加载并遵循匹配的参考文件：

| 模式 | 参考文件 |
|---|---|
| 文档分类器 | `references/document-categorizer.md` |
| 表单自动填写 | `references/form-autofill.md` |
| 合同分析器 | `references/contract-analyzer.md` |
| 收据扫描器 | `references/receipt-scanner.md` |
| 银行对账单分析器 | `references/bank-statement-analyzer.md` |
| 简历 / CV 解析器 | `references/resume-parser.md` |
| 身份证与护照扫描器 | `references/id-scanner.md` |
| 医疗摘要器 | `references/medical-summarizer.md` |
| 法律编辑器 | `references/legal-redactor.md` |
| 会议纪要 | `references/meeting-minutes.md` |
| 表格提取器 | `references/table-extractor.md` |
| 文档翻译器 | `references/document-translator.md` |
| 文档时间线 | `references/document-timeline.md` |
| **文档扫描** | `references/doc-scan.md` |

---

## 步骤 4 —— 编辑器：PII 规则覆盖

`redactor.py` 脚本针对全球文档类型（银行对账单、合同、医疗记录、发票、股权购买协议、政府表格等）覆盖了以下 PII 类别，跨越 **50+ 种规则类型**。

**类别 1 —— 个人标识符**（standard + light 模式）

| 规则 | 示例 |
|---|---|
| SSN (US) | 123-45-6789 |
| SIN (Canada) | 123-456-789 |
| UK National Insurance Number | AB 12 34 56 C |
| Australian TFN | 123 456 789 |
| Australian Medicare number | 1234 56789 1 |
| Indian Aadhaar | 1234 5678 9012 |
| Passport number | A12345678 |
| Driver's license | 关键词锚定 |
| UK NHS number | 943 476 5919 |
| National / voter ID | 关键词锚定 |
| Vehicle VIN | 关键词锚定的 17 字符代码 |
| NRIC (Singapore) | S1234567A |
| Medical record (MRN) | 关键词锚定 |
| Indian PAN | AABCW6386P |
| Email address | any@domain.com |
| Phone number | 所有国际格式；抑制日期/参考号的误判 |
| Street address | BLK/BLOCK/FLAT/UNIT/APT 前缀 + 号码 + 街道名 + 类型（Street、Ave、Rd、Hill、Close、Quay、Park 等） |
| Unit / apartment number | #02-01、Unit 3B、Apt 4C、Flat 12 |
| P.O. Box | PO Box 1234 |
| US ZIP / CA postal | 10001、M5V 3A8 |
| UK postcode | SW1A 2AA |
| International 6-digit postal | Singapore 229572、Bangalore 560067 |
| IPv4 address | 192.168.1.1 |
| MAC address | AA:BB:CC:DD:EE:FF |
| Date of birth | 关键词 + 数字/月份名称格式 |
| Age | "Age: 34" |
| Labeled name（50+ 字段关键词） | Bill To、Shipper、Attention、Buyer、Seller、Patient、Employee、Plaintiff、Trustee、Shareholder、Director、Tenant、Lender、Beneficiary 等 |
| Honorific prefix + name | Mr./Mrs./Ms./Dr./Prof./Rev./Hon./Mx. + 姓名 |

**类别 2 —— 财务数据**（standard + full 模式）

| 规则 | 示例 |
|---|---|
| Credit / debit card number | 4111 1111 1111 1111 |
| Card CVV | CVV: 123 |
| Card expiry | 03/26 |
| Bank account number | 关键词锚定 |
| IBAN | 经 IBAN 国家代码验证（GB、DE、FR 等） |
| ABA / routing number | "Routing No." 和 "ABA No." |
| UK Sort code | 20-00-00 |
| Australian BSB | 063-000 |
| Indian IFSC code | HDFC0000001 |
| SWIFT / BIC code | 允许代码中含空格（例如 CHAS US33） |
| Salary / compensation | salary、CTC、gross/net pay、take-home、remuneration |
| Credit score | 关键词锚定 |
| Loan / mortgage amount | 关键词锚定 |
| Tax figures | AGI、taxable income、tax paid |
| Net worth / total assets | 关键词锚定 |
| Cryptocurrency wallet | Bitcoin、Ethereum |

**类别 3 —— 敏感 / 受保护**（仅 full 模式）

HIV/AIDS 状态、血型、精神健康诊断（已扩展）、生殖健康、药物使用史、性取向 / 性别认同、残疾、犯罪记录、遗传信息、移民身份、未成年人姓名、律师—委托人特权、商业秘密。

### 编辑模式

| 标志 | 类别 | 用例 |
|---|---|---|
| `--mode light` | 仅类别 1 | 共享可保留财务细节的文档 |
| `--mode standard` | 类别 1 + 2（默认） | 一般隐私保护 |
| `--mode full` | 类别 1 + 2 + 3 | 法律文件、医疗、移民、HR |
| `--custom REGEX` | 类别 0 + 选定模式 | 特定领域或专有术语 |

### PDF 编辑的工作原理

1. 从 PDF 布局引擎提取单词边界框
2. 使用单遍、不重叠的正则引擎检测 PII
3. 将匹配的跨度映射回单词边界框
4. PyMuPDF 编辑注释（实心黑色填充）被放置在精确的单词矩形上
5. `apply_redactions()` 烧入黑色填充，并从内容流中移除底层文本数据——被编辑的文本无法复制粘贴或提取
6. 文件被增量保存——每个未被编辑的元素（字体、图像、矢量图形、元数据）都完全保持原样
7. 原始文件从不被修改；输出始终是一个独立副本

---

## 步骤 5 —— 文档扫描：工作原理

`doc_scanner.py` 脚本通过 7 个步骤将文档照片转换为专业扫描件：

1. **多策略边缘检测** —— 按顺序尝试三种方法：(A) 灰度上的 Canny；(B) 形态学梯度；(C) 颜色/亮度阈值。在首次成功时停止。
2. **亚像素角点细化** —— `cv2.cornerSubPix` 使四个角点精确到亚像素级别，以获得最精确的扭曲变换。
3. **透视扭曲** —— 使用 Lanczos 插值的四点变换将文档展平为完美的矩形。
4. **阴影去除** —— 逐通道背景估计 + 归一化，在不影响文本的情况下去除投射阴影和不均匀光照。
5. **扫描质量增强** —— 模式特定：BW = 自适应阈值（块大小按分辨率自动缩放）+ 笔画修复 + 降噪；Gray = 自动色阶 + CLAHE + 反锐化掩模；Color = 白平衡 + CLAHE + 锐化。
6. **扫描边框** —— 8 px 白色边框模拟扫描仪台面边缘。
7. **带 DPI 标签的输出** —— 保存时嵌入 DPI 元数据（默认 300 DPI，打印质量）。

### 当自动检测失败时

如果脚本报告 `"corners_detected": false`：
1. 提供手动角点提示：询问用户文档的四个角大致在哪里
2. 使用 `--no-warp` 至少在不进行透视校正的情况下应用增强
3. 提供拍摄技巧（见 `references/doc-scan.md` 步骤 8）

---

## 步骤 6 —— 文档时间线（选择加入）

默认关闭。在会话中完成首个文档任务后，询问一次：

> "你希望我为本会话保留处理日志吗？它会将文档类型、文件名和类别级摘要（无原始内容、无个人数据）记录到你本地机器上的 `~/.doc-process-timeline.json`。完全可选——是或否。"

- **是** → 确认"时间线记录已开启。" 记录当前及后续文档。每个都以"已记录到你的时间线。"宣告。
- **否** → 确认"不会保留日志。" 不运行任何时间线脚本。本会话不再询问。
- **无回应 / 不确定** → 视为否。

**摘要规则（严格执行）：** `--summary` 参数绝不能包含姓名、ID 号码、出生日期、地址、账号、卡号、医疗数值或任何可识别个人身份的数据。仅限类别级描述。

---

## 步骤 7 —— 交付输出

按每个参考文件中指定的方式，用带章节标题的整洁表格呈现输出。始终以与该模式相关的行动提示结尾。对于文档扫描，始终提供继续处理扫描输出的选项。

---

## 一般原则

- **绝不臆造字段值。** 未知值 → `[MISSING]` 或 `[UNREADABLE]`。
- **保守地标记风险**——有疑问时，将其纳入。
- **保持摘要易于浏览**，使用表格和要点。
- **不要回显敏感数据**，超出当前任务所必需的范围。
- **始终包含相关免责声明**（医疗、法律、隐私），凡参考指南要求处。
- **时间线按会话选择加入。** 未经确认同意绝不记录。
- **用于表单自动填写的个人数据仅限会话内。** 绝不写入文件。
- **在运行任何带第三方依赖的脚本之前**，如果依赖尚未安装，自动运行 `bash skills/doc-process/setup.sh`（见步骤 0）。无需询问——设置脚本是安全且幂等的。
- **先分类再询问**——但仅在确认用户想要自动分类之后。
- **对于文档扫描：** 始终先视觉评估图像；绝不处理非文档图像。
