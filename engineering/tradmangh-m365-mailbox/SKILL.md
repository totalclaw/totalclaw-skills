---
name: m365-mailbox
description: |
  通过 Microsoft Graph 实现 MS365 / Microsoft365 邮箱自动化，适用于 Microsoft 365 (M365) 商业版（工作/学校、Exchange Online）和 M365 家庭/消费者（hotmail.com、outlook.com、live.com）。在列出未读电子邮件、搜索邮件、阅读消息、创建草稿、编辑草稿、发送电子邮件、回复、转发以及对邮箱访问的 Graph/MSAL 设备代码身份验证进行故障排除时使用。相关关键字：Outlook、Exchange Online、IMAP 替代方案、OneDrive、SharePoint、Teams（通过 Microsoft Graph）、邮件、收件箱。隐私说明：无需第三方 API 密钥；身份验证使用您自己的 Microsoft 登录名（设备代码），并且令牌根据配置文件存储在本地。 **令牌成本：** 每次使用约 800-2k 令牌（技能主体约 3-4k 令牌，图形调用 + 解析）。
description_en: "MS365 / Microsoft365 mailbox automation via Microsoft Graph, for Microsoft 365 (M365) Business (work/school, Exchange Online) and M365 Family/Consumer (hotmail.com, outlook.com, live.com). Use when listing unread emails, searching mail, reading messages, creating drafts, editing drafts, sending emails, replying, forwarding, and troubleshooting Graph/MSAL device code authentication for mailbox access. Related keywords: Outlook, Exchange Online, IMAP alternative, OneDrive, SharePoint, Teams (via Microsoft Graph), mail, inbox. Privacy note: no third-party API key required; authentication uses your own Microsoft login (device code), and tokens are stored locally per profile. **Token cost:** ~800-2k tokens per use (skill body ~3-4k tokens, Graph calls + parsing)."
description_ar: "أتمتة صندوق بريد MS365 / Microsoft365 عبر Microsoft Graph، لإصدار Microsoft 365 (M365) للأعمال (عمل/مدرسة، Exchange Online) وM365 للمنزل/المستهلك (hotmail.com، outlook.com، live.com). يُستخدم عند سرد رسائل البريد غير المقروءة، أو البحث في البريد، أو قراءة الرسائل، أو إنشاء مسودات، أو تحرير المسودات، أو إرسال البريد، أو الرد، أو إعادة التوجيه، أو استكشاف أخطاء مصادقة رمز الجهاز Graph/MSAL للوصول إلى صندوق البريد. كلمات مفتاحية ذات صلة: Outlook، Exchange Online، بديل IMAP، OneDrive، SharePoint، Teams (عبر Microsoft Graph)، البريد، صندوق الوارد. ملاحظة الخصوصية: لا حاجة لمفتاح API لطرف ثالث؛ تستخدم المصادقة تسجيل دخول Microsoft الخاص بك (رمز الجهاز)، وتُخزَّن الرموز محليًا حسب ملف التعريف. **تكلفة الرموز:** حوالي 800-2k رمز لكل استخدام (نص المهارة حوالي 3-4k رمز، استدعاءات Graph + تحليل)."
description_ms: "Automasi peti mel MS365 / Microsoft365 melalui Microsoft Graph, untuk Microsoft 365 (M365) Business (kerja/sekolah, Exchange Online) dan M365 Home/Consumer (hotmail.com, outlook.com, live.com). Gunakan semasa menyenaraikan e-mel belum dibaca, mencari mel, membaca mesej, mencipta draf, mengedit draf, menghantar e-mel, membalas, memajukan dan menyelesaikan masalah pengesahan kod peranti Graph/MSAL untuk akses peti mel. Kata kunci berkaitan: Outlook, Exchange Online, alternatif IMAP Penyelesaian, OneDrive, SharePoint, Teams (melalui Microsoft Graph), mel, peti masuk. Nota privasi: tiada kunci API pihak ketiga diperlukan; pengesahan menggunakan log masuk Microsoft anda sendiri (kod peranti), dan token disimpan secara setempat mengikut profil. **Kos token:** kira-kira 800-2k token setiap penggunaan (badan Kemahiran kira-kira 3-4k token, panggilan Graph + penghuraian)."
description_vi: "Tự động hóa hộp thư MS365 / Microsoft365 qua Microsoft Graph, dành cho Microsoft 365 (M365) doanh nghiệp (công việc/trường học, Exchange Online) và M365 gia đình/cá nhân (hotmail.com, outlook.com, live.com). Sử dụng khi liệt kê email chưa đọc, tìm kiếm thư, đọc tin nhắn, tạo bản nháp, chỉnh sửa bản nháp, gửi email, trả lời, chuyển tiếp và khắc phục sự cố xác thực mã thiết bị Graph/MSAL cho truy cập hộp thư. Từ khóa liên quan: Outlook, Exchange Online, IMAP thay thế Giải pháp, OneDrive, SharePoint, Teams (qua Microsoft Graph), thư, hộp thư đến. Lưu ý quyền riêng tư: không cần khóa API bên thứ ba; xác thực dùng đăng nhập Microsoft của riêng bạn (mã thiết bị) và token được lưu cục bộ theo hồ sơ. **Chi phí token:** khoảng 800-2k token mỗi lần dùng (Kỹ năng chính khoảng 3-4k token, gọi Graph + phân tích)."

---

# M365 Mailbox (Microsoft Graph)

## Installation / runtime requirements

- Requires **Node.js** (scripts are Node ESM).
- This skill declares its npm dependency in `package.json`.
- After installing/updating the skill, install deps:

```bash
cd skills/m365-mailbox
npm install
```

## Security / boundaries

- Never commit or share token caches.
- Default secret location (per machine): `~/.openclaw/secrets/m365-mailbox/`

## Setup philosophy (permission-aware)

During setup, the user chooses:

1) **What Graph permissions to request** (minimal vs broad)
2) **What OpenClaw is allowed to do autonomously** vs what must ask for confirmation

Two modes:

- **Minimal-consent mode (more secure):** request only the scopes required for the chosen feature set.
- **Broad-consent mode (more flexible):** request a superset of scopes, but enforce an **autonomy policy** locally.

## Quick start

### 0) First question: connect **M365 Business** or **M365 Home/Consumer**?

- **Home/Consumer** = `hotmail.com`, `outlook.com`, `live.com`
- **Business** = Work/School account (Exchange Online)

### 1) Privacy / keys
- **No third-party API key required.**
- Auth is done via **your own Microsoft login** (device code flow).
- Tokens are stored **locally per profile** on the OpenClaw machine.

### 2) One-command setup (interactive)

```bash
node skills/m365-mailbox/scripts/setup.mjs --profile home --tenant consumers --email you@outlook.com --clientId <YOUR_APP_CLIENT_ID> --tz Europe/Vienna
node skills/m365-mailbox/scripts/setup.mjs --profile business --tenant organizations --email you@company.com --clientId <IT_PROVIDED_CLIENT_ID> --tz Europe/Vienna
```

### 3) Use (examples)

```bash
node skills/m365-mailbox/scripts/list-unread.mjs --profile home --top 20
node skills/m365-mailbox/scripts/search.mjs --profile home --query "invoice" --top 20
node skills/m365-mailbox/scripts/get-message.mjs --profile home --id <MSG_ID>
node skills/m365-mailbox/scripts/create-draft.mjs --profile home --to you@example.com --subject "Hi" --body "..."
node skills/m365-mailbox/scripts/send-draft.mjs --profile home --id <DRAFT_ID>
```

## Business note (users without IT admin rights)

Many tenants block:
- creating app registrations as a normal user
- user consent to new apps
- `Mail.Send` or `Mail.ReadWrite` without admin consent

In that case this skill can still work for Business accounts, but only if your **IT/SysAdmin** provides a `clientId` for an app registration configured with:
- Delegated Microsoft Graph permissions (depending on your chosen feature set): `Mail.Read`, `Mail.ReadWrite`, `Mail.Send`, (optional) `offline_access`
- **Public client flows enabled** (Device Code)
- (Often required) **Admin consent granted**

If you don’t get such a `clientId`/consent from IT, you can still use the skill with a **Consumer** account.
