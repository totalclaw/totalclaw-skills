---
name: content-recycler
description: 跨多个平台（包括 Twitter、LinkedIn、Facebook、Instagram、TikTok 和电子邮件）转换和重新利用内容。在为社交媒体调整长格式内容、创建特定于平台的变体、构建内容日历或跨渠道保持一致的消息传递时使用。
description_en: "Convert and repurpose content across multiple platforms including Twitter, LinkedIn, Facebook, Instagram, TikTok, and email. Use when adapting long-form content for social media, creating platform-specific variations, building a content calendar, or maintaining consistent messaging across channels."
description_ar: "قم بتحويل المحتوى وإعادة توظيفه عبر منصات متعددة بما في ذلك Twitter وLinkedIn وFacebook وInstagram وTikTok والبريد الإلكتروني. يُستخدم عند تكييف محتوى طويل لوسائل التواصل الاجتماعي، أو إنشاء تنوعات خاصة بالنظام الأساسي، أو إنشاء تقويم محتوى، أو الحفاظ على رسائل متسقة عبر القنوات."
description_ms: "Menukar dan menggunakan semula kandungan merentas berbilang platform (termasuk Twitter, LinkedIn, Facebook, Instagram, TikTok dan e-mel). Gunakan apabila menyesuaikan kandungan panjang untuk media sosial, mencipta variasi khusus platform, membina kalendar kandungan atau mengekalkan pemesejan yang konsisten merentas saluran."
description_vi: "Chuyển đổi và tái sử dụng nội dung trên nhiều nền tảng (bao gồm Twitter, LinkedIn, Facebook, Instagram, TikTok và email). Sử dụng khi điều chỉnh nội dung dài cho mạng xã hội, tạo biến thể riêng cho từng nền tảng, xây dựng lịch nội dung hoặc duy trì thông điệp nhất quán trên các kênh."

---

# Content Recycler

## Overview

Transform existing content into optimized variations for multiple platforms while maintaining brand voice and message consistency. Turn one blog post into a week's worth of social media content, newsletter copy, and cross-platform engagement.

## Core Capabilities

### 1. Long-Form to Micro-Content

**Transform blog posts into:**
- Twitter/X threads (280 char limits per tweet)
- LinkedIn posts (professional tone, character optimized)
- Facebook posts (conversational, community-focused)
- Instagram captions (emoji-rich, hashtag-optimized)
- TikTok/YouTube Shorts scripts (60-90 second scripts)
- Email newsletter summaries

**Example Request:**
"Take this 2000-word blog post about '10 Productivity Hacks' and create: (1) A Twitter thread, (2) LinkedIn post, (3) Facebook post, (4) Instagram caption, (5) TikTok script, and (6) Email teaser."

### 2. Platform-Specific Adaptation

**Optimize for each platform's unique characteristics:**

**Twitter/X:**
- Character limit: 280 per tweet
- Thread structure for longer content
- Hashtags: 1-3 per tweet
- Tone: Conversational, snappy, value-focused

**LinkedIn:**
- Character limit: 3,000
- Professional but conversational tone
- Data and statistics perform well
- Use line breaks and emojis strategically

**Facebook:**
- Character limit: 63,206
- Conversational, community-oriented
- Ask questions to drive engagement
- Include images/videos

**Instagram:**
- Character limit: 2,200
- Emoji-heavy
- Hashtags: 5-30 (optimal: 11)
- Aesthetic formatting, line breaks

**TikTok/Reels:**
- Scripts: 60-90 seconds (150-250 words)
- Hook in first 3 seconds
- Clear CTA
- Trending sounds/music suggestions

### 3. Content Calendar Generation

**From single content to multi-day schedule:**

Take one comprehensive piece (blog, video, guide) and generate a content calendar with:
- Day 1: Teaser (Twitter, Instagram Story)
- Day 2: Main content release (LinkedIn, Facebook)
- Day 3: Follow-up thread (Twitter/X)
- Day 4: Behind-the-scenes (Instagram, TikTok)
- Day 5: Q&A or poll (Facebook, Instagram)
- Day 6: Summary/stats (LinkedIn)
- Day 7: Call-to-action/next steps (Email newsletter)

**Example Request:**
"Create a 7-day content calendar from this blog post about 'Remote Work Tips' with daily posts for Twitter, LinkedIn, Instagram, and Facebook."

### 4. SEO & Hashtag Optimization

**Generate platform-appropriate tags:**

- **LinkedIn:** Tags in content, professional industry tags
- **Instagram:** 5-30 hashtags (mix of high, medium, low volume)
- **Twitter:** 1-3 hashtags per tweet
- **Facebook:** Minimal hashtags, more conversational tags
- **TikTok:** Trending sounds, challenge tags

**Example Request:**
"Generate optimized hashtags for Instagram and LinkedIn for this content about 'AI in Marketing'."

## Quick Start

### Transform Blog to All Platforms

```python
# Use scripts/recycle_content.py
python3 scripts/recycle_content.py \
  --input blog_post.md \
  --output-dir ./output \
  --platforms twitter,linkedin,facebook,instagram,tiktok,email \
  --format all
```

### Create Twitter Thread

```python
# Use scripts/to_twitter_thread.py
python3 scripts/to_twitter_thread.py \
  --input article.md \
  --max-tweets 10 \
  --hashtags 2 \
  --tone conversational
```

### Generate Content Calendar

```python
# Use scripts/generate_calendar.py
python3 scripts/generate_calendar.py \
  --input content.md \
  --days 7 \
  --platforms twitter,linkedin,facebook,instagram \
  --output calendar.md
```

## Scripts

### `recycle_content.py`
Transform content across multiple platforms.

**Parameters:**
- `--input`: Input file path (required)
- `--output-dir`: Output directory (default: ./output)
- `--platforms`: Comma-separated platforms (twitter,linkedin,facebook,instagram,tiktok,email)
- `--format`: Output format (all,threads,posts,captions,scripts)
- `--tone`: Tone preference (professional,conversational,playful)
- `--include-hashtags`: Include hashtag suggestions (true/false)
- `--cta`: Call-to-action to include

**Example:**
```bash
python3 scripts/recycle_content.py \
  --input blog_post.md \
  --output-dir ./output \
  --platforms twitter,linkedin,instagram \
  --tone professional \
  --include-hashtags \
  --cta "Read the full article at link in bio"
```

### `to_twitter_thread.py`
Convert long-form content to Twitter/X thread.

**Parameters:**
- `--input`: Input file path
- `--max-tweets`: Maximum number of tweets (default: 10)
- `--hashtags`: Number of hashtags per tweet (default: 2)
- `--tone`: Tone preference (default: conversational)
- `--include-cta`: Include CTA in final tweet

**Example:**
```bash
python3 scripts/to_twitter_thread.py \
  --input article.md \
  --max-tweets 8 \
  --hashtags 3 \
  --tone conversational \
  --include-cta
```

### `to_linkedin_post.py`
Create LinkedIn-optimized post from content.

**Parameters:**
- `--input`: Input file path
- `--max-length`: Max character length (default: 3000)
- `--tone`: Tone (professional,conversational,inspirational)
- `--include-stats`: Include statistics/data points
- `--formatting`: Use bolding, line breaks (true/false)

**Example:**
```bash
python3 scripts/to_linkedin_post.py \
  --input article.md \
  --tone professional \
  --include-stats \
  --formatting
```

### `generate_calendar.py`
Generate multi-day content calendar from source content.

**Parameters:**
- `--input`: Input file path
- `--days`: Number of days (default: 7)
- `--platforms`: Comma-separated platforms
- `--output`: Output file
- `--theme`: Daily themes (teaser,release,followup,behind_scenes,qa,summary,cta)

**Example:**
```bash
python3 scripts/generate_calendar.py \
  --input content.md \
  --days 7 \
  --platforms twitter,linkedin,facebook,instagram \
  --output calendar.md
```

### `optimize_hashtags.py`
Generate platform-optimized hashtags.

**Parameters:**
- `--input`: Input content or topic
- `--platforms`: Target platforms (instagram,linkedin,twitter,facebook,tiktok)
- `--count`: Number of hashtags per platform
- `--niche`: Industry/niche (tech,marketing,finance,health,etc.)

**Example:**
```bash
python3 scripts/optimize_hashtags.py \
  --input "AI in marketing automation" \
  --platforms instagram,linkedin,twitter \
  --count 15 \
  --niche marketing
```

## Content Adaptation Guidelines

### Twitter/X Best Practices

1. **Hook immediately** - First tweet is most important
2. **Number your threads** - 1/10, 2/10, etc.
3. **End with CTA** - Follow, like, share, link
4. **Use line breaks** - Every 2-3 sentences
5. **Add relevant images** - Between tweets

**Example Thread Structure:**
```
Tweet 1: Hook + what you'll learn + (1/X)
Tweet 2-8: Main points (one key insight per tweet)
Tweet 9: Bonus tip/counterintuitive point
Tweet 10: Summary + CTA + hashtags
```

### LinkedIn Best Practices

1. **First line matters** - 3-line hook with white space
2. **Use line breaks** - Every 1-2 sentences
3. **Add emojis strategically** - 1-2 per paragraph
4. **Include data/statistics** - Numbers perform well
5. **End with question** - Drive comments
6. **Tag relevant people** - 3-5 max

**Format Template:**
```
[Hook - 3 lines]

[White space]

[Key insight with data point]

[Personal story/example]

[Another key insight]

[Call to action or question]

#hashtags
```

### Instagram Best Practices

1. **Hook in first line** - Stop the scroll
2. **Use line breaks** - Every 1-2 sentences
3. **Emojis frequently** - But not spammy
4. **Hashtag strategy**:
   - 5-10: High volume
   - 5-10: Medium volume
   - 5-10: Niche/low volume
5. **End with CTA** - Link in bio, save, share

**Caption Template:**
```
[Hook - 2-3 lines with emojis]

[White space]

[Value/content]

[Another paragraph]

[CTA]

[Hashtags block]
```

### Facebook Best Practices

1. **Ask questions** - Drive engagement
2. **Use "You" language** - Personal connection
3. **Include media** - Image or video
4. **Keep it conversational** - Not too promotional
5. **Reply to comments** - Boost algorithm

### TikTok Scripts

1. **Hook in 3 seconds** - Value proposition
2. **Keep it short** - 60-90 seconds
3. **Use trends** - Music, sounds, formats
4. **Clear CTA** - Follow, link in bio
5. **Text overlay** - Key points on screen

**Script Structure:**
```
0-3s: Hook
3-45s: Main content (3-5 points)
45-55s: Call to action
55-60s: Outro
```

## Tone Guidelines

### Professional
- LinkedIn, email newsletters
- Data-driven, authoritative
- "We see...", "Research shows..."
- Avoid: Slang, excessive emojis

### Conversational
- Twitter, Facebook
- Personal stories, "I've found..."
- Emojis: 1-2 per post
- Casual but value-focused

### Playful
- Instagram, TikTok
- Trending language, emojis
- "Here's a secret...", "Guess what?"
- Memes, humor when appropriate

## Automation Integration

### Weekly Content Recycling Pipeline

```bash
# Weekly cron job - Sunday at 9 AM
0 9 * * 0 /path/to/content-recycler/scripts/recycle_content.py \
  --input ~/blog/posts/$(date +\%Y\%m\%d).md \
  --output-dir ~/content/calendar/$(date +\%Y\%m\%d) \
  --platforms all \
  --include-hashtags \
  --cta "Read more at blog.example.com"
```

### Auto-Publish to Social Media

Integrate with social media scheduling tools:
- Buffer
- Hootsuite
- Later
- SocialPilot

Output from content-recycler can be piped directly to their APIs or uploaded via CSV.

## Best Practices

### 1. Maintain Consistent Brand Voice

- Define brand voice guidelines in brand guide
- Adapt tone, don't change message
- Keep key phrases, mission statements consistent

### 2. Platform-First Thinking

Don't just copy-paste. Adapt to:
- Character limits
- Audience expectations
- Format conventions
- Engagement patterns

### 3. Test and Iterate

- Track engagement metrics
- A/B test different variations
- Learn what works on each platform
- Refine templates based on performance

### 4. Timing Matters

- **Twitter:** High engagement during work hours
- **LinkedIn:** Best Tue-Thu, 8-10 AM
- **Instagram:** 7-9 PM, 12-3 PM on weekends
- **Facebook:** 1-4 PM on weekdays
- **TikTok:** 7-11 PM, weekends

### 5. Visual Content

- Twitter: 1 image per 3 tweets
- Instagram: Every post needs image/video
- LinkedIn: Document carousels perform well
- Facebook: Image or video required
- TikTok: Video only

---

**Work smarter, not harder. One piece, ten platforms.**

---

## 中文说明

# Content Recycler

## 概述

将现有内容转化为面向多个平台的优化变体，同时保持品牌语调和信息一致性。把一篇博客文章变成一周的社交媒体内容、邮件文案和跨平台互动素材。

## 核心能力

### 1. 长内容转微内容

**将博客文章转化为：**
- Twitter/X 推文串（每条推文 280 字符上限）
- LinkedIn 帖子（专业语调，字符优化）
- Facebook 帖子（对话式，以社区为中心）
- Instagram 配文（富含表情符号、话题标签优化）
- TikTok/YouTube Shorts 脚本（60-90 秒脚本）
- 邮件简报摘要

**示例请求：**
"把这篇关于『10 个生产力技巧』的 2000 字博客文章，制作成：(1) 一条 Twitter 推文串，(2) LinkedIn 帖子，(3) Facebook 帖子，(4) Instagram 配文，(5) TikTok 脚本，(6) 邮件预告。"

### 2. 平台专属适配

**针对每个平台的独特特征进行优化：**

**Twitter/X：**
- 字符限制：每条推文 280
- 较长内容采用推文串结构
- 话题标签：每条推文 1-3 个
- 语调：对话式、简洁、聚焦价值

**LinkedIn：**
- 字符限制：3,000
- 专业但不失对话感的语调
- 数据和统计表现良好
- 有策略地使用换行和表情符号

**Facebook：**
- 字符限制：63,206
- 对话式、面向社区
- 提问以驱动互动
- 包含图片/视频

**Instagram：**
- 字符限制：2,200
- 大量使用表情符号
- 话题标签：5-30 个（最佳：11 个）
- 美观的排版、换行

**TikTok/Reels：**
- 脚本：60-90 秒（150-250 字）
- 前 3 秒抛出钩子
- 清晰的 CTA
- 热门音效/音乐建议

### 3. 内容日历生成

**从单一内容到多日排期：**

取一篇综合性内容（博客、视频、指南），生成一份内容日历，包含：
- 第 1 天：预告（Twitter、Instagram Story）
- 第 2 天：主内容发布（LinkedIn、Facebook）
- 第 3 天：后续推文串（Twitter/X）
- 第 4 天：幕后花絮（Instagram、TikTok）
- 第 5 天：问答或投票（Facebook、Instagram）
- 第 6 天：总结/数据（LinkedIn）
- 第 7 天：行动号召/后续步骤（邮件简报）

**示例请求：**
"根据这篇关于『远程工作技巧』的博客文章，创建一份 7 天内容日历，每天为 Twitter、LinkedIn、Instagram 和 Facebook 提供帖子。"

### 4. SEO 与话题标签优化

**生成适合各平台的标签：**

- **LinkedIn：** 内容中的标签、专业行业标签
- **Instagram：** 5-30 个话题标签（高、中、低搜索量混合）
- **Twitter：** 每条推文 1-3 个话题标签
- **Facebook：** 极少话题标签，更偏对话式标签
- **TikTok：** 热门音效、挑战标签

**示例请求：**
"为这篇关于『营销中的 AI』的内容生成适用于 Instagram 和 LinkedIn 的优化话题标签。"

## 快速开始

### 将博客转化到所有平台

```python
# Use scripts/recycle_content.py
python3 scripts/recycle_content.py \
  --input blog_post.md \
  --output-dir ./output \
  --platforms twitter,linkedin,facebook,instagram,tiktok,email \
  --format all
```

### 创建 Twitter 推文串

```python
# Use scripts/to_twitter_thread.py
python3 scripts/to_twitter_thread.py \
  --input article.md \
  --max-tweets 10 \
  --hashtags 2 \
  --tone conversational
```

### 生成内容日历

```python
# Use scripts/generate_calendar.py
python3 scripts/generate_calendar.py \
  --input content.md \
  --days 7 \
  --platforms twitter,linkedin,facebook,instagram \
  --output calendar.md
```

## 脚本

### `recycle_content.py`
跨多个平台转化内容。

**参数：**
- `--input`：输入文件路径（必需）
- `--output-dir`：输出目录（默认：./output）
- `--platforms`：逗号分隔的平台（twitter,linkedin,facebook,instagram,tiktok,email）
- `--format`：输出格式（all,threads,posts,captions,scripts）
- `--tone`：语调偏好（professional,conversational,playful）
- `--include-hashtags`：包含话题标签建议（true/false）
- `--cta`：要包含的行动号召

**示例：**
```bash
python3 scripts/recycle_content.py \
  --input blog_post.md \
  --output-dir ./output \
  --platforms twitter,linkedin,instagram \
  --tone professional \
  --include-hashtags \
  --cta "Read the full article at link in bio"
```

### `to_twitter_thread.py`
将长内容转换为 Twitter/X 推文串。

**参数：**
- `--input`：输入文件路径
- `--max-tweets`：推文最大数量（默认：10）
- `--hashtags`：每条推文的话题标签数量（默认：2）
- `--tone`：语调偏好（默认：conversational）
- `--include-cta`：在最后一条推文中包含 CTA

**示例：**
```bash
python3 scripts/to_twitter_thread.py \
  --input article.md \
  --max-tweets 8 \
  --hashtags 3 \
  --tone conversational \
  --include-cta
```

### `to_linkedin_post.py`
从内容创建 LinkedIn 优化帖子。

**参数：**
- `--input`：输入文件路径
- `--max-length`：最大字符长度（默认：3000）
- `--tone`：语调（professional,conversational,inspirational）
- `--include-stats`：包含统计/数据点
- `--formatting`：使用加粗、换行（true/false）

**示例：**
```bash
python3 scripts/to_linkedin_post.py \
  --input article.md \
  --tone professional \
  --include-stats \
  --formatting
```

### `generate_calendar.py`
从源内容生成多日内容日历。

**参数：**
- `--input`：输入文件路径
- `--days`：天数（默认：7）
- `--platforms`：逗号分隔的平台
- `--output`：输出文件
- `--theme`：每日主题（teaser,release,followup,behind_scenes,qa,summary,cta）

**示例：**
```bash
python3 scripts/generate_calendar.py \
  --input content.md \
  --days 7 \
  --platforms twitter,linkedin,facebook,instagram \
  --output calendar.md
```

### `optimize_hashtags.py`
生成平台优化的话题标签。

**参数：**
- `--input`：输入内容或主题
- `--platforms`：目标平台（instagram,linkedin,twitter,facebook,tiktok）
- `--count`：每个平台的话题标签数量
- `--niche`：行业/细分领域（tech,marketing,finance,health,etc.）

**示例：**
```bash
python3 scripts/optimize_hashtags.py \
  --input "AI in marketing automation" \
  --platforms instagram,linkedin,twitter \
  --count 15 \
  --niche marketing
```

## 内容适配指南

### Twitter/X 最佳实践

1. **立刻抛出钩子** —— 第一条推文最重要
2. **为推文串编号** —— 1/10、2/10 等
3. **以 CTA 结尾** —— 关注、点赞、分享、链接
4. **使用换行** —— 每 2-3 句一次
5. **添加相关图片** —— 穿插在推文之间

**示例推文串结构：**
```
Tweet 1: Hook + what you'll learn + (1/X)
Tweet 2-8: Main points (one key insight per tweet)
Tweet 9: Bonus tip/counterintuitive point
Tweet 10: Summary + CTA + hashtags
```

### LinkedIn 最佳实践

1. **首行至关重要** —— 带留白的三行钩子
2. **使用换行** —— 每 1-2 句一次
3. **有策略地添加表情符号** —— 每段 1-2 个
4. **包含数据/统计** —— 数字表现良好
5. **以问题结尾** —— 驱动评论
6. **标记相关人物** —— 最多 3-5 个

**格式模板：**
```
[Hook - 3 lines]

[White space]

[Key insight with data point]

[Personal story/example]

[Another key insight]

[Call to action or question]

#hashtags
```

### Instagram 最佳实践

1. **首行抛出钩子** —— 让人停止滑动
2. **使用换行** —— 每 1-2 句一次
3. **频繁使用表情符号** —— 但不要刷屏
4. **话题标签策略**：
   - 5-10 个：高搜索量
   - 5-10 个：中搜索量
   - 5-10 个：细分/低搜索量
5. **以 CTA 结尾** —— 主页链接、保存、分享

**配文模板：**
```
[Hook - 2-3 lines with emojis]

[White space]

[Value/content]

[Another paragraph]

[CTA]

[Hashtags block]
```

### Facebook 最佳实践

1. **提问** —— 驱动互动
2. **使用"你"的措辞** —— 建立个人连接
3. **包含媒体** —— 图片或视频
4. **保持对话感** —— 不要过于推销
5. **回复评论** —— 提升算法权重

### TikTok 脚本

1. **3 秒内抛出钩子** —— 价值主张
2. **保持简短** —— 60-90 秒
3. **借助趋势** —— 音乐、音效、形式
4. **清晰的 CTA** —— 关注、主页链接
5. **文字叠加** —— 把要点放在屏幕上

**脚本结构：**
```
0-3s: Hook
3-45s: Main content (3-5 points)
45-55s: Call to action
55-60s: Outro
```

## 语调指南

### 专业（Professional）
- LinkedIn、邮件简报
- 数据驱动、权威
- "我们看到……"、"研究表明……"
- 避免：俚语、过多表情符号

### 对话式（Conversational）
- Twitter、Facebook
- 个人故事、"我发现……"
- 表情符号：每帖 1-2 个
- 随意但聚焦价值

### 活泼（Playful）
- Instagram、TikTok
- 流行用语、表情符号
- "告诉你个秘密……"、"猜怎么着？"
- 在合适时使用梗和幽默

## 自动化集成

### 每周内容回收流水线

```bash
# Weekly cron job - Sunday at 9 AM
0 9 * * 0 /path/to/content-recycler/scripts/recycle_content.py \
  --input ~/blog/posts/$(date +\%Y\%m\%d).md \
  --output-dir ~/content/calendar/$(date +\%Y\%m\%d) \
  --platforms all \
  --include-hashtags \
  --cta "Read more at blog.example.com"
```

### 自动发布到社交媒体

与社交媒体排期工具集成：
- Buffer
- Hootsuite
- Later
- SocialPilot

content-recycler 的输出可直接管道传输到它们的 API，或通过 CSV 上传。

## 最佳实践

### 1. 保持一致的品牌语调

- 在品牌指南中定义品牌语调准则
- 调整语调，但不改变信息
- 保持关键短语、使命陈述的一致性

### 2. 平台优先思维

不要简单复制粘贴。要适配：
- 字符限制
- 受众期待
- 格式惯例
- 互动模式

### 3. 测试与迭代

- 跟踪互动指标
- A/B 测试不同变体
- 了解每个平台上有效的做法
- 根据表现优化模板

### 4. 时机很重要

- **Twitter：** 工作时间互动较高
- **LinkedIn：** 周二至周四最佳，上午 8-10 点
- **Instagram：** 晚上 7-9 点，周末中午 12-3 点
- **Facebook：** 工作日下午 1-4 点
- **TikTok：** 晚上 7-11 点，周末

### 5. 视觉内容

- Twitter：每 3 条推文配 1 张图片
- Instagram：每篇帖子都需要图片/视频
- LinkedIn：文档轮播（carousel）表现良好
- Facebook：必须有图片或视频
- TikTok：仅视频

---

**更聪明地工作，而非更辛苦。一份内容，十个平台。**
