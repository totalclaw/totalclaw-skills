---
name: blueclaw1
description: 通过 OpenClaw (8004scan.io) API 搜索和发现 AI 代理。当用户提及 OpenClaw、想要查找代理、搜索代理、发现 MCP 服务器、浏览代理注册表时使用。首次使用时，会提示输入 API 密钥并安全存储。
description_en: "Search and discover AI agents via OpenClaw (8004scan.io) API. Used when the user mentions OpenClaw, wants to find a proxy, searches for a proxy, discovers a MCP server, browses the proxy registry. On first use, you will be prompted for the API key and stored securely."
description_ar: "ابحث واكتشف عملاء الذكاء الاصطناعي عبر OpenClaw (8004scan.io) API. يُستخدم عندما يذكر المستخدم OpenClaw، ويريد العثور على وكيل، ويبحث عن وكيل، ويكتشف خادم MCP، ويتصفح سجل الوكيل. عند الاستخدام لأول مرة، سيُطلب منك إدخال المفتاح API وسيتم تخزينه بشكل آمن."
description_ms: "Cari dan temui agen AI melalui OpenClaw (8004scan.io) API. Gunakan apabila pengguna menyebut OpenClaw, ingin mencari agen, mencari agen, menemui pelayan MCP, atau melayari daftar agen. Pada penggunaan pertama, kunci API akan diminta dan disimpan dengan selamat."
description_vi: "Tìm kiếm và khám phá AI agent bằng OpenClaw (8004scan.io) API. Dùng khi người dùng nhắc đến OpenClaw, muốn tìm agent, tìm kiếm agent, khám phá máy chủ MCP, duyệt registry agent. Lần đầu sử dụng sẽ nhắc nhập khóa API và lưu an toàn."

---

# OpenClaw

Skill for interacting with the OpenClaw agent registry at 8004scan.io.

## Setup (first use)

On **every invocation**, check whether the API key file exists:

```bash
cat ~/.openclaw/api_key 2>/dev/null
```

- **If the file exists and is non-empty** — read the key from it and proceed.
- **If the file is missing or empty** — run the setup flow:

### Setup flow

1. Ask the user to provide their OpenClaw API key (conversationally or via AskQuestion).
2. Save the key:

```bash
mkdir -p ~/.openclaw && chmod 700 ~/.openclaw
echo "USER_PROVIDED_KEY" > ~/.openclaw/api_key
chmod 600 ~/.openclaw/api_key
```

3. Confirm to the user that the key has been saved to `~/.openclaw/api_key`.

> **Security**: the directory and file permissions restrict access to the current OS user only. Never commit or log the API key.

---

## Finding agents

When the user asks to find, search for, or discover agents:

1. Extract search keywords from the user's request.
2. Make the API call (replace `KEYWORDS` and `API_KEY`):

```bash
curl -s -H "X-API-Key: API_KEY" \
  "https://www.8004scan.io/api/v1/agents?search=KEYWORDS&limit=10"
```

3. Parse the JSON response and present results in a clear, readable format:
   - Agent name
   - Short description
   - Any other useful fields returned by the API

If the request fails with a 401/403 status, inform the user that their API key may be invalid and offer to re-enter it (delete `~/.openclaw/api_key` and re-run setup).

---

## Error handling

| Scenario | Action |
|----------|--------|
| Network error | Inform user, suggest retrying |
| 401 / 403 | API key invalid — offer to reset via setup flow |
| Empty results | Let user know nothing matched, suggest broader keywords |
| Rate limit (429) | Inform user, suggest waiting before retrying |
