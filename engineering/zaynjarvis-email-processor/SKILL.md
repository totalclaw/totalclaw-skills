---
name: email-processor
description: |
  自动处理 Gmail 收件箱 - 对未读电子邮件进行分类，将营销/新闻通讯/促销标记为已读，并显示需要关注的重要电子邮件。
  使用时间：用户要求“检查我的电子邮件”、“处理未读电子邮件”、“清理我的收件箱”、“将新闻通讯标记为已读”或任何 Gmail 自动化任务。
  需要：gog CLI (brew install steipete/tap/gogcli) + Google Cloud OAuth 凭据
description_en: >-
  Automatically process your Gmail inbox - triage unread emails, mark marketing/newsletters/promotions as read, and surface important emails that need attention. Use when: the user asks to "check my email", "process unread emails", "clean up my inbox", "mark newsletters as read", or any Gmail automation task. Requires: gog CLI (brew install steipete/tap/gogcli) + Google Cloud OAuth credentials
description_ar: >-
  معالجة صندوق وارد Gmail تلقائيًا - تصنيف الرسائل غير المقروءة، ووضع علامة مقروء على التسويق/النشرات الإخبارية/العروض الترويجية، وإظهار الرسائل المهمة التي تحتاج إلى انتباه. الاستخدام: عندما يطلب المستخدم "تحقق من بريدي" أو "عالج الرسائل غير المقروءة" أو "نظف صندوق الوارد" أو "ضع علامة مقروء على النشرات الإخبارية" أو أي مهمة أتمتة لـ Gmail. يتطلب: gog CLI (brew install steipete/tap/gogcli) + بيانات اعتماد Google Cloud OAuth
description_ms: >-
  Pemprosesan automatik peti masuk Gmail - mengelaskan e-mel belum dibaca, menandakan pemasaran/buletin/promosi sebagai dibaca, dan memaparkan e-mel penting yang memerlukan perhatian. Masa penggunaan: pengguna meminta "semak e-mel saya", "proses e-mel belum dibaca", "bersihkan peti masuk saya", "tandakan buletin sebagai dibaca" atau sebarang tugas automasi Gmail. Perlu: gog CLI (brew install steipete/tap/gogcli) + kelayakan Google Cloud OAuth
description_vi: >-
  Tự động xử lý hộp thư đến Gmail - phân loại email chưa đọc, đánh dấu đã đọc cho tiếp thị/bản tin/quảng cáo và hiển thị các email quan trọng cần chú ý. Thời điểm sử dụng: khi người dùng yêu cầu "kiểm tra email của tôi", "xử lý email chưa đọc", "dọn dẹp hộp thư đến", "đánh dấu bản tin là đã đọc" hoặc bất kỳ tác vụ tự động hóa Gmail nào. Cần: gog CLI (brew install steipete/tap/gogcli) + thông tin xác thực Google Cloud OAuth

---

# Email Processor

Automates Gmail inbox triage by categorizing unread emails and marking low-priority items as read.

## What It Does

1. Fetches all unread emails
2. Identifies marketing, newsletters, promotions, and news
3. Marks low-priority emails as read
4. Surfaces important emails (GitHub, security alerts, direct communications)
5. Generates a summary report

## Prerequisites

### 1. Install gog CLI

```bash
brew install steipete/tap/gogcli
```

Verify installation:
```bash
gog --version
```

### 2. Google Cloud OAuth Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project (or use existing)
3. Enable the Gmail API:
   - Navigate to "APIs & Services" > "Library"
   - Search for "Gmail API" and enable it
4. Create OAuth credentials:
   - Go to "APIs & Services" > "Credentials"
   - Click "Create Credentials" > "OAuth client ID"
   - Select "Desktop app" as application type
   - Download the JSON file

### 3. Authenticate gog

```bash
# Set credentials
gog auth credentials /path/to/client_secret.json

# Add your Gmail account
gog auth add your@gmail.com --services gmail

# Verify
gog auth list
```

## Usage

### Quick Process

```bash
bash ~/.openclaw/workspace/skills/email-processor/scripts/process-emails.sh
```

### Manual Processing (via Codex)

1. **Fetch unread emails:**
   ```bash
   gog gmail search 'is:unread' --json --max 100
   ```

2. **Mark specific thread as read:**
   ```bash
   gog gmail thread modify <thread-id> --remove UNREAD --force
   ```

3. **Mark marketing emails (batch):**
   ```bash
   gog gmail search 'is:unread' --json --max 100 | \
     jq -r '.threads[] | select(.labels | contains(["CATEGORY_PROMOTIONS"])) | .id' | \
     while read id; do gog gmail thread modify "$id" --remove UNREAD --force; done
   ```

## Email Categories

### Auto-Marked as Read

- `CATEGORY_PROMOTIONS` - Promotional emails
- `[Superhuman]/AI/News` - Newsletters
- `[Superhuman]/AI/Marketing` - Marketing emails
- `[Superhuman]/AI/Pitch` - Cold outreach/pitches
- `[Superhuman]/AI/AutoArchived` - Auto-categorized low priority

### Preserved (Important)

- GitHub notifications (PRs, issues, security alerts)
- Direct personal communications
- Financial/transaction emails
- Security alerts
- Calendar invites

## Verification

Check setup is working:

```bash
# Test gog connectivity
gog gmail search 'is:unread' --max 5

# Check account
gog auth list

# Test modify (dry run - just list what would be marked)
gog gmail search 'is:unread' --json --max 10 | \
  jq -r '.threads[] | select(.labels | contains(["CATEGORY_PROMOTIONS"])) | {id: .id, subject: .subject}'
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `gog: command not found` | Run `brew install steipete/tap/gogcli` |
| `authentication required` | Run `gog auth credentials` and `gog auth add` |
| `token expired` | Run `gog auth refresh your@gmail.com` |
| `Gmail API not enabled` | Enable at https://console.cloud.google.com/apis/library/gmail.googleapis.com |
| Rate limit errors | Add delays between requests or reduce batch size |

## Labels Reference

Gmail automatically applies these labels:
- `CATEGORY_PERSONAL` - Personal emails
- `CATEGORY_SOCIAL` - Social notifications
- `CATEGORY_PROMOTIONS` - Promotions
- `CATEGORY_UPDATES` - Updates/notifications
- `CATEGORY_FORUMS` - Forum messages
- `IMPORTANT` - Marked important
- `UNREAD` - Unread status

Superhuman AI labels (if using Superhuman):
- `[Superhuman]/AI/News` - Newsletters
- `[Superhuman]/AI/Marketing` - Marketing
- `[Superhuman]/AI/Pitch` - Pitches
- `[Superhuman]/AI/AutoArchived` - Auto-archived
