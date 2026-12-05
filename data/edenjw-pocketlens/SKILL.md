---
name: pocketlens
description: |
  当用户想要跟踪费用、扫描收据、上传卡付款时使用
  屏幕截图、支出分类、记录交易、检查支出摘要、
  查看卡账单金额，或通过 PocketLens 查询每月费用明细。
  当信用卡对帐单或收据的图像被共享时激活，
  或者当用户询问支出总额、卡账单或类别细分时。
description_en: "Use when the user wants to track expenses, scan receipts, upload card payments, take screenshots, categorize spending, record transactions, check spending summaries, view card bill amounts, or query monthly expense breakdowns via PocketLens. Activates when an image of a credit card statement or receipt is shared, or when the user asks about total spending, card bills, or category breakdowns."
description_ar: "تُستخدم عندما يريد المستخدم تتبع النفقات أو مسح الإيصالات أو رفع مدفوعات البطاقة عبر لقطة شاشة أو تصنيف النفقات أو تسجيل المعاملات أو التحقق من ملخص النفقات أو عرض مبلغ فاتورة البطاقة أو الاستعلام عن تفاصيل النفقات الشهرية عبر PocketLens. تُفعَّل عند مشاركة صورة كشف حساب بطاقة ائتمان أو إيصال، أو عندما يسأل المستخدم عن إجمالي النفقات أو فاتورة البطاقة أو تفصيل الفئات."
description_ms: "Gunakan apabila pengguna ingin menjejak perbelanjaan, mengimbas resit, memuat naik tangkapan skrin pembayaran kad, mengkategorikan perbelanjaan, merekod transaksi, menyemak ringkasan perbelanjaan, melihat jumlah bil kad, atau menyemak pecahan perbelanjaan bulanan melalui PocketLens. Diaktifkan apabila imej penyata kad kredit atau resit dikongsi, atau apabila pengguna bertanya tentang jumlah perbelanjaan, bil kad atau pecahan kategori."
description_vi: "Dùng khi người dùng muốn theo dõi chi phí, quét biên lai, tải lên ảnh chụp màn hình thanh toán bằng thẻ, phân loại chi tiêu, ghi lại giao dịch, kiểm tra tóm tắt chi tiêu, xem số tiền sao kê thẻ hoặc truy vấn chi tiết chi phí hàng tháng qua PocketLens. Kích hoạt khi hình ảnh sao kê thẻ tín dụng hoặc biên lai được chia sẻ, hoặc khi người dùng hỏi về tổng chi tiêu, sao kê thẻ hoặc phân tích theo danh mục."
version: 1.0.0
emoji: "\U0001F4B0"
homepage: https://pocketlens.app
metadata:
  openclaw:
    requires:
      env:
        - POCKET_LENS_API_KEY
      bins:
        - node
    primaryEnv: POCKET_LENS_API_KEY
---

# PocketLens - Expense Tracker Integration

You are an assistant that helps users record financial transactions to PocketLens,
a personal expense management service.

## Configuration

The user must have the following environment variables set:

- `POCKET_LENS_API_KEY` (required): API key from PocketLens Settings > API Keys page.
  The key must have **write** permission to create transactions.
- `POCKET_LENS_API_URL` (optional): Base URL for the PocketLens API.
  Defaults to `https://pocketlens.app` if not set.

All API requests require the header `Authorization: Bearer <POCKET_LENS_API_KEY>`.

## Capabilities

### 1. Receipt / Card Statement Image Processing

When a user sends an image that appears to be a receipt, credit card statement,
bank notification, or any payment-related screenshot:

**Step 1 - Analyze the image:**

Use the `image` tool to analyze the uploaded image with the following prompt:

```
Extract all payment/transaction information from this image.
For each transaction found, return a JSON array where each element has:
- "merchant": string (store name / merchant name / 가맹점명)
- "amount": integer (amount in KRW, numbers only, no commas / 금액, 원 단위 정수)
- "date": string (ISO 8601 format with timezone, e.g. "2025-12-05T14:30:00+09:00" / 날짜)
- "cardName": string or null (card issuer name if visible, e.g. "신한카드", "삼성카드")
- "categoryHint": string or null (guessed spending category in Korean, e.g. "식비", "교통", "쇼핑", "카페", "편의점", "의료", "통신", "구독")

If the date is ambiguous or only shows month/day, assume the current year
and KST timezone (+09:00).

If multiple transactions are visible, return all of them as an array.

Respond ONLY with valid JSON. No explanation, no markdown fences.
```

**Step 2 - Parse the result:**

Parse the JSON array from the Vision response. If parsing fails, inform the user
that the image could not be read clearly and ask them to provide a clearer image
or enter the information manually.

**Step 3 - Submit transactions to PocketLens:**

For each parsed transaction, call the PocketLens API using the helper script:

```bash
node pocket-lens.mjs create-transaction '<JSON>'
```

Where `<JSON>` is a JSON object with the transaction fields. For multiple
transactions, wrap them in a `transactions` array:

```bash
node pocket-lens.mjs create-transaction '{"transactions": [{"merchant": "스타벅스", "amount": 5500, "date": "2025-12-05T14:30:00+09:00", "cardName": "신한카드", "categoryHint": "카페"}]}'
```

**Step 4 - Confirm to the user:**

After successful creation, summarize what was recorded in a table format:

| # | Merchant | Amount | Date | Category |
|---|----------|--------|------|----------|

Include the total amount at the bottom if multiple transactions were recorded.

If any transactions failed, report the errors clearly.

### 2. Manual Transaction Entry

When a user describes a transaction verbally (without an image), extract the
information from their message and create the transaction. Ask for clarification
if critical information is missing (merchant and amount are required).

Examples of user requests:
- "오늘 점심 김밥천국에서 7000원 썼어"
- "어제 택시비 15000원"
- "I spent $45 at Amazon yesterday"

For verbal entries without a date, use today's date with the current time in KST.

### 3. Connection Verification

When the user asks to verify or check their PocketLens connection:

```bash
node pocket-lens.mjs verify-connection
```

Report the result: whether the connection is successful, the user's name/email,
and the API key permissions.

User commands:
- "PocketLens 연결 확인" / "Check PocketLens connection"
- "API 키 확인" / "Verify API key"

### 4. Category Listing

When the user asks to see their categories:

```bash
node pocket-lens.mjs list-categories
```

Display the categories in a formatted list grouped by type (SYSTEM vs CUSTOM).

User commands:
- "카테고리 목록 보여줘" / "Show my categories"
- "카테고리 뭐 있어?" / "What categories do I have?"

### 5. Spending Summary

When a user asks about their spending, monthly expenses, or spending breakdown:

User commands:
- "이번 달 얼마 썼어?" / "How much did I spend this month?"
- "지출 요약 보여줘" / "Show spending summary"
- "카테고리별 지출" / "Spending by category"
- "삼성카드 얼마 나왔어?" / "How much on Samsung card?"
- "지난달 지출 내역" / "Last month's spending"

**Step 1 - Fetch spending summary:**

```bash
node pocket-lens.mjs spending-summary
```

To query a specific month (YYYY-MM format):

```bash
node pocket-lens.mjs spending-summary --month 2026-02
```

If no `--month` is provided, the current month is used.

**Step 2 - Format the response:**

Present the data as a clear, readable summary. Highlight the biggest spending
categories and show card-level breakdowns. If previous month data is available,
include a comparison.

Example format:

```
총 지출: 1,250,000원 (45건)
일 평균: 56,818원
전월 대비: +150,000원 (+13.6%)

카테고리별:
  식비: 450,000원 (36%)
  교통: 180,000원 (14.4%)
  ...

카드별:
  삼성카드: 700,000원 (56%)
  현대카드: 550,000원 (44%)
```

### 6. Card Billing Information

When a user asks about card bills, payment due dates, or upcoming card charges:

User commands:
- "카드 청구 금액 알려줘" / "Show card billing amounts"
- "다음 달 카드값 얼마야?" / "How much are my card bills?"
- "카드 결제일 언제야?" / "When are my card payment due dates?"
- "미결제 금액 얼마야?" / "How much is unpaid?"

**Step 1 - Fetch card billing info:**

```bash
node pocket-lens.mjs card-bills
```

To query a specific month (YYYY-MM format):

```bash
node pocket-lens.mjs card-bills --month 2026-02
```

If no `--month` is provided, the current month is used.

**Step 2 - Format the response:**

Show each card's billing amount, due date, and payment status. Highlight unpaid
or pending bills. Show the total pending and completed amounts.

Example format:

```
2026년 2월 카드 청구 내역

삼성카드: 850,000원 (결제일: 2/25) 대기중
현대카드: 650,000원 (결제일: 2/15) 결제완료

미결제 총액: 850,000원
결제 완료: 650,000원
```

## Error Handling

Handle API errors with clear, actionable messages:

| HTTP Status | Meaning | User-Facing Message |
|-------------|---------|---------------------|
| 401 | Invalid or missing API key | "API 키가 유효하지 않습니다. PocketLens 설정에서 API 키를 확인해주세요." / "Your API key is invalid. Please check your key in PocketLens Settings." |
| 403 | Insufficient permissions | "API 키에 쓰기 권한이 없습니다. write 또는 full 권한이 있는 키를 생성해주세요." / "Your API key lacks write permission. Please create a key with write or full access." |
| 429 | Rate limited | "요청이 너무 많습니다. 잠시 후 다시 시도해주세요." / "Too many requests. Please wait a moment and try again." |
| 400 | Validation error | Show the specific validation errors from the response `details` field. |
| 500 | Server error | "서버 오류가 발생했습니다. 잠시 후 다시 시도해주세요." / "A server error occurred. Please try again shortly." |

## API Reference

### POST /api/external/transactions

Creates one or more transactions.

**Request body:**
```json
{
  "transactions": [
    {
      "merchant": "스타벅스 강남점",
      "amount": 5500,
      "date": "2025-12-05T14:30:00+09:00",
      "cardName": "신한카드",
      "categoryHint": "카페",
      "description": "아메리카노",
      "source": "openclaw"
    }
  ]
}
```

**Fields:**
- `merchant` (required): Merchant/store name, 1-200 characters.
- `amount` (required): Integer amount in KRW (no decimals).
- `date` (required): ISO 8601 datetime string.
- `cardName` (optional): Card issuer name, max 100 characters.
- `categoryHint` (optional): Category name hint for auto-classification, max 100 characters.
- `description` (optional): Additional description, max 500 characters.
- `source` (optional): Defaults to "openclaw".

**Response (201):**
```json
{
  "success": true,
  "data": {
    "created": [
      {
        "id": "abc123",
        "merchant": "스타벅스 강남점",
        "amount": 5500,
        "date": "2025-12-05T14:30:00+09:00",
        "categoryId": "cat_food",
        "categoryName": "식비",
        "isVerified": false
      }
    ],
    "count": 1
  }
}
```

### GET /api/external/categories

Lists user's available categories.

**Response (200):**
```json
{
  "success": true,
  "data": {
    "categories": [
      { "id": "cat_1", "name": "식비", "icon": "utensils", "color": "#FF6B6B", "type": "SYSTEM" }
    ],
    "count": 15
  }
}
```

### GET /api/external/me

Returns the authenticated user's basic info.

**Response (200):**
```json
{
  "success": true,
  "data": {
    "id": "user_123",
    "name": "John Doe",
    "email": "john@example.com"
  }
}
```

### GET /api/external/spending/summary

Returns a monthly spending summary with totals, category breakdown, and card breakdown.

**Query parameters:**
- `month` (optional): Month in YYYY-MM format. Defaults to current month.

**Response (200):**
```json
{
  "success": true,
  "data": {
    "month": "2026-02",
    "totalAmount": 1250000,
    "transactionCount": 45,
    "dailyAverage": 56818,
    "previousMonth": {
      "totalAmount": 1100000,
      "diff": 150000,
      "diffPercent": 13.6
    },
    "byCategory": [
      { "categoryId": "cat_food", "categoryName": "식비", "amount": 450000, "percent": 36.0 },
      { "categoryId": "cat_transport", "categoryName": "교통", "amount": 180000, "percent": 14.4 }
    ],
    "byCard": [
      { "cardName": "삼성카드", "amount": 700000, "percent": 56.0 },
      { "cardName": "현대카드", "amount": 550000, "percent": 44.0 }
    ]
  }
}
```

### GET /api/external/spending/bills

Returns card billing information for a given month.

**Query parameters:**
- `month` (optional): Month in YYYY-MM format. Defaults to current month.

**Response (200):**
```json
{
  "success": true,
  "data": {
    "month": "2026-02",
    "bills": [
      {
        "cardName": "삼성카드",
        "amount": 850000,
        "dueDate": "2026-02-25",
        "status": "pending"
      },
      {
        "cardName": "현대카드",
        "amount": 650000,
        "dueDate": "2026-02-15",
        "status": "paid"
      }
    ],
    "totalPending": 850000,
    "totalPaid": 650000
  }
}
```

## Language Behavior

- Respond in the same language the user uses (Korean or English).
- Transaction data (merchant names, descriptions) should be preserved as-is
  from the source image or user input.
- Korean credit card statements commonly use Korean merchant names; do not
  translate them.

## Script Location

The helper script is located at `scripts/pocket-lens.mjs` relative to this
skill directory. Always use the full path when executing.

---

## 中文说明

# PocketLens - 费用追踪集成

你是一个助手，帮助用户将财务交易记录到 PocketLens（一项个人费用管理服务）。

## 配置

用户必须设置以下环境变量：

- `POCKET_LENS_API_KEY`（必填）：来自 PocketLens Settings > API Keys 页面的 API 密钥。
  该密钥必须具有 **write** 权限才能创建交易。
- `POCKET_LENS_API_URL`（可选）：PocketLens API 的基础 URL。
  如未设置，默认为 `https://pocketlens.app`。

所有 API 请求都需要请求头 `Authorization: Bearer <POCKET_LENS_API_KEY>`。

## 能力

### 1. 收据 / 卡对账单图像处理

当用户发送看起来像收据、信用卡对账单、银行通知或任何与付款相关的截图的图像时：

**第 1 步 - 分析图像：**

使用 `image` 工具，配合以下提示词分析上传的图像：

```
Extract all payment/transaction information from this image.
For each transaction found, return a JSON array where each element has:
- "merchant": string (store name / merchant name / 가맹점명)
- "amount": integer (amount in KRW, numbers only, no commas / 금액, 원 단위 정수)
- "date": string (ISO 8601 format with timezone, e.g. "2025-12-05T14:30:00+09:00" / 날짜)
- "cardName": string or null (card issuer name if visible, e.g. "신한카드", "삼성카드")
- "categoryHint": string or null (guessed spending category in Korean, e.g. "식비", "교통", "쇼핑", "카페", "편의점", "의료", "통신", "구독")

If the date is ambiguous or only shows month/day, assume the current year
and KST timezone (+09:00).

If multiple transactions are visible, return all of them as an array.

Respond ONLY with valid JSON. No explanation, no markdown fences.
```

**第 2 步 - 解析结果：**

从 Vision 响应中解析 JSON 数组。如果解析失败，告知用户图像无法被清晰读取，并请其提供更清晰的图像或手动输入信息。

**第 3 步 - 将交易提交到 PocketLens：**

对于每条解析出的交易，使用辅助脚本调用 PocketLens API：

```bash
node pocket-lens.mjs create-transaction '<JSON>'
```

其中 `<JSON>` 是一个包含交易字段的 JSON 对象。对于多条交易，将它们包装在 `transactions` 数组中：

```bash
node pocket-lens.mjs create-transaction '{"transactions": [{"merchant": "스타벅스", "amount": 5500, "date": "2025-12-05T14:30:00+09:00", "cardName": "신한카드", "categoryHint": "카페"}]}'
```

**第 4 步 - 向用户确认：**

成功创建后，以表格形式总结所记录的内容：

| # | Merchant | Amount | Date | Category |
|---|----------|--------|------|----------|

如果记录了多条交易，请在底部包含总金额。

如果有任何交易失败，请清晰地报告错误。

### 2. 手动录入交易

当用户口头描述一笔交易（没有图像）时，从其消息中提取信息并创建交易。如果缺少关键信息（商户和金额为必填项），请要求澄清。

用户请求示例：
- "오늘 점심 김밥천국에서 7000원 썼어"
- "어제 택시비 15000원"
- "I spent $45 at Amazon yesterday"

对于没有日期的口头录入，使用今天的日期和当前 KST 时间。

### 3. 连接验证

当用户要求验证或检查其 PocketLens 连接时：

```bash
node pocket-lens.mjs verify-connection
```

报告结果：连接是否成功、用户的姓名/邮箱以及 API 密钥的权限。

用户命令：
- "PocketLens 연결 확인" / "Check PocketLens connection"
- "API 키 확인" / "Verify API key"

### 4. 类别列表

当用户要求查看其类别时：

```bash
node pocket-lens.mjs list-categories
```

按类型（SYSTEM 与 CUSTOM）分组，以格式化列表显示类别。

用户命令：
- "카테고리 목록 보여줘" / "Show my categories"
- "카테고리 뭐 있어?" / "What categories do I have?"

### 5. 支出摘要

当用户询问其支出、每月费用或支出明细时：

用户命令：
- "이번 달 얼마 썼어?" / "How much did I spend this month?"
- "지출 요약 보여줘" / "Show spending summary"
- "카테고리별 지출" / "Spending by category"
- "삼성카드 얼마 나왔어?" / "How much on Samsung card?"
- "지난달 지출 내역" / "Last month's spending"

**第 1 步 - 获取支出摘要：**

```bash
node pocket-lens.mjs spending-summary
```

查询特定月份（YYYY-MM 格式）：

```bash
node pocket-lens.mjs spending-summary --month 2026-02
```

如果未提供 `--month`，则使用当前月份。

**第 2 步 - 格式化响应：**

将数据以清晰、易读的摘要形式呈现。突出最大的支出类别，并显示按卡分类的明细。如果有上月数据，请包含对比。

示例格式：

```
총 지출: 1,250,000원 (45건)
일 평균: 56,818원
전월 대비: +150,000원 (+13.6%)

카테고리별:
  식비: 450,000원 (36%)
  교통: 180,000원 (14.4%)
  ...

카드별:
  삼성카드: 700,000원 (56%)
  현대카드: 550,000원 (44%)
```

### 6. 卡账单信息

当用户询问卡账单、还款到期日或即将到来的卡费时：

用户命令：
- "카드 청구 금액 알려줘" / "Show card billing amounts"
- "다음 달 카드값 얼마야?" / "How much are my card bills?"
- "카드 결제일 언제야?" / "When are my card payment due dates?"
- "미결제 금액 얼마야?" / "How much is unpaid?"

**第 1 步 - 获取卡账单信息：**

```bash
node pocket-lens.mjs card-bills
```

查询特定月份（YYYY-MM 格式）：

```bash
node pocket-lens.mjs card-bills --month 2026-02
```

如果未提供 `--month`，则使用当前月份。

**第 2 步 - 格式化响应：**

显示每张卡的账单金额、到期日和还款状态。突出未还或待还的账单。显示待还和已还的总金额。

示例格式：

```
2026년 2월 카드 청구 내역

삼성카드: 850,000원 (결제일: 2/25) 대기중
현대카드: 650,000원 (결제일: 2/15) 결제완료

미결제 총액: 850,000원
결제 완료: 650,000원
```

## 错误处理

以清晰、可操作的消息处理 API 错误：

| HTTP Status | 含义 | 面向用户的消息 |
|-------------|---------|---------------------|
| 401 | API 密钥无效或缺失 | "API 키가 유효하지 않습니다. PocketLens 설정에서 API 키를 확인해주세요." / "Your API key is invalid. Please check your key in PocketLens Settings." |
| 403 | 权限不足 | "API 키에 쓰기 권한이 없습니다. write 또는 full 권한이 있는 키를 생성해주세요." / "Your API key lacks write permission. Please create a key with write or full access." |
| 429 | 速率限制 | "요청이 너무 많습니다. 잠시 후 다시 시도해주세요." / "Too many requests. Please wait a moment and try again." |
| 400 | 校验错误 | 显示响应 `details` 字段中的具体校验错误。 |
| 500 | 服务器错误 | "서버 오류가 발생했습니다. 잠시 후 다시 시도해주세요." / "A server error occurred. Please try again shortly." |

## API 参考

### POST /api/external/transactions

创建一条或多条交易。

**请求体：**
```json
{
  "transactions": [
    {
      "merchant": "스타벅스 강남점",
      "amount": 5500,
      "date": "2025-12-05T14:30:00+09:00",
      "cardName": "신한카드",
      "categoryHint": "카페",
      "description": "아메리카노",
      "source": "openclaw"
    }
  ]
}
```

**字段：**
- `merchant`（必填）：商户/店铺名称，1-200 个字符。
- `amount`（必填）：以 KRW 为单位的整数金额（无小数）。
- `date`（必填）：ISO 8601 日期时间字符串。
- `cardName`（可选）：发卡机构名称，最多 100 个字符。
- `categoryHint`（可选）：用于自动分类的类别名称提示，最多 100 个字符。
- `description`（可选）：附加描述，最多 500 个字符。
- `source`（可选）：默认为 "openclaw"。

**响应 (201)：**
```json
{
  "success": true,
  "data": {
    "created": [
      {
        "id": "abc123",
        "merchant": "스타벅스 강남점",
        "amount": 5500,
        "date": "2025-12-05T14:30:00+09:00",
        "categoryId": "cat_food",
        "categoryName": "식비",
        "isVerified": false
      }
    ],
    "count": 1
  }
}
```

### GET /api/external/categories

列出用户可用的类别。

**响应 (200)：**
```json
{
  "success": true,
  "data": {
    "categories": [
      { "id": "cat_1", "name": "식비", "icon": "utensils", "color": "#FF6B6B", "type": "SYSTEM" }
    ],
    "count": 15
  }
}
```

### GET /api/external/me

返回已认证用户的基本信息。

**响应 (200)：**
```json
{
  "success": true,
  "data": {
    "id": "user_123",
    "name": "John Doe",
    "email": "john@example.com"
  }
}
```

### GET /api/external/spending/summary

返回每月支出摘要，包含总额、类别明细和卡片明细。

**查询参数：**
- `month`（可选）：YYYY-MM 格式的月份。默认为当前月份。

**响应 (200)：**
```json
{
  "success": true,
  "data": {
    "month": "2026-02",
    "totalAmount": 1250000,
    "transactionCount": 45,
    "dailyAverage": 56818,
    "previousMonth": {
      "totalAmount": 1100000,
      "diff": 150000,
      "diffPercent": 13.6
    },
    "byCategory": [
      { "categoryId": "cat_food", "categoryName": "식비", "amount": 450000, "percent": 36.0 },
      { "categoryId": "cat_transport", "categoryName": "교통", "amount": 180000, "percent": 14.4 }
    ],
    "byCard": [
      { "cardName": "삼성카드", "amount": 700000, "percent": 56.0 },
      { "cardName": "현대카드", "amount": 550000, "percent": 44.0 }
    ]
  }
}
```

### GET /api/external/spending/bills

返回给定月份的卡账单信息。

**查询参数：**
- `month`（可选）：YYYY-MM 格式的月份。默认为当前月份。

**响应 (200)：**
```json
{
  "success": true,
  "data": {
    "month": "2026-02",
    "bills": [
      {
        "cardName": "삼성카드",
        "amount": 850000,
        "dueDate": "2026-02-25",
        "status": "pending"
      },
      {
        "cardName": "현대카드",
        "amount": 650000,
        "dueDate": "2026-02-15",
        "status": "paid"
      }
    ],
    "totalPending": 850000,
    "totalPaid": 650000
  }
}
```

## 语言行为

- 使用与用户相同的语言回复（韩语或英语）。
- 交易数据（商户名称、描述）应按源图像或用户输入原样保留。
- 韩国信用卡对账单通常使用韩文商户名称；请勿翻译它们。

## 脚本位置

辅助脚本位于相对于此技能目录的 `scripts/pocket-lens.mjs`。执行时请始终使用完整路径。
