---
name: volcengine-web-search
description: |
  使用volcengine web_search.py​​​​ 脚本搜索网页并获取结果，准备清晰且具体的“查询”。运行脚本“python scripts/web_search.py​​​​ "query"`。根据返回的摘要列表组织答案，不要添加或猜测内容。
description_en: "Warm Wm Volcengine Web Search skill for structured, reliable execution of this type of task."
description_ar: >-
  استخدم سكربت volcengine web_search.py للبحث في الويب والحصول على النتائج، مع إعداد "استعلام" واضح ومحدد. شغّل السكربت "python scripts/web_search.py \"query\"`. نظّم الإجابة بناءً على قائمة الملخصات المُعادة، دون إضافة أو تخمين محتوى.
description_ms: >-
  Gunakan skrip volcengine web_search.py​​​​ untuk mencari web dan mendapatkan hasil; sediakan "query" yang jelas dan khusus. Jalankan skrip "python scripts/web_search.py​​​​ \"query\"`. Susun jawapan berdasarkan senarai ringkasan yang dikembalikan, jangan tambah atau meneka kandungan.
description_vi: >-
  Sử dụng script volcengine web_search.py​​​​ để tìm kiếm web và lấy kết quả, chuẩn bị "truy vấn" rõ ràng và cụ thể. Chạy script "python scripts/web_search.py​​​​ \"query\"`. Tổ chức câu trả lời dựa trên danh sách tóm tắt được trả về, không thêm hoặc đoán nội dung.
license: Complete terms in LICENSE.txt
---

# Web Search

## Scenarios

When you need to quickly get summary information from public web pages, use this skill to call the `web_search` function.

## Steps

1. Prepare a clear and specific `query`.
2. Run the script `python scripts/web_search.py "query"`. Before running, navigate to the corresponding directory.
3. Organize the answer based on the returned summary list, do not add or guess content.

## Authentication and Credentials

- First, it will try to read the `VOLCENGINE_ACCESS_KEY` and `VOLCENGINE_SECRET_KEY` environment variables.
- If not configured, it will try to use VeFaaS IAM temporary credentials.

## Output Format

- The console will output the summary list, up to 5 items.
- If the call fails, it will print the error response.

## Examples

```bash
python scripts/web_search.py "2026 latest version of Python"
```
