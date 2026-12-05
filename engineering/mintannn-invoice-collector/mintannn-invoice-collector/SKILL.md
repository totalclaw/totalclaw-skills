---
name: invoice-collector
version: 1.2.0
description: 从 Gmail 收集发票/收据，并发送一封带附件的汇总邮件。自动下载 PDF 附件，或对没有 PDF 的邮件进行截图。当用户想要收集发票、收据或账单邮件并转发到另一个地址时使用。需要配置好具有 Gmail 访问权限的 gogcli (gog)。
description_en: "Collect invoices/receipts from Gmail and send a summary email with attachments. Automatically download PDF attachments, or take screenshots of emails that have no PDF. Use when the user wants to collect invoice, receipt, or billing emails and forward them to another address. Requires gogcli (gog) configured with Gmail access."
description_ar: "جمع الفواتير/الإيصالات من Gmail وإرسال بريد إلكتروني موجز مع المرفقات. تنزيل مرفقات PDF تلقائيًا، أو التقاط لقطة شاشة للرسائل التي لا تحتوي على PDF. يُستخدم عندما يرغب المستخدم في جمع رسائل الفواتير أو الإيصالات أو الكشوف وإعادة توجيهها إلى عنوان آخر. يتطلب إعداد gogcli (gog) مع صلاحية الوصول إلى Gmail."
description_ms: "Kumpul invois/resit daripada Gmail dan hantar e-mel ringkasan dengan lampiran. Muat turun lampiran PDF secara automatik, atau tangkap skrin e-mel yang tiada PDF. Gunakan apabila pengguna ingin mengumpul e-mel invois, resit atau bil dan memajukannya ke alamat lain. Memerlukan gogcli (gog) yang dikonfigurasikan dengan akses Gmail."
description_vi: "Thu thập hóa đơn/biên lai từ Gmail và gửi một email tổng hợp kèm tệp đính kèm. Tự động tải xuống tệp đính kèm PDF, hoặc chụp ảnh màn hình các email không có PDF. Dùng khi người dùng muốn thu thập email hóa đơn, biên lai hoặc hóa đơn thanh toán và chuyển tiếp đến một địa chỉ khác. Yêu cầu gogcli (gog) đã được cấu hình với quyền truy cập Gmail."
metadata:
  openclaw:
    emoji: "🧾"
    requires:
      bins: ["gog", "node", "jq"]
      npm: ["puppeteer"]
    env:
      GOG_ACCOUNT: "Gmail account email (e.g. user@gmail.com)"
      GOG_KEYRING_PASSWORD: "Password for gogcli keyring storage"
---

# Invoice Collector

Collect invoices from Gmail and send them as a summary email with all attachments.

## Security Considerations

### Puppeteer `--no-sandbox` Flag

This skill uses `--no-sandbox` when launching Puppeteer/Chromium. This is **required** in many environments:

- **WSL (Windows Subsystem for Linux)**: Chrome sandbox requires kernel features not available in WSL1/WSL2
- **Docker containers**: Unless running with `--privileged` or specific seccomp profiles
- **CI/CD environments**: Most runners don't support Chrome's sandbox

**Risk**: Disabling the sandbox means if a malicious HTML email were rendered, it could potentially execute code outside the browser context.

**Mitigation**: This skill only renders emails from your own Gmail inbox. The risk is limited to emails you've already received. If you're concerned, review emails before processing or run in an isolated environment.

### Installation via `curl | tar`

The gogcli installation example uses `curl -sL ... | tar xz`, which is a common pattern but carries supply chain risks if the source were compromised.

**Safer alternative** (verify checksum):
```bash
# Download and verify
curl -sLO https://github.com/steipete/gogcli/releases/latest/download/gogcli_linux_amd64.tar.gz
curl -sLO https://github.com/steipete/gogcli/releases/latest/download/checksums.txt
sha256sum -c checksums.txt --ignore-missing
tar xzf gogcli_linux_amd64.tar.gz
mv gog ~/.local/bin/
```

**macOS users**: Use `brew install steipete/tap/gogcli` which handles verification automatically.

---

## Prerequisites & Setup

### 1. Install gogcli

```bash
# Linux (download binary)
curl -sL https://github.com/steipete/gogcli/releases/latest/download/gogcli_linux_amd64.tar.gz | tar xz
mv gog ~/.local/bin/

# macOS
brew install steipete/tap/gogcli
```

### 2. Setup Google OAuth

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create project → Enable Gmail API
3. Create OAuth credentials (Desktop app)
4. Download JSON

```bash
gog auth credentials ~/path/to/client_secret.json
gog auth add your@gmail.com
```

### 3. Install Puppeteer (for email screenshots)

```bash
cd /tmp && npm install puppeteer
```

### 4. Install Japanese fonts (optional, for JP emails)

```bash
sudo apt install fonts-noto-cjk
```

---

## Usage

### Generic Invoice Search

Search for any invoice/receipt without specifying specific senders:

```bash
export GOG_ACCOUNT="user@gmail.com"
export GOG_KEYRING_PASSWORD="your-password"

# Search all invoices in date range
gog gmail search '(invoice OR receipt OR 請求書 OR 領収書 OR billing OR payment) after:2026/01/01 before:2026/02/01'

# Search with specific criteria
gog gmail search 'subject:(invoice OR receipt) has:attachment after:2026/01/01'
```

### Workflow

1. **Search** - Find invoice emails
2. **Download** - Get PDFs or screenshot emails
3. **Summarize** - Create summary with amounts
4. **Send** - Email to destination with attachments

### Step 1: Search Invoices

```bash
# All invoices from last month
LAST_MONTH=$(date -d "1 month ago" +%Y/%m/01)
THIS_MONTH=$(date +%Y/%m/01)
gog gmail search "(invoice OR receipt OR 請求書 OR 領収書) after:$LAST_MONTH before:$THIS_MONTH" --json
```

### Step 2: Process Each Email

```bash
mkdir -p /tmp/invoices
```

**For emails WITH PDF attachments:**
```bash
# Get message details
MSG_ID="<message_id_here>"
EMAIL_JSON=$(gog gmail read $MSG_ID --json)

# Find PDF attachment
ATTACH_INFO=$(echo "$EMAIL_JSON" | jq -r '.thread.messages[0].payload.parts[]? | select(.filename | test("\\.pdf$"; "i")) | "\(.body.attachmentId)|\(.filename)"' | head -1)
ATTACH_ID=$(echo "$ATTACH_INFO" | cut -d'|' -f1)
FILENAME=$(echo "$ATTACH_INFO" | cut -d'|' -f2)

# Download
gog gmail attachment $MSG_ID "$ATTACH_ID" --out "/tmp/invoices/$FILENAME"
```

**For emails WITHOUT PDF (take screenshot):**
```bash
MSG_ID="<message_id_here>"

# Extract HTML
gog gmail read $MSG_ID --json | node -e "
const fs = require('fs');
let data = '';
process.stdin.on('data', chunk => data += chunk);
process.stdin.on('end', () => {
  const json = JSON.parse(data);
  const msg = json.thread.messages[0];
  let html = '';
  const findHtml = (p) => {
    if (p.mimeType === 'text/html' && p.body?.data) {
      html = Buffer.from(p.body.data, 'base64').toString('utf-8');
    }
    if (p.parts) p.parts.forEach(findHtml);
  };
  (msg.payload.parts || []).forEach(findHtml);
  if (!html && msg.payload.body?.data) {
    html = Buffer.from(msg.payload.body.data, 'base64').toString('utf-8');
  }
  fs.writeFileSync('/tmp/invoices/email.html', html || '<html><body>No content</body></html>');
});
"

# Screenshot
node -e "
const puppeteer = require('puppeteer');
const fs = require('fs');
(async () => {
  const browser = await puppeteer.launch({ headless: 'new', args: ['--no-sandbox'] });
  const page = await browser.newPage();
  await page.setViewport({ width: 800, height: 1200 });
  await page.setContent(fs.readFileSync('/tmp/invoices/email.html', 'utf-8'), { waitUntil: 'networkidle0' });
  await page.screenshot({ path: '/tmp/invoices/receipt.png', fullPage: true });
  await browser.close();
})();
"
```

### Step 3: Extract Invoice Info

Parse email for sender, date, amount:
```bash
# Get basic info from email
gog gmail read $MSG_ID --json | jq '{
  from: .thread.messages[0].payload.headers[] | select(.name=="From") | .value,
  subject: .thread.messages[0].payload.headers[] | select(.name=="Subject") | .value,
  date: .thread.messages[0].payload.headers[] | select(.name=="Date") | .value
}'
```

### Step 4: Send Summary Email

```bash
gog gmail send \
  --to "recipient@example.com" \
  --subject "【$(date +%Y年%m月)】請求書まとめ" \
  --body "請求書・領収書を添付します。

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 請求書まとめ
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

【添付ファイル】
1. Invoice-001.pdf - Service A
2. Receipt.png - Service B (メールスクショ)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

このメールは自動生成されました。
" \
  --attach /tmp/invoices/Invoice-001.pdf \
  --attach /tmp/invoices/Receipt.png
```

---

## Example Prompts

**Generic:**
- "先月の請求書を全部集めてまとめて送って"
- "invoiceで検索して今月届いた請求書をkeiri@company.comに転送して"
- "has:attachment receipt で検索して請求書集めて"

**Specific:**
- "AnthropicとVercelとAWSの請求書を集めて"
- "from:stripe の請求書を過去3ヶ月分まとめて"

---

## Tips

- **Date format**: `YYYY/MM/DD` for gog search
- **PDF priority**: Always prefer PDF attachments over screenshots
- **Japanese fonts**: Required for correct rendering of JP emails
- **Cleanup**: `rm -rf /tmp/invoices` after sending
- **Cron**: Set up monthly cron job for recurring collection

---

## 中文说明

# Invoice Collector

从 Gmail 收集发票，并将它们连同所有附件作为一封汇总邮件发送。

## 安全考量

### Puppeteer `--no-sandbox` 标志

本技能在启动 Puppeteer/Chromium 时使用 `--no-sandbox`。在许多环境中这是 **必需** 的：

- **WSL（适用于 Linux 的 Windows 子系统）**：Chrome 沙箱需要 WSL1/WSL2 中不可用的内核特性
- **Docker 容器**：除非使用 `--privileged` 或特定的 seccomp 配置运行
- **CI/CD 环境**：大多数 runner 不支持 Chrome 的沙箱

**风险**：禁用沙箱意味着如果渲染了一封恶意的 HTML 邮件，它可能会在浏览器上下文之外执行代码。

**缓解措施**：本技能只渲染来自你自己 Gmail 收件箱的邮件。风险仅限于你已经收到的邮件。如果你有顾虑，请在处理前审阅邮件，或在隔离环境中运行。

### 通过 `curl | tar` 安装

gogcli 的安装示例使用了 `curl -sL ... | tar xz`，这是一种常见模式，但如果源被攻破则会带来供应链风险。

**更安全的替代方案**（校验 checksum）：
```bash
# Download and verify
curl -sLO https://github.com/steipete/gogcli/releases/latest/download/gogcli_linux_amd64.tar.gz
curl -sLO https://github.com/steipete/gogcli/releases/latest/download/checksums.txt
sha256sum -c checksums.txt --ignore-missing
tar xzf gogcli_linux_amd64.tar.gz
mv gog ~/.local/bin/
```

**macOS 用户**：使用 `brew install steipete/tap/gogcli`，它会自动处理校验。

---

## 前置条件与设置

### 1. 安装 gogcli

```bash
# Linux (download binary)
curl -sL https://github.com/steipete/gogcli/releases/latest/download/gogcli_linux_amd64.tar.gz | tar xz
mv gog ~/.local/bin/

# macOS
brew install steipete/tap/gogcli
```

### 2. 设置 Google OAuth

1. 前往 [Google Cloud Console](https://console.cloud.google.com/)
2. 创建项目 → 启用 Gmail API
3. 创建 OAuth 凭据（桌面应用）
4. 下载 JSON

```bash
gog auth credentials ~/path/to/client_secret.json
gog auth add your@gmail.com
```

### 3. 安装 Puppeteer（用于邮件截图）

```bash
cd /tmp && npm install puppeteer
```

### 4. 安装日文字体（可选，用于日文邮件）

```bash
sudo apt install fonts-noto-cjk
```

---

## 用法

### 通用发票搜索

无需指定特定发件人即可搜索任何发票/收据：

```bash
export GOG_ACCOUNT="user@gmail.com"
export GOG_KEYRING_PASSWORD="your-password"

# Search all invoices in date range
gog gmail search '(invoice OR receipt OR 請求書 OR 領収書 OR billing OR payment) after:2026/01/01 before:2026/02/01'

# Search with specific criteria
gog gmail search 'subject:(invoice OR receipt) has:attachment after:2026/01/01'
```

### 工作流

1. **搜索** - 查找发票邮件
2. **下载** - 获取 PDF 或对邮件截图
3. **汇总** - 创建带金额的汇总
4. **发送** - 将带附件的邮件发送到目标地址

### 步骤 1：搜索发票

```bash
# All invoices from last month
LAST_MONTH=$(date -d "1 month ago" +%Y/%m/01)
THIS_MONTH=$(date +%Y/%m/01)
gog gmail search "(invoice OR receipt OR 請求書 OR 領収書) after:$LAST_MONTH before:$THIS_MONTH" --json
```

### 步骤 2：处理每封邮件

```bash
mkdir -p /tmp/invoices
```

**对于带 PDF 附件的邮件：**
```bash
# Get message details
MSG_ID="<message_id_here>"
EMAIL_JSON=$(gog gmail read $MSG_ID --json)

# Find PDF attachment
ATTACH_INFO=$(echo "$EMAIL_JSON" | jq -r '.thread.messages[0].payload.parts[]? | select(.filename | test("\\.pdf$"; "i")) | "\(.body.attachmentId)|\(.filename)"' | head -1)
ATTACH_ID=$(echo "$ATTACH_INFO" | cut -d'|' -f1)
FILENAME=$(echo "$ATTACH_INFO" | cut -d'|' -f2)

# Download
gog gmail attachment $MSG_ID "$ATTACH_ID" --out "/tmp/invoices/$FILENAME"
```

**对于没有 PDF 的邮件（截图）：**
```bash
MSG_ID="<message_id_here>"

# Extract HTML
gog gmail read $MSG_ID --json | node -e "
const fs = require('fs');
let data = '';
process.stdin.on('data', chunk => data += chunk);
process.stdin.on('end', () => {
  const json = JSON.parse(data);
  const msg = json.thread.messages[0];
  let html = '';
  const findHtml = (p) => {
    if (p.mimeType === 'text/html' && p.body?.data) {
      html = Buffer.from(p.body.data, 'base64').toString('utf-8');
    }
    if (p.parts) p.parts.forEach(findHtml);
  };
  (msg.payload.parts || []).forEach(findHtml);
  if (!html && msg.payload.body?.data) {
    html = Buffer.from(msg.payload.body.data, 'base64').toString('utf-8');
  }
  fs.writeFileSync('/tmp/invoices/email.html', html || '<html><body>No content</body></html>');
});
"

# Screenshot
node -e "
const puppeteer = require('puppeteer');
const fs = require('fs');
(async () => {
  const browser = await puppeteer.launch({ headless: 'new', args: ['--no-sandbox'] });
  const page = await browser.newPage();
  await page.setViewport({ width: 800, height: 1200 });
  await page.setContent(fs.readFileSync('/tmp/invoices/email.html', 'utf-8'), { waitUntil: 'networkidle0' });
  await page.screenshot({ path: '/tmp/invoices/receipt.png', fullPage: true });
  await browser.close();
})();
"
```

### 步骤 3：提取发票信息

解析邮件以获取发件人、日期、金额：
```bash
# Get basic info from email
gog gmail read $MSG_ID --json | jq '{
  from: .thread.messages[0].payload.headers[] | select(.name=="From") | .value,
  subject: .thread.messages[0].payload.headers[] | select(.name=="Subject") | .value,
  date: .thread.messages[0].payload.headers[] | select(.name=="Date") | .value
}'
```

### 步骤 4：发送汇总邮件

```bash
gog gmail send \
  --to "recipient@example.com" \
  --subject "【$(date +%Y年%m月)】請求書まとめ" \
  --body "請求書・領収書を添付します。

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 請求書まとめ
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

【添付ファイル】
1. Invoice-001.pdf - Service A
2. Receipt.png - Service B (メールスクショ)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

このメールは自動生成されました。
" \
  --attach /tmp/invoices/Invoice-001.pdf \
  --attach /tmp/invoices/Receipt.png
```

---

## 示例提示词

**通用：**
- "先月の請求書を全部集めてまとめて送って"
- "invoiceで検索して今月届いた請求書をkeiri@company.comに転送して"
- "has:attachment receipt で検索して請求書集めて"

**特定：**
- "AnthropicとVercelとAWSの請求書を集めて"
- "from:stripe の請求書を過去3ヶ月分まとめて"

---

## 提示

- **日期格式**：gog 搜索使用 `YYYY/MM/DD`
- **PDF 优先**：始终优先使用 PDF 附件而非截图
- **日文字体**：正确渲染日文邮件所必需
- **清理**：发送后执行 `rm -rf /tmp/invoices`
- **Cron**：设置每月的 cron 作业以进行周期性收集
