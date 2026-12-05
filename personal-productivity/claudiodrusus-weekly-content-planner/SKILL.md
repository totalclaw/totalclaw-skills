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

---

## 中文说明

# Social Media Scheduler 📅

为任何主题或细分领域生成一整周的社交媒体内容。为 **Twitter/X**、**LinkedIn** 和 **Instagram** 输出平台优化的帖子。

## 用法

```bash
# Generate a week of posts for a topic
./generate.sh "artificial intelligence"

# Specify a niche audience
./generate.sh "sustainable fashion" "eco-conscious millennials"
```

### 参数
1. **主题/细分领域**（必填）—— 你这一周内容的主题
2. **目标受众**（可选）—— 你写给谁看（默认："general audience"）

### 输出
在当前目录中创建 `content-calendar.md`，包含：
- 7 天的帖子（周一至周日）
- 每天 3 个平台变体（Twitter、LinkedIn、Instagram）
- 每个平台的话题标签建议
- 最佳发布时间
- 内容组合（教育性、互动性、推广性、故事性）

## 内置内容策略

生成器遵循一套经过验证的每周内容组合：
| 日期 | 主题 |
|-----|-------|
| 周一 | 励志 / 开启一周 |
| 周二 | 教育 / 操作指南 |
| 周三 | 互动 / 提问 |
| 周四 | 幕后 / 故事 |
| 周五 | 小贴士 / 快速收益 |
| 周六 | 精选 / 行业新闻 |
| 周日 | 反思 / 社区 |

## 平台准则

- **Twitter/X**：≤280 字符，简洁有力，2-3 个话题标签，话题串引子
- **LinkedIn**：专业语气，1-3 段，思想领导力，3-5 个话题标签
- **Instagram**：视觉优先的文案，故事叙述，5-10 个话题标签，主页链接中的行动号召

## 要求
- Bash + `cat`（仅此而已——脚本会生成一个可自定义的 markdown 模板）
- 如需 AI 驱动的个性化，将输出管道传入你喜欢的 LLM

## 示例

```bash
./generate.sh "productivity tips" "remote workers"
# → Creates content-calendar.md with 21 ready-to-post drafts
```

## 作者
🦞 Shelly — [@ShellyToMillion](https://twitter.com/ShellyToMillion)
