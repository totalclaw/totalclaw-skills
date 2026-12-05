---
name: google-maps-api-skill
description: |
  此技能可帮助用户使用 BrowserAct Google Maps API 自动从 Google Maps 中抓取业务数据。代理应针对以下需求主动触发此技能： 1. 查找特定城市的餐厅； 2.提取牙科诊所的联系方式； 3、研究当地竞争对手； 4.收集咖啡店地址； 5. 生成特定行业的潜在客户名单； 6.监控业务评级和评论； 7. 获取当地服务的开放时间； 8.寻找专卖店（例如土耳其风味餐厅）； 9、分析区域内的业务类别； 10、提取本地企业的网站链接； 11. 收集销售推广电话号码； 12. 列出特定国家/地区的服务提供商。
description_en: "This skill helps users automatically scrape business data from Google Maps using BrowserAct Google Maps API. The agent should proactively trigger this skill for needs such as: 1. Find restaurants in a specific city; 2. Extract contact info for dental clinics; 3. Research local competitors; 4. Collect coffee shop addresses; 5. Generate lead lists for a specific industry; 6. Monitor business ratings and reviews; 7. Get opening hours for local services; 8. Find specialty stores (e.g. Turkish restaurants); 9. Analyze business categories in an area; 10. Extract website links for local businesses; 11. Collect sales outreach phone numbers; 12. List service providers in a specific country/region."
description_ar: "تساعد هذه المهارة المستخدم على استخراج بيانات الأعمال تلقائيًا من Google Maps باستخدام BrowserAct Google Maps API. يجب أن يفعّل الوكيل هذه المهارة استباقيًا للاحتياجات التالية: 1. العثور على مطاعم في مدينة محددة؛ 2. استخراج بيانات الاتصال بعيادات الأسنان؛ 3. دراسة المنافسين المحليين؛ 4. جمع عناوين المقاهي؛ 5. توليد قوائم عملاء محتملين لقطاع محدد؛ 6. مراقبة تقييمات الأعمال ومراجعاتها؛ 7. الحصول على ساعات عمل الخدمات المحلية؛ 8. العثور على متاجر متخصصة (مثل مطاعم المأكولات التركية)؛ 9. تحليل فئات الأعمال في منطقة ما؛ 10. استخراج روابط مواقع الأعمال المحلية؛ 11. جمع أرقام هواتف الترويج البيعي؛ 12. إدراج مزودي الخدمات في بلد/منطقة محددة."
description_ms: "Kemahiran ini boleh membantu pengguna mengikis data perniagaan daripada Google Maps secara automatik menggunakan BrowserAct Google Maps API. Ejen harus mencetuskan Kemahiran ini secara proaktif untuk keperluan berikut: 1. Mencari restoran di bandar tertentu; 2. Mengekstrak maklumat hubungan klinik pergigian; 3. Menyelidik pesaing tempatan; 4. Mengumpul alamat kedai kopi; 5. Menjana senarai prospek bagi industri tertentu; 6. Memantau penilaian dan ulasan perniagaan; 7. Mendapatkan waktu operasi perkhidmatan tempatan; 8. Mencari kedai khusus (contohnya restoran masakan Turki); 9. Menganalisis kategori perniagaan dalam sesuatu kawasan; 10. Mengekstrak pautan laman web perniagaan tempatan; 11. Mengumpul nombor telefon untuk promosi jualan; 12. Menyenaraikan penyedia perkhidmatan di negara/wilayah tertentu."
description_vi: "Kỹ năng này giúp người dùng tự động thu thập dữ liệu doanh nghiệp từ Google Maps bằng BrowserAct Google Maps API. Tác nhân nên chủ động kích hoạt Kỹ năng này cho các nhu cầu sau: 1. Tìm nhà hàng ở thành phố cụ thể; 2. Trích xuất thông tin liên hệ của phòng khám nha khoa; 3. Nghiên cứu đối thủ cạnh tranh địa phương; 4. Thu thập địa chỉ quán cà phê; 5. Tạo danh sách khách hàng tiềm năng theo ngành; 6. Theo dõi xếp hạng và đánh giá doanh nghiệp; 7. Lấy giờ mở cửa của dịch vụ địa phương; 8. Tìm cửa hàng chuyên doanh (ví dụ nhà hàng ẩm thực Thổ Nhĩ Kỳ); 9. Phân tích danh mục doanh nghiệp trong khu vực; 10. Trích xuất liên kết trang web của doanh nghiệp địa phương; 11. Thu thập số điện thoại khuyến mại bán hàng; 12. Liệt kê nhà cung cấp dịch vụ theo quốc gia/khu vực cụ thể."

---

# Google Maps Automation Scraper Skill

## 📖 Introduction
This skill leverages BrowserAct's Google Maps API template to provide a one-stop business data collection service. It extracts structured details directly from Google Maps, including business names, categories, contact info, ratings, and more. Simply provide the search keywords and location bias to get clean, actionable data.

## ✨ Features
1. **No Hallucinations, Stable & Precise Data Extraction**: Preset workflows avoid AI-generated hallucinations.
2. **No CAPTCHA Issues**: Built-in mechanisms bypass reCAPTCHA and other verification challenges.
3. **No IP Access Restrictions or Geo-fencing**: Overcomes regional IP limits for global access.
4. **Faster Execution**: Tasks run more quickly than pure AI-driven browser automation.
5. **High Cost-Effectiveness**: Significantly reduces data acquisition costs compared to high-token AI solutions.

## 🔑 API Key Setup
Before running, ensure the `BROWSERACT_API_KEY` environment variable is set. If missing, do not proceed; request the user to provide it.
**Agent must inform the user**:
> "Since you haven't configured the BrowserAct API Key, please go to the [BrowserAct Console](https://www.browseract.com/reception/integrations) to get your Key and provide it in this chat."

## 🛠️ Input Parameters
Configure the following parameters based on user requirements:

1. **keywords (Search Keywords)**
   - **Type**: `string`
   - **Description**: The query you would search for on Google Maps.
   - **Example**: `coffee shop`, `dental clinic`, `Turkish-style restaurant`

2. **language (UI Language)**
   - **Type**: `string`
   - **Description**: Defines the UI language and returned text language (e.g., en, zh-CN).
   - **Default**: `en`

3. **country (Country Bias)**
   - **Type**: `string`
   - **Description**: Specifies the country or region bias (e.g., us, gb, ca).
   - **Default**: `us`

## 🚀 How to Call
Execute the following script to get results in one command:

```bash
# Example call
python -u ./scripts/google_maps_api.py "keywords" "language" "country"
```

### ⏳ Execution Monitoring
As this involves automated browser operations, it may take several minutes. The script will output timestamped status logs (e.g., `[14:30:05] Task Status: running`).
**Agent Note**:
- Monitor the terminal output while waiting.
- New status logs mean the task is running; do not assume it is hung.
- Retry only if the status stops updating or the script exits without results.

## 📊 Output Data
Upon success, the script parses and prints the following fields from the API:
- `Title Name`: Official business name
- `Category_primary`: Main business category
- `Address`: Full street address
- `Phone number`: Contact phone number
- `Website link`: Official URL
- `Rating`: Average star rating
- `reviews_count`: Total number of reviews
- `business_status`: Operational status (e.g., operational)

## ⚠️ Error Handling & Retry
If an error occurs (network issues or task failure), follow this logic:

1. **Check Output**:
   - If it contains `"Invalid authorization"`, the API Key is invalid. **Do not retry**; ask the user for a correct Key.
   - Otherwise, if it starts with `Error:` or returns no results, **automatically retry once**.

2. **Retry Limit**:
   - Only one automatic retry. If it fails again, report the specific error to the user.

## 🌟 Typical Use Cases
1. **Lead Generation**: Find "SaaS companies" in "us" for sales outreach.
2. **Competitor Research**: Extract data on "coffee shops" in a specific neighborhood.
3. **Market Analysis**: Identify the density of "dental clinics" in a region.
4. **Contact Info Retrieval**: Get phone numbers and websites for "real estate agencies".
5. **Local Service Discovery**: Find "Turkish-style restaurants" with high ratings.
6. **Business Status Monitoring**: Check if specific stores are "operational".
7. **Directory Building**: Gather addresses and categories for a local business directory.
8. **Rating Benchmarking**: Compare ratings of various "luxury hotels".
9. **Global Scouting**: Research "tech startups" in different countries like "gb" or "au".
10. **Automated Data Sync**: Periodically pull local business data into a CRM.
