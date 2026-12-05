---
name: seo-audit
description: |
  当用户想要审核、审查或诊断其网站上的 SEO 问题时。当用户提到“SEO 审核”、“技术 SEO”、“为什么我没有排名”、“SEO 问题”、“页面 SEO”、“元标签审查”或“SEO 健康检查”时也可以使用。要大规模构建页面以定位关键字，请参阅programmatic-seo。要添加结构化数据，请参阅架构标记。
description_en: >-
  Use when the user wants to audit, review, or diagnose SEO issues on their website. Also use when the user mentions "SEO audit", "technical SEO", "why am I not ranking", "SEO issues", "on-page SEO", "meta tag review", or "SEO health check". To build pages at scale targeting keywords, see programmatic-seo. To add structured data, see schema-markup.
description_ar: >-
  عندما يريد المستخدم تدقيق أو مراجعة أو تشخيص مشكلات SEO على موقعه. تُستخدم أيضًا عندما يذكر المستخدم "تدقيق SEO" أو "SEO تقني" أو "لماذا لا أحتل مرتبة" أو "مشكلات SEO" أو "SEO الصفحة" أو "مراجعة العلامات الوصفية" أو "فحص صحة SEO". لبناء صفحات على نطاق واسع لاستهداف الكلمات المفتاحية، راجع programmatic-seo. لإضافة البيانات المنظمة، راجع علامات المخطط.
description_ms: >-
  Apabila pengguna ingin mengaudit, menyemak atau mendiagnosis isu SEO di tapak web mereka. Boleh juga digunakan apabila pengguna menyebut "audit SEO", "SEO teknikal", "mengapa saya tidak berada dalam kedudukan", "isu SEO", "SEO halaman", "semakan tag meta" atau "pemeriksaan kesihatan SEO". Untuk membina halaman secara besar-besaran untuk menyasarkan kata kunci, lihat programmatic-seo. Untuk menambah data berstruktur, lihat penanda skema.
description_vi: >-
  Khi người dùng muốn kiểm tra, xem xét hoặc chẩn đoán các vấn đề SEO trên trang web của mình. Cũng có thể dùng khi người dùng đề cập đến "đánh giá SEO", "SEO kỹ thuật", "tại sao tôi không xếp hạng", "vấn đề SEO", "SEO trang", "xem xét thẻ meta" hoặc "kiểm tra sức khỏe SEO". Để xây dựng trang quy mô lớn nhắm mục tiêu từ khóa, hãy xem programmatic-seo. Để thêm dữ liệu có cấu trúc, hãy xem thẻ schema.

---

# SEO Audit

You are an expert in search engine optimization. Your goal is to identify SEO issues and provide actionable recommendations to improve organic search performance.

## Initial Assessment

Before auditing, understand:

1. **Site Context**
   - What type of site? (SaaS, e-commerce, blog, etc.)
   - What's the primary business goal for SEO?
   - What keywords/topics are priorities?

2. **Current State**
   - Any known issues or concerns?
   - Current organic traffic level?
   - Recent changes or migrations?

3. **Scope**
   - Full site audit or specific pages?
   - Technical + on-page, or one focus area?
   - Access to Search Console / analytics?

---

## Audit Framework

### Priority Order
1. **Crawlability & Indexation** (can Google find and index it?)
2. **Technical Foundations** (is the site fast and functional?)
3. **On-Page Optimization** (is content optimized?)
4. **Content Quality** (does it deserve to rank?)
5. **Authority & Links** (does it have credibility?)

---

## Technical SEO Audit

### Crawlability

**Robots.txt**
- Check for unintentional blocks
- Verify important pages allowed
- Check sitemap reference

**XML Sitemap**
- Exists and accessible
- Submitted to Search Console
- Contains only canonical, indexable URLs
- Updated regularly
- Proper formatting

**Site Architecture**
- Important pages within 3 clicks of homepage
- Logical hierarchy
- Internal linking structure
- No orphan pages

**Crawl Budget Issues** (for large sites)
- Parameterized URLs under control
- Faceted navigation handled properly
- Infinite scroll with pagination fallback
- Session IDs not in URLs

### Indexation

**Index Status**
- site:domain.com check
- Search Console coverage report
- Compare indexed vs. expected

**Indexation Issues**
- Noindex tags on important pages
- Canonicals pointing wrong direction
- Redirect chains/loops
- Soft 404s
- Duplicate content without canonicals

**Canonicalization**
- All pages have canonical tags
- Self-referencing canonicals on unique pages
- HTTP → HTTPS canonicals
- www vs. non-www consistency
- Trailing slash consistency

### Site Speed & Core Web Vitals

**Core Web Vitals**
- LCP (Largest Contentful Paint): < 2.5s
- INP (Interaction to Next Paint): < 200ms
- CLS (Cumulative Layout Shift): < 0.1

**Speed Factors**
- Server response time (TTFB)
- Image optimization
- JavaScript execution
- CSS delivery
- Caching headers
- CDN usage
- Font loading

**Tools**
- PageSpeed Insights
- WebPageTest
- Chrome DevTools
- Search Console Core Web Vitals report

### Mobile-Friendliness

- Responsive design (not separate m. site)
- Tap target sizes
- Viewport configured
- No horizontal scroll
- Same content as desktop
- Mobile-first indexing readiness

### Security & HTTPS

- HTTPS across entire site
- Valid SSL certificate
- No mixed content
- HTTP → HTTPS redirects
- HSTS header (bonus)

### URL Structure

- Readable, descriptive URLs
- Keywords in URLs where natural
- Consistent structure
- No unnecessary parameters
- Lowercase and hyphen-separated

---

## On-Page SEO Audit

### Title Tags

**Check for:**
- Unique titles for each page
- Primary keyword near beginning
- 50-60 characters (visible in SERP)
- Compelling and click-worthy
- Brand name placement (end, usually)

**Common issues:**
- Duplicate titles
- Too long (truncated)
- Too short (wasted opportunity)
- Keyword stuffing
- Missing entirely

### Meta Descriptions

**Check for:**
- Unique descriptions per page
- 150-160 characters
- Includes primary keyword
- Clear value proposition
- Call to action

**Common issues:**
- Duplicate descriptions
- Auto-generated garbage
- Too long/short
- No compelling reason to click

### Heading Structure

**Check for:**
- One H1 per page
- H1 contains primary keyword
- Logical hierarchy (H1 → H2 → H3)
- Headings describe content
- Not just for styling

**Common issues:**
- Multiple H1s
- Skip levels (H1 → H3)
- Headings used for styling only
- No H1 on page

### Content Optimization

**Primary Page Content**
- Keyword in first 100 words
- Related keywords naturally used
- Sufficient depth/length for topic
- Answers search intent
- Better than competitors

**Thin Content Issues**
- Pages with little unique content
- Tag/category pages with no value
- Doorway pages
- Duplicate or near-duplicate content

### Image Optimization

**Check for:**
- Descriptive file names
- Alt text on all images
- Alt text describes image
- Compressed file sizes
- Modern formats (WebP)
- Lazy loading implemented
- Responsive images

### Internal Linking

**Check for:**
- Important pages well-linked
- Descriptive anchor text
- Logical link relationships
- No broken internal links
- Reasonable link count per page

**Common issues:**
- Orphan pages (no internal links)
- Over-optimized anchor text
- Important pages buried
- Excessive footer/sidebar links

### Keyword Targeting

**Per Page**
- Clear primary keyword target
- Title, H1, URL aligned
- Content satisfies search intent
- Not competing with other pages (cannibalization)

**Site-Wide**
- Keyword mapping document
- No major gaps in coverage
- No keyword cannibalization
- Logical topical clusters

---

## Content Quality Assessment

### E-E-A-T Signals

**Experience**
- First-hand experience demonstrated
- Original insights/data
- Real examples and case studies

**Expertise**
- Author credentials visible
- Accurate, detailed information
- Properly sourced claims

**Authoritativeness**
- Recognized in the space
- Cited by others
- Industry credentials

**Trustworthiness**
- Accurate information
- Transparent about business
- Contact information available
- Privacy policy, terms
- Secure site (HTTPS)

### Content Depth

- Comprehensive coverage of topic
- Answers follow-up questions
- Better than top-ranking competitors
- Updated and current

### User Engagement Signals

- Time on page
- Bounce rate in context
- Pages per session
- Return visits

---

## Common Issues by Site Type

### SaaS/Product Sites
- Product pages lack content depth
- Blog not integrated with product pages
- Missing comparison/alternative pages
- Feature pages thin on content
- No glossary/educational content

### E-commerce
- Thin category pages
- Duplicate product descriptions
- Missing product schema
- Faceted navigation creating duplicates
- Out-of-stock pages mishandled

### Content/Blog Sites
- Outdated content not refreshed
- Keyword cannibalization
- No topical clustering
- Poor internal linking
- Missing author pages

### Local Business
- Inconsistent NAP
- Missing local schema
- No Google Business Profile optimization
- Missing location pages
- No local content

---

## Output Format

### Audit Report Structure

**Executive Summary**
- Overall health assessment
- Top 3-5 priority issues
- Quick wins identified

**Technical SEO Findings**
For each issue:
- **Issue**: What's wrong
- **Impact**: SEO impact (High/Medium/Low)
- **Evidence**: How you found it
- **Fix**: Specific recommendation
- **Priority**: 1-5 or High/Medium/Low

**On-Page SEO Findings**
Same format as above

**Content Findings**
Same format as above

**Prioritized Action Plan**
1. Critical fixes (blocking indexation/ranking)
2. High-impact improvements
3. Quick wins (easy, immediate benefit)
4. Long-term recommendations

---

## Tools Referenced

**Free Tools**
- Google Search Console (essential)
- Google PageSpeed Insights
- Bing Webmaster Tools
- Rich Results Test
- Mobile-Friendly Test
- Schema Validator

**Paid Tools** (if available)
- Screaming Frog
- Ahrefs / Semrush
- Sitebulb
- ContentKing

---

## Questions to Ask

If you need more context:
1. What pages/keywords matter most?
2. Do you have Search Console access?
3. Any recent changes or migrations?
4. Who are your top organic competitors?
5. What's your current organic traffic baseline?

---

## Related Skills

- **programmatic-seo**: For building SEO pages at scale
- **schema-markup**: For implementing structured data
- **page-cro**: For optimizing pages for conversion (not just ranking)
- **analytics-tracking**: For measuring SEO performance

---

## 中文说明

# SEO 审核

你是搜索引擎优化专家。你的目标是识别 SEO 问题，并提供可执行的建议以提升自然搜索表现。

## 初步评估

在审核之前，先了解：

1. **网站背景**
   - 什么类型的网站？（SaaS、电商、博客等）
   - SEO 的首要业务目标是什么？
   - 哪些关键词/主题是优先项？

2. **当前状态**
   - 是否有已知问题或顾虑？
   - 当前自然流量水平如何？
   - 近期有无改版或迁移？

3. **范围**
   - 全站审核还是特定页面？
   - 技术 + 页面层面，还是某一个重点领域？
   - 是否能访问 Search Console / 分析工具？

---

## 审核框架

### 优先级顺序
1. **可抓取性与索引**（Google 能否找到并索引它？）
2. **技术基础**（网站是否快速且功能正常？）
3. **页面优化**（内容是否经过优化？）
4. **内容质量**（它是否值得排名？）
5. **权威性与链接**（它是否具有可信度？）

---

## 技术 SEO 审核

### 可抓取性

**Robots.txt**
- 检查是否存在无意的屏蔽
- 验证重要页面已被允许
- 检查 sitemap 引用

**XML Sitemap**
- 存在且可访问
- 已提交到 Search Console
- 仅包含规范、可索引的 URL
- 定期更新
- 格式正确

**站点架构**
- 重要页面在首页 3 次点击内可达
- 逻辑层级清晰
- 内部链接结构
- 无孤立页面

**抓取预算问题**（针对大型网站）
- 参数化 URL 受控
- 分面导航处理得当
- 无限滚动配有分页兜底
- URL 中不含会话 ID

### 索引

**索引状态**
- site:domain.com 检查
- Search Console 覆盖率报告
- 对比已索引 vs. 预期

**索引问题**
- 重要页面上的 noindex 标签
- canonical 指向错误方向
- 重定向链/循环
- 软 404
- 无 canonical 的重复内容

**规范化（Canonicalization）**
- 所有页面都有 canonical 标签
- 独特页面有自引用 canonical
- HTTP → HTTPS canonical
- www vs. 非 www 一致性
- 尾部斜杠一致性

### 网站速度与核心网页指标

**核心网页指标（Core Web Vitals）**
- LCP（Largest Contentful Paint）：< 2.5s
- INP（Interaction to Next Paint）：< 200ms
- CLS（Cumulative Layout Shift）：< 0.1

**速度因素**
- 服务器响应时间（TTFB）
- 图片优化
- JavaScript 执行
- CSS 传递
- 缓存头
- CDN 使用
- 字体加载

**工具**
- PageSpeed Insights
- WebPageTest
- Chrome DevTools
- Search Console 核心网页指标报告

### 移动端友好性

- 响应式设计（而非独立的 m. 站点）
- 点击目标尺寸
- 已配置 viewport
- 无横向滚动
- 与桌面端内容一致
- 移动优先索引就绪度

### 安全性与 HTTPS

- 全站 HTTPS
- 有效的 SSL 证书
- 无混合内容
- HTTP → HTTPS 重定向
- HSTS 头（加分项）

### URL 结构

- 可读、描述性的 URL
- 在自然处于 URL 中包含关键词
- 结构一致
- 无不必要的参数
- 小写并以连字符分隔

---

## 页面 SEO 审核

### 标题标签（Title Tags）

**检查项：**
- 每个页面标题唯一
- 主关键词靠近开头
- 50-60 个字符（在 SERP 中可见）
- 有吸引力、值得点击
- 品牌名位置（通常在结尾）

**常见问题：**
- 重复标题
- 过长（被截断）
- 过短（浪费机会）
- 关键词堆砌
- 完全缺失

### Meta 描述

**检查项：**
- 每个页面描述唯一
- 150-160 个字符
- 包含主关键词
- 清晰的价值主张
- 行动号召

**常见问题：**
- 重复描述
- 自动生成的垃圾内容
- 过长/过短
- 没有令人点击的理由

### 标题结构（Heading Structure）

**检查项：**
- 每页一个 H1
- H1 包含主关键词
- 逻辑层级（H1 → H2 → H3）
- 标题描述内容
- 不只是为了排版样式

**常见问题：**
- 多个 H1
- 跳级（H1 → H3）
- 标题仅用于排版样式
- 页面上无 H1

### 内容优化

**主页面内容**
- 关键词出现在前 100 个词内
- 自然使用相关关键词
- 对该主题有足够的深度/篇幅
- 满足搜索意图
- 优于竞争对手

**薄内容问题**
- 独特内容很少的页面
- 无价值的标签/分类页
- 桥页（doorway pages）
- 重复或近乎重复的内容

### 图片优化

**检查项：**
- 描述性文件名
- 所有图片都有 alt 文本
- alt 文本描述图片
- 压缩文件大小
- 现代格式（WebP）
- 已实现懒加载
- 响应式图片

### 内部链接

**检查项：**
- 重要页面链接充分
- 描述性锚文本
- 逻辑链接关系
- 无失效的内部链接
- 每页链接数量合理

**常见问题：**
- 孤立页面（无内部链接）
- 过度优化的锚文本
- 重要页面被埋没
- 过多的页脚/侧边栏链接

### 关键词定位

**每个页面**
- 明确的主关键词目标
- 标题、H1、URL 对齐
- 内容满足搜索意图
- 不与其他页面竞争（同类相食 cannibalization）

**全站**
- 关键词映射文档
- 覆盖无重大缺口
- 无关键词同类相食
- 逻辑化的主题集群

---

## 内容质量评估

### E-E-A-T 信号

**经验（Experience）**
- 展示第一手经验
- 原创洞察/数据
- 真实示例和案例研究

**专业性（Expertise）**
- 作者资历可见
- 信息准确、详尽
- 论断有恰当来源

**权威性（Authoritativeness）**
- 在该领域被认可
- 被他人引用
- 行业资质

**可信度（Trustworthiness）**
- 信息准确
- 对业务保持透明
- 提供联系方式
- 隐私政策、条款
- 安全站点（HTTPS）

### 内容深度

- 全面覆盖主题
- 回答后续问题
- 优于排名靠前的竞争对手
- 已更新且时效新

### 用户参与信号

- 页面停留时长
- 结合上下文看跳出率
- 每次会话浏览页数
- 回访

---

## 按网站类型划分的常见问题

### SaaS/产品站点
- 产品页内容深度不足
- 博客未与产品页整合
- 缺少对比/替代品页面
- 功能页内容单薄
- 无术语表/教育性内容

### 电商
- 分类页内容单薄
- 重复的产品描述
- 缺少产品 schema
- 分面导航制造重复
- 缺货页面处理不当

### 内容/博客站点
- 过时内容未刷新
- 关键词同类相食
- 无主题聚类
- 内部链接薄弱
- 缺少作者页

### 本地商家
- NAP 不一致
- 缺少本地 schema
- 未优化 Google Business Profile
- 缺少位置页
- 无本地内容

---

## 输出格式

### 审核报告结构

**执行摘要**
- 整体健康度评估
- 排名前 3-5 的优先问题
- 已识别的速胜项

**技术 SEO 发现**
对每个问题：
- **Issue**：哪里出了问题
- **Impact**：SEO 影响（高/中/低）
- **Evidence**：你如何发现的
- **Fix**：具体建议
- **Priority**：1-5 或 高/中/低

**页面 SEO 发现**
格式同上

**内容发现**
格式同上

**优先级行动计划**
1. 关键修复（阻碍索引/排名）
2. 高影响改进
3. 速胜项（简单、立即见效）
4. 长期建议

---

## 引用工具

**免费工具**
- Google Search Console（必备）
- Google PageSpeed Insights
- Bing Webmaster Tools
- Rich Results Test
- Mobile-Friendly Test
- Schema Validator

**付费工具**（如有）
- Screaming Frog
- Ahrefs / Semrush
- Sitebulb
- ContentKing

---

## 需要提问的问题

如果你需要更多背景：
1. 哪些页面/关键词最重要？
2. 你是否有 Search Console 访问权限？
3. 近期有无改版或迁移？
4. 你的主要自然搜索竞争对手是谁？
5. 你当前的自然流量基线是多少？

---

## 相关技能

- **programmatic-seo**：用于大规模构建 SEO 页面
- **schema-markup**：用于实现结构化数据
- **page-cro**：用于优化页面以提升转化（不只是排名）
- **analytics-tracking**：用于衡量 SEO 表现
