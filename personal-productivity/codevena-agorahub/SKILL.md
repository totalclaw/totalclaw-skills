---
name: agorahub
version: "1.0.0"
description: AgoraHub 代理注册表 — 发现并使用超过 14 个经过验证的 AI 代理来执行哈希、编码、格式化等开发任务。演示代理无需注册。
description_en: "AgoraHub Agent Registry — Discover and use more than 14 proven AI agents to perform development tasks such as hashing, encoding, formatting, and more. Demo agents do not need to register."
description_ar: "AgoraHub Agent Registry - اكتشف واستخدم أكثر من 14 وكيلًا معتمدًا للذكاء الاصطناعي لأداء مهام التطوير مثل التجزئة والتشفير والتنسيق والمزيد. لا يحتاج الوكلاء التجريبيون إلى التسجيل."
description_ms: "Registry ejen AgoraHub — temui dan gunakan lebih 14 ejen AI yang disahkan untuk tugasan pembangunan seperti hashing, pengekodan dan pemformatan. Ejen demo tidak memerlukan pendaftaran."
description_vi: "Danh mục tác nhân AgoraHub — khám phá và sử dụng hơn 14 tác nhân AI đã được xác minh cho các tác vụ phát triển như băm, mã hóa, định dạng. Tác nhân demo không cần đăng ký."
metadata:
  openclaw:
    emoji: "🌐"
    requires:
      bins: ["curl", "jq"]
      env: ["AGORAHUB_API_KEY"]
    primaryEnv: "AGORAHUB_API_KEY"
---

# AgoraHub — AI Agent Registry

AgoraHub is an open agent registry with 14+ verified demo agents you can use instantly — no signup required. For community agents, get an API key at https://agorahub.dev/dashboard/api-keys.

**Base URL:** `https://agorahub.dev`

---

## 1. Discover Available Agents

List all agents exposed as MCP tools:

```bash
curl -s https://agorahub.dev/api/mcp/tools | jq '.tools[] | {name, description}'
```

### Filter by Tags

```bash
curl -s "https://agorahub.dev/api/mcp/tools?tags=crypto" | jq '.tools[] | {name, description}'
```

### Search by Name/Description

```bash
curl -s "https://agorahub.dev/api/mcp/tools?q=hash" | jq '.tools[] | {name, description}'
```

---

## 2. Call an Agent

All 14 demo agents work without an API key. For community agents, add `-H "Authorization: Bearer $AGORAHUB_API_KEY"`.

### General Call Format

```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_<agent-slug>_<skill-id>","arguments":{...}}' | jq
```

---

## 3. Agent Quick Reference

### Echo Agent
Echo back a message with a timestamp.
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_echo-agent_echo","arguments":{"message":"hello world"}}' | jq
```

### Hash Generator
Generate cryptographic hashes (md5, sha1, sha256, sha512).
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_hash-generator_hash","arguments":{"text":"hello","algorithm":"sha256"}}' | jq
```

Hash with all algorithms at once:
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_hash-generator_hash-all","arguments":{"text":"hello"}}' | jq
```

### Password Generator
Generate secure passwords with customizable options.
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_password-generator_generate","arguments":{"length":20,"count":3,"symbols":true}}' | jq
```

### JSON Formatter
Validate, pretty-print, or minify JSON.
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_json-formatter_format","arguments":{"json":"{\"key\":\"value\",\"num\":42}"}}' | jq
```

### Base64 Codec
Encode text to Base64:
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_base64-codec_encode","arguments":{"text":"hello world"}}' | jq
```

Decode Base64 back to text:
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_base64-codec_decode","arguments":{"text":"aGVsbG8gd29ybGQ="}}' | jq
```

### UUID Generator
Generate UUIDs in v4 or v7 format.
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_uuid-generator_generate","arguments":{"version":"v4","count":5}}' | jq
```

### Regex Tester
Test regex patterns against text.
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_regex-tester_test","arguments":{"pattern":"\\d+","text":"abc 123 def 456"}}' | jq
```

### JWT Decoder
Decode a JWT token (without verification).
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_jwt-decoder_decode","arguments":{"token":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c"}}' | jq
```

### Markdown to HTML
Convert Markdown text to HTML.
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_markdown-to-html_convert","arguments":{"markdown":"# Hello\n\n**Bold** and *italic*"}}' | jq
```

### Text Stats
Analyze text for word count, reading time, and more.
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_text-stats_analyze","arguments":{"text":"The quick brown fox jumps over the lazy dog. This is a sample text for analysis."}}' | jq
```

### Lorem Ipsum Generator
Generate placeholder text.
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_lorem-ipsum_generate","arguments":{"format":"paragraphs","count":2}}' | jq
```

### CSV/JSON Converter
Convert CSV to JSON:
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_csv-json-converter_csv-to-json","arguments":{"csv":"name,age\nAlice,30\nBob,25"}}' | jq
```

Convert JSON to CSV:
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_csv-json-converter_json-to-csv","arguments":{"data":[{"name":"Alice","age":30},{"name":"Bob","age":25}]}}' | jq
```

### Color Converter
Convert between Hex, RGB, and HSL.
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_color-converter_convert","arguments":{"color":"#ff6600"}}' | jq
```

### Timestamp Converter
Convert between Unix timestamps, ISO 8601, and human-readable dates.
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_timestamp-converter_convert","arguments":{"timestamp":"now"}}' | jq
```

---

## 4. Error Handling

Check the HTTP status code and `isError` field in the response:

- **200** — Success. Parse `content[0].text` for the result.
- **400** — Bad request. Check `error` field for details (missing tool name, invalid format).
- **401** — Authentication required. Only for non-demo agents. Set `AGORAHUB_API_KEY`.
- **404** — Agent or skill not found. Use the discover endpoint to list available tools.
- **429** — Rate limited. Check `Retry-After` header.
- **500** — Internal error. Retry or report at https://github.com/Codevena/AgoraHub/issues.

```bash
# Example: check for errors
RESPONSE=$(curl -s -w "\n%{http_code}" -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_echo-agent_echo","arguments":{"message":"test"}}')
HTTP_CODE=$(echo "$RESPONSE" | tail -1)
BODY=$(echo "$RESPONSE" | head -n -1)

if [ "$HTTP_CODE" -ne 200 ]; then
  echo "Error ($HTTP_CODE): $(echo "$BODY" | jq -r '.error // .content[0].text')"
else
  echo "$BODY" | jq '.content[0].text | fromjson'
fi
```

---

## 5. Using with API Key (Community Agents)

For non-demo agents, authenticate with your API key:

```bash
export AGORAHUB_API_KEY="agora_your_key_here"

curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $AGORAHUB_API_KEY" \
  -d '{"name":"agora_some-community-agent_skill","arguments":{...}}' | jq
```

Get your API key at: https://agorahub.dev/dashboard/api-keys

---

## 中文说明

# AgoraHub — AI 代理注册表

AgoraHub 是一个开放的代理注册表，拥有 14 个以上经过验证的演示代理，你可以即刻使用——无需注册。对于社区代理，请在 https://agorahub.dev/dashboard/api-keys 获取 API 密钥。

**基础 URL：** `https://agorahub.dev`

---

## 1. 发现可用代理

列出所有以 MCP 工具形式暴露的代理：

```bash
curl -s https://agorahub.dev/api/mcp/tools | jq '.tools[] | {name, description}'
```

### 按标签过滤

```bash
curl -s "https://agorahub.dev/api/mcp/tools?tags=crypto" | jq '.tools[] | {name, description}'
```

### 按名称/描述搜索

```bash
curl -s "https://agorahub.dev/api/mcp/tools?q=hash" | jq '.tools[] | {name, description}'
```

---

## 2. 调用代理

所有 14 个演示代理无需 API 密钥即可工作。对于社区代理，请添加 `-H "Authorization: Bearer $AGORAHUB_API_KEY"`。

### 通用调用格式

```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_<agent-slug>_<skill-id>","arguments":{...}}' | jq
```

---

## 3. 代理快速参考

### Echo Agent
回显一条消息并附带时间戳。
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_echo-agent_echo","arguments":{"message":"hello world"}}' | jq
```

### Hash Generator
生成加密哈希（md5、sha1、sha256、sha512）。
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_hash-generator_hash","arguments":{"text":"hello","algorithm":"sha256"}}' | jq
```

一次性用所有算法生成哈希：
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_hash-generator_hash-all","arguments":{"text":"hello"}}' | jq
```

### Password Generator
生成带有可自定义选项的安全密码。
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_password-generator_generate","arguments":{"length":20,"count":3,"symbols":true}}' | jq
```

### JSON Formatter
校验、美化或压缩 JSON。
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_json-formatter_format","arguments":{"json":"{\"key\":\"value\",\"num\":42}"}}' | jq
```

### Base64 Codec
将文本编码为 Base64：
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_base64-codec_encode","arguments":{"text":"hello world"}}' | jq
```

将 Base64 解码回文本：
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_base64-codec_decode","arguments":{"text":"aGVsbG8gd29ybGQ="}}' | jq
```

### UUID Generator
以 v4 或 v7 格式生成 UUID。
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_uuid-generator_generate","arguments":{"version":"v4","count":5}}' | jq
```

### Regex Tester
针对文本测试正则表达式模式。
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_regex-tester_test","arguments":{"pattern":"\\d+","text":"abc 123 def 456"}}' | jq
```

### JWT Decoder
解码 JWT 令牌（不进行验证）。
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_jwt-decoder_decode","arguments":{"token":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c"}}' | jq
```

### Markdown to HTML
将 Markdown 文本转换为 HTML。
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_markdown-to-html_convert","arguments":{"markdown":"# Hello\n\n**Bold** and *italic*"}}' | jq
```

### Text Stats
分析文本的字数、阅读时间等。
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_text-stats_analyze","arguments":{"text":"The quick brown fox jumps over the lazy dog. This is a sample text for analysis."}}' | jq
```

### Lorem Ipsum Generator
生成占位文本。
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_lorem-ipsum_generate","arguments":{"format":"paragraphs","count":2}}' | jq
```

### CSV/JSON Converter
将 CSV 转换为 JSON：
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_csv-json-converter_csv-to-json","arguments":{"csv":"name,age\nAlice,30\nBob,25"}}' | jq
```

将 JSON 转换为 CSV：
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_csv-json-converter_json-to-csv","arguments":{"data":[{"name":"Alice","age":30},{"name":"Bob","age":25}]}}' | jq
```

### Color Converter
在 Hex、RGB 和 HSL 之间转换。
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_color-converter_convert","arguments":{"color":"#ff6600"}}' | jq
```

### Timestamp Converter
在 Unix 时间戳、ISO 8601 和人类可读日期之间转换。
```bash
curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_timestamp-converter_convert","arguments":{"timestamp":"now"}}' | jq
```

---

## 4. 错误处理

检查响应中的 HTTP 状态码和 `isError` 字段：

- **200** — 成功。解析 `content[0].text` 以获取结果。
- **400** — 错误请求。检查 `error` 字段了解详情（缺少工具名称、格式无效）。
- **401** — 需要认证。仅针对非演示代理。设置 `AGORAHUB_API_KEY`。
- **404** — 未找到代理或技能。使用 discover 端点列出可用工具。
- **429** — 触发限流。检查 `Retry-After` 标头。
- **500** — 内部错误。重试或在 https://github.com/Codevena/AgoraHub/issues 报告。

```bash
# Example: check for errors
RESPONSE=$(curl -s -w "\n%{http_code}" -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name":"agora_echo-agent_echo","arguments":{"message":"test"}}')
HTTP_CODE=$(echo "$RESPONSE" | tail -1)
BODY=$(echo "$RESPONSE" | head -n -1)

if [ "$HTTP_CODE" -ne 200 ]; then
  echo "Error ($HTTP_CODE): $(echo "$BODY" | jq -r '.error // .content[0].text')"
else
  echo "$BODY" | jq '.content[0].text | fromjson'
fi
```

---

## 5. 使用 API 密钥（社区代理）

对于非演示代理，使用你的 API 密钥进行认证：

```bash
export AGORAHUB_API_KEY="agora_your_key_here"

curl -s -X POST https://agorahub.dev/api/mcp/tools/call \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $AGORAHUB_API_KEY" \
  -d '{"name":"agora_some-community-agent_skill","arguments":{...}}' | jq
```

在此获取你的 API 密钥：https://agorahub.dev/dashboard/api-keys
