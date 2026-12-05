---
name: amazon-product-search-api-skill
description: |
  该技能旨在帮助用户自动从亚马逊搜索结果中提取产品数据。当用户提出以下请求时，代理应主动应用此技能： 1. 搜索与[关键字]相关的产品； 2. 查找【品牌】的畅销单品； 3. 监控亚马逊上的产品价格和供货情况； 4. 提取产品列表进行市场研究； 5. 收集产品评分和评论数量以进行竞争分析； 6. 查找最大数量为[number]的特定产品； 7. 使用[语言]搜索亚马逊以获取本地化结果； 8. 跟踪[品牌]产品的每月销售预估； 9. 收集产品目录的产品 URL 和标题； 10. 扫描亚马逊特定类别中的“Best Seller”标签； 11. 监控[品牌]商品的运输和交货信息； 12. 构建亚马逊搜索结果的结构化数据集。
description_en: >-
  This skill is designed to help users automatically extract product data from Amazon search results. The agent should proactively apply this skill when the user makes the following requests: 1. Search for products related to [keyword]; 2. Find best-selling items of [brand]; 3. Monitor product prices and availability on Amazon; 4. Extract product listings for market research; 5. Collect product ratings and review counts for competitive analysis; 6. Find specific products with a maximum count of [number]; 7. Search Amazon using [language] for localized results; 8. Track monthly sales estimates for [brand] products; 9. Collect product URL and titles for the product catalog; 10. Scan for "Best Seller" badges in a specific Amazon category; 11. Monitor shipping and delivery information for [brand] items; 12. Build a structured dataset of Amazon search results.
description_ar: >-
  تهدف هذه المهارة إلى مساعدة المستخدم على استخراج بيانات المنتجات تلقائيًا من نتائج بحث Amazon. ينبغي للوكيل تطبيق هذه المهارة تلقائيًا عندما يطلب المستخدم ما يلي: 1. البحث عن منتجات مرتبطة بـ[الكلمة المفتاحية]؛ 2. العثور على الأكثر مبيعًا لـ[العلامة التجارية]؛ 3. مراقبة أسعار المنتجات وتوفرها على Amazon؛ 4. استخراج قوائم المنتجات لبحوث السوق؛ 5. جمع تقييمات المنتجات وعدد المراجعات لتحليل المنافسة؛ 6. العثور على منتجات محددة بحد أقصى [number]؛ 7. البحث في Amazon بـ[اللغة] للحصول على نتائج محلية؛ 8. تتبع تقديرات المبيعات الشهرية لمنتجات [العلامة التجارية]؛ 9. جمع URL وعناوين المنتجات لكتالوج المنتجات؛ 10. فحص شارة "Best Seller" في فئة معينة على Amazon؛ 11. مراقبة معلومات الشحن والتسليم لمنتجات [العلامة التجارية]؛ 12. بناء مجموعة بيانات منظمة من نتائج بحث Amazon.
description_ms: >-
  Kemahiran ini bertujuan membantu pengguna mengekstrak data produk secara automatik daripada hasil carian Amazon. Apabila pengguna mengemukakan permintaan berikut, ejen hendaklah menggunakan Kemahiran ini secara proaktif: 1. Cari produk berkaitan [kata kunci]; 2. Cari item terlaris [jenama]; 3. Pantau harga dan ketersediaan produk di Amazon; 4. Ekstrak senarai produk untuk penyelidikan pasaran; 5. Kumpul penilaian produk dan bilangan ulasan untuk analisis persaingan; 6. Cari produk tertentu dengan bilangan maksimum [number]; 7. Cari di Amazon menggunakan [bahasa] untuk hasil setempat; 8. Jejaki anggaran jualan bulanan produk [jenama]; 9. Kumpul URL dan tajuk produk dalam katalog produk; 10. Imbas label "Best Seller" dalam kategori tertentu di Amazon; 11. Pantau maklumat penghantaran dan penghantaran item [jenama]; 12. Bina set data berstruktur hasil carian Amazon.
description_vi: >-
  Kỹ năng này nhằm giúp người dùng tự động trích xuất dữ liệu sản phẩm từ kết quả tìm kiếm Amazon. Khi người dùng đưa ra các yêu cầu sau, tác nhân nên chủ động áp dụng Kỹ năng này: 1. Tìm kiếm sản phẩm liên quan đến [từ khóa]; 2. Tìm sản phẩm bán chạy của [thương hiệu]; 3. Theo dõi giá và tình trạng hàng hóa trên Amazon; 4. Trích xuất danh sách sản phẩm để nghiên cứu thị trường; 5. Thu thập điểm đánh giá và số lượng nhận xét sản phẩm để phân tích cạnh tranh; 6. Tìm sản phẩm cụ thể với số lượng tối đa là [number]; 7. Tìm kiếm trên Amazon bằng [ngôn ngữ] để có kết quả bản địa hóa; 8. Theo dõi ước tính doanh số hàng tháng của sản phẩm [thương hiệu]; 9. Thu thập URL và tiêu đề sản phẩm của danh mục sản phẩm; 10. Quét nhãn "Best Seller" trong danh mục cụ thể trên Amazon; 11. Theo dõi thông tin vận chuyển và giao hàng của mặt hàng [thương hiệu]; 12. Xây dựng tập dữ liệu có cấu trúc từ kết quả tìm kiếm Amazon.

---

# Amazon Product Search Automation Skill

## 📖 Introduction
This skill provides a one-stop product data collection service through BrowserAct's Amazon Product Search API template. It directly extracts structured product results from Amazon search lists. Simply input search keywords, brand filters, and quantity limits to get clean, usable product data.

## ✨ Features
1. **No Hallucinations, Ensuring Stable and Accurate Data Extraction**: Preset workflows avoid AI generative hallucinations.
2. **No CAPTCHA Issues**: Built-in bypass mechanisms, no need to handle reCAPTCHA or other verification challenges.
3. **No IP Access Restrictions or Geofencing**: Breaks through regional IP restrictions to ensure stable global access.
4. **Faster Execution Speed**: Compared to pure AI-driven browser automation solutions, task execution is faster.
5. **High Cost-Efficiency**: Significantly reduces data acquisition costs compared to high-token-consuming AI solutions.

## 🔑 API Key Guidance
Before running, check the `BROWSERACT_API_KEY` environment variable. If it is not set, do not take other measures; instead, request and wait for the user to provide it.
**The Agent must inform the user at this point**:
> "Since you have not configured the BrowserAct API Key, please go to the [BrowserAct Console](https://www.browseract.com/reception/integrations) to get your Key and provide it to me in this dialog."

## 🛠️ Input Parameters Detail
When calling the script, the Agent should flexibly configure the following parameters based on user needs:

1. **KeyWords (Search Keywords)**
   - **Type**: `string`
   - **Description**: The keywords the user wants to search for on Amazon.
   - **Example**: `phone`, `wireless earbuds`, `laptop stand`

2. **Brand (Brand Filter)**
   - **Type**: `string`
   - **Description**: Filter products by brand name shown in the listing.
   - **Example**: `Apple`, `Samsung`, `Sony`

3. **Maximum_date (Maximum Products)**
   - **Type**: `number`
   - **Description**: The maximum number of products to extract across paginated search results.
   - **Default**: `50`

4. **language (UI Language)**
   - **Type**: `string`
   - **Description**: UI language for the Amazon browsing session.
   - **Options**: `en`, `de`, `fr`, `it`, `es`, `ja`, `zh-CN`, `zh-TW`
   - **Default**: `en`

## 🚀 Call Method (Recommended)
The Agent should execute the following independent script to achieve "one-line command for results":

```bash
# Example Call
python -u ./.cursor/skills/amazon-product-search-api-skill/scripts/amazon_product_search_api.py "Keywords" "Brand" Quantity "language"
```

### ⏳ Running Status Monitoring
Since this task involves automated browser operations, it may take a long time (several minutes). The script will **continuously output status logs with timestamps** while running (e.g., `[14:30:05] Task Status: running`).
**Agent Notes**:
- Keep an eye on the terminal output while waiting for the script to return results.
- As long as the terminal is outputting new status logs, the task is running normally; do not misjudge it as a deadlock or unresponsiveness.
- If the status remains unchanged for a long time or the script stops outputting without returning results, consider triggering a retry mechanism.

## 📊 Output Data Description
After successful execution, the script will parse and print results directly from the API response. Results include:
- `product_title`: Product name
- `product_url`: Detail page URL
- `rating_score`: Average star rating
- `review_count`: Total number of reviews
- `monthly_sales`: Estimated monthly sales (if available)
- `current_price`: Current selling price
- `list_price`: Original list price (if available)
- `delivery_info`: Delivery or fulfillment information
- `shipping_location`: Shipping origin or location
- `is_best_seller`: Whether marked as Best Seller
- `is_available`: Whether available for purchase

## ⚠️ Error Handling & Retry Mechanism
If an error is encountered during script execution (e.g., network fluctuations or task failure), the Agent should follow this logic:

1. **Check Output Content**:
   - If the output **contains** `"Invalid authorization"`, the API Key is invalid or expired. **Do not retry**; instead, guide the user to recheck and provide the correct API Key.
   - If the output **does not contain** `"Invalid authorization"` but the task fails (e.g., output starts with `Error:` or returns empty results), the Agent should **automatically try to re-execute** the script once.

2. **Retry Limit**:
   - Automatic retry is limited to **once**. If the second attempt still fails, stop retrying and report the specific error information to the user.

## 🌟 Typical Use Cases
1. **Market Research**: Search for "wireless earbuds" from "Sony" to analyze the current market.
2. **Competitive Monitoring**: Track "Samsung" phone prices and availability on Amazon.
3. **Catalog Discovery**: Gather product titles and URLs for a new product catalog in the "laptop stand" category.
4. **Localized Analysis**: Search Amazon in "ja" (Japanese) to understand products available in the Japan region.
5. **Best Seller Tracking**: Identify products marked as "Best Seller" for a specific brand.
6. **Pricing Intelligence**: Compare `current_price` and `list_price` to monitor discounts.
7. **Sales Trend Estimation**: Use `monthly_sales` data to estimate market demand for certain items.
8. **Shipping Efficiency Study**: Analyze `delivery_info` and `shipping_location` for various brands.
9. **Large-scale Data Extraction**: Collect up to 100 products for a comprehensive dataset.
10. **Product Availability Check**: Verify if specific brand products are currently `is_available` for purchase.
