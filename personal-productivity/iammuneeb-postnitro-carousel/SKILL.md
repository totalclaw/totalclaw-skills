---
name: postnitro-carousel
description: |
  使用 PostNitro.ai Embed API 生成专业的社交媒体轮播帖子。支持 LinkedIn、Instagram、TikTok 和 X (Twitter) 轮播的 AI 驱动内容生成和手动内容导入。每当用户想要创建轮播、社交媒体帖子、社交媒体幻灯片、多幻灯片内容或提及 PostNitro 时，请使用此技能。当用户要求将文本、文章、博客文章或主题转换为轮播帖子，或者想要自动创建社交媒体内容时也会触发。输出 PNG 图像或 PDF 文件。需要 PostNitro API 密钥。
description_en: "Generate professional social media carousel posts with the PostNitro.ai Embed API. Supports AI-driven content generation and manual content import for LinkedIn, Instagram, TikTok, and X (Twitter) carousels. Use this skill whenever the user wants to create carousels, social media posts, social media slides, multi-slide content, or mentions PostNitro. Also triggers when the user asks to convert text, articles, blog posts, or topics into carousel posts, or wants to automate social media content creation. Outputs PNG images or PDF files. Requires a PostNitro API key."
description_ar: "أنشئ منشورات كاروسيل احترافية لوسائل التواصل باستخدام PostNitro.ai Embed API. يدعم التوليد المدعوم بالذكاء الاصطناعي واستيراد المحتوى اليدوي لكاروسيل LinkedIn وInstagram وTikTok وX (Twitter). استخدم هذه المهارة كلما أراد المستخدم إنشاء كاروسيل أو منشور وسائل تواصل أو شرائح وسائل تواصل أو محتوى متعدد الشرائح أو ذكر PostNitro. تُفعّل أيضًا عندما يطلب المستخدم تحويل نص أو مقال أو منشور مدونة أو موضوع إلى منشور كاروسيل أو يريد إنشاء محتوى وسائل تواصل تلقائيًا. الناتج صور PNG أو ملفات PDF. يتطلب مفتاح PostNitro API."
description_ms: "Gunakan PostNitro.ai Embed API untuk menjana siaran karusel media sosial profesional. Menyokong penjanaan kandungan berkuasa AI dan import kandungan manual untuk karusel LinkedIn, Instagram, TikTok dan X (Twitter). Gunakan Kemahiran ini setiap kali pengguna ingin mencipta karusel, siaran media sosial, slaid media sosial, kandungan berbilang slaid atau menyebut PostNitro. Ia juga dicetuskan apabila pengguna meminta untuk menukar teks, artikel, catatan blog atau topik kepada siaran karusel, atau ingin mencipta kandungan media sosial secara automatik. Output imej PNG atau fail PDF. Memerlukan kunci API PostNitro."
description_vi: "Sử dụng PostNitro.ai Embed API để tạo bài đăng carousel mạng xã hội chuyên nghiệp. Hỗ trợ tạo nội dung bằng AI và nhập nội dung thủ công cho carousel LinkedIn, Instagram, TikTok và X (Twitter). Sử dụng Kỹ năng này bất cứ khi nào người dùng muốn tạo carousel, bài đăng mạng xã hội, slide mạng xã hội, nội dung nhiều slide hoặc đề cập đến PostNitro. Cũng kích hoạt khi người dùng yêu cầu chuyển văn bản, bài viết, bài blog hoặc chủ đề thành bài đăng carousel, hoặc muốn tự động tạo nội dung mạng xã hội. Xuất ảnh PNG hoặc tệp PDF. Yêu cầu khóa API PostNitro."
homepage: https://postnitro.ai
metadata: {"openclaw":{"emoji":"🎠","primaryEnv":"POSTNITRO_API_KEY","requires":{"env":["POSTNITRO_API_KEY","POSTNITRO_TEMPLATE_ID","POSTNITRO_BRAND_ID","POSTNITRO_PRESET_ID"]}}}
---

# PostNitro Carousel Generator

Generate social media carousel posts via the PostNitro.ai Embed API. Two workflows: **AI generation** (topic/article/X post → carousel) and **content import** (your own slides, with optional infographics).

## Setup

1. Sign up at https://postnitro.ai (free plan: 5 credits/month)
2. Go to account settings → "Embed" → generate an API key
3. Set up your template, brand, and AI preset in the PostNitro dashboard
4. Set environment variables:
   ```bash
   export POSTNITRO_API_KEY="your-api-key"
   export POSTNITRO_TEMPLATE_ID="your-template-id"
   export POSTNITRO_BRAND_ID="your-brand-id"
   export POSTNITRO_PRESET_ID="your-ai-preset-id"
   ```

Base URL: `https://embed-api.postnitro.ai`
Auth header: `embed-api-key: $POSTNITRO_API_KEY`

## Core Workflow

All carousel creation is asynchronous: **Initiate → Poll Status → Get Output**.

### 1. Generate a carousel with AI

```bash
curl -X POST 'https://embed-api.postnitro.ai/post/initiate/generate' \
  -H 'Content-Type: application/json' \
  -H "embed-api-key: $POSTNITRO_API_KEY" \
  -d '{
    "postType": "CAROUSEL",
    "templateId": "'"$POSTNITRO_TEMPLATE_ID"'",
    "brandId": "'"$POSTNITRO_BRAND_ID"'",
    "presetId": "'"$POSTNITRO_PRESET_ID"'",
    "responseType": "PNG",
    "aiGeneration": {
      "type": "text",
      "context": "5 tips for growing your LinkedIn audience in 2026",
      "instructions": "Professional tone, actionable advice"
    }
  }'
```

Returns `{ "success": true, "data": { "embedPostId": "post123", "status": "PENDING" } }`. Save the `embedPostId`.

**`aiGeneration.type` values:**
- `"text"` — context is the text content to turn into a carousel
- `"article"` — context is an article URL to extract and convert
- `"x"` — context is an X (Twitter) post or thread URL

See [examples/generate-from-text.json](examples/generate-from-text.json), [examples/generate-from-article.json](examples/generate-from-article.json), and [examples/generate-from-x-post.json](examples/generate-from-x-post.json).

### 2. Import your own slide content

```bash
curl -X POST 'https://embed-api.postnitro.ai/post/initiate/import' \
  -H 'Content-Type: application/json' \
  -H "embed-api-key: $POSTNITRO_API_KEY" \
  -d '{
    "postType": "CAROUSEL",
    "templateId": "'"$POSTNITRO_TEMPLATE_ID"'",
    "brandId": "'"$POSTNITRO_BRAND_ID"'",
    "responseType": "PNG",
    "slides": [
      { "type": "starting_slide", "heading": "Your Title", "description": "Intro text" },
      { "type": "body_slide", "heading": "Key Point", "description": "Details here" },
      { "type": "ending_slide", "heading": "Take Action!", "cta_button": "Learn More" }
    ]
  }'
```

Returns same response format with `embedPostId`.

**Slide rules:**
- Exactly 1 `starting_slide` (required)
- At least 1 `body_slide` (required)
- Exactly 1 `ending_slide` (required)
- `heading` is required on every slide

**Slide fields:** `heading` (required), `sub_heading`, `description`, `image` (URL), `background_image` (URL), `cta_button`, `layoutType`, `layoutConfig`.

For infographic slides, set `layoutType: "infographic"` on body slides — replaces the image with structured data columns. See [examples/import-infographics.json](examples/import-infographics.json) and [references/api-reference.md](references/api-reference.md) for full infographics config.

### 3. Check post status

```bash
curl -X GET "https://embed-api.postnitro.ai/post/status/$EMBED_POST_ID" \
  -H "embed-api-key: $POSTNITRO_API_KEY"
```

Poll every 3–5 seconds until `data.embedPost.status` is `"COMPLETED"`. The `logs` array shows step-by-step progress.

### 4. Get the output

```bash
curl -X GET "https://embed-api.postnitro.ai/post/output/$EMBED_POST_ID" \
  -H "embed-api-key: $POSTNITRO_API_KEY"
```

Returns downloadable URLs in `data.result.data`:
- **PNG**: Array of URLs (one per slide)
- **PDF**: Single URL

See [references/api-reference.md](references/api-reference.md) for full response schemas.

## Common Patterns

### Pattern 1: LinkedIn thought leadership carousel

Generate a carousel from a topic with professional tone:

```json
{
  "aiGeneration": {
    "type": "text",
    "context": "5 mistakes startups make with their LinkedIn strategy and how to fix each one",
    "instructions": "Professional but conversational tone. Each slide should have one clear takeaway."
  }
}
```

### Pattern 2: Repurpose a blog post

Turn an existing article into a carousel:

```json
{
  "aiGeneration": {
    "type": "article",
    "context": "https://yourblog.com/posts/social-media-strategy-2026",
    "instructions": "Extract the 5 most actionable points. Keep slide text concise."
  }
}
```

### Pattern 3: Repurpose an X thread

Convert a viral X thread into a visual carousel:

```json
{
  "aiGeneration": {
    "type": "x",
    "context": "https://x.com/username/status/1234567890",
    "instructions": "Maintain the original voice and key points"
  }
}
```

### Pattern 4: Data-driven infographic carousel

Import slides with structured infographic layouts:

See [examples/import-infographics.json](examples/import-infographics.json) for a complete example with grid and cycle layouts.

## Content Strategy Tips

- **LinkedIn**: Professional tone, actionable insights, 6–10 slides, clear CTA.
- **Instagram**: Visual-first, concise text, 5–8 slides, storytelling arc.
- **TikTok**: Trendy, punchy, 4–7 slides, hook on slide 1.
- **X (Twitter)**: Data-driven, 3–6 slides, provocative opening.

## Common Gotchas

1. **Default responseType is PDF** — always specify `"PNG"` explicitly if you want individual slide images.
2. **`heading` is required** on every slide — omitting it returns an error.
3. **Slide structure is strict** — exactly 1 starting, at least 1 body, exactly 1 ending.
4. **Article type needs a URL** — `"article"` type expects a URL as `context`, not plain text.
5. **X type needs an X post URL** — `"x"` type expects `https://x.com/...` or `https://twitter.com/...` as `context`.
6. **Infographics replace images** — setting `layoutType: "infographic"` overrides any `image` on that slide.
7. **Cyclical infographics use first column only** — `columnDisplay: "cycle"` ignores data in columns 2+.
8. **Max 3 columns** — `columnCount` cannot exceed 3 for infographic layouts.
9. **Image URLs must be public** — `image` and `background_image` fields require publicly accessible URLs.
10. **Credits vary by method** — AI generation costs 2 credits/slide, content import costs 1 credit/slide.

## Credits & Pricing

| Plan | Price | Credits/Month |
|------|-------|---------------|
| Free | $0 | 5 |
| Monthly | $10 | 250+ (scalable) |

- Content import: 1 credit per slide
- AI generation: 2 credits per slide

## Supporting Resources

**Reference docs:**
- [references/api-reference.md](references/api-reference.md) — Complete endpoint reference with request/response schemas and infographics config

**Ready-to-use examples:**
- [examples/EXAMPLES.md](examples/EXAMPLES.md) — Index of all examples
- [examples/generate-from-text.json](examples/generate-from-text.json) — AI generation from text
- [examples/generate-from-article.json](examples/generate-from-article.json) — AI generation from article URL
- [examples/generate-from-x-post.json](examples/generate-from-x-post.json) — AI generation from X post
- [examples/import-default.json](examples/import-default.json) — Basic slide import
- [examples/import-infographics.json](examples/import-infographics.json) — Import with infographic layouts

## Quick Reference

```
# Auth
Header: embed-api-key: $POSTNITRO_API_KEY

# AI generation
POST /post/initiate/generate  { postType, templateId, brandId, presetId, responseType?, requestorId?, aiGeneration: { type, context, instructions? } }

# Content import
POST /post/initiate/import  { postType, templateId, brandId, responseType?, requestorId?, slides: [{ type, heading, ... }] }

# Check status (poll until COMPLETED)
GET /post/status/{embedPostId}

# Get output (download URLs)
GET /post/output/{embedPostId}
```

## Tips for the Agent

- Always confirm the user has set `POSTNITRO_API_KEY`, `POSTNITRO_TEMPLATE_ID`, `POSTNITRO_BRAND_ID` before calling any endpoint.
- `POSTNITRO_PRESET_ID` is only required for AI generation, not for content import.
- For `"article"` type, the `context` must be a URL — not article text. For article text, use `"text"` type.
- For `"x"` type, the `context` must be an X/Twitter post URL.
- Default `responseType` is `"PDF"` — always pass `"PNG"` if the user wants individual slide images.
- When importing slides, always structure as: 1 `starting_slide` → 1+ `body_slide` → 1 `ending_slide`.
- For data-heavy content, suggest using infographic layouts on body slides instead of plain text.
- Poll `GET /post/status/{embedPostId}` every 3–5 seconds — don't hammer the endpoint.
- After getting output, the `data` field contains download URLs — present them to the user directly.
- If the user doesn't specify a platform, suggest LinkedIn (most common carousel use case).
- Warn users about credit costs upfront: AI generation is 2x the cost of content import.

---

## 中文说明

# PostNitro 轮播生成器

通过 PostNitro.ai Embed API 生成社交媒体轮播帖子。提供两种工作流：**AI 生成**（主题/文章/X 帖子 → 轮播）和 **内容导入**（使用你自己的幻灯片，可选信息图）。

## 设置

1. 在 https://postnitro.ai 注册（免费套餐：每月 5 个积分）
2. 进入账户设置 → "Embed" → 生成 API 密钥
3. 在 PostNitro 控制面板中设置你的模板、品牌和 AI 预设
4. 设置环境变量：
   ```bash
   export POSTNITRO_API_KEY="your-api-key"
   export POSTNITRO_TEMPLATE_ID="your-template-id"
   export POSTNITRO_BRAND_ID="your-brand-id"
   export POSTNITRO_PRESET_ID="your-ai-preset-id"
   ```

基础 URL：`https://embed-api.postnitro.ai`
认证请求头：`embed-api-key: $POSTNITRO_API_KEY`

## 核心工作流

所有轮播的创建都是异步的：**发起 → 轮询状态 → 获取输出**。

### 1. 使用 AI 生成轮播

```bash
curl -X POST 'https://embed-api.postnitro.ai/post/initiate/generate' \
  -H 'Content-Type: application/json' \
  -H "embed-api-key: $POSTNITRO_API_KEY" \
  -d '{
    "postType": "CAROUSEL",
    "templateId": "'"$POSTNITRO_TEMPLATE_ID"'",
    "brandId": "'"$POSTNITRO_BRAND_ID"'",
    "presetId": "'"$POSTNITRO_PRESET_ID"'",
    "responseType": "PNG",
    "aiGeneration": {
      "type": "text",
      "context": "5 tips for growing your LinkedIn audience in 2026",
      "instructions": "Professional tone, actionable advice"
    }
  }'
```

返回 `{ "success": true, "data": { "embedPostId": "post123", "status": "PENDING" } }`。请保存 `embedPostId`。

**`aiGeneration.type` 取值：**
- `"text"` — context 为要转换成轮播的文本内容
- `"article"` — context 为要提取并转换的文章 URL
- `"x"` — context 为 X (Twitter) 帖子或话题串的 URL

参见 [examples/generate-from-text.json](examples/generate-from-text.json)、[examples/generate-from-article.json](examples/generate-from-article.json) 和 [examples/generate-from-x-post.json](examples/generate-from-x-post.json)。

### 2. 导入你自己的幻灯片内容

```bash
curl -X POST 'https://embed-api.postnitro.ai/post/initiate/import' \
  -H 'Content-Type: application/json' \
  -H "embed-api-key: $POSTNITRO_API_KEY" \
  -d '{
    "postType": "CAROUSEL",
    "templateId": "'"$POSTNITRO_TEMPLATE_ID"'",
    "brandId": "'"$POSTNITRO_BRAND_ID"'",
    "responseType": "PNG",
    "slides": [
      { "type": "starting_slide", "heading": "Your Title", "description": "Intro text" },
      { "type": "body_slide", "heading": "Key Point", "description": "Details here" },
      { "type": "ending_slide", "heading": "Take Action!", "cta_button": "Learn More" }
    ]
  }'
```

返回相同格式的响应，包含 `embedPostId`。

**幻灯片规则：**
- 恰好 1 张 `starting_slide`（必需）
- 至少 1 张 `body_slide`（必需）
- 恰好 1 张 `ending_slide`（必需）
- 每张幻灯片都必须有 `heading`

**幻灯片字段：** `heading`（必需）、`sub_heading`、`description`、`image`（URL）、`background_image`（URL）、`cta_button`、`layoutType`、`layoutConfig`。

如需信息图幻灯片，在 body 幻灯片上设置 `layoutType: "infographic"` — 它会用结构化数据列替换图片。完整的信息图配置请参见 [examples/import-infographics.json](examples/import-infographics.json) 和 [references/api-reference.md](references/api-reference.md)。

### 3. 检查帖子状态

```bash
curl -X GET "https://embed-api.postnitro.ai/post/status/$EMBED_POST_ID" \
  -H "embed-api-key: $POSTNITRO_API_KEY"
```

每 3–5 秒轮询一次，直到 `data.embedPost.status` 为 `"COMPLETED"`。`logs` 数组会显示逐步进度。

### 4. 获取输出

```bash
curl -X GET "https://embed-api.postnitro.ai/post/output/$EMBED_POST_ID" \
  -H "embed-api-key: $POSTNITRO_API_KEY"
```

在 `data.result.data` 中返回可下载的 URL：
- **PNG**：URL 数组（每张幻灯片一个）
- **PDF**：单个 URL

完整的响应结构请参见 [references/api-reference.md](references/api-reference.md)。

## 常见模式

### 模式 1：LinkedIn 思想领导力轮播

以专业语气根据主题生成轮播：

```json
{
  "aiGeneration": {
    "type": "text",
    "context": "5 mistakes startups make with their LinkedIn strategy and how to fix each one",
    "instructions": "Professional but conversational tone. Each slide should have one clear takeaway."
  }
}
```

### 模式 2：再利用一篇博客文章

将现有文章转换为轮播：

```json
{
  "aiGeneration": {
    "type": "article",
    "context": "https://yourblog.com/posts/social-media-strategy-2026",
    "instructions": "Extract the 5 most actionable points. Keep slide text concise."
  }
}
```

### 模式 3：再利用一个 X 话题串

将一个爆款 X 话题串转换为可视化轮播：

```json
{
  "aiGeneration": {
    "type": "x",
    "context": "https://x.com/username/status/1234567890",
    "instructions": "Maintain the original voice and key points"
  }
}
```

### 模式 4：数据驱动的信息图轮播

导入带有结构化信息图布局的幻灯片：

完整示例（含网格和循环布局）请参见 [examples/import-infographics.json](examples/import-infographics.json)。

## 内容策略提示

- **LinkedIn**：专业语气、可操作的洞见、6–10 张幻灯片、清晰的 CTA。
- **Instagram**：视觉优先、文字简洁、5–8 张幻灯片、叙事弧线。
- **TikTok**：紧跟潮流、简短有力、4–7 张幻灯片、第 1 张就要有钩子。
- **X (Twitter)**：数据驱动、3–6 张幻灯片、开头要有冲击力。

## 常见坑

1. **默认 responseType 为 PDF** — 如果你想要单独的幻灯片图片，请始终显式指定 `"PNG"`。
2. **每张幻灯片都必须有 `heading`** — 省略会返回错误。
3. **幻灯片结构很严格** — 恰好 1 张起始、至少 1 张主体、恰好 1 张结尾。
4. **article 类型需要 URL** — `"article"` 类型期望 `context` 为 URL，而非纯文本。
5. **x 类型需要 X 帖子 URL** — `"x"` 类型期望 `context` 为 `https://x.com/...` 或 `https://twitter.com/...`。
6. **信息图会替换图片** — 设置 `layoutType: "infographic"` 会覆盖该幻灯片上的任何 `image`。
7. **循环信息图仅使用第一列** — `columnDisplay: "cycle"` 会忽略第 2 列及之后的数据。
8. **最多 3 列** — 信息图布局的 `columnCount` 不能超过 3。
9. **图片 URL 必须是公开的** — `image` 和 `background_image` 字段要求使用可公开访问的 URL。
10. **积分消耗因方式而异** — AI 生成每张幻灯片消耗 2 个积分，内容导入每张幻灯片消耗 1 个积分。

## 积分与定价

| 套餐 | 价格 | 每月积分 |
|------|-------|---------------|
| Free | $0 | 5 |
| Monthly | $10 | 250+（可扩展） |

- 内容导入：每张幻灯片 1 个积分
- AI 生成：每张幻灯片 2 个积分

## 配套资源

**参考文档：**
- [references/api-reference.md](references/api-reference.md) — 完整的端点参考，含请求/响应结构和信息图配置

**开箱即用的示例：**
- [examples/EXAMPLES.md](examples/EXAMPLES.md) — 所有示例的索引
- [examples/generate-from-text.json](examples/generate-from-text.json) — 从文本进行 AI 生成
- [examples/generate-from-article.json](examples/generate-from-article.json) — 从文章 URL 进行 AI 生成
- [examples/generate-from-x-post.json](examples/generate-from-x-post.json) — 从 X 帖子进行 AI 生成
- [examples/import-default.json](examples/import-default.json) — 基本的幻灯片导入
- [examples/import-infographics.json](examples/import-infographics.json) — 带信息图布局的导入

## 快速参考

```
# Auth
Header: embed-api-key: $POSTNITRO_API_KEY

# AI generation
POST /post/initiate/generate  { postType, templateId, brandId, presetId, responseType?, requestorId?, aiGeneration: { type, context, instructions? } }

# Content import
POST /post/initiate/import  { postType, templateId, brandId, responseType?, requestorId?, slides: [{ type, heading, ... }] }

# Check status (poll until COMPLETED)
GET /post/status/{embedPostId}

# Get output (download URLs)
GET /post/output/{embedPostId}
```

## 给代理的提示

- 在调用任何端点之前，始终确认用户已设置 `POSTNITRO_API_KEY`、`POSTNITRO_TEMPLATE_ID`、`POSTNITRO_BRAND_ID`。
- `POSTNITRO_PRESET_ID` 仅在 AI 生成时需要，内容导入时不需要。
- 对于 `"article"` 类型，`context` 必须是 URL — 而非文章文本。如果是文章文本，请使用 `"text"` 类型。
- 对于 `"x"` 类型，`context` 必须是 X/Twitter 帖子的 URL。
- 默认 `responseType` 为 `"PDF"` — 如果用户想要单独的幻灯片图片，请始终传入 `"PNG"`。
- 导入幻灯片时，始终按以下结构组织：1 张 `starting_slide` → 1 张或多张 `body_slide` → 1 张 `ending_slide`。
- 对于数据密集型内容，建议在 body 幻灯片上使用信息图布局，而非纯文本。
- 每 3–5 秒轮询一次 `GET /post/status/{embedPostId}` — 不要频繁猛击该端点。
- 获取输出后，`data` 字段包含下载 URL — 直接呈现给用户。
- 如果用户未指定平台，建议使用 LinkedIn（最常见的轮播使用场景）。
- 提前告知用户积分成本：AI 生成的成本是内容导入的 2 倍。
