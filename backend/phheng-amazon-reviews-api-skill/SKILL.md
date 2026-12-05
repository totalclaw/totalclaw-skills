---
name: amazon-reviews-api-skill
description: |
  该技能可帮助用户通过亚马逊评论 API 自动提取亚马逊产品评论。当用户表达以下需求时，代理应主动应用此技能： 1. 获取带有 ASIN B07TS6R1SF 的亚马逊产品评论； 2. 分析客户对特定亚马逊商品的反馈； 3. 获取竞品的评分和评论； 4. 跟踪近期亚马逊评论的情绪； 5. 提取经过验证的购买评论以进行质量评估； 6. 总结亚马逊产品页面的用户体验； 7、通过客户评论监控产品性能； 8. 收集审稿人资料和链接以进行市场研究； 9. 收集评论标题和描述以进行内容分析； 10.无需登录即可抓取亚马逊评论。
description_en: "This skill helps users automatically extract Amazon product reviews via the Amazon Reviews API. The agent should proactively apply this skill when the user expresses the following needs: 1. Get Amazon product reviews with ASIN B07TS6R1SF; 2. Analyze customer feedback on a specific Amazon item; 3. Get competitor ratings and reviews; 4. Track sentiment of recent Amazon reviews; 5. Extract verified purchase reviews for quality assessment; 6. Summarize user experience on Amazon product pages; 7. Monitor product performance through customer reviews; 8. Collect reviewer profiles and links for market research; 9. Collect review titles and descriptions for content analysis; 10. Scrape Amazon reviews without login."
description_ar: "تساعد هذه المهارة المستخدم على استخراج مراجعات منتجات Amazon تلقائيًا عبر API لمراجعات Amazon. ينبغي للوكيل تطبيق هذه المهارة تلقائيًا عندما يعبّر المستخدم عن الحاجات التالية: 1. جلب مراجعات منتج Amazon بالمعرّف ASIN B07TS6R1SF؛ 2. تحليل ملاحظات العملاء حول منتج Amazon معيّن؛ 3. جلب تقييمات ومراجعات المنافسين؛ 4. تتبع مشاعر مراجعات Amazon الحديثة؛ 5. استخراج مراجعات الشراء الموثّقة لتقييم الجودة؛ 6. تلخيص تجربة المستخدم في صفحة منتج Amazon؛ 7. مراقبة أداء المنتج عبر مراجعات العملاء؛ 8. جمع ملفات المراجعين وروابطهم لبحوث السوق؛ 9. جمع عناوين المراجعات ووصفها لتحليل المحتوى؛ 10. كشط مراجعات Amazon دون تسجيل الدخول."
description_ms: "Kemahiran ini membantu pengguna mengekstrak ulasan produk Amazon secara automatik melalui ulasan Amazon API. Apabila pengguna menyatakan keperluan berikut, ejen hendaklah menggunakan Kemahiran ini secara proaktif: 1. Dapatkan ulasan produk Amazon dengan ASIN B07TS6R1SF; 2. Analisis maklum balas pelanggan terhadap produk Amazon tertentu; 3. Dapatkan penilaian dan ulasan pesaing; 4. Jejaki sentimen ulasan Amazon terkini; 5. Ekstrak ulasan pembelian yang disahkan untuk penilaian kualiti; 6. Ringkaskan pengalaman pengguna halaman produk Amazon; 7. Pantau prestasi produk melalui ulasan pelanggan; 8. Kumpul profil dan pautan pengulas untuk penyelidikan pasaran; 9. Kumpul tajuk dan penerangan ulasan untuk analisis kandungan; 10. Kikis ulasan Amazon tanpa perlu log masuk."
description_vi: "Kỹ năng này giúp người dùng tự động trích xuất đánh giá sản phẩm Amazon thông qua đánh giá Amazon API. Khi người dùng thể hiện các nhu cầu sau, tác nhân nên chủ động áp dụng Kỹ năng này: 1. Lấy đánh giá sản phẩm Amazon có ASIN B07TS6R1SF; 2. Phân tích phản hồi của khách hàng về một mặt hàng Amazon cụ thể; 3. Lấy điểm đánh giá và nhận xét của đối thủ cạnh tranh; 4. Theo dõi cảm xúc của các đánh giá Amazon gần đây; 5. Trích xuất các đánh giá đã xác minh mua hàng để đánh giá chất lượng; 6. Tóm tắt trải nghiệm người dùng trên trang sản phẩm Amazon; 7. Giám sát hiệu suất sản phẩm qua đánh giá khách hàng; 8. Thu thập hồ sơ và liên kết của người đánh giá để nghiên cứu thị trường; 9. Thu thập tiêu đề và mô tả đánh giá để phân tích nội dung; 10. Thu thập đánh giá Amazon mà không cần đăng nhập."

---

# Amazon Reviews Automation Extraction Skill

## 📖 Introduction
This skill provides a one-stop Amazon review collection service through BrowserAct's Amazon Reviews API template. It can directly extract structured review results from Amazon product pages. By simply providing an ASIN, you can get clean, usable review data without building crawler scripts or requiring an Amazon account login.

## ✨ Features
1. **No Hallucination, Ensuring Stable and Accurate Extraction**: Preset workflows avoid AI-generated hallucinations.
2. **No Anti-Bot Issues**: Built-in mechanisms bypass reCAPTCHA and other verification challenges.
3. **No IP Restrictions or Geofencing**: Breaks through regional IP limits to ensure stable global access.
4. **Agile Execution**: Tasks run faster than pure AI-driven browser automation solutions.
5. **High Cost-Efficiency**: Significantly reduces data acquisition costs compared to token-heavy AI schemes.

## 🔑 API Key Setup Flow
Before running, you must check for the `BROWSERACT_API_KEY` environment variable. If it's not set, do not take other actions; instead, request and wait for the user to provide it.
**Agent must inform the user**:
> "Since you haven't configured the BrowserAct API Key, please go to the [BrowserAct Console](https://www.browseract.com/reception/integrations) to get your Key and provide it to me here."

## 🛠️ Input Parameters
When calling the script, the Agent should flexibly configure parameters based on user needs:

1. **ASIN (Amazon Standard Identification Number)**
   - **Type**: `string`
   - **Description**: The unique identifier for the product on Amazon.
   - **Example**: `B07TS6R1SF`, `B08N5WRWJ6`

## 🚀 Usage (Recommended)
The Agent should execute the following standalone script to "get results in one line":

```bash
# Example call
python -u ./scripts/amazon_reviews_api.py "ASIN_HERE"
```

### ⏳ Runtime Monitoring
Since this task involves automated browser operations, it may take several minutes. The script will **continuously output status logs with timestamps** (e.g., `[14:30:05] Task Status: running`).
**Agent Note**:
- Keep monitoring the terminal output while waiting for results.
- As long as the terminal is outputting new status logs, the task is running normally; do not misjudge it as stuck or unresponsive.
- Only consider retrying if the status remains unchanged for a long time or the script stops outputting without returning results.

## 📊 Output Data
After successful execution, the script will parse and print results directly from the API response. Each review item includes:
- `Commentator`: Reviewer's name
- `Commenter profile link`: Link to the reviewer's profile
- `Rating`: Star rating
- `reviewTitle`: Headline of the review
- `review Description`: Full text of the review
- `Published at`: Date the review was published
- `Country`: Reviewer's country
- `Variant`: Product variant info (if available)
- `Is Verified`: Whether it's a verified purchase

## ⚠️ Error Handling & Retry
If an error occurs (e.g., network issues or task failure), follow this logic:

1. **Check Output**:
   - If output contains `"Invalid authorization"`, the API Key is invalid or expired. **Do not retry**; guide the user to check and provide a correct API Key.
   - If output does **not** contain `"Invalid authorization"` but the task fails (e.g., starts with `Error:` or returns empty results), the Agent should **automatically try to re-execute** the script once.

2. **Retry Limit**:
   - Automatic retry is limited to **once**. If the second attempt fails, stop and report the specific error to the user.

## 🌟 Typical Use Cases
1. **Competitor Analysis**: Extract reviews for competitors' products to understand their strengths and weaknesses.
2. **Product Feedback**: Summarize feedback for your own products to identify areas for improvement.
3. **Market Research**: Collect data on customer preferences and common complaints in a specific category.
4. **Sentiment Monitoring**: Monitor recent reviews to detect shifts in customer sentiment.
5. **QA Insights**: Use customer reviews to identify potential quality issues or bugs.
