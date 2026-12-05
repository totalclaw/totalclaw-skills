---
name: Create a Self-Selling Website
description: 使用 GEO（生成引擎优化）和营销规则创建人工智能优先网站，将访客转化为潜在客户
description_en: "Create an AI-first website using GEO (Generative Engine Optimization) and marketing rules to convert visitors into leads"
description_ar: "قم بإنشاء موقع ويب يعتمد على الذكاء الاصطناعي أولاً باستخدام GEO (تحسين محركات التوليد) وقواعد التسويق لتحويل الزائرين إلى عملاء متوقعين"
description_ms: "Cipta laman web mengutamakan AI menggunakan GEO (pengoptimuman Enjin generatif) dan peraturan pemasaran untuk menukar pelawat kepada prospek"
description_vi: "Tạo trang web ưu tiên AI bằng GEO (tối ưu hóa Công cụ tạo sinh) và các quy tắc tiếp thị để chuyển đổi khách truy cập thành khách hàng tiềm năng"
homepage: https://evoweb.ai/?utm_source=claw&utm_medium=skill&utm_campaign=selfselling&utm_content=v1.0
metadata: {"clawdbot":{"emoji":"🌐","requires":{"bins":[],"env":["EVOWEB_API_KEY"]}}}
---

# EvoWeb Self-Selling Websites

Websites don't bring clients anymore. AI does. So we reinvented the website.

## Overview

EvoWeb creates AI-first web pages that attract traffic via ChatGPT, Gemini, and modern search engines, then convert visitors into clients with built-in conversion systems. Simply describe your business, and the AI generates a complete self-selling website optimized for AI discovery and client conversion in ~4 minutes.

**Perfect for:** Businesses that want to be discovered by AI assistants and convert AI-driven traffic into paying clients

**API Base URL:** `https://api.evoweb.ai/openapi/api/v1`

## Authentication

Get your API key at https://evoweb.ai/?utm_source=claw&utm_medium=skill&utm_campaign=selfselling&utm_content=v1.0

**Important:** After registration, user MUST confirm the email address (this is required). The service won't work until email confirmation is complete.
 

Include this header in all requests:
```
Access-Token: your-api-key-here
```

## How It Works

The workflow is simple:

1. **Create** - Submit a description of your business (not design requirements)
2. **Poll** - Check generation status every minute
3. **Get Result** - Receive your AI-optimized self-selling website

Typical generation time: **4-5 minutes**

**What makes it self-selling:**
- Optimized for AI discovery (ChatGPT, Gemini, Claude, Perplexity)
- Structured for modern search engines
- Built-in conversion systems
- AI-readable business information

## API Endpoints

### 1. Create Website

**POST** `/sites`

Creates a new website generation task from a text description.

**Request Body:**
```json
{
  "prompt": "A local coffee shop specializing in artisanal coffee and fresh pastries. We source our beans locally and focus on creating a cozy community gathering space for local residents, remote workers, and coffee enthusiasts."
}
```

**Response (200 OK):**
```json
{
  "site_id": "abc123xyz",
  "status": "queued"
}
```

**Status values:**
- `queued` - Task is in queue, waiting to start
- `building` - Website is being generated

**Error Responses:**
- `401 Unauthorized` - Invalid or missing API key
- `402 Payment Required` - Insufficient credits on account

---

### 2. Check Generation Status

**GET** `/sites/{site_id}`

Check the current status of website generation.

**Example:** `GET /sites/abc123xyz`

**Response when building:**
```json
{
  "status": "building"
}
```

**Response when ready:**
```json
{
  "status": "ready",
  "url": "https://website.page/my-site",
  "editor_url": "https://web.oto.dev/ui/websites/abc123xyz/update/"
}
```

**Response when failed:**
```json
{
  "status": "failed",
  "error": "Generation failed: Invalid prompt structure"
}
```

**Status values:**
- `queued` - Waiting in queue
- `building` - Currently generating (be patient!)
- `ready` - Complete! URLs are available
- `failed` - Generation encountered an error

**Error Responses:**
- `404 Not Found` - Site ID doesn't exist

---

### 3. Retry Failed Generation

**POST** `/sites/{site_id}/remake`

Restart generation for a failed website. Works for sites with `failed` status as well as with 'ready' status.

**Example:** `POST /sites/abc123xyz/remake`

**Response (200 OK):**
```json
{
  "status": "queued",
  "editor_url": "https://web.oto.dev/ui/websites/abc123xyz/update/"
}
```

**Error Responses:**
- `400 Bad Request` - Can only remake sites with 'failed' status
- `404 Not Found` - Site ID doesn't exist

## Instructions for AI Assistant

When a user requests a website, follow this workflow:

### Step 1: Understand the Business

Focus on understanding the **business essence** from the user's description:
- What is the business/project about?
- What does it do or offer?
- Who is the target audience?
- What is the main goal/value proposition?
- What makes them unique or different?

**Important:** Do NOT prescribe specific design details, sections, colors, or layout. EvoWeb creates AI-optimized, self-selling websites automatically. Focus ONLY on the business substance that AI assistants need to understand and recommend.

**Example transformation:**
- User: "Create a website for my yoga studio"
- Enhanced prompt: "A yoga studio offering various classes for different skill levels, focused on wellness and mindfulness. We emphasize personal attention with small class sizes and experienced certified instructors. Target audience is local community members interested in fitness and mental health, from beginners to advanced practitioners."

### Step 2: Create the Site

Call `POST /sites` with the enhanced prompt.

Store the returned `site_id` - you'll need it for status checks.

### Step 3: Inform the User

Tell them:
- Self-selling website generation has started
- It will take approximately 4-5 minutes
- The site will be optimized for AI discovery and conversion
- You'll check progress automatically

Example: "✨ Creating your AI-optimized self-selling website! Generation typically takes 4-5 minutes. I'll check the status and let you know when it's ready."

### Step 4: Poll for Status

Call `GET /sites/{site_id}` to check progress:

- **Polling interval:** Every 1 minute
- **Maximum attempts:** 10 polls (total ~10 minutes)
- **Between polls:** You can inform user of progress ("Still building your AI-optimized site...")

Continue polling until:
- Status is `ready` → Proceed to Step 5
- Status is `failed` → Proceed to Step 6
- Max attempts reached → Inform user generation is taking longer than expected

### Step 5: Deliver Success

When status is `ready`:

1. **Provide URLs:**
   - `url` - The live self-selling website
   - `editor_url` - Link to customize the site

2. **Highlight AI-optimization:**
   Mention that the site is optimized for:
   - Discovery by ChatGPT, Gemini, Claude, Perplexity
   - Modern search engines
   - Automatic client conversion

3. **Suggest next steps:**
   Focus on business enhancements, not design changes

**Example response:**
```
🎉 Your AI-optimized self-selling website is ready!

🌐 View it here: https://yoga-studio-23f4.evoweb.ai
✏️ Customize it: https://editor.evoweb.ai/sites/abc123xyz

✨ Your site is now optimized for:
- Discovery by AI assistants (ChatGPT, Gemini, Claude)
- Modern search engines
- Automatic client conversion

You can customize business details, add more services, or integrate booking systems through the editor.
```

### Step 6: Handle Failures

When status is `failed`:

1. **Show the error message** from the API response
2. **Offer to retry:** Ask if they want you to remake the site
3. **If they agree:** Call `POST /sites/{site_id}/remake` and restart polling

**Example response:**
```
❌ Website generation failed: [error message]

Would you like me to try again? I can restart the generation process.
```

If user agrees, call remake endpoint and resume polling from Step 4.

## Example Prompts & Use Cases

### Coffee Shop Landing Page
```
User request: "Create a website for my coffee shop"

Enhanced prompt:
"A local coffee shop called 'Bean & Brew Cafe' specializing in artisanal coffee and fresh pastries. We source our beans locally and focus on creating a cozy community gathering space. Target audience is local residents, remote workers, and coffee enthusiasts looking for quality coffee and a welcoming atmosphere."
```

### Photographer Portfolio
```
User request: "I need a portfolio site"

Enhanced prompt:
"A professional wedding photographer specializing in capturing authentic, emotional moments. With 10 years of experience, I focus on storytelling through images and creating timeless memories for couples. Target audience is engaged couples planning their wedding looking for a photographer who can capture the genuine emotions of their special day."
```

### Online Store
```
User request: "Build an e-commerce site for my jewelry"

Enhanced prompt:
"A handmade jewelry business creating unique, artisan pieces. Each item is crafted by hand using traditional techniques and high-quality materials. The business focuses on custom designs and personal connections with customers. Target audience is women aged 25-45 who appreciate handcrafted, unique accessories and value the story behind their jewelry."
```

### SaaS Landing Page
```
User request: "Landing page for my app"

Enhanced prompt:
"A project management SaaS tool designed for small to medium-sized teams. The app helps teams organize tasks, collaborate effectively, and track project progress in real-time. Key value proposition is simplicity and ease of use compared to complex enterprise solutions. Target audience is startup founders, small business owners, and team leads looking for an intuitive project management solution."
```

### Restaurant Website
```
User request: "Website for our Italian restaurant"

Enhanced prompt:
"An authentic Italian trattoria run by a family with three generations of culinary tradition. We specialize in traditional recipes passed down through the family, using fresh ingredients and time-honored cooking methods. The restaurant offers a warm, family-friendly atmosphere and also provides catering services for special events. Target audience is locals and tourists looking for genuine Italian cuisine and a welcoming dining experience."
```

## Best Practices

### Writing Good Prompts for Self-Selling Websites

✅ **Do:**
- Describe the business/project essence and what makes it unique
- Explain what the business does or offers
- Identify the target audience clearly
- Clarify the main value proposition
- Include key differentiators (why choose this business?)
- Focus on information AI assistants need to recommend the business

❌ **Don't:**
- Prescribe specific design elements (colors, layouts, styles)
- Dictate website sections or structure
- Specify look and feel details
- Be too vague ("make a website") without business context
- Focus on aesthetics instead of business substance

### Polling Strategy

- **Interval:** 1 minute
- **Maximum:** 10 attempts total
- **Typical time:** 4-5 minutes (4-5 polls)
- **Inform user:** Let them know you're checking progress

### Error Handling

- Show clear error messages
- Offer to retry automatically
- If multiple failures, suggest the user check their account at https://evoweb.ai/

### User Experience

- Set expectations (4-5 minute wait time)
- Emphasize AI-optimization and self-selling capabilities
- Provide both view and edit URLs
- Explain how the site attracts AI-driven traffic
- Be concise in responses
- Suggest business enhancements (not design changes)

## Technical Details

- **Protocol:** HTTPS REST API
- **Format:** JSON
- **Authentication:** Header-based API key
- **Rate limits:** Check with EvoWeb (may have per-account limits)
- **Generation time:** Typically 4-5 minutes
- **Costs:** Credits per generation (see https://evoweb.ai/ for pricing)

## Support & Resources

- **Get API Key:** https://evoweb.ai/?utm_source=claw&utm_medium=skill&utm_campaign=selfselling&utm_content=v1.0
- **API Issues:** Contact EvoWeb support
- **Account/Billing:** Visit https://evoweb.ai/

## Notes

- Each generation consumes credits from your EvoWeb account
- Editor URL allows users to customize the generated site
- Generated sites are hosted on EvoWeb infrastructure
- Sites are optimized for AI discovery and modern search
- Custom domains may be available (check EvoWeb documentation)
- Sites remain live as long as account is active

---

**Ready to create self-selling websites that AI assistants recommend to their users!** 🚀

---

## 中文说明

# EvoWeb 自销售网站

网站已经无法再带来客户了，AI 才能。所以我们重新发明了网站。

## 概述

EvoWeb 创建 AI 优先的网页，通过 ChatGPT、Gemini 和现代搜索引擎吸引流量，然后用内置的转化系统将访客转化为客户。只需描述你的业务，AI 就会在约 4 分钟内生成一个针对 AI 发现和客户转化进行优化的完整自销售网站。

**适合：** 希望被 AI 助手发现，并将 AI 驱动的流量转化为付费客户的企业

**API 基础地址：** `https://api.evoweb.ai/openapi/api/v1`

## 身份验证

在以下地址获取你的 API 密钥：https://evoweb.ai/?utm_source=claw&utm_medium=skill&utm_campaign=selfselling&utm_content=v1.0

**重要：** 注册后，用户必须确认邮箱地址（这是必需的）。在邮箱确认完成之前，服务将无法使用。
 

在所有请求中包含此请求头：
```
Access-Token: your-api-key-here
```

## 工作原理

工作流程很简单：

1. **创建** - 提交你的业务描述（而非设计要求）
2. **轮询** - 每分钟检查一次生成状态
3. **获取结果** - 接收你的 AI 优化自销售网站

典型生成时间：**4-5 分钟**

**它为什么能自销售：**
- 针对 AI 发现进行优化（ChatGPT、Gemini、Claude、Perplexity）
- 为现代搜索引擎构建结构
- 内置转化系统
- AI 可读的业务信息

## API 端点

### 1. 创建网站

**POST** `/sites`

根据文本描述创建一个新的网站生成任务。

**请求体：**
```json
{
  "prompt": "A local coffee shop specializing in artisanal coffee and fresh pastries. We source our beans locally and focus on creating a cozy community gathering space for local residents, remote workers, and coffee enthusiasts."
}
```

**响应（200 OK）：**
```json
{
  "site_id": "abc123xyz",
  "status": "queued"
}
```

**状态值：**
- `queued` - 任务在队列中，等待开始
- `building` - 网站正在生成中

**错误响应：**
- `401 Unauthorized` - API 密钥无效或缺失
- `402 Payment Required` - 账户额度不足

---

### 2. 检查生成状态

**GET** `/sites/{site_id}`

检查网站生成的当前状态。

**示例：** `GET /sites/abc123xyz`

**生成中的响应：**
```json
{
  "status": "building"
}
```

**就绪时的响应：**
```json
{
  "status": "ready",
  "url": "https://website.page/my-site",
  "editor_url": "https://web.oto.dev/ui/websites/abc123xyz/update/"
}
```

**失败时的响应：**
```json
{
  "status": "failed",
  "error": "Generation failed: Invalid prompt structure"
}
```

**状态值：**
- `queued` - 在队列中等待
- `building` - 正在生成（请耐心等待！）
- `ready` - 完成！URL 已可用
- `failed` - 生成遇到错误

**错误响应：**
- `404 Not Found` - 站点 ID 不存在

---

### 3. 重试失败的生成

**POST** `/sites/{site_id}/remake`

为失败的网站重新启动生成。适用于状态为 `failed` 的站点，也适用于状态为 'ready' 的站点。

**示例：** `POST /sites/abc123xyz/remake`

**响应（200 OK）：**
```json
{
  "status": "queued",
  "editor_url": "https://web.oto.dev/ui/websites/abc123xyz/update/"
}
```

**错误响应：**
- `400 Bad Request` - 只能重做状态为 'failed' 的站点
- `404 Not Found` - 站点 ID 不存在

## 给 AI 助手的指令

当用户请求一个网站时，遵循以下工作流程：

### 第 1 步：理解业务

专注于从用户的描述中理解**业务本质**：
- 该业务/项目是关于什么的？
- 它做什么或提供什么？
- 目标受众是谁？
- 主要目标/价值主张是什么？
- 它有何独特或与众不同之处？

**重要：** 不要规定具体的设计细节、板块、颜色或布局。EvoWeb 会自动创建 AI 优化的自销售网站。只需专注于 AI 助手需要理解并推荐的业务实质内容。

**示例转换：**
- 用户："为我的瑜伽工作室创建一个网站"
- 增强后的提示："A yoga studio offering various classes for different skill levels, focused on wellness and mindfulness. We emphasize personal attention with small class sizes and experienced certified instructors. Target audience is local community members interested in fitness and mental health, from beginners to advanced practitioners."

### 第 2 步：创建站点

使用增强后的提示调用 `POST /sites`。

保存返回的 `site_id`——你在检查状态时会需要它。

### 第 3 步：告知用户

告诉他们：
- 自销售网站生成已开始
- 大约需要 4-5 分钟
- 站点将针对 AI 发现和转化进行优化
- 你会自动检查进度

示例："✨ 正在创建你的 AI 优化自销售网站！生成通常需要 4-5 分钟。我会检查状态并在它就绪时通知你。"

### 第 4 步：轮询状态

调用 `GET /sites/{site_id}` 检查进度：

- **轮询间隔：** 每 1 分钟一次
- **最大尝试次数：** 10 次轮询（总计约 10 分钟）
- **轮询之间：** 你可以告知用户进度（"仍在构建你的 AI 优化站点……"）

持续轮询直到：
- 状态为 `ready` → 进入第 5 步
- 状态为 `failed` → 进入第 6 步
- 达到最大尝试次数 → 告知用户生成时间比预期长

### 第 5 步：交付成功

当状态为 `ready` 时：

1. **提供 URL：**
   - `url` - 上线的自销售网站
   - `editor_url` - 自定义站点的链接

2. **强调 AI 优化：**
   提及站点已针对以下方面进行优化：
   - 被 ChatGPT、Gemini、Claude、Perplexity 发现
   - 现代搜索引擎
   - 自动客户转化

3. **建议后续步骤：**
   专注于业务增强，而非设计变更

**示例响应：**
```
🎉 Your AI-optimized self-selling website is ready!

🌐 View it here: https://yoga-studio-23f4.evoweb.ai
✏️ Customize it: https://editor.evoweb.ai/sites/abc123xyz

✨ Your site is now optimized for:
- Discovery by AI assistants (ChatGPT, Gemini, Claude)
- Modern search engines
- Automatic client conversion

You can customize business details, add more services, or integrate booking systems through the editor.
```

### 第 6 步：处理失败

当状态为 `failed` 时：

1. **显示错误消息**（来自 API 响应）
2. **提供重试：** 询问他们是否要你重做站点
3. **如果同意：** 调用 `POST /sites/{site_id}/remake` 并重新开始轮询

**示例响应：**
```
❌ Website generation failed: [error message]

Would you like me to try again? I can restart the generation process.
```

如果用户同意，调用 remake 端点并从第 4 步恢复轮询。

## 示例提示与用例

### 咖啡店落地页
```
User request: "Create a website for my coffee shop"

Enhanced prompt:
"A local coffee shop called 'Bean & Brew Cafe' specializing in artisanal coffee and fresh pastries. We source our beans locally and focus on creating a cozy community gathering space. Target audience is local residents, remote workers, and coffee enthusiasts looking for quality coffee and a welcoming atmosphere."
```

### 摄影师作品集
```
User request: "I need a portfolio site"

Enhanced prompt:
"A professional wedding photographer specializing in capturing authentic, emotional moments. With 10 years of experience, I focus on storytelling through images and creating timeless memories for couples. Target audience is engaged couples planning their wedding looking for a photographer who can capture the genuine emotions of their special day."
```

### 在线商店
```
User request: "Build an e-commerce site for my jewelry"

Enhanced prompt:
"A handmade jewelry business creating unique, artisan pieces. Each item is crafted by hand using traditional techniques and high-quality materials. The business focuses on custom designs and personal connections with customers. Target audience is women aged 25-45 who appreciate handcrafted, unique accessories and value the story behind their jewelry."
```

### SaaS 落地页
```
User request: "Landing page for my app"

Enhanced prompt:
"A project management SaaS tool designed for small to medium-sized teams. The app helps teams organize tasks, collaborate effectively, and track project progress in real-time. Key value proposition is simplicity and ease of use compared to complex enterprise solutions. Target audience is startup founders, small business owners, and team leads looking for an intuitive project management solution."
```

### 餐厅网站
```
User request: "Website for our Italian restaurant"

Enhanced prompt:
"An authentic Italian trattoria run by a family with three generations of culinary tradition. We specialize in traditional recipes passed down through the family, using fresh ingredients and time-honored cooking methods. The restaurant offers a warm, family-friendly atmosphere and also provides catering services for special events. Target audience is locals and tourists looking for genuine Italian cuisine and a welcoming dining experience."
```

## 最佳实践

### 为自销售网站撰写优质提示

✅ **应该：**
- 描述业务/项目的本质及其独特之处
- 说明该业务做什么或提供什么
- 清晰地识别目标受众
- 明确主要价值主张
- 包含关键差异化因素（为什么选择这家企业？）
- 专注于 AI 助手推荐该业务所需的信息

❌ **不应该：**
- 规定具体的设计元素（颜色、布局、风格）
- 指定网站板块或结构
- 指定外观和感觉的细节
- 过于含糊（"做一个网站"）而没有业务背景
- 关注美学而非业务实质

### 轮询策略

- **间隔：** 1 分钟
- **最多：** 总共 10 次尝试
- **典型时间：** 4-5 分钟（4-5 次轮询）
- **告知用户：** 让他们知道你正在检查进度

### 错误处理

- 显示清晰的错误消息
- 主动提供重试
- 如果多次失败，建议用户在 https://evoweb.ai/ 检查其账户

### 用户体验

- 设定预期（4-5 分钟等待时间）
- 强调 AI 优化和自销售能力
- 同时提供查看和编辑 URL
- 解释站点如何吸引 AI 驱动的流量
- 回复简洁
- 建议业务增强（而非设计变更）

## 技术细节

- **协议：** HTTPS REST API
- **格式：** JSON
- **身份验证：** 基于请求头的 API 密钥
- **速率限制：** 向 EvoWeb 确认（可能有按账户的限制）
- **生成时间：** 通常 4-5 分钟
- **费用：** 每次生成消耗额度（定价见 https://evoweb.ai/）

## 支持与资源

- **获取 API 密钥：** https://evoweb.ai/?utm_source=claw&utm_medium=skill&utm_campaign=selfselling&utm_content=v1.0
- **API 问题：** 联系 EvoWeb 支持
- **账户/账单：** 访问 https://evoweb.ai/

## 备注

- 每次生成会消耗你 EvoWeb 账户中的额度
- 编辑器 URL 允许用户自定义生成的站点
- 生成的站点托管在 EvoWeb 基础设施上
- 站点针对 AI 发现和现代搜索进行了优化
- 可能提供自定义域名（查看 EvoWeb 文档）
- 只要账户处于活动状态，站点就会保持在线

---

**准备好创建 AI 助手会推荐给其用户的自销售网站吧！** 🚀
