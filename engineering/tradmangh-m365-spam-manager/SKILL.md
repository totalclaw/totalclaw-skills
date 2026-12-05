---
name: m365-spam-manager
description: |
  适用于 Outlook/Exchange 邮箱的 Microsoft 365 垃圾邮件文件夹管理器。自动分析垃圾邮件，根据结构模式（缺少取消订阅链接、不良语言、可疑域、错误字符集等）计算可疑分数，并帮助清理垃圾文件夹。支持用户批准每个操作的审核模式（默认）以及批处理的自动模式。通过 --mailbox 标志使用共享邮箱。相关关键词：Outlook、Exchange Online、垃圾邮件过滤器、垃圾邮件、网络钓鱼、电子邮件安全。 **代币成本：** 每次使用约 500-1.5k 代币。
description_en: "Microsoft 365 junk folder manager for Outlook/Exchange mailboxes. Automatically analyzes junk mail, computes suspicion scores based on structural patterns (missing unsubscribe links, poor language, suspicious domains, wrong charsets, etc.), and helps clean up the junk folder. Supports a review mode (default) where the user approves each action, and an auto mode for batch processing. Use shared mailboxes via the --mailbox flag. Related keywords: Outlook, Exchange Online, junk filter, spam, phishing, email security. **Token cost:** ~500-1.5k tokens per use."
description_ar: "مدير مجلد البريد العشوائي في Microsoft 365 لصناديق بريد Outlook/Exchange. يحلل البريد العشوائي تلقائيًا، ويحسب درجة الريبة بناءً على أنماط بنيوية (غياب رابط إلغاء الاشتراك، لغة رديئة، نطاقات مشبوهة، مجموعات محارف خاطئة، إلخ)، ويساعد في تنظيف مجلد البريد العشوائي. يدعم وضع المراجعة بموافقة المستخدم على كل إجراء (افتراضي) ووضعًا تلقائيًا للمعالجة المجمعة. استخدم صندوق بريد مشترك عبر علم --mailbox. كلمات مفتاحية ذات صلة: Outlook، Exchange Online، مرشح البريد العشوائي، البريد العشوائي، التصيد، أمان البريد الإلكتروني. **تكلفة الرموز:** حوالي 500-1.5k رمز لكل استخدام."
description_ms: "Pengurus folder spam Microsoft 365 untuk peti mel Outlook/Exchange. Menganalisis spam secara automatik, mengira skor kesangsian berdasarkan corak struktur (tiada pautan nyahlanggan, bahasa tidak baik, domain mencurigakan, set aksara salah, dsb.) dan membantu membersihkan folder spam. Menyokong mod semakan kelulusan pengguna untuk setiap tindakan (lalai) serta mod automatik untuk pemprosesan kelompok. Gunakan peti mel kongsi melalui bendera --mailbox. Kata kunci berkaitan: Outlook, Exchange Online, penapis spam, spam, pancingan data, keselamatan e-mel. **Kos token:** kira-kira 500-1.5k token setiap penggunaan."
description_vi: "Trình quản lý thư mục thư rác Microsoft 365 cho hộp thư Outlook/Exchange. Tự động phân tích thư rác, tính điểm đáng ngờ dựa trên mẫu cấu trúc (thiếu liên kết hủy đăng ký, ngôn ngữ kém, miền đáng ngờ, bộ ký tự sai, v.v.) và giúp dọn dẹp thư mục rác. Hỗ trợ chế độ xem xét với phê duyệt của người dùng cho mỗi thao tác (mặc định) và chế độ tự động xử lý hàng loạt. Sử dụng hộp thư dùng chung qua cờ --mailbox. Từ khóa liên quan: Outlook, Exchange Online, bộ lọc thư rác, thư rác, lừa đảo, bảo mật email. **Chi phí token:** khoảng 500-1.5k token mỗi lần sử dụng."

---

# M365 Spam Manager (Microsoft Graph)

## Installation

Requires Node.js + npm install in the skill folder:
```bash
cd skills/m365-spam-manager
npm install
```

## Setup

Uses the same profile/credentials as `m365-mailbox`. Ensure you have a profile configured:
```bash
node skills/m365-mailbox/scripts/setup.mjs --profile tom-business ...
```

## Usage

### Review mode (default) — user must approve each action

```bash
# Analyze junk folder and show suspicious scores (review mode - default)
node skills/m365-spam-manager/scripts/analyze.mjs --profile tom-business-mail --mailbox radman@e-ola.com

# Move a false positive to inbox (requires confirmation)
node skills/m365-spam-manager/scripts/move-to-inbox.mjs --profile tom-business-mail --mailbox radman@e-ola.com --id <MSG_ID>

# Move confirmed spam to learning folder
node skills/m365-spam-manager/scripts/move-to-learning.mjs --profile tom-business-mail --mailbox radman@e-ola.com --id <MSG_ID>
```

### Automatic mode (no confirmation)

```bash
# Auto-clean: move high-confidence spam to learning, medium to review
node skills/m365-spam-manager/scripts/auto-clean.mjs --profile tom-business-mail --mailbox radman@e-ola.com --threshold 80
```

## Suspicious Score Calculation

The analyzer calculates a score (0-100) based on:

| Pattern | Points | Description |
|---------|--------|-------------|
| No unsubscribe link | +20 | Legitimate marketing must have one |
| Suspicious sender domain | +15 | Free email, misspellings, random strings |
| All caps subject | +10 | Spam often shouts |
| Excessive punctuation | +10 | !!!, ???, $$$ |
| Suspicious keywords | +15 | crypto, win, free, urgent, verify, bank, password, ... |
| Mismatched language | +10 | Subject in DE, body EN or vice versa |
| Known scam patterns | +25 | "Attention - suspected SPAM", fake invoices |
| Free email provider | +10 | gmail, yahoo, hotmail in From (not Reply-To) |
| No DKIM/SPF indication | +5 | Graph doesn't show auth results |

### Score thresholds

- **0-30**: Low suspicion — likely legitimate
- **31-70**: Medium — review recommended
- **71-100**: High — almost certainly spam

## Policy

This skill respects the same policy as `m365-mailbox`:
- `read`: autonomous (analyze, list)
- `move`: controlled (move to inbox/learning folder)

In review mode, the script always prompts for confirmation before moving emails.
