---
name: amazon-product-api-skill
description: |
  此技能可帮助用户从亚马逊提取结构化产品列表，包括标题、ASIN、价格、评级和规格。当用户想要在亚马逊上搜索产品、查找最畅销的品牌产品、跟踪商品的价格变化、获取高评级类别列表、比较亚马逊上的不同品牌产品、提取亚马逊产品数据进行市场研究、查找特定语言或市场的产品、分析关键字的竞争对手定价、查找搜索词的特色产品、获取产品列表的材料或颜色等技术规格时，请使用此技能。
description_en: "This skill helps users extract structured product listings from Amazon, including title, ASIN, price, rating, and specifications. Use this skill when users want to search for products on Amazon, find best-selling brand products, track price changes for items, get highly rated category listings, compare different brand products on Amazon, extract Amazon product data for market research, find products in a specific language or marketplace, analyze competitor pricing for keywords, find featured products for search terms, or get technical specs like material or color for product listings."
description_ar: "تساعد هذه المهارة المستخدم على استخراج قوائم منتجات منظمة من Amazon، بما في ذلك العناوين وASIN والأسعار والتقييمات والمواصفات. استخدم هذه المهارة عندما يريد المستخدم البحث عن منتجات على Amazon، أو العثور على منتجات علامة تجارية الأكثر مبيعًا، أو تتبع تغيرات أسعار العناصر، أو الحصول على قوائم فئات عالية التقييم، أو مقارنة منتجات علامات تجارية مختلفة على Amazon، أو استخراج بيانات منتجات Amazon لبحوث السوق، أو العثور على منتجات بلغة أو سوق محددة، أو تحليل تسعير المنافسين لكلمة مفتاحية، أو العثور على المنتجات المميزة لمصطلح بحث، أو الحصول على مواصفات تقنية مثل المواد أو الألوان لقوائم المنتجات."
description_ms: "Kemahiran ini boleh membantu pengguna mengekstrak senarai produk berstruktur daripada Amazon, termasuk tajuk, ASIN, harga, penilaian dan spesifikasi. Gunakan Kemahiran ini apabila pengguna ingin mencari produk di Amazon, mencari produk jenama terlaris, menjejak perubahan harga item, mendapatkan senarai kategori berpenilaian tinggi, membandingkan produk jenama berbeza di Amazon, mengekstrak data produk Amazon untuk penyelidikan pasaran, mencari produk dalam bahasa atau pasaran tertentu, menganalisis harga pesaing bagi kata kunci, mencari produk pilihan bagi istilah carian, mendapatkan spesifikasi teknikal seperti bahan atau warna senarai produk."
description_vi: "Kỹ năng này giúp người dùng trích xuất danh sách sản phẩm có cấu trúc từ Amazon, bao gồm tiêu đề, ASIN, giá, xếp hạng và thông số kỹ thuật. Hãy dùng Kỹ năng này khi người dùng muốn tìm kiếm sản phẩm trên Amazon, tìm sản phẩm bán chạy của thương hiệu, theo dõi thay đổi giá hàng hóa, lấy danh sách danh mục xếp hạng cao, so sánh sản phẩm các thương hiệu khác nhau trên Amazon, trích xuất dữ liệu sản phẩm Amazon để nghiên cứu thị trường, tìm sản phẩm theo ngôn ngữ hoặc thị trường cụ thể, phân tích giá đối thủ theo từ khóa, tìm sản phẩm nổi bật cho từ khóa tìm kiếm, lấy thông số kỹ thuật như chất liệu hoặc màu sắc của danh sách sản phẩm."

---

# Amazon Product Search Skill

## 📖 Introduction
This skill utilizes BrowserAct's Amazon Product API template to extract structured product listings from Amazon search results. It provides detailed information including titles, ASINs, prices, ratings, and product specifications, enabling efficient market research and product monitoring without manual data collection.

## ✨ Features
1. **No Hallucinations, Reliable Data**: Uses a pre-defined workflow to ensure accurate data extraction without AI-generated errors.
2. **No CAPTCHA Challenges**: Built-in mechanisms bypass reCAPTCHA and other bot detection systems.
3. **Global Access, No Geo-fencing**: Overcomes IP restrictions to ensure stable access from any location.
4. **Fast Execution**: More efficient than general-purpose AI browser automation.
5. **Cost-Effective**: Reduces data acquisition costs compared to high-token consumption AI models.

## 🔑 API Key Workflow
Before running the skill, the `BROWSERACT_API_KEY` environment variable must be checked. If it is not set, do not proceed; instead, request the key from the user.
**Agent Instruction**:
> "Since you haven't configured the BrowserAct API Key yet, please go to the [BrowserAct Console](https://www.browseract.com/reception/integrations) to get your Key and provide it here."

## 🛠️ Input Parameters
The agent should configure the following parameters based on user requirements:

1. **KeyWords**
   - **Type**: `string`
   - **Description**: Search keywords used to find products on Amazon.
   - **Required**: Yes
   - **Example**: `laptop`, `wireless earbuds`

2. **Brand**
   - **Type**: `string`
   - **Description**: Filter products by brand name.
   - **Default**: `Apple`
   - **Example**: `Dell`, `Samsung`

3. **Maximum_number_of_page_turns**
   - **Type**: `number`
   - **Description**: Number of search result pages to paginate through.
   - **Default**: `1`

4. **language**
   - **Type**: `string`
   - **Description**: UI language for the Amazon browsing session.
   - **Default**: `en`
   - **Example**: `zh-CN`, `de`

## 🚀 Usage (Recommended)
The agent should execute the following script to get results in one command:

```bash
# Example Usage
python -u ./scripts/amazon_product_api.py "keywords" "brand" pages "language"
```

### ⏳ Progress Monitoring
Since this task involves automated browser operations, it may take a few minutes. The script outputs real-time timestamped status logs (e.g., `[14:30:05] Task Status: running`).
**Agent Note**:
- Monitor the terminal output while waiting for results.
- As long as new status logs are appearing, the task is running normally.
- Only consider retrying if the status remains unchanged for a long period or the script stops without output.

## 📊 Output Data Description
Upon success, the script parses and prints the structured product data from the API response, which includes:
- `product_title`: Full title of the product.
- `asin`: Amazon Standard Identification Number.
- `product_url`: URL of the Amazon product page.
- `brand`: Brand name.
- `price_current_amount`: Current price.
- `price_original_amount`: Original price (if applicable).
- `rating_average`: Average star rating.
- `rating_count`: Total number of ratings.
- `featured`: Badges like "Best Seller" or "Amazon's Choice".
- `color`, `material`, `style`: Product attributes (if available).

## ⚠️ Error Handling & Retry Mechanism
If an error occurs during execution, the agent should follow this logic:

1. **Check Output**:
   - If the output contains `"Invalid authorization"`, the API Key is invalid. **Do not retry**; ask the user to provide a valid key.
   - If the output does not contain `"Invalid authorization"` but the task fails (e.g., output starts with `Error:` or returns empty results), the agent should **automatically retry once**.

2. **Retry Limit**:
   - Automatic retry is limited to **once**. If it fails again, stop and report the error to the user.

## 🌟 Typical Use Cases
1. **Market Research**: Search for a specific product category to analyze top brands and pricing.
2. **Competitor Monitoring**: Track product listings and price changes for specific competitor brands.
3. **Product Catalog Enrichment**: Extract structured details like ASINs and specifications to build or update a product database.
4. **Rating Analysis**: Find high-rated products for specific keywords to identify market leaders.
5. **Localized Research**: Search Amazon in different languages to analyze international markets.
6. **Price Tracking**: Monitor current and original prices to identify discount trends.
7. **Brand Performance**: Evaluate the presence of a specific brand in search results across multiple pages.
8. **Attribute Extraction**: Gather technical specifications like material or color for a list of products.
9. **Lead Generation**: Identify popular products and their manufacturers for business outreach.
10. **Automated Data Feed**: Periodically pull Amazon search results into external BI tools or dashboards.
