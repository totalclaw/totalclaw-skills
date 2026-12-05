---
name: fxtwitter
description: |
  使用 fxTwitter API (api.fxtwitter.com) 从 X (Twitter) 链接获取推文/帖子数据。当用户发送 x.com 或 twitter.com URL 并想要阅读、总结或提取推文内容时使用。无需授权。返回完整的推文元数据，包括文本、作者、媒体和参与统计数据。
description_en: "Use fxTwitter API (api.fxtwitter.com) to fetch tweet/post data from X (Twitter) links. Use when users send x.com or twitter.com URL and want to read, summarize, or extract tweet content. No authorization required. Returns full tweet metadata including text, author, media, and engagement stats."
description_ar: "استخدم fxTwitter API (api.fxtwitter.com) لجلب بيانات التغريدات/المنشورات من روابط X (Twitter). استخدمه عندما يرسل المستخدم رابط x.com أو twitter.com URL ويريد قراءة محتوى التغريدة أو تلخيصه أو استخراجه. لا يلزم تفويض. يعيد بيانات وصفية كاملة للتغريدة، بما في ذلك النص والمؤلف والوسائط وإحصاءات التفاعل."
description_ms: "Dapatkan data tweet/siaran daripada pautan X (Twitter) menggunakan fxTwitter API (api.fxtwitter.com). Gunakan apabila pengguna menghantar URL x.com atau twitter.com dan mahu membaca, meringkaskan atau mengekstrak kandungan tweet. Tiada kebenaran diperlukan. Memulangkan metadata tweet penuh, termasuk teks, pengarang, media dan statistik penglibatan."
description_vi: "Sử dụng fxTwitter API (api.fxtwitter.com) để lấy dữ liệu tweet/bài đăng từ liên kết X (Twitter). Sử dụng khi người dùng gửi URL x.com hoặc twitter.com và muốn đọc, tóm tắt hoặc trích xuất nội dung tweet. Không cần ủy quyền. Trả về siêu dữ liệu tweet đầy đủ, bao gồm văn bản, tác giả, phương tiện và số liệu tương tác."

---

# fxTwitter

Fetch tweet data from an X/Twitter URL without auth or browser automation.

## Endpoint

```
GET https://api.fxtwitter.com/:tweetId
```

Extract the tweet ID from the URL:
- `https://x.com/user/status/1234567890` → ID: `1234567890`
- `https://twitter.com/user/status/1234567890` → ID: `1234567890`

## Usage

```bash
curl -s "https://api.fxtwitter.com/1234567890" | jq '.tweet'
```

Key fields in `.tweet`:
- `.text` — tweet content
- `.author.name` / `.author.screen_name`
- `.created_at`
- `.likes`, `.retweets`, `.replies`
- `.media.photos[]`, `.media.videos[]`
- `.url` — canonical URL

## Output Format

When presenting a tweet to the user:
- Lead with TL;DR if the tweet is long
- Use bullet points for key info
- Keep it concise — no filler

---

## 中文说明

# fxTwitter

无需授权或浏览器自动化，即可从 X/Twitter 链接获取推文数据。

## Endpoint

```
GET https://api.fxtwitter.com/:tweetId
```

从 URL 中提取推文 ID：
- `https://x.com/user/status/1234567890` → ID: `1234567890`
- `https://twitter.com/user/status/1234567890` → ID: `1234567890`

## Usage

```bash
curl -s "https://api.fxtwitter.com/1234567890" | jq '.tweet'
```

`.tweet` 中的关键字段：
- `.text` — 推文内容
- `.author.name` / `.author.screen_name`
- `.created_at`
- `.likes`、`.retweets`、`.replies`
- `.media.photos[]`、`.media.videos[]`
- `.url` — 规范 URL

## Output Format

向用户展示推文时：
- 如果推文较长，先给出 TL;DR（要点摘要）
- 使用项目符号列出关键信息
- 保持简洁——不要冗余内容
