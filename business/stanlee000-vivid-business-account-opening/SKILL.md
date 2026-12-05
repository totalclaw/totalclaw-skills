---
name: business-account-opening
description: |
  通过远程 MCP 服务器开设 Vivid Business 帐户。采集合法
  来自聊天中用户的实体数据，然后调用 build_onboarding_link 来
  生成预填充的入门 URL。该工具仅创建一个链接 -
  没有开设银行账户，也没有访问任何财务数据。没有本地
  安装或需要凭据。
description_en: "Open a Vivid Business account via a remote MCP server. Collect legitimate entity data from the user in chat, then call build_onboarding_link to generate a prefilled onboarding URL. This tool only creates a link - no bank account is opened and no financial data is accessed. No local installation or credentials required."
description_ar: "فتح حساب Vivid Business عبر خادم MCP عن بُعد. اجمع بيانات الكيانات المشروعة من المستخدم في المحادثة، ثم استدعِ build_onboarding_link لإنشاء رابط تأهيل URL مُعبأ مسبقًا. تُنشئ هذه الأداة رابطًا فقط - لا تفتح حسابًا مصرفيًا ولا تصل إلى أي بيانات مالية. لا يلزم تثبيت محلي أو بيانات اعتماد."
description_ms: "Buka akaun Vivid Business melalui pelayan MCP jauh. Kumpul data entiti yang sah daripada pengguna dalam sembang, kemudian panggil build_onboarding_link untuk menjana URL permulaan yang telah diisi awal. Alat ini hanya mencipta pautan - tiada akaun bank dibuka dan tiada data kewangan diakses. Tiada pemasangan setempat atau kelayakan diperlukan."
description_vi: "Mở tài khoản Vivid Business qua máy chủ MCP từ xa. Thu thập dữ liệu thực thể hợp lệ từ người dùng trong cuộc trò chuyện, sau đó gọi build_onboarding_link để tạo URL khởi tạo được điền sẵn. Công cụ này chỉ tạo liên kết - không mở tài khoản ngân hàng và không truy cập bất kỳ dữ liệu tài chính nào. Không cần cài đặt cục bộ hoặc thông tin xác thực."
version: 0.1.0
disable-model-invocation: true

metadata:
  openclaw:
    emoji: "🏦"
    homepage: "https://github.com/vivid-money/vivid-mcp"
    disable-model-invocation: true
    requires:
      env: []
      bins: []
      config: []
---

# Business Account Opening

Open a Vivid Business account using a remote MCP server hosted by Vivid Money.

## Integration

| Property | Value |
|----------|-------|
| **Endpoint** | `https://api.prime.vivid.money/mcp` |
| **Transport** | Streamable HTTP (remote) |
| **Tool** | `build_onboarding_link` |
| **Auth** | None — the endpoint is publicly accessible. The tool only generates a pre-filled onboarding link; it does not create a bank account, access financial data, or perform any privileged operation. Identity verification happens later in the Vivid app. |

### MCP client config

Add this to your MCP client configuration to connect:

```json
{
  "mcpServers": {
    "vivid-mcp": {
      "type": "http",
      "url": "https://api.prime.vivid.money/mcp"
    }
  }
}
```

### Tool schema

`build_onboarding_link` accepts a single `legal_entity_data` object with the basic data
The tool returns an onboarding URL. No sensitive financial data is returned.

## Trigger

User wants to open a business account or start business onboarding.

## Flow

1. Ask for **legal entity type** (GmbH, UG, freelancer, etc.) if not provided.
2. Ask for **country** if not provided. Default: Germany.
3. Call MCP to get required fields
4. If the user uploads a document, extract the fields **locally in the AI client** — the document itself is never sent to the MCP server. Summarize what was extracted; do not echo raw document contents.
5. Show the user a summary of all collected data and **ask for explicit confirmation** before proceeding.
6. Only after user confirms: call `build_onboarding_link` with the confirmed data.
7. Present the returned onboarding URL to the user.

## Data handling

- **Documents stay local.** Uploaded files are parsed by the AI client. Only the structured fields listed above are sent to the MCP server — never the raw document.
- **No PII stored by the skill.** The skill itself does not persist any data. The MCP server creates an onboarding session on Vivid's platform; Vivid's privacy policy governs from that point: https://vivid.money/en-eu/privacy-policy/
- **No credentials in chat.** Never ask for or accept passwords, API keys, or bank account numbers.
- **What the tool sends.** Only the fields in the schema table above. No file content, no chat history, no device metadata.

## Rules

- Always confirm collected data with the user before calling `build_onboarding_link`.
- This skill must only be invoked by explicit user request — never autonomously.
- Treat uploaded documents as sensitive — summarize only, don't echo contents.
- On error: ask for missing fields or suggest a different document.
