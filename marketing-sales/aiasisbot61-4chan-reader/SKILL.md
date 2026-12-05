---
name: 4chan-reader
description: 浏览 4chan 版块并将主题讨论提取到结构化文本文件中。当您需要从 4chan 版块（如 /a/、/vg/、/v/ 等）获取目录信息或特定线程内容（包括帖子文本和文件元数据）时使用。
description_en: "Browse 4chan forums and extract topic discussions into structured text files. Use when you need to get directory information or specific thread content (including post text and file metadata) from a 4chan forum (such as /a/, /vg/, /v/, etc.)."
description_ar: "تصفح منتديات 4chan واستخرج مناقشات الموضوع في ملفات نصية منظمة. يُستخدم عندما تحتاج إلى الحصول على معلومات الدليل أو محتوى موضوع معين (بما في ذلك نص النشر وبيانات تعريف الملف) من منتدى 4chan (مثل /a/، /vg/، /v/، وما إلى ذلك)."
description_ms: "Layari papan 4chan dan ekstrak perbincangan topik ke dalam fail teks berstruktur. Digunakan apabila anda perlu mendapatkan maklumat katalog atau kandungan benang tertentu (termasuk teks siaran dan metadata fail) daripada papan 4chan (seperti /a/, /vg/, /v/ dan lain-lain)."
description_vi: "Duyệt các bảng 4chan và trích xuất thảo luận chủ đề vào tệp văn bản có cấu trúc. Sử dụng khi bạn cần lấy thông tin danh mục hoặc nội dung luồng cụ thể (bao gồm văn bản bài đăng và siêu dữ liệu tệp) từ các bảng 4chan (như /a/, /vg/, /v/, v.v.)."

---

# 4chan Reader

This skill allows you to catalog and extract threads from 4chan boards into structured text.

## Workflows

### 1. View Board Catalog
To see active threads and their reply counts on a board:
```bash
python3 scripts/chan_extractor.py catalog <board>
```
Output format: `ThreadID|PostCount|TeaserText`

### 2. Extract Thread Content
To read a specific thread and optionally save it:
```bash
python3 scripts/chan_extractor.py thread <board> <thread_id> [output_root_dir] [word_limit]
```
- `output_root_dir` (optional): If provided, saves content to `<output_root_dir>/<board>_<timestamp>/<thread_id>.txt`.
- `word_limit` (optional): Limits each line of post text to the specified number of words.

## Details
- **Scripts**: Uses [chan_extractor.py](scripts/chan_extractor.py) for all operations.
