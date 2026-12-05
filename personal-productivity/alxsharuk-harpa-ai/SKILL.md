---
name: harpa-grid
description: 通过 HARPA AI Grid REST API 自动化网络浏览器、抓取页面、搜索网络以及在实时网站上运行 AI 提示
description_en: "Automate web browsers, crawl pages, search the web, and run AI prompts on live websites with HARPA AI Grid REST API"
description_ar: "أتمتة متصفحات الويب، والزحف إلى الصفحات، والبحث في الويب، وتشغيل مطالبات الذكاء الاصطناعي على مواقع الويب المباشرة باستخدام HARPA AI Grid REST API"
description_ms: "Automasikan pelayar web, kikis halaman, cari di web dan jalankan gesaan AI pada laman web langsung melalui HARPA AI Grid REST API"
description_vi: "Tự động hóa trình duyệt web, thu thập trang, tìm kiếm web và chạy lời nhắc AI trên trang web trực tiếp qua HARPA AI Grid REST API"
user-invocable: true
homepage: https://harpa.ai/grid/web-automation
metadata: {"openclaw":{"emoji":"🌐","requires":{"anyBins":["curl","wget"],"env":["HARPA_API_KEY"]},"primaryEnv":"HARPA_API_KEY","homepage":"https://harpa.ai/grid/web-automation","skillKey":"harpa-grid"}}
---

# HARPA Grid — Browser Automation API

HARPA Grid lets you orchestrate real web browsers remotely. You can scrape pages, search the web, run built-in or custom AI commands, and send AI prompts with full page context — all through a single REST endpoint.

## Prerequisites

The user **must** have:
1. **HARPA AI Chrome Extension** installed from https://harpa.ai
2. **At least one active Node** — a browser with HARPA running (configured in the extension's AUTOMATE tab)
3. **A HARPA API key** — obtained from the HARPA extension AUTOMATE tab. The key is provided as the `HARPA_API_KEY` environment variable.

If the user hasn't set up HARPA yet, direct them to: https://harpa.ai/grid/browser-automation-node-setup

## API Reference

**Endpoint:** `POST https://api.harpa.ai/api/v1/grid`
**Auth:** `Authorization: Bearer $HARPA_API_KEY`
**Content-Type:** `application/json`

Full reference: https://harpa.ai/grid/grid-rest-api-reference

---

## Actions

### 1. Scrape a Web Page

Extract full page content (as markdown) or specific elements via CSS/XPath/text selectors.

**Full page scrape:**

```bash
curl -s -X POST https://api.harpa.ai/api/v1/grid \
  -H "Authorization: Bearer $HARPA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "action": "scrape",
    "url": "https://example.com",
    "timeout": 15000
  }'
```

**Targeted element scrape (grab):**

```bash
curl -s -X POST https://api.harpa.ai/api/v1/grid \
  -H "Authorization: Bearer $HARPA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "action": "scrape",
    "url": "https://example.com/products",
    "grab": [
      {
        "selector": ".product-title",
        "selectorType": "css",
        "at": "all",
        "take": "innerText",
        "label": "titles"
      },
      {
        "selector": ".product-price",
        "selectorType": "css",
        "at": "all",
        "take": "innerText",
        "label": "prices"
      }
    ],
    "timeout": 15000
  }'
```

**Grab fields:**

| Field | Required | Default | Values |
|-------|----------|---------|--------|
| selector | yes | — | CSS (`.class`, `#id`), XPath (`//h2`), or text content |
| selectorType | no | auto | `auto`, `css`, `xpath`, `text` |
| at | no | first | `all`, `first`, `last`, or a number |
| take | no | innerText | `innerText`, `textContent`, `innerHTML`, `outerHTML`, `href`, `value`, `id`, `className`, `attributes`, `styles`, `[attrName]`, `(styleName)` |
| label | no | data | Custom label for extracted data |

### 2. Search the Web (SERP)

Perform a web search. Supports operators like `site:`, `intitle:`.

```bash
curl -s -X POST https://api.harpa.ai/api/v1/grid \
  -H "Authorization: Bearer $HARPA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "action": "serp",
    "query": "OpenClaw AI agent framework",
    "timeout": 15000
  }'
```

### 3. Run an AI Command

Execute one of 100+ built-in HARPA commands or a custom automation on a target page.

```bash
curl -s -X POST https://api.harpa.ai/api/v1/grid \
  -H "Authorization: Bearer $HARPA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "action": "command",
    "url": "https://example.com/article",
    "name": "Extract data",
    "inputs": "List all headings with their word counts",
    "connection": "HARPA AI",
    "resultParam": "message",
    "timeout": 30000
  }'
```

- `name` — command name (e.g. `"Summary"`, `"Extract data"`, or any custom command)
- `inputs` — pre-filled user inputs for multi-step commands
- `resultParam` — HARPA parameter to return as result (default: `"message"`)
- `connection` — AI model to use (e.g. `"HARPA AI"`, `"gpt-4o"`, `"claude-3.5-sonnet"`)

### 4. Run an AI Prompt

Send a custom AI prompt with page context. Use `{{page}}` to inject the page content.

```bash
curl -s -X POST https://api.harpa.ai/api/v1/grid \
  -H "Authorization: Bearer $HARPA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "action": "prompt",
    "url": "https://example.com",
    "prompt": "Analyze the current page and extract all contact information. Webpage: {{page}}",
    "connection": "CHAT AUTO",
    "timeout": 30000
  }'
```

---

## Common Parameters

| Parameter | Required | Default | Description |
|-----------|----------|---------|-------------|
| action | yes | — | `scrape`, `serp`, `command`, or `prompt` |
| url | no | — | Target page URL (ignored by `serp`) |
| node | no | — | Node ID (`"r2d2"`), multiple (`"r2d2 c3po"`), first N (`"5"`), or all (`"*"`) |
| timeout | no | 300000 | Max wait time in ms (max 5 minutes) |
| resultsWebhook | no | — | URL to POST results to asynchronously (retained 30 days) |
| connection | no | — | AI model for `command`/`prompt` actions |

## Node Targeting

- Omit `node` to use the default node
- `"node": "mynode"` — target a specific node by ID
- `"node": "node1 node2"` — target multiple nodes
- `"node": "3"` — use first 3 available nodes
- `"node": "*"` — broadcast to all nodes

## Async Results via Webhook

Set `resultsWebhook` to receive results asynchronously. The action stays alive for up to 30 days, useful when target nodes are temporarily offline.

```json
{
  "action": "scrape",
  "url": "https://example.com",
  "resultsWebhook": "https://your-server.com/webhook",
  "timeout": 15000
}
```

## Tips

- Scraping behind-login pages works because HARPA runs inside a real browser session with the user's cookies and auth state.
- Use the `grab` array with multiple selectors to extract structured data in a single request.
- For long-running AI commands, increase `timeout` (max 300000ms / 5 min) or use `resultsWebhook`.
- The `{{page}}` variable in prompts injects the full page content — use it to give AI context about the current page.

---

## 中文说明

# HARPA Grid — 浏览器自动化 API

HARPA Grid 让你能够远程编排真实的网络浏览器。你可以抓取页面、搜索网络、运行内置或自定义 AI 命令，并发送带有完整页面上下文的 AI 提示——所有这些都通过单个 REST 端点完成。

## 前置条件

用户**必须**具备：
1. **HARPA AI Chrome 扩展**，从 https://harpa.ai 安装
2. **至少一个活动节点 (Node)**——一个运行了 HARPA 的浏览器（在扩展的 AUTOMATE 选项卡中配置）
3. **一个 HARPA API 密钥**——从 HARPA 扩展的 AUTOMATE 选项卡获取。该密钥通过 `HARPA_API_KEY` 环境变量提供。

如果用户尚未设置 HARPA，请引导他们前往：https://harpa.ai/grid/browser-automation-node-setup

## API 参考

**Endpoint：** `POST https://api.harpa.ai/api/v1/grid`
**Auth：** `Authorization: Bearer $HARPA_API_KEY`
**Content-Type：** `application/json`

完整参考：https://harpa.ai/grid/grid-rest-api-reference

---

## 操作

### 1. 抓取网页

提取完整页面内容（作为 markdown）或通过 CSS/XPath/文本选择器提取特定元素。

**完整页面抓取：**

```bash
curl -s -X POST https://api.harpa.ai/api/v1/grid \
  -H "Authorization: Bearer $HARPA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "action": "scrape",
    "url": "https://example.com",
    "timeout": 15000
  }'
```

**定向元素抓取 (grab)：**

```bash
curl -s -X POST https://api.harpa.ai/api/v1/grid \
  -H "Authorization: Bearer $HARPA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "action": "scrape",
    "url": "https://example.com/products",
    "grab": [
      {
        "selector": ".product-title",
        "selectorType": "css",
        "at": "all",
        "take": "innerText",
        "label": "titles"
      },
      {
        "selector": ".product-price",
        "selectorType": "css",
        "at": "all",
        "take": "innerText",
        "label": "prices"
      }
    ],
    "timeout": 15000
  }'
```

**Grab 字段：**

| 字段 | 必需 | 默认值 | 取值 |
|-------|----------|---------|--------|
| selector | 是 | — | CSS (`.class`, `#id`)、XPath (`//h2`) 或文本内容 |
| selectorType | 否 | auto | `auto`, `css`, `xpath`, `text` |
| at | 否 | first | `all`, `first`, `last` 或一个数字 |
| take | 否 | innerText | `innerText`, `textContent`, `innerHTML`, `outerHTML`, `href`, `value`, `id`, `className`, `attributes`, `styles`, `[attrName]`, `(styleName)` |
| label | 否 | data | 提取数据的自定义标签 |

### 2. 搜索网络 (SERP)

执行网络搜索。支持 `site:`、`intitle:` 等操作符。

```bash
curl -s -X POST https://api.harpa.ai/api/v1/grid \
  -H "Authorization: Bearer $HARPA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "action": "serp",
    "query": "OpenClaw AI agent framework",
    "timeout": 15000
  }'
```

### 3. 运行 AI 命令

在目标页面上执行 100 多个内置 HARPA 命令之一或自定义自动化。

```bash
curl -s -X POST https://api.harpa.ai/api/v1/grid \
  -H "Authorization: Bearer $HARPA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "action": "command",
    "url": "https://example.com/article",
    "name": "Extract data",
    "inputs": "List all headings with their word counts",
    "connection": "HARPA AI",
    "resultParam": "message",
    "timeout": 30000
  }'
```

- `name` — 命令名称（例如 `"Summary"`、`"Extract data"` 或任何自定义命令）
- `inputs` — 多步骤命令的预填充用户输入
- `resultParam` — 作为结果返回的 HARPA 参数（默认：`"message"`）
- `connection` — 要使用的 AI 模型（例如 `"HARPA AI"`、`"gpt-4o"`、`"claude-3.5-sonnet"`）

### 4. 运行 AI 提示

发送带有页面上下文的自定义 AI 提示。使用 `{{page}}` 注入页面内容。

```bash
curl -s -X POST https://api.harpa.ai/api/v1/grid \
  -H "Authorization: Bearer $HARPA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "action": "prompt",
    "url": "https://example.com",
    "prompt": "Analyze the current page and extract all contact information. Webpage: {{page}}",
    "connection": "CHAT AUTO",
    "timeout": 30000
  }'
```

---

## 通用参数

| 参数 | 必需 | 默认值 | 说明 |
|-----------|----------|---------|-------------|
| action | 是 | — | `scrape`、`serp`、`command` 或 `prompt` |
| url | 否 | — | 目标页面 URL（`serp` 会忽略） |
| node | 否 | — | 节点 ID (`"r2d2"`)、多个 (`"r2d2 c3po"`)、前 N 个 (`"5"`) 或全部 (`"*"`) |
| timeout | 否 | 300000 | 最大等待时间（毫秒，最长 5 分钟） |
| resultsWebhook | 否 | — | 异步 POST 结果的 URL（保留 30 天） |
| connection | 否 | — | 用于 `command`/`prompt` 操作的 AI 模型 |

## 节点定位

- 省略 `node` 以使用默认节点
- `"node": "mynode"` — 按 ID 定位特定节点
- `"node": "node1 node2"` — 定位多个节点
- `"node": "3"` — 使用前 3 个可用节点
- `"node": "*"` — 广播到所有节点

## 通过 Webhook 获取异步结果

设置 `resultsWebhook` 以异步接收结果。该操作最长可保持 30 天活动状态，在目标节点临时离线时很有用。

```json
{
  "action": "scrape",
  "url": "https://example.com",
  "resultsWebhook": "https://your-server.com/webhook",
  "timeout": 15000
}
```

## 提示

- 抓取登录后页面是可行的，因为 HARPA 在真实的浏览器会话中运行，带有用户的 cookie 和认证状态。
- 使用带有多个选择器的 `grab` 数组，可在单个请求中提取结构化数据。
- 对于长时间运行的 AI 命令，增加 `timeout`（最大 300000ms / 5 分钟）或使用 `resultsWebhook`。
- 提示中的 `{{page}}` 变量会注入完整的页面内容——用它为 AI 提供当前页面的上下文。
