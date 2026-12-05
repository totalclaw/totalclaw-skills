---
name: bits-mcp
description: 通过 Bits MCP 服务器控制浏览器自动化代理。在运行网页抓取、表单填写、数据提取或任何基于浏览器的自动化任务时使用。 Bits 代理可以导航网站、单击元素、填写表单、处理 OAuth 流以及提取结构化数据。
description_en: "Control browser automation agents via Bits MCP server. Use when running web scraping, form filling, data extraction, or any browser-based automation task. Bits agents can navigate websites, click elements, fill out forms, process OAuth streams, and extract structured data."
description_ar: "التحكم في وكلاء أتمتة المتصفح عبر خادم Bits MCP. يُستخدم عند تشغيل تجريف الويب أو ملء النماذج أو استخراج البيانات أو أي مهمة أتمتة تعتمد على المتصفح. يمكن لوكلاء البت التنقل عبر مواقع الويب، والنقر فوق العناصر، وملء النماذج، ومعالجة تدفقات OAuth، واستخراج البيانات المنظمة."
description_ms: "Kawal ejen automasi pelayar melalui pelayan Bits MCP. Gunakan semasa menjalankan penorehan web, pengisian borang, pengekstrakan data atau sebarang tugas automasi berasaskan pelayar. Ejen Bits boleh menavigasi laman web, mengklik elemen, mengisi borang, mengendalikan strim OAuth dan mengekstrak data berstruktur."
description_vi: "Điều khiển tác nhân tự động hóa trình duyệt thông qua máy chủ Bits MCP. Sử dụng khi chạy các tác vụ thu thập dữ liệu web, điền biểu mẫu, trích xuất dữ liệu hoặc bất kỳ tác vụ tự động hóa nào dựa trên trình duyệt. Tác nhân Bits có thể điều hướng trang web, nhấp vào phần tử, điền biểu mẫu, xử lý luồng OAuth và trích xuất dữ liệu có cấu trúc."

---

# Bits MCP - Browser Automation

Bits is an AI browser automation platform. The MCP server lets you run browser automation tasks from your AI assistant.

## Setup

### 1. Get an API Key

1. Go to [app.usebits.com](https://app.usebits.com)
2. Sign in with Google
3. Navigate to **Settings → API Keys**
4. Click **Create API Key**, give it a name
5. Copy the key (starts with `bb_`) — you won't see it again

### 2. Configure MCP

Add to your MCP config (e.g., `~/.openclaw/openclaw.json`):

```json
{
  "mcpServers": {
    "bits": {
      "command": "npx",
      "args": ["-y", "usebits-mcp"],
      "env": {
        "BITS_API_KEY": "bb_your_key_here"
      }
    }
  }
}
```

For Claude Code (`~/.claude.json`):

```json
{
  "mcpServers": {
    "bits": {
      "command": "npx",
      "args": ["-y", "usebits-mcp"],
      "env": {
        "BITS_API_KEY": "bb_your_key_here"
      }
    }
  }
}
```

### 3. Restart

Restart your gateway/client to pick up the new MCP server.

## Usage

The Bits MCP uses "Code Mode" — you write TypeScript SDK code that executes in a sandbox. Two tools are available:

1. **Documentation search** — Query the SDK docs
2. **Code execution** — Write and run TypeScript against the Bits SDK

### Example: Scrape a Website

```
Use the Bits MCP to go to news.ycombinator.com and get the top 5 story titles
```

The agent will:
1. Search docs for navigation/scraping methods
2. Write TypeScript code to navigate and extract data
3. Execute it and return results

### Example: Fill a Form

```
Use Bits to go to example.com/contact, fill out the contact form with name "Test" and email "test@example.com", then submit
```

### Example: Extract Structured Data

```
Use Bits to scrape the product listings from example-store.com/products and return them as JSON with name, price, and URL fields
```

## Capabilities

- **Navigate** — Go to URLs, handle redirects
- **Read pages** — Extract text, get page layouts, take screenshots
- **Interact** — Click elements, fill inputs, press keys
- **Handle auth** — OAuth popups, login forms, 2FA (with stored credentials)
- **Multi-window** — Switch between tabs/popups
- **Structured output** — Return data in specific JSON schemas

## Creating Workflows (Optional)

For repeated tasks, create a workflow in the Bits web app:

1. Go to [app.usebits.com](https://app.usebits.com) → **Workflows**
2. Create a workflow with a definition (instructions for the agent)
3. Optionally add an output schema for structured responses
4. Run via API: `POST /workflows/{id}/runs`

## Troubleshooting

**"API key invalid"** — Check your key starts with `bb_` and is copied correctly.

**Slow startup** — First run downloads the MCP package via npx. Subsequent runs are faster.

**Task stuck** — Browser automation can hit CAPTCHAs or unexpected modals. Check the live view URL in the response.

## Links

- Web app: [app.usebits.com](https://app.usebits.com)
- API docs: [api.usebits.com/openapi.json](https://api.usebits.com/openapi.json)
