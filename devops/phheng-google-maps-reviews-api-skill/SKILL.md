---
name: google-maps-reviews-api-skill
description: |
  该技能旨在帮助用户通过 Google Maps Reviews API 自动从 Google Maps 中提取评论。当用户提出以下请求时，代理应主动应用此技能： 1. 查找本地企业的评论（例如咖啡店、诊所）； 2. 监控特定品牌或地点的客户反馈； 3. 分析竞争对手的评论情绪； 4. 提取连锁商店或服务的评论； 5. 追踪当地餐厅的声誉； 6. 收集特定场地的用户评价； 7、对当地商家的服务质量进行市场调查； 8. 监控新零售地点的评论； 9.收集有关公共景点或公园的反馈； 10. 确定特定服务提供商的常见投诉； 11. 研究城市中评价最好的地方； 12. 分析特定行业评论中反复出现的主题。
description_en: "This skill is designed to help users automatically extract reviews from Google Maps via Google Maps Reviews API. The agent should proactively apply this skill when the user makes the following requests: 1. Find reviews of local businesses (e.g., coffee shops, clinics); 2. Monitor customer feedback for a specific brand or location; 3. Analyze review sentiment of competitors; 4. Extract reviews of chain stores or services; 5. Track the reputation of local restaurants; 6. Collect user reviews of a specific venue; 7. Conduct market research on service quality of local merchants; 8. Monitor reviews of new retail locations; 9. Collect feedback about public attractions or parks; 10. Identify common complaints about a specific service provider; 11. Research the best-rated places in a city; 12. Analyze recurring themes in reviews of a specific industry."
description_ar: "تهدف هذه المهارة إلى مساعدة المستخدم على استخراج المراجعات تلقائيًا من Google Maps عبر API لمراجعات Google Maps. ينبغي للوكيل تطبيق هذه المهارة تلقائيًا عندما يطلب المستخدم ما يلي: 1. العثور على مراجعات الأعمال المحلية (مثل مقهى أو عيادة)؛ 2. مراقبة ملاحظات العملاء حول علامة تجارية أو موقع معيّن؛ 3. تحليل مشاعر مراجعات المنافسين؛ 4. استخراج مراجعات سلاسل المتاجر أو الخدمات؛ 5. تتبع سمعة المطاعم المحلية؛ 6. جمع تقييمات المستخدمين لموقع معيّن؛ 7. إجراء بحوث سوق حول جودة خدمة التجار المحليين؛ 8. مراقبة مراجعات مواقع التجزئة الجديدة؛ 9. جمع الملاحظات حول المعالم العامة أو الحدائق؛ 10. تحديد الشكاوى الشائعة لمزوّد خدمة معيّن؛ 11. دراسة أفضل الأماكن تقييمًا في المدينة؛ 12. تحليل الموضوعات المتكررة في مراجعات قطاع معيّن."
description_ms: "Kemahiran ini bertujuan membantu pengguna mengekstrak ulasan secara automatik daripada Google Maps melalui Google Maps Reviews API. Apabila pengguna mengemukakan permintaan berikut, ejen hendaklah menggunakan Kemahiran ini secara proaktif: 1. Cari ulasan perniagaan tempatan (contohnya kedai kopi, klinik); 2. Pantau maklum balas pelanggan bagi jenama atau lokasi tertentu; 3. Analisis sentimen ulasan pesaing; 4. Ekstrak ulasan rangkaian kedai atau perkhidmatan; 5. Jejaki reputasi restoran tempatan; 6. Kumpul ulasan pengguna bagi premis tertentu; 7. Jalankan penyelidikan pasaran tentang kualiti perkhidmatan peniaga tempatan; 8. Pantau ulasan lokasi runcit baharu; 9. Kumpul maklum balas tentang tarikan atau taman awam; 10. Kenal pasti aduan biasa bagi penyedia perkhidmatan tertentu; 11. Kaji tempat paling tinggi penilaian di bandar; 12. Analisis tema berulang dalam ulasan industri tertentu."
description_vi: "Kỹ năng này nhằm giúp người dùng tự động trích xuất đánh giá từ Google Maps thông qua Google Maps Reviews API. Khi người dùng đưa ra các yêu cầu sau, tác nhân nên chủ động áp dụng Kỹ năng này: 1. Tìm đánh giá của doanh nghiệp địa phương (ví dụ quán cà phê, phòng khám); 2. Theo dõi phản hồi khách hàng về thương hiệu hoặc địa điểm cụ thể; 3. Phân tích cảm xúc đánh giá của đối thủ cạnh tranh; 4. Trích xuất đánh giá của chuỗi cửa hàng hoặc dịch vụ; 5. Theo dõi danh tiếng của nhà hàng địa phương; 6. Thu thập đánh giá người dùng về địa điểm cụ thể; 7. Khảo sát thị trường về chất lượng dịch vụ của doanh nghiệp địa phương; 8. Theo dõi đánh giá về địa điểm bán lẻ mới; 9. Thu thập phản hồi về điểm tham quan hoặc công viên công cộng; 10. Xác định khiếu nại phổ biến về nhà cung cấp dịch vụ cụ thể; 11. Nghiên cứu những nơi được đánh giá tốt nhất trong thành phố; 12. Phân tích các chủ đề lặp lại trong đánh giá của ngành cụ thể."

---

# Google Maps Reviews Automation Skill

## 📖 Introduction
This skill provides a one-stop review collection service using BrowserAct's Google Maps Reviews API template. It can extract structured review data directly from Google Maps search results. Simply provide the search keywords, language, and country to get clean, usable review data.

## ✨ Capability Features
1. **No Hallucination, Precision Data Extraction**: Uses preset workflows to avoid AI-generated hallucinations.
2. **No CAPTCHA Issues**: Built-in mechanisms to bypass reCAPTCHA or other verification challenges.
3. **No IP Restrictions or Geo-fencing**: Breaks through regional IP limits to ensure stable access worldwide.
4. **Agile Execution**: Faster task execution compared to pure AI-driven browser automation solutions.
5. **High Cost-Effectiveness**: Significantly reduces data acquisition costs compared to high-token-consumption AI solutions.

## 🔑 API Key Guidance
Before running, check the `BROWSERACT_API_KEY` environment variable. If not set, do not take other measures; instead, request the user to provide it.
**Agent must inform the user**:
> "Since you haven't configured the BrowserAct API Key, please go to the [BrowserAct Console](https://www.browseract.com/reception/integrations) to get your Key and provide it to me in this chat."

## 🛠️ Input Parameters Details
The Agent should flexibly configure the following parameters when calling the script:

1. **KeyWords (Search Keywords)**
   - **Type**: `string`
   - **Description**: The query used to find places on Google Maps (e.g., business names, categories).
   - **Example**: `coffee shop`, `dental clinic`, `Tesla showroom`

2. **language (Language)**
   - **Type**: `string`
   - **Description**: Sets the UI language and the language of the returned text.
   - **Supported values**: `en`, `zh-CN`, `es`, `fr`, etc.
   - **Default**: `en`

3. **country (Country)**
   - **Type**: `string`
   - **Description**: Country or region bias for search results.
   - **Supported values**: `us`, `gb`, `ca`, `au`, `jp`, etc.
   - **Default**: `us`

## 🚀 Invocation Method (Recommended)
The Agent should execute the following script to get results:

```bash
# Example call
python -u ./.cursor/skills/google-maps-reviews-api-skill/scripts/google_maps_reviews_api.py "Keywords" "Language" "Country"
```

### ⏳ Running Status Monitoring
Since this task involves automated browser operations, it may take several minutes. The script will continuously output status logs with timestamps (e.g., `[14:30:05] Task Status: running`).
**Agent Notes**:
- Stay focused on the terminal output while waiting for results.
- As long as the terminal is outputting new status logs, the task is running normally; do not misjudge it as hung or non-responsive.
- If the status remains unchanged for a long time or the script stops outputting without returning results, consider a retry.

## 📊 Output Data Description
After successful execution, the script parses and prints results from the API response:
- `author_name`: Display name of the reviewer
- `author_profile_url`: Profile URL of the reviewer
- `rating`: Star rating
- `text`: Review text content
- `comment_date`: Human-readable date
- `likes_count`: Number of likes
- `author_image_url`: Reviewer's avatar URL

## ⚠️ Exception Handling & Retry Mechanism
If an error occurs (e.g., network fluctuations or task failure), follow this logic:

1. **Check Output Content**:
   - If output contains `"Invalid authorization"`, the API Key is invalid or expired. **Do not retry**; guide the user to provide a correct Key.
   - If output does not contain `"Invalid authorization"` but the task fails (e.g., output starts with `Error:` or returns empty results), the Agent should **automatically try to re-run the script once**.

2. **Retry Limit**:
   - Automatic retry is limited to **once**. If the second attempt fails, stop and report the error to the user.

## 🌟 Typical Use Cases
1. **Local Business Analysis**: Find reviews for cafes or clinics in a specific area.
2. **Reputation Monitoring**: Track feedback for a specific brand location.
3. **Competitive Benchmarking**: Analyze reviews of competitor stores.
4. **Sentiment Analysis**: Gather review text for emotion and topic modeling.
5. **Market Research**: Evaluate service quality across different regions.
6. **Lead Qualification**: Use review data to identify high-quality service providers.
7. **Customer Insight**: Understand recurring complaints or praises.
8. **Venue Research**: Collect testimonials for parks, museums, or attractions.
9. **Retail Monitoring**: Gather feedback for newly opened stores.
10. **Service Quality Audit**: Analyze ratings and comments for a specific service chain.
