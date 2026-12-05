---
name: fundraiseup
description: 与 FundraiseUp REST API 交互以管理捐赠、定期计划、支持者、活动和捐赠者门户访问。处理线上和线下捐款、检索筹款分析并与非营利组织 CRM 系统集成。
description_en: "Interact with FundraiseUp REST API to manage donations, recurring programs, supporters, events, and donor portal access. Process online and offline donations, retrieve fundraising analytics, and integrate with nonprofit CRM systems."
description_ar: "تفاعل مع FundraiseUp REST API لإدارة التبرعات والبرامج المتكررة والداعمين والأحداث والوصول إلى بوابة الجهات المانحة. قم بمعالجة التبرعات عبر الإنترنت وخارجها، واسترجاع تحليلات جمع التبرعات، والتكامل مع أنظمة إدارة علاقات العملاء (CRM) غير الربحية."
description_ms: "Berinteraksi dengan REST API FundraiseUp untuk mengurus derma, pelan berulang, penyokong, kempen dan akses portal penderma. Mengendalikan derma dalam talian dan luar talian, mendapatkan semula analitik pengumpulan dana dan bersepadu dengan sistem CRM organisasi bukan untung."
description_vi: "Tương tác với FundraiseUp REST API để quản lý quyên góp, kế hoạch định kỳ, người ủng hộ, chiến dịch và quyền truy cập cổng nhà tài trợ. Xử lý quyên góp trực tuyến và ngoại tuyến, truy xuất phân tích gây quỹ và tích hợp với hệ thống CRM của tổ chức phi lợi nhuận."
compatibility: 
  - bash_tool
  - web_search
  - web_fetch
metadata:
  author: Amish
  version: 1.0.0
  api_version: v1
  tags:
    - fundraising
    - donations
    - nonprofit
    - payments
    - crm-integration
    - stripe
---

# FundraiseUp API Skill

## Overview
This skill enables Claude to interact with the FundraiseUp REST API for processing donations, managing recurring plans, retrieving supporter data, and accessing fundraising analytics. FundraiseUp is a digital fundraising platform that allows nonprofits to process donations from various channels.

## Configuration
Required environment variables:


```FUNDRAISEUP_API_KEY ```- API Key (e.g., ```ABEDDDD_XSSSHwzZc98KR53CWQeWeclA```)

## Base URL
```
https://api.fundraiseup.com/v1
```

## Authentication

### API Key Generation
1. Go to Dashboard > Settings > API keys
2. Click "Create API key"
3. Enter a descriptive name
4. Select data mode:
   - **Live data**: For production use
   - **Test data**: For testing (keys have `test_` prefix)
5. Select permissions:
   - Retrieve donation data
   - Create new donations
   - Generate Donor Portal access links
6. Save the API key securely (shown only once)

### Authentication Header
All API requests must include the `Authorization` header with Bearer token:

```bash
Authorization: Bearer YOUR_API_KEY
```

### Important Notes
- API keys are scoped to specific accounts/subaccounts
- Parent account API keys cannot create donations for subaccounts
- Only Organization Administrators can create API keys
- Never expose API keys publicly

## Rate Limits
- **8 requests per second**
- **128 requests per minute**
- Implement retry logic with exponential backoff for rate limit handling

## Required Headers
```bash
Content-Type: application/json
Accept: application/json
Authorization: Bearer YOUR_API_KEY
```

---

## API Endpoints

### 1. Donations

#### List Donations
**Endpoint:** `GET /donations`

**Description:** Retrieve all donations with cursor-based pagination.

**Query Parameters:**
- `limit` (optional): Number of records per page (1-100, default: 10)
- `starting_after` (optional): Cursor for pagination (donation ID)
- `ending_before` (optional): Cursor for backward pagination (donation ID)
- Note: `starting_after` and `ending_before` are mutually exclusive

**Example Request:**
```bash
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/donations?limit=50' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

**Response Fields:**
- `id`: Donation identifier
- `created_at`: ISO 8601 timestamp
- `livemode`: Boolean (true for live, false for test)
- `amount`: Donation amount in selected currency
- `amount_in_default_currency`: Amount in organization's default currency
- `currency`: Three-letter ISO code (lowercase)
- `status`: Donation status (e.g., succeeded, pending, failed)
- `campaign`: Campaign details (id, code, name)
- `supporter`: Supporter information
- `recurring_plan`: Recurring plan details (if applicable)
- `designation`: Fund/program designation
- `tribute`: Tribute information (if provided)
- `custom_fields`: Array of custom field values
- `processing_fee`: Processing fee details
- `platform_fee`: Platform fee details
- `fees_covered`: Amount of fees covered by donor

---

#### Get Single Donation
**Endpoint:** `GET /donations/{id}`

**Description:** Retrieve details of a specific donation.

**Path Parameters:**
- `id` (required): Donation ID

**Example Request:**
```bash
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/donations/DFQLCFEP' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

---

#### Create Donation
**Endpoint:** `POST /donations`

**Description:** Create a one-time or recurring donation. API-created donations will have "API" as the donation source.

**Prerequisites:**
- Stripe account connected to FundraiseUp and activated
- Active campaign with money-based payment method
- API key with "create new donations" permission
- Stripe Payment Method ID (created via Stripe API)
- PCI compliance requirements met

**Request Body:**
```json
{
  "campaign_id": "FUNCPJTZZQR",
  "amount": "25.00",
  "currency": "usd",
  "payment_method_id": "pm_1234567890abcdef",
  "supporter": {
    "first_name": "John",
    "last_name": "Doe",
    "email": "john.doe@example.com",
    "phone": "+1234567890",
    "mailing_address": {
      "line1": "123 Main St",
      "line2": "Apt 4B",
      "city": "New York",
      "region": "NY",
      "postal_code": "10001",
      "country": "us"
    }
  },
  "recurring_plan": {
    "frequency": "monthly"
  },
  "designation": [
    {
      "id": "EHHJ9R36"
    }
  ],
  "tribute": {
    "type": "in_honor_of",
    "honoree": "Jane Smith"
  },
  "comment": "Monthly donation for general fund",
  "anonymous": false,
  "custom_fields": [
    {
      "name": "referral_source",
      "value": "Email Campaign"
    }
  ]
}
```

**Required Fields:**
- `campaign_id`: Must belong to the account and be active
- `amount`: Decimal string (e.g., "9.99" for USD, "200" for JPY), minimum $1 or equivalent
- `currency`: Three-letter ISO code (lowercase)
- `payment_method_id`: Stripe Payment Method ID
- `supporter.first_name`: Up to 256 characters
- `supporter.last_name`: Up to 256 characters
- `supporter.email`: Valid email address (not verified by API)
- `supporter.phone`: Up to 20 characters (required if campaign requires it)
- `supporter.mailing_address`: Required if campaign requires it

**Optional Fields:**
- `recurring_plan.frequency`: Creates recurring plan ("monthly", "weekly", "quarterly", "yearly", "daily")
- `designation`: Array of designation IDs
- `tribute.type`: "in_honor_of" or "in_memory_of"
- `tribute.honoree`: Name of person being honored
- `comment`: Donation comment
- `anonymous`: Boolean (default: false)
- `custom_fields`: Array of custom field objects

**Example Request:**
```bash
curl --request POST \
  --url 'https://api.fundraiseup.com/v1/donations' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}' \
  --header 'Content-Type: application/json' \
  --data '{
    "campaign_id": "FUNCPJTZZQR",
    "amount": "50.00",
    "currency": "usd",
    "payment_method_id": "pm_1234567890",
    "supporter": {
      "first_name": "Jane",
      "last_name": "Smith",
      "email": "jane@example.com"
    }
  }'
```

**Important Notes:**
- All string parameters are trimmed; empty strings converted to null
- Addresses and emails are not formatted or verified
- Only credit card payments are currently supported
- Fees may show as 0 initially until Stripe finalizes (use Events endpoint for finalized fees)

---

#### Update Donation
**Endpoint:** `PATCH /donations/{id}`

**Description:** Update a donation. Updates only allowed within 24 hours of creation and only for API-created donations.

**Path Parameters:**
- `id` (required): Donation ID

**Limitations:**
- Only API-created donations can be updated
- Updates must occur within 24 hours of creation
- No bulk updates supported

---

### 2. Recurring Plans

#### List Recurring Plans
**Endpoint:** `GET /recurring_plans`

**Description:** Retrieve all recurring donation plans.

**Query Parameters:**
- `limit` (optional): Number of records per page (1-100)
- `starting_after` (optional): Cursor for pagination
- `ending_before` (optional): Cursor for backward pagination

**Example Request:**
```bash
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/recurring_plans?limit=50' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

**Response Fields:**
- `id`: Recurring plan identifier
- `created_at`: ISO 8601 timestamp
- `frequency`: "monthly", "weekly", "quarterly", "yearly", or "daily"
- `amount`: Recurring donation amount
- `currency`: Three-letter ISO code
- `status`: Plan status (active, paused, canceled)
- `next_installment_at`: Next scheduled donation date
- `ended_at`: End date (if set)
- `campaign`: Associated campaign details
- `supporter`: Supporter information

---

#### Get Single Recurring Plan
**Endpoint:** `GET /recurring_plans/{id}`

**Description:** Retrieve details of a specific recurring plan.

**Path Parameters:**
- `id` (required): Recurring plan ID

**Example Request:**
```bash
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/recurring_plans/RVSHJNPJ' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

---

#### Update Recurring Plan
**Endpoint:** `PATCH /recurring_plans/{id}`

**Description:** Update a recurring plan. Updates only allowed within 24 hours of creation and only for API-created plans.

---

### 3. Supporters

#### List Supporters
**Endpoint:** `GET /supporters`

**Description:** Retrieve all supporters/donors.

**Query Parameters:**
- `limit` (optional): Number of records per page (1-100)
- `starting_after` (optional): Cursor for pagination
- `ending_before` (optional): Cursor for backward pagination

**Example Request:**
```bash
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/supporters?limit=50' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

**Response Fields:**
- `id`: Supporter identifier
- `created_at`: ISO 8601 timestamp
- `email`: Email address
- `first_name`: First name
- `last_name`: Last name
- `phone`: Phone number
- `mailing_address`: Address details
- `mailing_list_subscribed`: Boolean
- `anonymous`: Boolean
- `employer`: Employer name (if provided)

---

#### Get Single Supporter
**Endpoint:** `GET /supporters/{id}`

**Description:** Retrieve details of a specific supporter.

**Path Parameters:**
- `id` (required): Supporter ID

**Example Request:**
```bash
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/supporters/SXXXXXXX' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

---

### 4. Events

#### List Events
**Endpoint:** `GET /events`

**Description:** Retrieve audit log events for donations, recurring plans, and supporters.

**Query Parameters:**
- `limit` (optional): Number of records per page (1-100)
- `starting_after` (optional): Cursor for pagination
- `ending_before` (optional): Cursor for backward pagination

**Example Request:**
```bash
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/events?limit=50' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

**Use Cases:**
- Track when fees are finalized (look for `donation.success` event)
- Monitor status changes
- Audit trail for compliance
- Integration debugging

---

### 5. Campaigns

#### List Campaigns
**Endpoint:** `GET /campaigns`

**Description:** Retrieve all campaigns.

**Query Parameters:**
- `limit` (optional): Number of records per page (1-100)
- `starting_after` (optional): Cursor for pagination
- `ending_before` (optional): Cursor for backward pagination

**Example Request:**
```bash
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/campaigns' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

**Response Fields:**
- `id`: Campaign identifier
- `code`: Campaign code
- `name`: Campaign name
- `status`: Campaign status

---

#### Get Single Campaign
**Endpoint:** `GET /campaigns/{id}`

**Path Parameters:**
- `id` (required): Campaign ID

---

### 6. Designations

#### List Designations
**Endpoint:** `GET /designations`

**Description:** Retrieve all fund/program designations.

**Example Request:**
```bash
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/designations' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

---

### 7. Donor Portal Access

#### Generate Supporter Portal Link
**Endpoint:** `POST /donor_portal/access_links/supporters/{id}`

**Description:** Generate a secure link for a supporter to access their Donor Portal without logging in.

**Path Parameters:**
- `id` (required): Supporter ID

**Prerequisites:**
- API key with "Generate Donor Portal access links" permission enabled

**Example Request:**
```bash
curl --request POST \
  --url 'https://api.fundraiseup.com/v1/donor_portal/access_links/supporters/64b0ba9d9a19ea001fa3516a' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

**Response:**
```json
{
  "url": "https://yourorg.org/login/?auth=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Important Security Notes:**
- Links are valid for **1 minute only**
- Should only be used within Donor Portal context
- **Never** share via email, SMS, or public channels
- Provides access to sensitive data (payment methods, donation history, receipts)
- Validate supporter ownership before generating links
- Implement automatic redirect (do not require manual action)

---

#### Generate Recurring Plan Portal Link
**Endpoint:** `POST /donor_portal/access_links/recurring_plans/{id}`

**Description:** Generate a link for a supporter to access a specific recurring plan in the Donor Portal.

**Path Parameters:**
- `id` (required): Recurring plan ID

**Optional Query Parameters:**
- `return_url` (optional): URL to return to after managing the recurring plan

**Example Request:**
```bash
curl --request POST \
  --url 'https://api.fundraiseup.com/v1/donor_portal/access_links/recurring_plans/RVSHJNPJ' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

**Response:**
```json
{
  "url": "https://yourorg.org/login/?auth=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

---

## Pagination Best Practices

All list endpoints use cursor-based pagination:

1. **Initial Request:** Set `limit` parameter (1-100)
2. **Next Page:** Use the last item's `id` in `starting_after`
3. **Previous Page:** Use the first item's `id` in `ending_before`
4. **Sorting:** Records sorted by creation date (newest first), then by ID (Z to A)

**Example Pagination Flow:**
```bash
# Page 1
GET /donations?limit=50

# Page 2 (use last donation ID from page 1)
GET /donations?limit=50&starting_after=LAST_DONATION_ID

# Previous page
GET /donations?limit=50&ending_before=FIRST_DONATION_ID
```

---

## Error Handling

### Standard HTTP Response Codes
- `200 OK`: Successful GET request
- `201 Created`: Successful POST request
- `400 Bad Request`: Invalid request parameters
- `401 Unauthorized`: Missing or invalid API key
- `403 Forbidden`: Insufficient permissions
- `404 Not Found`: Resource not found
- `429 Too Many Requests`: Rate limit exceeded
- `500 Internal Server Error`: Server error

### Best Practices
1. Implement exponential backoff for rate limits
2. Log all API errors with request details
3. Validate data before sending to API
4. Handle null values gracefully
5. Check for finalized fees using Events endpoint

---

## Code Examples

### Python Example
```python
import requests
import os

API_KEY = os.environ.get('FUNDRAISEUP_API_KEY')
BASE_URL = 'https://api.fundraiseup.com/v1'

headers = {
    'Authorization': f'Bearer {API_KEY}',
    'Accept': 'application/json',
    'Content-Type': 'application/json'
}

# List donations
def get_donations(limit=50):
    url = f'{BASE_URL}/donations'
    params = {'limit': limit}
    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()
    return response.json()

# Create donation
def create_donation(campaign_id, amount, currency, payment_method_id, supporter):
    url = f'{BASE_URL}/donations'
    data = {
        'campaign_id': campaign_id,
        'amount': str(amount),
        'currency': currency,
        'payment_method_id': payment_method_id,
        'supporter': supporter
    }
    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status()
    return response.json()

# Get single donation
def get_donation(donation_id):
    url = f'{BASE_URL}/donations/{donation_id}'
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()
```

### Node.js Example
```javascript
const axios = require('axios');

const API_KEY = process.env.FUNDRAISEUP_API_KEY;
const BASE_URL = 'https://api.fundraiseup.com/v1';

const headers = {
  'Authorization': `Bearer ${API_KEY}`,
  'Accept': 'application/json',
  'Content-Type': 'application/json'
};

// List donations
async function getDonations(limit = 50) {
  const response = await axios.get(`${BASE_URL}/donations`, {
    headers,
    params: { limit }
  });
  return response.data;
}

// Create donation
async function createDonation(campaignId, amount, currency, paymentMethodId, supporter) {
  const response = await axios.post(`${BASE_URL}/donations`, {
    campaign_id: campaignId,
    amount: amount.toString(),
    currency,
    payment_method_id: paymentMethodId,
    supporter
  }, { headers });
  return response.data;
}

// Get single donation
async function getDonation(donationId) {
  const response = await axios.get(`${BASE_URL}/donations/${donationId}`, { headers });
  return response.data;
}
```

### cURL Example with Environment Variable
```bash
# Set your API key as environment variable
export FUNDRAISEUP_API_KEY="your_api_key_here"

# List donations
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/donations?limit=50' \
  --header "Accept: application/json" \
  --header "Authorization: Bearer $FUNDRAISEUP_API_KEY"

# Create donation
curl --request POST \
  --url 'https://api.fundraiseup.com/v1/donations' \
  --header "Accept: application/json" \
  --header "Authorization: Bearer $FUNDRAISEUP_API_KEY" \
  --header "Content-Type: application/json" \
  --data '{
    "campaign_id": "FUNCPJTZZQR",
    "amount": "25.00",
    "currency": "usd",
    "payment_method_id": "pm_1234567890",
    "supporter": {
      "first_name": "John",
      "last_name": "Doe",
      "email": "john@example.com"
    }
  }'

# Get single donation
curl --request GET \
  --url "https://api.fundraiseup.com/v1/donations/DFQLCFEP" \
  --header "Accept: application/json" \
  --header "Authorization: Bearer $FUNDRAISEUP_API_KEY"
```

---

## Testing

### Test Mode
- Generate API keys with "Test data" mode
- Test keys have `test_` prefix
- Test mode data doesn't affect live data or banking networks
- Use test Stripe Payment Methods for creating test donations

### URL Parameter for Testing
Add `fundraiseupLivemode=no` to any URL for testing without processing real donations

---

## Integration Patterns

### Historical Data Sync
1. Use `limit` parameter to fetch batches (recommended: 50-100)
2. Use `starting_after` with last record ID for next batch
3. Process batches sequentially
4. Implement error handling and retry logic

### Real-time Polling
1. Poll API at regular intervals (respect rate limits)
2. Use Events endpoint to track changes
3. Store last processed record ID
4. Use `starting_after` to get only new records

### Event-Based Integration
- Use Zapier for event triggers (FundraiseUp doesn't support direct webhooks)
- Configure Zapier to trigger on FundraiseUp events
- Trigger sync jobs in your system based on events

---

## Common Use Cases

1. **Processing Offline Donations**
   - Face-to-face fundraising
   - Direct mail donations
   - Telethon pledges
   - Event registrations

2. **CRM Integration**
   - Sync donation data to CRM (Salesforce, HubSpot, etc.)
   - Update supporter records
   - Track recurring plans
   - Generate reports

3. **Analytics and Reporting**
   - Export donation data for BI tools
   - Track campaign performance
   - Analyze donor behavior
   - Calculate lifetime value

4. **Donor Portal Integration**
   - Seamless authentication from custom portals
   - Direct access to recurring plan management
   - Single sign-on experience

---

## Security Best Practices

1. **API Key Management**
   - Store API keys in environment variables (never hardcode)
   - Use separate keys for different integrations
   - Rotate keys periodically
   - Revoke compromised keys immediately

2. **HTTPS Only**
   - All requests must use HTTPS
   - HTTP requests are rejected

3. **Data Validation**
   - Validate all input before sending to API
   - Sanitize user-provided data
   - Check response data before processing

4. **PCI Compliance**
   - Never handle raw card data in your application
   - Use Stripe Payment Methods API for card processing
   - Meet PCI DSS requirements (SAQ D for direct API integration)
   - Consider using Stripe Elements to reduce PCI scope

5. **Donor Portal Security**
   - Validate supporter ownership before generating access links
   - Use automatic redirects (never manual links)
   - Never share access links via email or public channels
   - Access links expire in 1 minute

---

## Limitations and Considerations

1. **Payment Methods:** Currently only credit cards are supported
2. **Updates:** Only allowed within 24 hours of creation, only for API-created records
3. **Bulk Operations:** No bulk update support
4. **Webhooks:** Direct webhooks not supported (use Zapier for events)
5. **Subaccounts:** Parent API keys cannot create donations for subaccounts
6. **Fee Calculations:** Fees may be 0 initially; use Events endpoint for finalized fees
7. **Address Validation:** API does not format or verify addresses
8. **Email Validation:** API does not verify email addresses
9. **Migration:** REST API is not a migration mechanism (use Migration service)

---

## Additional Resources

- Official Documentation: https://fundraiseup.com/docs/rest-api/
- API Resources: https://fundraiseup.com/docs/rest-api-resources/
- Donor Portal Integration: https://fundraiseup.com/docs/seamless-donor-portal/
- Support: https://fundraiseup.com/support/

---

## Troubleshooting

### Common Issues

**401 Unauthorized**
- Check API key is correct and active
- Verify Authorization header format
- Ensure API key has required permissions

**429 Rate Limit Exceeded**
- Implement exponential backoff
- Reduce request frequency
- Batch operations where possible

**400 Bad Request**
- Validate all required fields are present
- Check data types and formats
- Ensure currency codes are lowercase
- Verify amount format (decimal string)

**Fees Showing as 0**
- Fees are finalized asynchronously
- Use Events endpoint to get finalized fees
- Look for `donation.success` event

**Cannot Update Donation**
- Verify donation was created via API
- Ensure update is within 24 hours
- Check API key permissions

---

## Version Information
- API Version: v1
- Last Updated: February 2026
- Supported Payment Methods: Credit Card only

---

## 中文说明

# FundraiseUp API Skill

## 概述
本技能使 Claude 能够与 FundraiseUp REST API 交互，以处理捐赠、管理定期计划、检索支持者数据以及访问筹款分析。FundraiseUp 是一个数字筹款平台，允许非营利组织处理来自各种渠道的捐赠。

## 配置
所需环境变量：


```FUNDRAISEUP_API_KEY ```- API 密钥（例如 ```ABEDDDD_XSSSHwzZc98KR53CWQeWeclA```）

## 基础 URL
```
https://api.fundraiseup.com/v1
```

## 身份验证

### API 密钥生成
1. 转到 Dashboard > Settings > API keys
2. 点击 "Create API key"
3. 输入描述性名称
4. 选择数据模式：
   - **Live data**：用于生产环境
   - **Test data**：用于测试（密钥带有 `test_` 前缀）
5. 选择权限：
   - 检索捐赠数据
   - 创建新捐赠
   - 生成捐赠者门户访问链接
6. 安全地保存 API 密钥（仅显示一次）

### 身份验证标头
所有 API 请求必须包含带 Bearer 令牌的 `Authorization` 标头：

```bash
Authorization: Bearer YOUR_API_KEY
```

### 重要说明
- API 密钥的作用域限定于特定账户/子账户
- 父账户 API 密钥不能为子账户创建捐赠
- 只有组织管理员才能创建 API 密钥
- 切勿公开 API 密钥

## 速率限制
- **每秒 8 个请求**
- **每分钟 128 个请求**
- 为速率限制处理实现带指数退避的重试逻辑

## 必需的标头
```bash
Content-Type: application/json
Accept: application/json
Authorization: Bearer YOUR_API_KEY
```

---

## API 端点

### 1. 捐赠 (Donations)

#### 列出捐赠
**端点：** `GET /donations`

**描述：** 使用基于游标的分页检索所有捐赠。

**查询参数：**
- `limit`（可选）：每页记录数（1-100，默认值：10）
- `starting_after`（可选）：分页游标（捐赠 ID）
- `ending_before`（可选）：向后分页游标（捐赠 ID）
- 注意：`starting_after` 和 `ending_before` 互斥

**示例请求：**
```bash
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/donations?limit=50' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

**响应字段：**
- `id`：捐赠标识符
- `created_at`：ISO 8601 时间戳
- `livemode`：布尔值（live 为 true，test 为 false）
- `amount`：以所选货币计的捐赠金额
- `amount_in_default_currency`：以组织默认货币计的金额
- `currency`：三字母 ISO 代码（小写）
- `status`：捐赠状态（例如 succeeded、pending、failed）
- `campaign`：活动详情（id、code、name）
- `supporter`：支持者信息
- `recurring_plan`：定期计划详情（如适用）
- `designation`：基金/项目指定
- `tribute`：致敬信息（如提供）
- `custom_fields`：自定义字段值数组
- `processing_fee`：处理费详情
- `platform_fee`：平台费详情
- `fees_covered`：捐赠者承担的费用金额

---

#### 获取单个捐赠
**端点：** `GET /donations/{id}`

**描述：** 检索特定捐赠的详情。

**路径参数：**
- `id`（必需）：捐赠 ID

**示例请求：**
```bash
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/donations/DFQLCFEP' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

---

#### 创建捐赠
**端点：** `POST /donations`

**描述：** 创建一次性或定期捐赠。通过 API 创建的捐赠将以 "API" 作为捐赠来源。

**前提条件：**
- 已连接并激活到 FundraiseUp 的 Stripe 账户
- 具有基于资金支付方式的活动
- 具有 "create new donations" 权限的 API 密钥
- Stripe 支付方式 ID（通过 Stripe API 创建）
- 满足 PCI 合规要求

**请求正文：**
```json
{
  "campaign_id": "FUNCPJTZZQR",
  "amount": "25.00",
  "currency": "usd",
  "payment_method_id": "pm_1234567890abcdef",
  "supporter": {
    "first_name": "John",
    "last_name": "Doe",
    "email": "john.doe@example.com",
    "phone": "+1234567890",
    "mailing_address": {
      "line1": "123 Main St",
      "line2": "Apt 4B",
      "city": "New York",
      "region": "NY",
      "postal_code": "10001",
      "country": "us"
    }
  },
  "recurring_plan": {
    "frequency": "monthly"
  },
  "designation": [
    {
      "id": "EHHJ9R36"
    }
  ],
  "tribute": {
    "type": "in_honor_of",
    "honoree": "Jane Smith"
  },
  "comment": "Monthly donation for general fund",
  "anonymous": false,
  "custom_fields": [
    {
      "name": "referral_source",
      "value": "Email Campaign"
    }
  ]
}
```

**必需字段：**
- `campaign_id`：必须属于该账户并处于激活状态
- `amount`：十进制字符串（例如 USD 的 "9.99"、JPY 的 "200"），最低 $1 或等值
- `currency`：三字母 ISO 代码（小写）
- `payment_method_id`：Stripe 支付方式 ID
- `supporter.first_name`：最多 256 个字符
- `supporter.last_name`：最多 256 个字符
- `supporter.email`：有效的电子邮件地址（API 不验证）
- `supporter.phone`：最多 20 个字符（如果活动要求则必需）
- `supporter.mailing_address`：如果活动要求则必需

**可选字段：**
- `recurring_plan.frequency`：创建定期计划（"monthly"、"weekly"、"quarterly"、"yearly"、"daily"）
- `designation`：指定 ID 数组
- `tribute.type`："in_honor_of" 或 "in_memory_of"
- `tribute.honoree`：被致敬者的姓名
- `comment`：捐赠评论
- `anonymous`：布尔值（默认值：false）
- `custom_fields`：自定义字段对象数组

**示例请求：**
```bash
curl --request POST \
  --url 'https://api.fundraiseup.com/v1/donations' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}' \
  --header 'Content-Type: application/json' \
  --data '{
    "campaign_id": "FUNCPJTZZQR",
    "amount": "50.00",
    "currency": "usd",
    "payment_method_id": "pm_1234567890",
    "supporter": {
      "first_name": "Jane",
      "last_name": "Smith",
      "email": "jane@example.com"
    }
  }'
```

**重要说明：**
- 所有字符串参数都会被去除空格；空字符串转换为 null
- 地址和电子邮件不会被格式化或验证
- 目前仅支持信用卡支付
- 费用最初可能显示为 0，直到 Stripe 最终确定（使用 Events 端点获取最终费用）

---

#### 更新捐赠
**端点：** `PATCH /donations/{id}`

**描述：** 更新捐赠。仅允许在创建后 24 小时内更新，且仅适用于通过 API 创建的捐赠。

**路径参数：**
- `id`（必需）：捐赠 ID

**限制：**
- 只有通过 API 创建的捐赠才能更新
- 更新必须在创建后 24 小时内进行
- 不支持批量更新

---

### 2. 定期计划 (Recurring Plans)

#### 列出定期计划
**端点：** `GET /recurring_plans`

**描述：** 检索所有定期捐赠计划。

**查询参数：**
- `limit`（可选）：每页记录数（1-100）
- `starting_after`（可选）：分页游标
- `ending_before`（可选）：向后分页游标

**示例请求：**
```bash
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/recurring_plans?limit=50' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

**响应字段：**
- `id`：定期计划标识符
- `created_at`：ISO 8601 时间戳
- `frequency`："monthly"、"weekly"、"quarterly"、"yearly" 或 "daily"
- `amount`：定期捐赠金额
- `currency`：三字母 ISO 代码
- `status`：计划状态（active、paused、canceled）
- `next_installment_at`：下一次预定捐赠日期
- `ended_at`：结束日期（如已设置）
- `campaign`：关联的活动详情
- `supporter`：支持者信息

---

#### 获取单个定期计划
**端点：** `GET /recurring_plans/{id}`

**描述：** 检索特定定期计划的详情。

**路径参数：**
- `id`（必需）：定期计划 ID

**示例请求：**
```bash
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/recurring_plans/RVSHJNPJ' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

---

#### 更新定期计划
**端点：** `PATCH /recurring_plans/{id}`

**描述：** 更新定期计划。仅允许在创建后 24 小时内更新，且仅适用于通过 API 创建的计划。

---

### 3. 支持者 (Supporters)

#### 列出支持者
**端点：** `GET /supporters`

**描述：** 检索所有支持者/捐赠者。

**查询参数：**
- `limit`（可选）：每页记录数（1-100）
- `starting_after`（可选）：分页游标
- `ending_before`（可选）：向后分页游标

**示例请求：**
```bash
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/supporters?limit=50' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

**响应字段：**
- `id`：支持者标识符
- `created_at`：ISO 8601 时间戳
- `email`：电子邮件地址
- `first_name`：名
- `last_name`：姓
- `phone`：电话号码
- `mailing_address`：地址详情
- `mailing_list_subscribed`：布尔值
- `anonymous`：布尔值
- `employer`：雇主名称（如提供）

---

#### 获取单个支持者
**端点：** `GET /supporters/{id}`

**描述：** 检索特定支持者的详情。

**路径参数：**
- `id`（必需）：支持者 ID

**示例请求：**
```bash
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/supporters/SXXXXXXX' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

---

### 4. 事件 (Events)

#### 列出事件
**端点：** `GET /events`

**描述：** 检索捐赠、定期计划和支持者的审计日志事件。

**查询参数：**
- `limit`（可选）：每页记录数（1-100）
- `starting_after`（可选）：分页游标
- `ending_before`（可选）：向后分页游标

**示例请求：**
```bash
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/events?limit=50' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

**用例：**
- 跟踪费用何时最终确定（查找 `donation.success` 事件）
- 监控状态变化
- 用于合规的审计跟踪
- 集成调试

---

### 5. 活动 (Campaigns)

#### 列出活动
**端点：** `GET /campaigns`

**描述：** 检索所有活动。

**查询参数：**
- `limit`（可选）：每页记录数（1-100）
- `starting_after`（可选）：分页游标
- `ending_before`（可选）：向后分页游标

**示例请求：**
```bash
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/campaigns' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

**响应字段：**
- `id`：活动标识符
- `code`：活动代码
- `name`：活动名称
- `status`：活动状态

---

#### 获取单个活动
**端点：** `GET /campaigns/{id}`

**路径参数：**
- `id`（必需）：活动 ID

---

### 6. 指定 (Designations)

#### 列出指定
**端点：** `GET /designations`

**描述：** 检索所有基金/项目指定。

**示例请求：**
```bash
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/designations' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

---

### 7. 捐赠者门户访问 (Donor Portal Access)

#### 生成支持者门户链接
**端点：** `POST /donor_portal/access_links/supporters/{id}`

**描述：** 为支持者生成一个安全链接，使其无需登录即可访问其捐赠者门户。

**路径参数：**
- `id`（必需）：支持者 ID

**前提条件：**
- 启用了 "Generate Donor Portal access links" 权限的 API 密钥

**示例请求：**
```bash
curl --request POST \
  --url 'https://api.fundraiseup.com/v1/donor_portal/access_links/supporters/64b0ba9d9a19ea001fa3516a' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

**响应：**
```json
{
  "url": "https://yourorg.org/login/?auth=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**重要安全说明：**
- 链接仅在 **1 分钟内** 有效
- 仅应在捐赠者门户上下文中使用
- **切勿** 通过电子邮件、短信或公开渠道分享
- 提供对敏感数据的访问（支付方式、捐赠历史、收据）
- 在生成链接前验证支持者的所有权
- 实现自动重定向（不要求手动操作）

---

#### 生成定期计划门户链接
**端点：** `POST /donor_portal/access_links/recurring_plans/{id}`

**描述：** 为支持者生成一个链接，使其能在捐赠者门户中访问特定的定期计划。

**路径参数：**
- `id`（必需）：定期计划 ID

**可选查询参数：**
- `return_url`（可选）：管理定期计划后返回的 URL

**示例请求：**
```bash
curl --request POST \
  --url 'https://api.fundraiseup.com/v1/donor_portal/access_links/recurring_plans/RVSHJNPJ' \
  --header 'Accept: application/json' \
  --header 'Authorization: Bearer {{FUNDRAISEUP_API_KEY}}'
```

**响应：**
```json
{
  "url": "https://yourorg.org/login/?auth=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

---

## 分页最佳实践

所有列表端点都使用基于游标的分页：

1. **初始请求：** 设置 `limit` 参数（1-100）
2. **下一页：** 在 `starting_after` 中使用最后一项的 `id`
3. **上一页：** 在 `ending_before` 中使用第一项的 `id`
4. **排序：** 记录按创建日期排序（最新优先），然后按 ID 排序（Z 到 A）

**示例分页流程：**
```bash
# Page 1
GET /donations?limit=50

# Page 2 (use last donation ID from page 1)
GET /donations?limit=50&starting_after=LAST_DONATION_ID

# Previous page
GET /donations?limit=50&ending_before=FIRST_DONATION_ID
```

---

## 错误处理

### 标准 HTTP 响应代码
- `200 OK`：成功的 GET 请求
- `201 Created`：成功的 POST 请求
- `400 Bad Request`：无效的请求参数
- `401 Unauthorized`：缺失或无效的 API 密钥
- `403 Forbidden`：权限不足
- `404 Not Found`：未找到资源
- `429 Too Many Requests`：超出速率限制
- `500 Internal Server Error`：服务器错误

### 最佳实践
1. 为速率限制实现指数退避
2. 记录所有带请求详情的 API 错误
3. 在发送到 API 之前验证数据
4. 优雅地处理空值
5. 使用 Events 端点检查最终费用

---

## 代码示例

### Python 示例
```python
import requests
import os

API_KEY = os.environ.get('FUNDRAISEUP_API_KEY')
BASE_URL = 'https://api.fundraiseup.com/v1'

headers = {
    'Authorization': f'Bearer {API_KEY}',
    'Accept': 'application/json',
    'Content-Type': 'application/json'
}

# List donations
def get_donations(limit=50):
    url = f'{BASE_URL}/donations'
    params = {'limit': limit}
    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()
    return response.json()

# Create donation
def create_donation(campaign_id, amount, currency, payment_method_id, supporter):
    url = f'{BASE_URL}/donations'
    data = {
        'campaign_id': campaign_id,
        'amount': str(amount),
        'currency': currency,
        'payment_method_id': payment_method_id,
        'supporter': supporter
    }
    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status()
    return response.json()

# Get single donation
def get_donation(donation_id):
    url = f'{BASE_URL}/donations/{donation_id}'
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()
```

### Node.js 示例
```javascript
const axios = require('axios');

const API_KEY = process.env.FUNDRAISEUP_API_KEY;
const BASE_URL = 'https://api.fundraiseup.com/v1';

const headers = {
  'Authorization': `Bearer ${API_KEY}`,
  'Accept': 'application/json',
  'Content-Type': 'application/json'
};

// List donations
async function getDonations(limit = 50) {
  const response = await axios.get(`${BASE_URL}/donations`, {
    headers,
    params: { limit }
  });
  return response.data;
}

// Create donation
async function createDonation(campaignId, amount, currency, paymentMethodId, supporter) {
  const response = await axios.post(`${BASE_URL}/donations`, {
    campaign_id: campaignId,
    amount: amount.toString(),
    currency,
    payment_method_id: paymentMethodId,
    supporter
  }, { headers });
  return response.data;
}

// Get single donation
async function getDonation(donationId) {
  const response = await axios.get(`${BASE_URL}/donations/${donationId}`, { headers });
  return response.data;
}
```

### 带环境变量的 cURL 示例
```bash
# Set your API key as environment variable
export FUNDRAISEUP_API_KEY="your_api_key_here"

# List donations
curl --request GET \
  --url 'https://api.fundraiseup.com/v1/donations?limit=50' \
  --header "Accept: application/json" \
  --header "Authorization: Bearer $FUNDRAISEUP_API_KEY"

# Create donation
curl --request POST \
  --url 'https://api.fundraiseup.com/v1/donations' \
  --header "Accept: application/json" \
  --header "Authorization: Bearer $FUNDRAISEUP_API_KEY" \
  --header "Content-Type: application/json" \
  --data '{
    "campaign_id": "FUNCPJTZZQR",
    "amount": "25.00",
    "currency": "usd",
    "payment_method_id": "pm_1234567890",
    "supporter": {
      "first_name": "John",
      "last_name": "Doe",
      "email": "john@example.com"
    }
  }'

# Get single donation
curl --request GET \
  --url "https://api.fundraiseup.com/v1/donations/DFQLCFEP" \
  --header "Accept: application/json" \
  --header "Authorization: Bearer $FUNDRAISEUP_API_KEY"
```

---

## 测试

### 测试模式
- 生成 "Test data" 模式的 API 密钥
- 测试密钥带有 `test_` 前缀
- 测试模式数据不影响实时数据或银行网络
- 使用测试 Stripe 支付方式创建测试捐赠

### 用于测试的 URL 参数
将 `fundraiseupLivemode=no` 添加到任何 URL，即可在不处理真实捐赠的情况下进行测试

---

## 集成模式

### 历史数据同步
1. 使用 `limit` 参数批量获取（推荐：50-100）
2. 使用 `starting_after` 和最后一条记录 ID 获取下一批
3. 顺序处理批次
4. 实现错误处理和重试逻辑

### 实时轮询
1. 以固定间隔轮询 API（遵守速率限制）
2. 使用 Events 端点跟踪变化
3. 存储最后处理的记录 ID
4. 使用 `starting_after` 仅获取新记录

### 基于事件的集成
- 使用 Zapier 进行事件触发（FundraiseUp 不支持直接 webhook）
- 配置 Zapier 在 FundraiseUp 事件上触发
- 基于事件在你的系统中触发同步作业

---

## 常见用例

1. **处理线下捐赠**
   - 面对面筹款
   - 直邮捐赠
   - 电视马拉松认捐
   - 活动报名

2. **CRM 集成**
   - 将捐赠数据同步到 CRM（Salesforce、HubSpot 等）
   - 更新支持者记录
   - 跟踪定期计划
   - 生成报告

3. **分析和报告**
   - 为 BI 工具导出捐赠数据
   - 跟踪活动表现
   - 分析捐赠者行为
   - 计算生命周期价值

4. **捐赠者门户集成**
   - 来自自定义门户的无缝身份验证
   - 直接访问定期计划管理
   - 单点登录体验

---

## 安全最佳实践

1. **API 密钥管理**
   - 将 API 密钥存储在环境变量中（切勿硬编码）
   - 为不同集成使用单独的密钥
   - 定期轮换密钥
   - 立即吊销已泄露的密钥

2. **仅 HTTPS**
   - 所有请求必须使用 HTTPS
   - HTTP 请求会被拒绝

3. **数据验证**
   - 在发送到 API 之前验证所有输入
   - 清理用户提供的数据
   - 在处理之前检查响应数据

4. **PCI 合规**
   - 切勿在你的应用程序中处理原始卡数据
   - 使用 Stripe 支付方式 API 进行卡处理
   - 满足 PCI DSS 要求（直接 API 集成需 SAQ D）
   - 考虑使用 Stripe Elements 以减少 PCI 范围

5. **捐赠者门户安全**
   - 在生成访问链接前验证支持者的所有权
   - 使用自动重定向（切勿手动链接）
   - 切勿通过电子邮件或公开渠道分享访问链接
   - 访问链接在 1 分钟内过期

---

## 限制和注意事项

1. **支付方式：** 目前仅支持信用卡
2. **更新：** 仅允许在创建后 24 小时内进行，且仅适用于通过 API 创建的记录
3. **批量操作：** 不支持批量更新
4. **Webhook：** 不支持直接 webhook（使用 Zapier 处理事件）
5. **子账户：** 父 API 密钥不能为子账户创建捐赠
6. **费用计算：** 费用最初可能为 0；使用 Events 端点获取最终费用
7. **地址验证：** API 不格式化或验证地址
8. **电子邮件验证：** API 不验证电子邮件地址
9. **迁移：** REST API 不是迁移机制（使用 Migration 服务）

---

## 其他资源

- 官方文档：https://fundraiseup.com/docs/rest-api/
- API 资源：https://fundraiseup.com/docs/rest-api-resources/
- 捐赠者门户集成：https://fundraiseup.com/docs/seamless-donor-portal/
- 支持：https://fundraiseup.com/support/

---

## 故障排除

### 常见问题

**401 Unauthorized**
- 检查 API 密钥是否正确且处于激活状态
- 验证 Authorization 标头格式
- 确保 API 密钥具有所需权限

**429 Rate Limit Exceeded**
- 实现指数退避
- 降低请求频率
- 尽可能批量操作

**400 Bad Request**
- 验证所有必需字段是否存在
- 检查数据类型和格式
- 确保货币代码为小写
- 验证金额格式（十进制字符串）

**费用显示为 0**
- 费用是异步最终确定的
- 使用 Events 端点获取最终费用
- 查找 `donation.success` 事件

**无法更新捐赠**
- 验证捐赠是否通过 API 创建
- 确保更新在 24 小时内
- 检查 API 密钥权限

---

## 版本信息
- API 版本：v1
- 最后更新：2026 年 2 月
- 支持的支付方式：仅信用卡