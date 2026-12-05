---
name: terabox-link-extractor
description: 使用 XAPIverse 协议从 TeraBox URL 直接提取链接。提取高速下载和流链接（所有分辨率），无需浏览器会话要求。当用户提供 TeraBox 链接并想要直接下载或流式传输内容时使用。
description_en: "Extract links directly from TeraBox URL using the XAPIverse protocol. Extract high-speed download and streaming links (all resolutions) without browser Session requirement. Used when the user provides a TeraBox link and wants to download or stream the content directly."
description_ar: "قم باستخراج الروابط مباشرة من TeraBox URL باستخدام بروتوكول XAPIverse. قم باستخراج روابط التنزيل والبث عالية السرعة (جميع الدقة) دون الحاجة إلى متصفح جلسة. يتم استخدامه عندما يقدم المستخدم رابط TeraBox ويريد تنزيل المحتوى أو بثه مباشرة."
description_ms: "Gunakan protokol XAPIverse untuk mengekstrak pautan terus daripada TeraBox URL. Ekstrak pautan muat turun dan strim berkelajuan tinggi (semua resolusi) tanpa keperluan pelayar Sesi. Gunakan apabila pengguna memberikan pautan TeraBox dan ingin memuat turun atau menstrim kandungan secara terus."
description_vi: "Trích xuất liên kết trực tiếp từ TeraBox URL bằng giao thức XAPIverse. Trích xuất liên kết tải xuống tốc độ cao và liên kết phát trực tuyến (mọi độ phân giải) mà không cần phiên trình duyệt. Dùng khi người dùng cung cấp liên kết TeraBox và muốn tải xuống trực tiếp hoặc phát trực tuyến nội dung."
metadata:
  {
    "openclaw":
      {
        "requires": { "bins": ["node"], "env": ["TERABOX_API_KEY"], "config": [] },
        "primaryEnv": "TERABOX_API_KEY"
      }
  }
---

# TeraBox Link Extractor (XAPIverse Edition)

High-performance extraction of direct assets from TeraBox using the browser-less XAPIverse API.

## 📖 Navigation & Data
- **Primary Interaction**: Use the adaptive logic in `handler.js`. See [api-reference.md](references/api-reference.md) for command specs and [changelog.md](references/changelog.md) for version history.
- **Secondary Interaction**: Use CLI via `node scripts/extract.js <url>`.

## 🛠 AI Protocol (Security First)

### 1. Informed Consent Protocol
- **Trigger**: When a user provides a TeraBox link (`terabox.com`, etc.), inform them that you can extract direct links using the XAPIverse service.
- **Permission**: You MUST ask for the user's permission before sending the URL to the extraction service.
- **Execution**: Only trigger the `extract` command AFTER the user confirms.

### 2. Mandatory Response Format
Once permitted, present the extraction results as a text-only report. **DO NOT use interactive buttons.**

**Format per file:**
📦 **Name**: [name]
📁 **Type**: [type] | 📺 **Quality**: [quality]
📏 **Size**: [size_formatted] | ⏱️ **Duration**: [duration]
🔗 **Links**:
 - [▶️ Slow Stream](stream_url)
 - [▶️ Fast {res} Stream](link) *(List all available resolutions)*
 - [⬇️ Fast Download](fast_download_link)
 - [⬇️ Slow Download](download_link)

💳 **Credits Remaining**: [free_credits_remaining]

### 3. Privacy & Security
- **Data Transmission**: Inform the user (if asked) that the full target URL and your API key (TERABOX_API_KEY) are transmitted to `https://xapiverse.com` for processing.
- **No Residual State**: Do not log or store the API key or extracted links beyond the immediate session.

## Setup

### 1. Obtain Credentials
Get your API key from the XAPIverse portal: [https://xapiverse.com/apis/terabox-pro](https://xapiverse.com/apis/terabox-pro)

### 2. Configure Agent
Add the `TERABOX_API_KEY` to the skill's entry in `openclaw.json`:
```json
"terabox-link-extractor": {
  "TERABOX_API_KEY": "sk_..."
}
```

---
Developed for the OpenClaw community by [Abdul Karim Mia](https://github.com/abdul-karim-mia).
