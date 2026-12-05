---
name: insta-cog
description: |
  只需一个提示即可完成完整的视频制作。脚本、拍摄、拼接、配乐——自动完成。 30 到 4 分钟的 Instagram Reels、TikTok、故事和轮播，具有一致的角色和代理编辑。适用于社交媒体内容的最先进的 AI 视频套件，由 DeepResearch Bench 上的#1（2026 年 2 月）提供支持。
description_en: "Complete full video production from a single prompt. Script, shoot, stitch, score — automatically. 30-second to 4-minute Instagram Reels, TikToks, Stories, and carousels with consistent characters and agentic editing. The state-of-the-art AI video suite for social media content, powered by #1 on DeepResearch Bench (Feb 2026)."
description_ar: "إنتاج فيديو كامل من مجرد توجيه واحد. النص والتصوير والمونتاج والموسيقى — كل ذلك تلقائيًا. مقاطع Instagram Reels وTikTok والقصص والكاروسيل من 30 ثانية إلى 4 دقائق، بشخصيات متسقة وتحرير وكيل. أحدث مجموعة أدوات فيديو بالذكاء الاصطناعي لمحتوى وسائل التواصل الاجتماعي، مدعومة بالمرتبة #1 على DeepResearch Bench (فبراير 2026)."
description_ms: "Satu gesaan sahaja untuk penghasilan video penuh. Skrip, penggambaran, penyuntingan, muzik latar—semua automatik. Instagram Reels, TikTok, Stories dan carousel 30 saat hingga 4 minit dengan Peranan yang konsisten dan penyuntingan agen. Suite video AI tercanggih untuk kandungan media sosial, dikuasakan oleh #1 di DeepResearch Bench (Februari 2026)."
description_vi: "Chỉ cần một lời nhắc là hoàn tất toàn bộ quy trình làm video. Kịch bản, quay, ghép, phối nhạc — tự động hoàn thành. Instagram Reels, TikTok, story và carousel từ 30 giây đến 4 phút, với Vai trò nhất quán và biên tập bằng agent. Bộ công cụ video AI tiên tiến nhất cho nội dung mạng xã hội, được hỗ trợ bởi #1 trên DeepResearch Bench (tháng 2/2026)."
metadata:
  openclaw:
    emoji: "📸"
author: CellCog
dependencies: [cellcog]
---

# Insta Cog - Full Video Production From a Single Prompt

**Script, shoot, stitch, score — automatically.** The most advanced AI video suite, powered by #1 on DeepResearch Bench (Feb 2026).

No other AI platform generates multi-scene, production-ready Reels and TikToks from a single prompt. CellCog handles the entire pipeline: coherent script, scene-by-scene generation with consistent characters, background music, and automatic editing — 30 seconds to 4 minutes, ready to post. Plus carousels, Stories, and static posts.

---

## Prerequisites

This skill requires the `cellcog` skill for SDK setup and API calls.

```bash
clawhub install cellcog
```

**Read the cellcog skill first** for SDK setup. This skill shows you what's possible.

**Quick pattern (v1.0+):**
```python
# Fire-and-forget - returns immediately
result = client.create_chat(
    prompt="[your social content request]",
    notify_session_key="agent:main:main",
    task_label="insta-content",
    chat_mode="agent"  # Agent mode for most content
)
# Daemon notifies you when complete - do NOT poll
```

---

## What Content You Can Create

### Reels & TikToks

Short-form video that stops the scroll:

- **Trending Format Videos**: "Create a 15-second Reel using the 'day in my life' format for a coffee shop"
- **Product Showcases**: "Make a TikTok showing our new sneakers with trending transitions"
- **Educational Clips**: "Create a 30-second explainer about compound interest for Gen Z"
- **Behind-the-Scenes**: "Make a BTS Reel of a bakery kitchen with satisfying visuals"
- **Transformation Videos**: "Create a before/after transformation Reel for a home renovation"

**Example prompt:**
> "Create a 20-second Instagram Reel for a matcha cafe:
> 
> Hook: 'POV: You found the best matcha in the city'
> Show: Barista making ceremonial matcha, latte art, aesthetic interior shots
> Vibe: Cozy, ASMR-style sounds, warm lighting
> 
> End with: Shop name and 'link in bio'
> 
> Trending audio style - chill lo-fi beats."

### Instagram Carousels

Multi-slide content that educates and engages:

- **Educational Carousels**: "Create a 10-slide carousel explaining how to start investing"
- **Listicles**: "Make a '7 productivity hacks' carousel with bold graphics"
- **Storytelling**: "Create a carousel telling our brand's origin story"
- **Tips & Tricks**: "Make a carousel with 5 Photoshop shortcuts every designer needs"
- **Infographics**: "Create a data visualization carousel about climate change"

**Example prompt:**
> "Create a 7-slide Instagram carousel: '7 Morning Habits of Successful People'
> 
> Slide 1: Hook - 'Steal these morning habits'
> Slides 2-6: One habit each with icon and brief explanation
> Slide 7: CTA - 'Save this & follow for more'
> 
> Style: Clean, modern, muted earth tones
> Font: Bold sans-serif for headlines"

### Instagram Posts

Single-image content that pops:

- **Quote Posts**: "Create an inspirational quote graphic with modern design"
- **Announcement Posts**: "Make a product launch announcement post"
- **Meme-Style Posts**: "Create a relatable meme for the marketing industry"
- **Aesthetic Shots**: "Generate a lifestyle image for a wellness brand"
- **Infographic Posts**: "Create a single-image infographic about sleep statistics"

### Stories

Ephemeral content that connects:

- **Poll Stories**: "Create a Story template with engagement polls"
- **Q&A Stories**: "Design a 'Ask me anything' Story template"
- **Countdown Stories**: "Make a product launch countdown Story sequence"
- **Behind-the-Scenes**: "Create BTS Story content for a photoshoot"

---

## Platform-Specific Formats

### Instagram Specs

| Format | Dimensions | Duration |
|--------|------------|----------|
| Feed Post | 1080×1080 (square) or 1080×1350 (portrait) | - |
| Carousel | 1080×1080 or 1080×1350 | Up to 10 slides |
| Reels | 1080×1920 (9:16) | 15-90 seconds |
| Stories | 1080×1920 (9:16) | 15 seconds each |

### TikTok Specs

| Format | Dimensions | Duration |
|--------|------------|----------|
| Video | 1080×1920 (9:16) | 15 sec - 10 min |
| Photo Mode | 1080×1920 | Up to 35 images |

---

## Content Styles

CellCog can create content in various aesthetics:

| Style | Best For | Characteristics |
|-------|----------|-----------------|
| **Clean Minimal** | Professional brands, wellness | White space, muted colors, simple typography |
| **Bold & Bright** | Youth brands, entertainment | Saturated colors, dynamic layouts, playful |
| **Dark Aesthetic** | Tech, gaming, luxury | Dark backgrounds, neon accents, edgy |
| **Organic/Natural** | Food, lifestyle, eco brands | Earth tones, textures, warm lighting |
| **Y2K/Retro** | Fashion, music, Gen Z | Nostalgic elements, gradients, playful chaos |
| **Corporate Modern** | B2B, fintech, SaaS | Professional, structured, trustworthy |

---

## Chat Mode for Social Content

| Scenario | Recommended Mode |
|----------|------------------|
| Single posts, Stories, standard Reels | `"agent"` |
| Multi-part campaigns, brand storytelling series, complex video concepts | `"agent team"` |

**Use `"agent"` for most social content.** Individual posts, Reels, and carousels execute well in agent mode.

**Use `"agent team"` for campaign-level thinking** - when you need a cohesive content strategy across multiple pieces or complex creative direction.

---

## Example Prompts

**TikTok product video:**
> "Create a 15-second TikTok for wireless earbuds:
> 
> Hook (first 2 sec): 'Wait, these are only $30?!'
> Demo: Show features - noise cancellation, case, wearing them
> Social proof: 'Over 10,000 5-star reviews'
> CTA: 'Link in bio'
> 
> Fast cuts, trending transition style, upbeat music vibe."

**Educational carousel:**
> "Create an Instagram carousel: 'How to negotiate your salary'
> 
> Target: Young professionals, first job negotiation
> 
> Slides:
> 1. Hook: 'I got a $15K raise using these 5 steps'
> 2. Research market rates
> 3. Document your wins
> 4. Practice the conversation
> 5. Ask for more than you want
> 6. Get it in writing
> 7. CTA: Save & share
> 
> Bold, confident design. Blue and white."

**Aesthetic brand post:**
> "Create an Instagram post for a luxury candle brand:
> 
> Show: A lit candle in a minimalist setting, warm golden hour lighting
> Vibe: Cozy, aspirational, 'that girl' aesthetic
> Text overlay: None (let the image speak)
> 
> Should feel like it belongs on a curated feed."

---

## Tips for Better Social Content

1. **Lead with the hook**: First 1-2 seconds determine if people keep watching. Make it count.

2. **Know the platform**: TikTok is raw and trendy. Instagram is polished and aesthetic. Same message, different execution.

3. **Specify the vibe**: "Cozy autumn aesthetic" or "high-energy hype" gives CellCog clear creative direction.

4. **Include CTAs**: "Save this", "Follow for more", "Link in bio" - tell people what to do next.

5. **Reference trends**: Mention specific formats ("Get ready with me", "POV", "storytime") for platform-native content.

6. **Think mobile-first**: All content will be viewed on phones. Bold text, clear visuals, vertical format.

---

## 中文说明

# Insta Cog - 只需一个提示即可完成完整的视频制作

**脚本、拍摄、拼接、配乐——自动完成。** 最先进的 AI 视频套件，由 DeepResearch Bench 上的 #1 提供支持（2026 年 2 月）。

没有其他 AI 平台能从单个提示生成多场景、可直接发布的 Reels 和 TikTok。CellCog 处理整个流程：连贯的脚本、角色一致的逐场景生成、背景音乐和自动剪辑——30 秒到 4 分钟，随时可发布。此外还有轮播、Stories 和静态帖子。

---

## 前置条件

此技能需要 `cellcog` 技能来完成 SDK 设置和 API 调用。

```bash
clawhub install cellcog
```

**请先阅读 cellcog 技能** 了解 SDK 设置。此技能向你展示能做什么。

**快速模式（v1.0+）：**
```python
# Fire-and-forget - returns immediately
result = client.create_chat(
    prompt="[your social content request]",
    notify_session_key="agent:main:main",
    task_label="insta-content",
    chat_mode="agent"  # Agent mode for most content
)
# Daemon notifies you when complete - do NOT poll
```

---

## 你可以创建哪些内容

### Reels 和 TikTok

让人停止滑动的短视频：

- **热门格式视频**："Create a 15-second Reel using the 'day in my life' format for a coffee shop"
- **产品展示**："Make a TikTok showing our new sneakers with trending transitions"
- **教学短片**："Create a 30-second explainer about compound interest for Gen Z"
- **幕后花絮**："Make a BTS Reel of a bakery kitchen with satisfying visuals"
- **变身/对比视频**："Create a before/after transformation Reel for a home renovation"

**示例提示：**
> "Create a 20-second Instagram Reel for a matcha cafe:
> 
> Hook: 'POV: You found the best matcha in the city'
> Show: Barista making ceremonial matcha, latte art, aesthetic interior shots
> Vibe: Cozy, ASMR-style sounds, warm lighting
> 
> End with: Shop name and 'link in bio'
> 
> Trending audio style - chill lo-fi beats."

### Instagram 轮播

教育并吸引用户的多张幻灯片内容：

- **教学轮播**："Create a 10-slide carousel explaining how to start investing"
- **清单式内容**："Make a '7 productivity hacks' carousel with bold graphics"
- **讲故事**："Create a carousel telling our brand's origin story"
- **技巧与窍门**："Make a carousel with 5 Photoshop shortcuts every designer needs"
- **信息图**："Create a data visualization carousel about climate change"

**示例提示：**
> "Create a 7-slide Instagram carousel: '7 Morning Habits of Successful People'
> 
> Slide 1: Hook - 'Steal these morning habits'
> Slides 2-6: One habit each with icon and brief explanation
> Slide 7: CTA - 'Save this & follow for more'
> 
> Style: Clean, modern, muted earth tones
> Font: Bold sans-serif for headlines"

### Instagram 帖子

抢眼的单图内容：

- **金句帖**："Create an inspirational quote graphic with modern design"
- **公告帖**："Make a product launch announcement post"
- **梗图风格帖**："Create a relatable meme for the marketing industry"
- **美学大片**："Generate a lifestyle image for a wellness brand"
- **信息图帖**："Create a single-image infographic about sleep statistics"

### Stories

建立连接的临时内容：

- **投票 Stories**："Create a Story template with engagement polls"
- **问答 Stories**："Design a 'Ask me anything' Story template"
- **倒计时 Stories**："Make a product launch countdown Story sequence"
- **幕后花絮**："Create BTS Story content for a photoshoot"

---

## 各平台专用格式

### Instagram 规格

| 格式 | 尺寸 | 时长 |
|--------|------------|----------|
| Feed 帖子 | 1080×1080（方形）或 1080×1350（竖版） | - |
| 轮播 | 1080×1080 或 1080×1350 | 最多 10 张幻灯片 |
| Reels | 1080×1920 (9:16) | 15-90 秒 |
| Stories | 1080×1920 (9:16) | 每条 15 秒 |

### TikTok 规格

| 格式 | 尺寸 | 时长 |
|--------|------------|----------|
| 视频 | 1080×1920 (9:16) | 15 秒 - 10 分钟 |
| 图片模式 | 1080×1920 | 最多 35 张图片 |

---

## 内容风格

CellCog 可以以多种美学风格创建内容：

| 风格 | 最适合 | 特征 |
|-------|----------|-----------------|
| **简洁极简（Clean Minimal）** | 专业品牌、健康养生 | 留白、柔和的颜色、简单的排版 |
| **大胆明亮（Bold & Bright）** | 年轻品牌、娱乐 | 饱和的颜色、动感的布局、活泼 |
| **暗黑美学（Dark Aesthetic）** | 科技、游戏、奢侈品 | 深色背景、霓虹点缀、前卫 |
| **有机/自然（Organic/Natural）** | 食品、生活方式、环保品牌 | 大地色调、纹理、暖光 |
| **千禧/复古（Y2K/Retro）** | 时尚、音乐、Z 世代 | 怀旧元素、渐变、玩味的混搭 |
| **企业现代（Corporate Modern）** | B2B、金融科技、SaaS | 专业、有条理、值得信赖 |

---

## 社交内容的对话模式

| 场景 | 推荐模式 |
|----------|------------------|
| 单条帖子、Stories、标准 Reels | `"agent"` |
| 多部分活动、品牌故事系列、复杂的视频构思 | `"agent team"` |

**大多数社交内容使用 `"agent"`。** 单条帖子、Reels 和轮播在 agent 模式下表现良好。

**活动层级的思考使用 `"agent team"`** ——当你需要跨多个内容片段的连贯内容策略或复杂的创意方向时。

---

## 示例提示

**TikTok 产品视频：**
> "Create a 15-second TikTok for wireless earbuds:
> 
> Hook (first 2 sec): 'Wait, these are only $30?!'
> Demo: Show features - noise cancellation, case, wearing them
> Social proof: 'Over 10,000 5-star reviews'
> CTA: 'Link in bio'
> 
> Fast cuts, trending transition style, upbeat music vibe."

**教学轮播：**
> "Create an Instagram carousel: 'How to negotiate your salary'
> 
> Target: Young professionals, first job negotiation
> 
> Slides:
> 1. Hook: 'I got a $15K raise using these 5 steps'
> 2. Research market rates
> 3. Document your wins
> 4. Practice the conversation
> 5. Ask for more than you want
> 6. Get it in writing
> 7. CTA: Save & share
> 
> Bold, confident design. Blue and white."

**美学品牌帖：**
> "Create an Instagram post for a luxury candle brand:
> 
> Show: A lit candle in a minimalist setting, warm golden hour lighting
> Vibe: Cozy, aspirational, 'that girl' aesthetic
> Text overlay: None (let the image speak)
> 
> Should feel like it belongs on a curated feed."

---

## 打造更优质社交内容的技巧

1. **以钩子开场**：前 1-2 秒决定人们是否继续观看。要好好把握。

2. **了解平台**：TikTok 原生而紧跟潮流。Instagram 精致而注重美感。同样的信息，不同的呈现方式。

3. **明确氛围**："Cozy autumn aesthetic" 或 "high-energy hype" 能给 CellCog 清晰的创意方向。

4. **加入行动号召（CTA）**："Save this"、"Follow for more"、"Link in bio"——告诉人们接下来该做什么。

5. **引用潮流**：提及具体的格式（"Get ready with me"、"POV"、"storytime"）来制作贴合平台原生风格的内容。

6. **以移动端优先思考**：所有内容都将在手机上观看。大号文字、清晰的视觉、竖屏格式。
