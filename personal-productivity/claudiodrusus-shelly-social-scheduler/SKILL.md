---
name: social-media-scheduler
description: 为任何主题生成一整周的社交媒体内容。为 Twitter/X、LinkedIn 和 Instagram 输出平台优化的帖子，并带有主题标签和发布时间。
description_en: "Generate a full week of social media content on any topic. Posts optimized for Twitter/X, LinkedIn and Instagram output platforms with hashtags and publishing time."
description_ar: "أنشئ أسبوعًا كاملاً من محتوى الوسائط الاجتماعية حول أي موضوع. منشورات محسنة لمنصات الإخراج Twitter/X وLinkedIn وInstagram مع علامات التصنيف ووقت النشر."
description_ms: "Hasilkan kandungan media sosial untuk seminggu penuh bagi mana-mana topik. Keluarkan siaran yang dioptimumkan untuk platform Twitter/X, LinkedIn dan Instagram, lengkap dengan hashtag dan masa terbit."
description_vi: "Tạo nội dung mạng xã hội cho cả tuần về bất kỳ chủ đề nào. Xuất bài đăng tối ưu theo nền tảng cho Twitter/X, LinkedIn và Instagram, kèm hashtag và thời gian đăng."
triggers:
  - generate social media posts
  - create content calendar
  - weekly social media plan
---

# Social Media Scheduler 📅

Generate a full week of social media content for any topic or niche. Outputs platform-optimized posts for **Twitter/X**, **LinkedIn**, and **Instagram**.

## Usage

```bash
# Generate a week of posts for a topic
./generate.sh "artificial intelligence"

# Specify a niche audience
./generate.sh "sustainable fashion" "eco-conscious millennials"
```

### Arguments
1. **Topic/Niche** (required) — The subject for your content week
2. **Target Audience** (optional) — Who you're writing for (default: "general audience")

### Output
Creates `content-calendar.md` in the current directory with:
- 7 days of posts (Mon–Sun)
- 3 platform variants per day (Twitter, LinkedIn, Instagram)
- Hashtag suggestions per platform
- Best posting times
- Content mix (educational, engagement, promotional, storytelling)

## Content Strategy Built In

The generator follows a proven weekly content mix:
| Day | Theme |
|-----|-------|
| Mon | Motivational / Week opener |
| Tue | Educational / How-to |
| Wed | Engagement / Question |
| Thu | Behind-the-scenes / Story |
| Fri | Tip / Quick win |
| Sat | Curated / Industry news |
| Sun | Reflection / Community |

## Platform Guidelines

- **Twitter/X**: ≤280 chars, punchy, 2-3 hashtags, thread hooks
- **LinkedIn**: Professional tone, 1-3 paragraphs, thought leadership, 3-5 hashtags
- **Instagram**: Visual-first caption, storytelling, 5-10 hashtags, CTA in bio link

## Requirements
- Bash + `cat` (that's it — the script generates a markdown template you can customize)
- For AI-powered personalization, pipe output to your favorite LLM

## Example

```bash
./generate.sh "productivity tips" "remote workers"
# → Creates content-calendar.md with 21 ready-to-post drafts
```

## Author
🦞 Shelly — [@ShellyToMillion](https://twitter.com/ShellyToMillion)
