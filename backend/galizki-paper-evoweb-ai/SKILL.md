---
name: Scientific Article PDF Generator
description: 通过人工智能驱动的研究和引文生成可发表的 PDF 格式的科学文章
description_en: "Generate publishable scientific articles in PDF format with AI-driven research and citations"
description_ar: "أنشئ مقالات علمية قابلة للنشر بتنسيق PDF باستخدام الأبحاث والاستشهادات المستندة إلى الذكاء الاصطناعي"
description_ms: "Hasilkan artikel saintifik dalam format PDF yang boleh diterbitkan melalui penyelidikan dan penjanaan sitasi yang dipacu AI."
description_vi: "Tạo bài báo khoa học định dạng PDF có thể xuất bản thông qua nghiên cứu và tạo trích dẫn do AI điều khiển"
homepage: https://paper.evoweb.ai/?utm_source=claw&utm_medium=skill&utm_campaign=paper&utm_content=v1.0.0
metadata: {"clawdbot":{"emoji":"📄","requires":{"bins":[],"env":["EVOWEB_API_KEY"]}}}
---

# Paper.EvoWeb.ai Scientific Article PDF Generator

Generate scientific articles in PDF format with AI-powered content enrichment, citations, and professional formatting.

## Overview

Paper.EvoWeb.ai transforms draft text and product information into publication-ready scientific articles. The system enriches your content with research, adds proper citations, generates visualizations, and exports a professionally formatted PDF document.

**Perfect for:** Scientific papers, product research articles, white papers, technical documentation

**API Base URL:** `https://paper.evoweb.ai`

## Authentication

Get your API key at https://hub.oto.dev/app/register?utm_source=claw&utm_medium=skill&utm_campaign=paper&utm_content=v1.0.0

**Important:** After registration, user MUST confirm the email.

The API Key will be displayed in the Dashboard under the "API Key Settings" section.

Include this header in all requests:
```
Access-Token: your-api-key-here
```

## How It Works

The workflow is straightforward:

1. **Submit** - Send article parameters including title, product info, and draft text
2. **Generate** - AI enriches content with research, citations, and formatting
3. **Download** - Receive PDF file automatically

Typical generation time: **2-5 minutes**

## API Endpoints

### Generate Scientific Article PDF

**POST** `/`

Generates a scientific article in PDF format from provided text and product information. The PDF file will be returned as a binary response with automatic browser download.

**Request Headers:**
```
Access-Token: your-api-key-here
Content-Type: application/x-www-form-urlencoded
```

**Request Body (form-urlencoded):**

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `article_title` | string | Yes | - | The main title that will appear at the top of the PDF (max 200 chars) |
| `article_subtitle` | string | No | - | Optional subtitle or author/affiliation line (max 300 chars) |
| `product_name` | string | Yes | - | The target product name that can be referenced throughout the article (max 120 chars) |
| `product_url` | string (URL) | No | - | Link to the official product page (will be cited in references) |
| `product_url_priority` | boolean | No | true | If checked, the product URL will be cited as the primary source |
| `product_facts` | string (text) | Yes | - | Key facts, descriptions, and figures verified by the client |
| `source_text` | string (text) | Yes | - | The base text draft to expand. Free-form input is accepted |
| `research_focus` | string | No | - | Optional description of the research focus to guide the output |
| `include_sources` | boolean | No | true | Include references and citations in the article |
| `enable_research` | boolean | No | false | If enabled, the system will gather sources and citations before writing the article |
| `include_charts` | boolean | No | false | Generate 1-3 data visualizations based on the research findings |

**Example Request:**
```json
{
  "article_title": "Effects of Hyaluronic Acid on Skin Hydration",
  "article_subtitle": "A Comprehensive Review",
  "product_name": "HydraGlow Serum",
  "product_url": "https://example.com/hydraglow-serum",
  "product_url_priority": true,
  "product_facts": "Contains 2% hyaluronic acid, clinically tested on 100 participants, showed 45% improvement in skin hydration after 4 weeks, dermatologist approved, suitable for all skin types",
  "source_text": "Hyaluronic acid is a naturally occurring substance in the human body that plays a crucial role in skin hydration. This study examines the effectiveness of topical hyaluronic acid applications in improving skin moisture levels and overall skin health.",
  "research_focus": "impact on skin health and hydration levels",
  "include_sources": true,
  "enable_research": true,
  "include_charts": true
}
```

**Response (200 OK):**
- **Content-Type:** `application/pdf`
- **Content-Disposition:** `attachment; filename="article-title.pdf"`
- **Body:** Binary PDF file data

The PDF file will be automatically downloaded by the browser.

**Error Responses:**
- `400 Bad Request` - Missing required fields or invalid data
- `401 Unauthorized` - Invalid or missing API key
- `402 Payment Required` - Insufficient credits on account
- `500 Internal Server Error` - Generation failed

## Instructions for AI Assistant

When a user requests a scientific article PDF, follow this workflow:

### Step 1: Gather Required Information

Ensure you have all required fields:
- **Article title** - Clear, descriptive title for the paper
- **Product name** - The product being discussed
- **Product facts** - Verified claims and data about the product
- **Source text** - The base draft text to expand

Ask the user for any missing required information.

### Step 2: Enhance Optional Fields

Encourage users to provide:
- **Article subtitle** - Add author names, affiliations, or subtitle
- **Product URL** - Official product page for citations
- **Research focus** - Specific areas to emphasize

### Step 3: Configure Generation Options

Ask about preferences:
- **Enable Deep Research Mode** (`enable_research`) - Gather external sources and citations (takes longer but more comprehensive)
- **Include Charts** (`include_charts`) - Add 1-3 data visualizations
- **Include Sources** (`include_sources`) - Add references section

**Default recommendations:**
- `include_sources: true` - Always include citations
- `enable_research: true` - For comprehensive articles
- `include_charts: false` - Only if data visualization would be valuable

### Step 4: Submit the Request

Call `POST /` with all parameters as form-urlencoded data.

**Important:** The response will be a binary PDF file. Handle it appropriately:
- Inform the user that the PDF is being generated
- The file will download automatically in their browser
- Generation typically takes 2-5 minutes

### Step 5: Inform the User

Tell them:
- PDF generation has started
- Expected completion time (2-5 minutes)
- The file will download automatically when ready

**Example message:**
```
📄 Generating your scientific article PDF now!

Title: "Effects of Hyaluronic Acid on Skin Hydration"
Product: HydraGlow Serum
Options: Deep research mode enabled, charts included

⏱️ This typically takes 3-5 minutes. The PDF will download automatically when ready.
```

### Step 6: Handle Errors

If the request fails:
- Show the error message clearly
- For `400 Bad Request` - Check required fields and data format
- For `401 Unauthorized` - Verify API key
- For `402 Payment Required` - User needs to add credits at https://paper.evoweb.ai/
- For `500 Internal Server Error` - Suggest trying again or simplifying the request

## Example Use Cases

### Product Research Article
```
User: "Create a scientific paper about our new anti-aging cream"

Required info:
- Article title: "Clinical Evaluation of Advanced Retinol Complex in Anti-Aging Treatment"
- Article subtitle: "A 12-Week Study on Wrinkle Reduction and Skin Elasticity"
- Product name: "AgeLess Retinol Cream"
- Product facts: "Contains 0.5% retinol, tested on 150 participants aged 35-65, showed 38% reduction in fine lines, 42% improvement in skin elasticity, dermatologically tested"
- Source text: "Retinol has been recognized as one of the most effective anti-aging ingredients in skincare. This clinical study evaluates the effectiveness of a novel retinol formulation..."
- Research focus: "anti-aging effects and wrinkle reduction"
- Enable research: true
- Include charts: true
```

### Product Comparison Study
```
User: "Need a paper comparing different protein supplements"

Required info:
- Article title: "Comparative Analysis of Whey Protein Isolate Formulations"
- Product name: "PureFit Whey Protein"
- Product facts: "99% protein purity, 25g protein per serving, contains all essential amino acids, lactose-free, tested for heavy metals"
- Source text: "Protein supplementation is crucial for muscle recovery and growth. This paper examines various protein sources and their bioavailability..."
- Research focus: "protein absorption rates and muscle recovery"
- Enable research: true
```

### White Paper for B2B
```
User: "Write a white paper about our enterprise software solution"

Required info:
- Article title: "Improving Enterprise Productivity Through AI-Powered Workflow Automation"
- Article subtitle: "A Technical White Paper"
- Product name: "WorkflowPro AI"
- Product url: "https://example.com/workflowpro"
- Product facts: "Reduces manual task processing by 65%, integrates with 200+ enterprise tools, processes 1M+ tasks monthly, 99.9% uptime SLA"
- Source text: "Modern enterprises face increasing pressure to optimize workflows and reduce operational costs. This white paper presents a comprehensive analysis..."
- Research focus: "workflow automation and ROI in enterprise environments"
- Enable research: true
- Include charts: true
```

## Best Practices

### Writing Effective Article Content

✅ **Do:**
- Provide clear, factual product information
- Include specific numbers and verified claims
- Write comprehensive source text with key points
- Specify research focus for targeted content
- Enable deep research for comprehensive articles

❌ **Don't:**
- Submit vague or unverified claims
- Provide minimal source text
- Skip important product details
- Expect the AI to invent data or facts

### Product Facts Guidelines

Include specific, measurable information:
- Clinical trial results (if available)
- Ingredients and concentrations
- Target audience or use cases
- Certifications or approvals
- Performance metrics
- Safety information

**Example:**
```
Good: "Contains 10% vitamin C, clinically tested on 200 participants, showed 52% improvement in skin brightness after 8 weeks, dermatologically approved, suitable for sensitive skin"

Poor: "Good vitamin C product that works well"
```

### Choosing Generation Options

**Enable Deep Research Mode when:**
- Creating comprehensive research papers
- Need external citations and references
- Topic requires supporting scientific evidence
- Higher quality output is priority over speed

**Include Charts when:**
- Presenting statistical data
- Comparing multiple products or studies
- Visualizing trends or results
- Data would enhance understanding

**Include Sources when:**
- Academic or professional audience
- Credibility is important
- Need to reference external research
- Building trust in claims

### Title Writing Tips

Create clear, professional titles:
- Use descriptive, specific language
- Include key terms (product type, benefit, study type)
- Keep under 200 characters
- Follow academic title conventions

**Examples:**
- "Clinical Efficacy of Topical Vitamin C in Treating Hyperpigmentation: A 12-Week Study"
- "Comparative Analysis of Plant-Based Protein Sources for Athletic Performance"
- "The Role of Probiotics in Digestive Health: A Comprehensive Review"

## Technical Details

- **Protocol:** HTTPS REST API
- **Format:** Form-urlencoded input, PDF binary output
- **Authentication:** Header-based API key
- **Response:** Binary PDF file with automatic download
- **Generation time:** Typically 2-5 minutes
- **Max field lengths:** See parameter table above
- **Costs:** Credits per generation (see https://paper.evoweb.ai/ for pricing)

## File Download Handling

The PDF response includes these headers:
```
Content-Type: application/pdf
Content-Disposition: attachment; filename="sanitized-article-title.pdf"
```

The filename is automatically generated from the article title:
- Cyrillic characters are transliterated to Latin
- Spaces converted to hyphens
- Invalid characters removed
- Limited to 100 characters
- Falls back to "article-config.pdf" if title is empty

## Support & Resources

- **Get API Key:** https://hub.oto.dev/app/register?utm_source=claw&utm_medium=skill&utm_campaign=paper&utm_content=v1.0.0
- **Homepage:** https://paper.evoweb.ai/
- **API Issues:** Contact Paper.EvoWeb.ai support
- **Account/Billing:** Visit https://paper.evoweb.ai/

## Notes

- Each generation consumes credits from your account
- PDF quality depends on input quality (detailed facts and source text produce better results)
- Deep research mode takes longer but provides more comprehensive content
- Charts are generated based on data in product facts and research findings
- All content is AI-generated and should be reviewed before publication
- The system prioritizes product URL as source when `product_url_priority` is true

---

**Ready to generate publication-ready scientific articles!** 📄✨

---

## 中文说明

# Paper.EvoWeb.ai 科学文章 PDF 生成器

通过 AI 驱动的内容增强、引文和专业排版，生成 PDF 格式的科学文章。

## 概述

Paper.EvoWeb.ai 将草稿文本和产品信息转化为可发表的科学文章。系统通过研究丰富你的内容、添加恰当的引文、生成可视化图表，并导出专业排版的 PDF 文档。

**非常适合：** 科学论文、产品研究文章、白皮书、技术文档

**API 基础 URL：** `https://paper.evoweb.ai`

## 认证

在 https://hub.oto.dev/app/register?utm_source=claw&utm_medium=skill&utm_campaign=paper&utm_content=v1.0.0 获取你的 API 密钥

**重要：** 注册后，用户必须确认邮箱。

API 密钥将显示在 Dashboard 的 “API Key Settings” 区域。

在所有请求中包含此请求头：
```
Access-Token: your-api-key-here
```

## 工作原理

工作流很简单：

1. **提交** - 发送文章参数，包括标题、产品信息和草稿文本
2. **生成** - AI 通过研究、引文和排版丰富内容
3. **下载** - 自动接收 PDF 文件

典型生成时间：**2-5 分钟**

## API 端点

### 生成科学文章 PDF

**POST** `/`

根据提供的文本和产品信息生成 PDF 格式的科学文章。PDF 文件将作为二进制响应返回，并自动触发浏览器下载。

**请求头：**
```
Access-Token: your-api-key-here
Content-Type: application/x-www-form-urlencoded
```

**请求体（form-urlencoded）：**

| 字段 | 类型 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| `article_title` | string | 是 | - | 将显示在 PDF 顶部的主标题（最多 200 字符） |
| `article_subtitle` | string | 否 | - | 可选的副标题或作者/单位行（最多 300 字符） |
| `product_name` | string | 是 | - | 可在全文中引用的目标产品名称（最多 120 字符） |
| `product_url` | string (URL) | 否 | - | 官方产品页面链接（将在参考文献中引用） |
| `product_url_priority` | boolean | 否 | true | 如勾选，产品 URL 将作为主要来源被引用 |
| `product_facts` | string (text) | 是 | - | 由客户验证的关键事实、描述和数据 |
| `source_text` | string (text) | 是 | - | 用于扩展的基础草稿文本。接受自由格式输入 |
| `research_focus` | string | 否 | - | 用于引导输出的研究重点的可选描述 |
| `include_sources` | boolean | 否 | true | 在文章中包含参考文献和引文 |
| `enable_research` | boolean | 否 | false | 如启用，系统将在撰写文章前收集来源和引文 |
| `include_charts` | boolean | 否 | false | 根据研究结果生成 1-3 个数据可视化图表 |

**示例请求：**
```json
{
  "article_title": "Effects of Hyaluronic Acid on Skin Hydration",
  "article_subtitle": "A Comprehensive Review",
  "product_name": "HydraGlow Serum",
  "product_url": "https://example.com/hydraglow-serum",
  "product_url_priority": true,
  "product_facts": "Contains 2% hyaluronic acid, clinically tested on 100 participants, showed 45% improvement in skin hydration after 4 weeks, dermatologist approved, suitable for all skin types",
  "source_text": "Hyaluronic acid is a naturally occurring substance in the human body that plays a crucial role in skin hydration. This study examines the effectiveness of topical hyaluronic acid applications in improving skin moisture levels and overall skin health.",
  "research_focus": "impact on skin health and hydration levels",
  "include_sources": true,
  "enable_research": true,
  "include_charts": true
}
```

**响应（200 OK）：**
- **Content-Type：** `application/pdf`
- **Content-Disposition：** `attachment; filename="article-title.pdf"`
- **Body：** 二进制 PDF 文件数据

PDF 文件将由浏览器自动下载。

**错误响应：**
- `400 Bad Request` - 缺少必填字段或数据无效
- `401 Unauthorized` - API 密钥无效或缺失
- `402 Payment Required` - 账户额度不足
- `500 Internal Server Error` - 生成失败

## 给 AI 助手的说明

当用户请求科学文章 PDF 时，遵循以下工作流：

### 第 1 步：收集必填信息

确保你拥有所有必填字段：
- **文章标题** - 论文的清晰、描述性标题
- **产品名称** - 所讨论的产品
- **产品事实** - 关于产品的已验证主张和数据
- **源文本** - 用于扩展的基础草稿文本

向用户询问任何缺失的必填信息。

### 第 2 步：增强可选字段

鼓励用户提供：
- **文章副标题** - 添加作者姓名、单位或副标题
- **产品 URL** - 用于引用的官方产品页面
- **研究重点** - 需要强调的具体方面

### 第 3 步：配置生成选项

询问偏好：
- **启用深度研究模式**（`enable_research`）- 收集外部来源和引文（耗时更长但更全面）
- **包含图表**（`include_charts`）- 添加 1-3 个数据可视化图表
- **包含来源**（`include_sources`）- 添加参考文献部分

**默认建议：**
- `include_sources: true` - 始终包含引文
- `enable_research: true` - 用于全面的文章
- `include_charts: false` - 仅当数据可视化有价值时

### 第 4 步：提交请求

以 form-urlencoded 数据调用 `POST /` 并附上所有参数。

**重要：** 响应将是二进制 PDF 文件。请妥善处理：
- 告知用户正在生成 PDF
- 文件将在其浏览器中自动下载
- 生成通常需要 2-5 分钟

### 第 5 步：告知用户

告诉他们：
- PDF 生成已开始
- 预计完成时间（2-5 分钟）
- 文件就绪后将自动下载

**示例消息：**
```
📄 Generating your scientific article PDF now!

Title: "Effects of Hyaluronic Acid on Skin Hydration"
Product: HydraGlow Serum
Options: Deep research mode enabled, charts included

⏱️ This typically takes 3-5 minutes. The PDF will download automatically when ready.
```

### 第 6 步：处理错误

如果请求失败：
- 清晰地显示错误消息
- 对于 `400 Bad Request` - 检查必填字段和数据格式
- 对于 `401 Unauthorized` - 验证 API 密钥
- 对于 `402 Payment Required` - 用户需要在 https://paper.evoweb.ai/ 添加额度
- 对于 `500 Internal Server Error` - 建议重试或简化请求

## 示例用例

### 产品研究文章
```
User: "Create a scientific paper about our new anti-aging cream"

Required info:
- Article title: "Clinical Evaluation of Advanced Retinol Complex in Anti-Aging Treatment"
- Article subtitle: "A 12-Week Study on Wrinkle Reduction and Skin Elasticity"
- Product name: "AgeLess Retinol Cream"
- Product facts: "Contains 0.5% retinol, tested on 150 participants aged 35-65, showed 38% reduction in fine lines, 42% improvement in skin elasticity, dermatologically tested"
- Source text: "Retinol has been recognized as one of the most effective anti-aging ingredients in skincare. This clinical study evaluates the effectiveness of a novel retinol formulation..."
- Research focus: "anti-aging effects and wrinkle reduction"
- Enable research: true
- Include charts: true
```

### 产品对比研究
```
User: "Need a paper comparing different protein supplements"

Required info:
- Article title: "Comparative Analysis of Whey Protein Isolate Formulations"
- Product name: "PureFit Whey Protein"
- Product facts: "99% protein purity, 25g protein per serving, contains all essential amino acids, lactose-free, tested for heavy metals"
- Source text: "Protein supplementation is crucial for muscle recovery and growth. This paper examines various protein sources and their bioavailability..."
- Research focus: "protein absorption rates and muscle recovery"
- Enable research: true
```

### B2B 白皮书
```
User: "Write a white paper about our enterprise software solution"

Required info:
- Article title: "Improving Enterprise Productivity Through AI-Powered Workflow Automation"
- Article subtitle: "A Technical White Paper"
- Product name: "WorkflowPro AI"
- Product url: "https://example.com/workflowpro"
- Product facts: "Reduces manual task processing by 65%, integrates with 200+ enterprise tools, processes 1M+ tasks monthly, 99.9% uptime SLA"
- Source text: "Modern enterprises face increasing pressure to optimize workflows and reduce operational costs. This white paper presents a comprehensive analysis..."
- Research focus: "workflow automation and ROI in enterprise environments"
- Enable research: true
- Include charts: true
```

## 最佳实践

### 撰写有效的文章内容

✅ **应该：**
- 提供清晰、真实的产品信息
- 包含具体数字和已验证的主张
- 编写包含关键要点的全面源文本
- 指定研究重点以获得针对性内容
- 为全面文章启用深度研究

❌ **不应该：**
- 提交模糊或未经验证的主张
- 提供过少的源文本
- 跳过重要的产品细节
- 期望 AI 凭空捏造数据或事实

### 产品事实指南

包含具体、可衡量的信息：
- 临床试验结果（如有）
- 成分及浓度
- 目标受众或用例
- 认证或批准
- 性能指标
- 安全信息

**示例：**
```
Good: "Contains 10% vitamin C, clinically tested on 200 participants, showed 52% improvement in skin brightness after 8 weeks, dermatologically approved, suitable for sensitive skin"

Poor: "Good vitamin C product that works well"
```

### 选择生成选项

**在以下情况启用深度研究模式：**
- 创建全面的研究论文
- 需要外部引文和参考文献
- 主题需要支持性的科学证据
- 优先考虑更高质量的输出而非速度

**在以下情况包含图表：**
- 呈现统计数据
- 对比多个产品或研究
- 可视化趋势或结果
- 数据有助于增进理解

**在以下情况包含来源：**
- 面向学术或专业受众
- 可信度很重要
- 需要引用外部研究
- 为主张建立信任

### 标题撰写技巧

创建清晰、专业的标题：
- 使用描述性、具体的语言
- 包含关键术语（产品类型、益处、研究类型）
- 控制在 200 字符以内
- 遵循学术标题惯例

**示例：**
- "Clinical Efficacy of Topical Vitamin C in Treating Hyperpigmentation: A 12-Week Study"
- "Comparative Analysis of Plant-Based Protein Sources for Athletic Performance"
- "The Role of Probiotics in Digestive Health: A Comprehensive Review"

## 技术细节

- **协议：** HTTPS REST API
- **格式：** Form-urlencoded 输入，PDF 二进制输出
- **认证：** 基于请求头的 API 密钥
- **响应：** 二进制 PDF 文件，自动下载
- **生成时间：** 通常 2-5 分钟
- **字段最大长度：** 见上方参数表
- **费用：** 每次生成消耗额度（定价见 https://paper.evoweb.ai/）

## 文件下载处理

PDF 响应包含以下请求头：
```
Content-Type: application/pdf
Content-Disposition: attachment; filename="sanitized-article-title.pdf"
```

文件名根据文章标题自动生成：
- 西里尔字符转写为拉丁字符
- 空格转换为连字符
- 移除无效字符
- 限制为 100 字符
- 如标题为空，回退为 "article-config.pdf"

## 支持与资源

- **获取 API 密钥：** https://hub.oto.dev/app/register?utm_source=claw&utm_medium=skill&utm_campaign=paper&utm_content=v1.0.0
- **主页：** https://paper.evoweb.ai/
- **API 问题：** 联系 Paper.EvoWeb.ai 支持
- **账户/账单：** 访问 https://paper.evoweb.ai/

## 注意事项

- 每次生成都会从你的账户消耗额度
- PDF 质量取决于输入质量（详细的事实和源文本会带来更好的结果）
- 深度研究模式耗时更长，但提供更全面的内容
- 图表根据产品事实和研究结果中的数据生成
- 所有内容均为 AI 生成，发布前应进行审阅
- 当 `product_url_priority` 为 true 时，系统优先将产品 URL 作为来源

---

**准备好生成可发表的科学文章了！** 📄✨
