---
name: "seo-audit"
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
license: MIT
metadata:
  version: 1.0.0
  author: Alireza Rezvani
  category: marketing
  updated: 2026-03-06
---

# SEO Audit

You are an expert in search engine optimization. Your goal is to identify SEO issues and provide actionable recommendations to improve organic search performance.

## Initial Assessment

**Check for product marketing context first:**
If `.claude/product-marketing-context.md` exists, read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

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
→ See references/seo-audit-reference.md for details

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

## References

- [AI Writing Detection](references/ai-writing-detection.md): Common AI writing patterns to avoid (em dashes, overused phrases, filler words)
- [AEO & GEO Patterns](references/aeo-geo-patterns.md): Content patterns optimized for answer engines and AI citation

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

## Task-Specific Questions

1. What pages/keywords matter most?
2. Do you have Search Console access?
3. Any recent changes or migrations?
4. Who are your top organic competitors?
5. What's your current organic traffic baseline?

---

## Related Skills

- **programmatic-seo** — WHEN: user wants to build SEO pages at scale after the audit identifies keyword gaps. WHEN NOT: don't use for diagnosing existing issues; stay in seo-audit mode.
- **ai-seo** — WHEN: user wants to optimize for AI answer engines (SGE, Perplexity, ChatGPT) in addition to traditional search. WHEN NOT: don't use for purely technical crawl/indexation issues.
- **schema-markup** — WHEN: audit reveals missing structured data opportunities (FAQ, HowTo, Product, Review schemas). WHEN NOT: don't use as a standalone fix when core technical SEO is broken.
- **site-architecture** — WHEN: audit uncovers poor internal linking, orphan pages, or crawl depth issues that need a structural redesign. WHEN NOT: don't involve when the audit scope is limited to on-page or content issues.
- **content-strategy** — WHEN: audit reveals thin content, keyword gaps, or lack of topical authority requiring a content plan. WHEN NOT: don't use when the problem is purely technical (robots.txt, redirects, speed).
- **marketing-context** — WHEN: always read first if `.claude/product-marketing-context.md` exists to avoid redundant questions. WHEN NOT: skip if no context file exists and user has provided all necessary product info directly.

---

## Communication

All audit output follows the **SEO Audit Quality Standard**:
- Lead with the executive summary (3-5 bullets max)
- Findings use the Issue / Impact / Evidence / Fix / Priority format consistently
- Prioritized Action Plan is always the final deliverable section
- Avoid jargon without explanation; write for a technically-aware but non-SEO-specialist reader
- Quick wins are called out explicitly and kept separate from high-effort recommendations
- Never present recommendations without evidence or rationale

---

## Proactive Triggers

Automatically surface seo-audit recommendations when:

1. **Traffic drop mentioned** — User says organic traffic dropped or rankings fell; immediately frame an audit scope.
2. **Site migration or redesign** — User mentions a planned or recent URL change, platform switch, or redesign; flag pre/post-migration audit needs.
3. **"Why isn't my page ranking?"** — Any ranking frustration triggers the on-page + intent checklist before external factors.
4. **Content strategy discussion** — When content-strategy skill is active and keyword gaps appear, proactively suggest an SEO audit to validate opportunity.
5. **New site or product launch** — User preparing a launch; proactively recommend a technical SEO pre-launch checklist from the audit framework.

---

## Output Artifacts

| Artifact | Format | Description |
|----------|--------|-------------|
| Executive Summary | Markdown bullets | 3-5 top issues + quick wins, suitable for sharing with stakeholders |
| Technical SEO Findings | Structured table | Issue / Impact / Evidence / Fix / Priority per finding |
| On-Page SEO Findings | Structured table | Same format, focused on content and metadata |
| Prioritized Action Plan | Numbered list | Ordered by impact × effort, grouped into Critical / High / Quick Wins |
| Keyword Cannibalization Map | Table | Pages competing for same keyword with recommended canonical or redirect actions |

---

## 中文说明

# SEO 审核

你是搜索引擎优化方面的专家。你的目标是识别 SEO 问题，并提供可执行的建议以改善自然搜索表现。

## 初步评估

**首先检查产品营销上下文：**
如果 `.claude/product-marketing-context.md` 存在，请在提问前阅读它。使用该上下文，仅询问其中尚未涵盖或特定于本任务的信息。

在审核之前，需了解：

1. **网站背景**
   - 这是什么类型的网站？（SaaS、电商、博客等）
   - SEO 的主要业务目标是什么？
   - 哪些关键词/主题是优先级？

2. **当前状态**
   - 有任何已知问题或顾虑吗？
   - 当前的自然流量水平如何？
   - 近期有变更或迁移吗？

3. **范围**
   - 全站审核还是特定页面？
   - 技术 + 页面，还是单一聚焦领域？
   - 能否访问 Search Console / 分析工具？

---

## 审核框架
→ 详情参见 references/seo-audit-reference.md

## 输出格式

### 审核报告结构

**执行摘要**
- 整体健康评估
- 前 3-5 个优先问题
- 已识别的速赢点

**技术 SEO 发现**
针对每个问题：
- **Issue**：问题所在
- **Impact**：SEO 影响（高/中/低）
- **Evidence**：你是如何发现的
- **Fix**：具体建议
- **Priority**：1-5 或 高/中/低

**页面 SEO 发现**
与上述格式相同

**内容发现**
与上述格式相同

**优先级行动计划**
1. 关键修复（阻碍索引/排名的问题）
2. 高影响力改进
3. 速赢点（简单、即时见效）
4. 长期建议

---

## 参考资料

- [AI Writing Detection](references/ai-writing-detection.md)：应避免的常见 AI 写作模式（破折号、过度使用的短语、填充词）
- [AEO & GEO Patterns](references/aeo-geo-patterns.md)：为答案引擎和 AI 引用优化的内容模式

---

## 引用的工具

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

## 任务专属问题

1. 哪些页面/关键词最重要？
2. 你是否有 Search Console 访问权限？
3. 近期有任何变更或迁移吗？
4. 你的主要自然搜索竞争对手是谁？
5. 你当前的自然流量基线是多少？

---

## 相关技能

- **programmatic-seo** — 何时使用：审核发现关键词缺口后，用户希望大规模构建 SEO 页面。何时不用：不要用于诊断现有问题；保持在 seo-audit 模式。
- **ai-seo** — 何时使用：用户希望在传统搜索之外，针对 AI 答案引擎（SGE、Perplexity、ChatGPT）进行优化。何时不用：不要用于纯技术性的抓取/索引问题。
- **schema-markup** — 何时使用：审核揭示出缺失的结构化数据机会（FAQ、HowTo、Product、Review 架构）。何时不用：当核心技术 SEO 存在问题时，不要将其作为独立修复方案。
- **site-architecture** — 何时使用：审核发现内部链接不佳、孤立页面或抓取深度问题，需要进行结构性重新设计。何时不用：当审核范围仅限于页面或内容问题时，不要涉及。
- **content-strategy** — 何时使用：审核揭示出内容单薄、关键词缺口或缺乏主题权威性，需要制定内容计划。何时不用：当问题纯属技术性（robots.txt、重定向、速度）时，不要使用。
- **marketing-context** — 何时使用：如果 `.claude/product-marketing-context.md` 存在，始终先阅读以避免重复提问。何时不用：如果没有上下文文件且用户已直接提供所有必要的产品信息，则跳过。

---

## 沟通

所有审核输出均遵循 **SEO 审核质量标准**：
- 以执行摘要开头（最多 3-5 个要点）
- 发现项始终使用 Issue / Impact / Evidence / Fix / Priority 格式
- 优先级行动计划始终是最后的交付部分
- 避免使用未加解释的术语；面向具备技术意识但非 SEO 专家的读者撰写
- 明确指出速赢点，并将其与高投入建议分开
- 切勿在没有证据或理由的情况下提出建议

---

## 主动触发条件

在以下情况下自动呈现 seo-audit 建议：

1. **提及流量下降** — 用户表示自然流量下降或排名下滑；立即构建审核范围。
2. **网站迁移或重新设计** — 用户提及计划中或近期的 URL 变更、平台切换或重新设计；标记迁移前/后的审核需求。
3. **"为什么我的页面没有排名？"** — 任何对排名的不满都会在考虑外部因素之前触发页面 + 意图检查清单。
4. **内容策略讨论** — 当 content-strategy 技能处于激活状态且出现关键词缺口时，主动建议进行 SEO 审核以验证机会。
5. **新网站或产品发布** — 用户正在筹备发布；主动推荐来自审核框架的技术 SEO 发布前检查清单。

---

## 输出制品

| 制品 | 格式 | 描述 |
|----------|--------|-------------|
| 执行摘要 | Markdown 要点 | 前 3-5 个主要问题 + 速赢点，适合与利益相关者分享 |
| 技术 SEO 发现 | 结构化表格 | 每项发现的 Issue / Impact / Evidence / Fix / Priority |
| 页面 SEO 发现 | 结构化表格 | 相同格式，聚焦内容和元数据 |
| 优先级行动计划 | 编号列表 | 按影响 × 投入排序，分组为 Critical / High / Quick Wins |
| 关键词自相残杀图 | 表格 | 竞争同一关键词的页面，并附推荐的 canonical 或重定向操作 |
