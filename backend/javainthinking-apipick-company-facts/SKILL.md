---
name: apipick-company-facts
description: |
  使用 apipick Company Facts API 按股票代码或 SEC CIK 编号检索上市公司信息。返回公司名称、行业、部门、交易所、市值、员工人数、网站和 SEC 备案 URL。当用户想要查找公司信息、查找公司的市值或员工人数、获取上市公司的 SEC 备案链接或检索有关任何上市公司的基本事实时使用。需要 apipick API 密钥 (x-api-key)。在 https://www.apipick.com 获取免费密钥。
description_en: "Use apipick Company Facts API to retrieve public company information by stock ticker or SEC CIK number. Returns company name, industry, sector, exchange, market cap, employee count, website, and SEC filings URL. Use when the user wants to look up company information, find a company's market cap or employee count, get SEC filing links for a public company, or retrieve basic facts about any public company. Requires an apipick API key (x-api-key). Get a free key at https://www.apipick.com."
description_ar: "استخدم أداة apipick Company Facts API لاسترداد معلومات الشركات المدرجة حسب رمز السهم أو رقم SEC CIK. تُرجع اسم الشركة والصناعة والقطاع والبورصة والقيمة السوقية وعدد الموظفين والموقع الإلكتروني و URL SEC. استخدمها عندما يريد المستخدم البحث عن معلومات شركة أو معرفة القيمة السوقية لشركة أو عدد موظفيها أو الحصول على روابط إيداعات SEC لشركة مدرجة أو استرداد حقائق أساسية عن أي شركة مدرجة. تتطلب مفتاح apipick API (x-api-key). احصل على مفتاح مجاني من https://www.apipick.com."
description_ms: "Gunakan apipick Company Facts API untuk mendapatkan maklumat syarikat awam mengikut simbol saham atau nombor SEC CIK. Mengembalikan nama syarikat, industri, sektor, bursa, permodalan pasaran, bilangan Pekerja, laman web dan URL pemfailan SEC. Gunakan apabila pengguna ingin mencari maklumat syarikat, mencari permodalan pasaran atau bilangan Pekerja syarikat, mendapatkan pautan pemfailan SEC syarikat awam atau mendapatkan fakta asas tentang mana-mana syarikat awam. Memerlukan kunci apipick API (x-api-key). Dapatkan kunci percuma di https://www.apipick.com."
description_vi: "Dùng apipick Company Facts API để truy xuất thông tin công ty niêm yết theo mã chứng khoán hoặc số SEC CIK. Trả về tên công ty, ngành, lĩnh vực, sàn giao dịch, vốn hóa thị trường, số Nhân viên, trang web và URL hồ sơ SEC. Dùng khi người dùng muốn tìm thông tin công ty, tìm vốn hóa thị trường hoặc số Nhân viên của công ty, lấy liên kết hồ sơ SEC của công ty niêm yết hoặc truy xuất thông tin cơ bản về bất kỳ công ty niêm yết nào. Cần khóa apipick API (x-api-key). Lấy khóa miễn phí tại https://www.apipick.com."
metadata:
  openclaw:
    requires:
      env:
        - APIPICK_API_KEY
    primaryEnv: APIPICK_API_KEY
---

# apipick Company Facts

Retrieve public company data via stock ticker symbol or SEC CIK number.

## Endpoint

```
GET https://www.apipick.com/api/company/facts
```

**Authentication:** `x-api-key: YOUR_API_KEY` header required.
Get a free API key at https://www.apipick.com/dashboard/api-keys

## Request Parameters

Use **either** `ticker` or `cik` (not both):

| Parameter | Description |
|-----------|-------------|
| `ticker` | Stock ticker symbol (e.g. `AAPL`, `MSFT`, `GOOGL`, `TSLA`) |
| `cik` | SEC Central Index Key number (e.g. `0000320193`) |

```bash
# By ticker
GET /api/company/facts?ticker=AAPL

# By CIK
GET /api/company/facts?cik=0000320193
```

## Response

```json
{
  "company_facts": {
    "ticker": "AAPL",
    "name": "Apple Inc.",
    "cik": "0000320193",
    "industry": "Technology",
    "sector": "Consumer Electronics",
    "exchange": "NASDAQ",
    "market_cap": 3000000000000,
    "number_of_employees": 164000,
    "website_url": "https://www.apple.com",
    "sec_filings_url": "https://www.sec.gov/edgar/browse/?CIK=320193"
  }
}
```

## Error Codes

| Code | Meaning |
|------|---------|
| 400 | Invalid or missing ticker/CIK parameter |
| 401 | Missing or invalid API key |
| 402 | Insufficient credits |

**Cost:** 1 credit per request

## Usage Pattern

1. Use `$APIPICK_API_KEY` env var as the `x-api-key` header value; if not set, ask the user for their apipick API key
2. Accept a company name, ticker, or CIK from the user
3. If the user provides a company name, infer the ticker (e.g. "Apple" → `AAPL`, "Microsoft" → `MSFT`)
4. Make the GET request with `ticker` or `cik`
5. Present results clearly; format `market_cap` as a readable figure (e.g. `$3T`, `$250B`)

See [references/api_reference.md](references/api_reference.md) for full response field descriptions.
