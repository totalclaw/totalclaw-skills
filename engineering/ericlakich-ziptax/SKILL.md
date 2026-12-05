---
name: ziptax-sales-tax
description: |
  使用 ZipTax API 查找美国销售税率。当用户询问销售税率时使用，
  美国地址/邮政编码/坐标、运费或服务应税性的税务计算，
  司法管辖区级别的税收明细、使用税与销售税或需要整合销售税
  数据到应用程序中。还处理帐户使用指标和产品应税代码 (TIC)。
  支持 12,000 多个司法管辖区的地址级（门级）、纬度/经度和邮政编码查找。
description_en: "Use ZipTax API to look up US sales tax rates. Use when users ask about sales tax rates, tax calculations for US addresses/ZIP codes/coordinates, shipping or service taxability, jurisdiction-level tax breakdowns, use tax vs. sales tax, or need to integrate sales tax data into an application. Also handles account usage metrics and product taxability codes (TIC). Supports address-level (door-level), latitude/longitude, and ZIP code lookups across 12,000+ jurisdictions."
description_ar: "استخدم ZipTax API للبحث عن معدلات ضريبة المبيعات الأمريكية. استخدمه عندما يسأل المستخدم عن معدلات ضريبة المبيعات، أو حساب الضريبة لعنوان/رمز بريدي/إحداثيات أمريكية، أو خضوع الشحن أو الخدمة للضريبة، أو تفصيل الضريبة على مستوى الولاية القضائية، أو ضريبة الاستخدام مقابل ضريبة المبيعات، أو عندما تحتاج إلى دمج بيانات ضريبة المبيعات في التطبيقات. يتعامل أيضًا مع مقاييس استخدام الحساب ورموز المنتجات الخاضعة للضريبة (TIC). يدعم البحث على مستوى العنوان (مستوى الباب) وخط العرض/الطول والرمز البريدي في أكثر من 12,000 ولاية قضائية."
description_ms: "Gunakan ZipTax API untuk mencari kadar cukai jualan AS. Gunakan apabila pengguna bertanya tentang kadar cukai jualan, pengiraan cukai untuk alamat/poskod/koordinat AS, penghantaran atau kebolehcukaan perkhidmatan, pecahan cukai peringkat bidang kuasa, cukai penggunaan berbanding cukai jualan, atau perlu menyepadukan data cukai jualan ke dalam aplikasi. Turut mengendalikan metrik penggunaan akaun dan Kod Boleh Cukai Produk (TIC). Menyokong carian peringkat alamat (peringkat pintu), latitud/longitud dan poskod di lebih 12,000 bidang kuasa."
description_vi: "Sử dụng ZipTax API để tra cứu thuế suất bán hàng tại Hoa Kỳ. Dùng khi người dùng hỏi về thuế suất bán hàng, tính thuế cho địa chỉ/mã ZIP/tọa độ Hoa Kỳ, phí vận chuyển hoặc tính chịu thuế của dịch vụ, phân tích thuế ở cấp khu vực tài phán, thuế sử dụng so với thuế bán hàng hoặc cần tích hợp dữ liệu thuế bán hàng vào ứng dụng. Cũng xử lý số liệu sử dụng tài khoản và mã chịu thuế sản phẩm (TIC). Hỗ trợ tra cứu ở cấp địa chỉ (cấp cửa), vĩ độ/kinh độ và mã ZIP trên hơn 12.000 khu vực tài phán."

---

# ZipTax Sales Tax Lookup

## Setup

Set `ZIPTAX_API_KEY` env variable with your API key from https://platform.zip.tax (DEVELOP > API Keys).
Free tier gives 100 calls/month. **Never share your API key publicly.**

## Quick Start

### Address Lookup (most accurate)
```bash
curl -s "https://api.zip-tax.com/request/v60?address=200+Spectrum+Center+Drive+Irvine+CA+92618" \
  -H "X-API-KEY: $ZIPTAX_API_KEY"
```

### Postal Code Lookup
```bash
curl -s "https://api.zip-tax.com/request/v60?postalcode=92618" \
  -H "X-API-KEY: $ZIPTAX_API_KEY"
```

### Lat/Lng Lookup
```bash
curl -s "https://api.zip-tax.com/request/v60?lat=33.6525&lng=-117.7479" \
  -H "X-API-KEY: $ZIPTAX_API_KEY"
```

## Workflow

1. Determine lookup type: address (best), lat/lng, or postal code
2. Use **v60** (latest) for full jurisdiction breakdowns; use v10 for simple combined rate
3. Make GET request to `https://api.zip-tax.com/request/v60` with auth header
4. Check `metadata.response.code` — 100 means success
5. Read `taxSummaries[0].rate` for total sales tax rate
6. Read `baseRates` array for state/county/city/district breakdown
7. Check `service.taxable` and `shipping.taxable` for service/freight taxability

## Key Points

- **Address > Postal code**: Address gives one exact result; postal code returns all rates in that ZIP
- **Auth**: Header `X-API-KEY` or query param `key`
- **Rate format**: Decimal (0.0775 = 7.75%)
- **Response code 100** = success; check `metadata.response.code`
- **Metrics endpoint** (`/account/metrics`) does not count against quota

## Bundled Resources

- **`scripts/lookup.sh`** — CLI wrapper for quick lookups. Run with `--address`, `--lat`/`--lng`, `--postalcode`, or `--metrics`
- **`references/api-reference.md`** — Full API reference with all endpoints, response schemas, code samples, response codes, and SDK links. Read when you need endpoint details or response field definitions.
