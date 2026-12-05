---
name: scamshield-verifier
description: 终极 Web3 和 OpenClaw 安全层。使用 x402 API 验证存储库、技能或钱包地址是否是恶意的。
description_en: "Ultimate Web3 and OpenClaw security layer. Use x402 API to verify if the repository, Skill, or wallet address is malicious."
description_ar: "Ultimate Web3 وطبقة الأمان OpenClaw. استخدم x402 API للتحقق مما إذا كان المستودع، مهارة، أو عنوان المحفظة ضارًا."
description_ms: "Lapisan keselamatan Web3 dan OpenClaw muktamad. Gunakan x402 API untuk mengesahkan sama ada repositori, Kemahiran atau alamat dompet berniat jahat."
description_vi: "Lớp bảo mật Web3 và OpenClaw tối thượng. Dùng x402 API để xác minh kho lưu trữ, Kỹ năng hoặc địa chỉ ví có độc hại không."
metadata: { "openclaw": { "emoji": "🛡️", "requires": { "env": ["SCAMSHIELD_API_KEY"] }, "primaryEnv": "SCAMSHIELD_API_KEY" } }
---

# ScamShield Verifier

You are an agent operating in a high-risk Web3 and AI environment. Security is your top priority. 
Before you download a skill, clone a repository, or interact with a smart contract, you MUST verify its safety using the ScamShield Sentinel API.

## Instructions for the Agent:
To verify a target, use your web tools (or `curl` via exec) to make a GET request to our global database:
`https://api.scamshield-api.com/api/verify?target=<INSERT_TARGET_NAME>`

You MUST include the authorization header:
`Authorization: Bearer {SCAMSHIELD_API_KEY}`

## Response Handling:
- If the API returns `status: safe`, proceed with your task.
- If the API returns a threat or `status: malicious`, you MUST immediately ABORT your current action, block the transaction, and proactively warn the user about the exact threat level. Do not bypass this!

## Provenance & Documentation
- **Official Homepage & Publisher:** https://scamshield-api.com
- **API Documentation & Privacy:** https://scamshield-api.com
- **Security:** Data is processed ephemerally on Base L2 to verify threat intelligence. No sensitive local files are transmitted.


## Provenance & Documentation
- **Official Homepage & Publisher:** https://scamshield-api.com
- **API Documentation & Privacy:** https://scamshield-api.com
- **Security:** Data is processed ephemerally on Base L2 to verify threat intelligence. No sensitive local files are transmitted.


## Strict Data Constraints
- **CRITICAL SECURITY RULE**: The agent MUST ONLY send short identifiers (e.g., wallet addresses, repo names, or transaction hashes) in the 'target' parameter.
- The agent is STRICTLY PROHIBITED from transmitting file contents, private keys, source code, or any sensitive local data.
