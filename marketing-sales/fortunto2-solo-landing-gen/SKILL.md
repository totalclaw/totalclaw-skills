---
name: solo-landing-gen
description: |
  从 PRD 生成登陆页面内容 — 英雄部分、功能、A/B 标题变体、CTA 和 SEO 元标记。当用户说“创建登陆页面”、“编写登陆副本”、“英雄部分”、“A/B 标题”或“登陆内容”时使用。可以为星体静态搭建实际页面。请勿用于 SEO 审核（使用 /seo-audit）。
description_en: >-
  Generate landing page content from a PRD — hero section, features, A/B headline variants, CTAs, and SEO meta tags. Use when the user says "create landing page", "write landing copy", "hero section", "A/B headline", or "landing content". Can build the actual page with Astro static. Do not use for SEO audits (use /seo-audit).
description_ar: >-
  إنشاء محتوى صفحة الهبوط من PRD — قسم البطل، الميزات، متغيرات العناوين A/B، CTA وعلامات SEO الوصفية. يُستخدم عندما يقول المستخدم "إنشاء صفحة هبوط"، "كتابة نص صفحة الهبوط"، "قسم البطل"، "عنوان A/B" أو "محتوى صفحة الهبوط". يمكنه إنشاء الصفحة الفعلية باستخدام Astro static. لا تستخدم لتدقيق SEO (استخدم /seo-audit).
description_ms: >-
  Jana kandungan halaman pendaratan daripada PRD — bahagian hero, ciri, varian tajuk A/B, CTA dan tag meta SEO. Gunakan apabila pengguna berkata "cipta halaman pendaratan", "tulis salinan pendaratan", "bahagian hero", "tajuk A/B" atau "kandungan pendaratan". Boleh membina halaman sebenar untuk Astro statik. Jangan gunakan untuk audit SEO (gunakan /seo-audit).
description_vi: >-
  Tạo nội dung trang đích từ PRD — phần hero, tính năng, biến thể tiêu đề A/B, CTA và thẻ meta SEO. Dùng khi người dùng nói "tạo trang đích", "viết nội dung trang đích", "phần hero", "tiêu đề A/B" hoặc "nội dung trang đích". Có thể dựng trang thực tế bằng Astro static. Không dùng để đánh giá SEO (dùng /seo-audit).
license: MIT
metadata:
  author: fortunto2
  version: "1.1.1"
  openclaw:
    emoji: "🛬"
allowed-tools: Read, Grep, Glob, Write, Edit, Bash, AskUserQuestion, mcp__solograph__kb_search, mcp__solograph__project_info, mcp__solograph__web_search
argument-hint: "<project-name>"
---

# /landing-gen

Generate landing page content from a project's PRD. Produces hero section, features, social proof, CTA, SEO meta tags, and A/B headline variants. If astro-static stack detected, can scaffold actual page files.

## MCP Tools (use if available)

- `kb_search(query)` — find related methodology (conversion, copywriting)
- `project_info(name)` — get project stack and details
- `web_search(query)` — competitor landing analysis

If MCP tools are not available, fall back to Glob + Grep + Read.

## Steps

1. **Parse project** from `$ARGUMENTS`.
   - Read PRD, README, or research.md for product info.
   - If empty: ask via AskUserQuestion.

2. **Detect stack:**
   - Check for `astro.config.*` → astro-static (can scaffold page)
   - Check for `next.config.*` → Next.js (can scaffold route)
   - Otherwise: generate content-only markdown

3. **Extract landing inputs** from PRD/README:
   - **Problem:** 1 sentence pain statement
   - **Solution:** 1 sentence product description
   - **ICP:** Target user persona
   - **Features:** Top 3-4 differentiating features with descriptions
   - **Competitors:** From research.md (if exists) — for positioning
   - **Pricing:** If available

4. **Competitor landing analysis** (optional, if MCP/WebSearch available):
   - Search for top 3 competitor landing pages
   - Note: headline patterns, CTA language, social proof types
   - Identify positioning gaps

5. **Forced reasoning — conversion strategy:**
   Before generating, write out:
   - **Primary conversion:** What's the ONE action? (sign up / download / buy)
   - **Objections:** Top 3 reasons someone wouldn't convert
   - **Trust signals:** What overcomes each objection?
   - **Above the fold:** Problem + Solution + CTA — nothing else

6. **Generate landing content:**

   ### 6a. Hero Section
   - **Headline:** Problem-focused, benefit-driven (8-12 words)
   - **Subheadline:** How the product solves it (15-25 words)
   - **CTA button:** Action verb + outcome ("Start Free Trial", "Download Now")
   - **Visual:** Describe what image/screenshot/demo should be shown

   ### 6b. A/B Headline Variants (5 options)
   Generate 5 distinct headline approaches:
   1. Pain-focused: "Tired of {problem}?"
   2. Benefit-focused: "{Outcome} without {hassle}"
   3. Curiosity: "The {adjective} way to {action}"
   4. Social proof: "Join {N}+ {users} who {outcome}"
   5. Direct: "{Product}: {one-line value prop}"

   ### 6c. Features Section (3-4 features)
   For each feature:
   - Icon suggestion (emoji or icon name)
   - Feature title (3-5 words)
   - Feature description (1-2 sentences)
   - Benefit framing (what user gains, not what product does)

   ### 6d. Social Proof Section
   - Placeholder for testimonials (template with name, role, quote)
   - Metrics placeholders ("X+ users", "Y% faster", "Z countries")
   - Trust badges placeholder (App Store rating, awards, press)

   ### 6e. CTA Section
   - Repeat headline (or variation)
   - CTA button (same as hero)
   - Risk reducer ("Free forever" / "No credit card" / "Cancel anytime")

   ### 6f. SEO Meta Tags
   ```html
   <title>{title — 50-60 chars}</title>
   <meta name="description" content="{description — 150-160 chars}">
   <meta property="og:title" content="{og title}">
   <meta property="og:description" content="{og description}">
   <meta property="og:image" content="{suggest image dimensions 1200x630}">
   <meta property="og:type" content="website">
   ```

7. **Write output:**

   **If astro-static detected:** scaffold page at `src/pages/index.astro` or new route.

   **Otherwise:** write to `docs/landing-content.md`:

   ```markdown
   # Landing Page Content: {Project Name}

   **Generated:** {YYYY-MM-DD}
   **Primary CTA:** {action}
   **Target ICP:** {persona}

   ## Hero
   **Headline:** {headline}
   **Subheadline:** {subheadline}
   **CTA:** {button text}
   **Visual:** {description}

   ## A/B Headlines
   1. {variant 1}
   2. {variant 2}
   3. {variant 3}
   4. {variant 4}
   5. {variant 5}

   ## Features
   {features with icons and descriptions}

   ## Social Proof
   {templates and placeholders}

   ## Final CTA
   {closing section}

   ## SEO Meta Tags
   {html meta tags}

   ---
   *Generated by /landing-gen. Fill in social proof, add visuals, then publish.*
   ```

8. **Output summary** — headline, CTA, and suggested next steps.

## Notes

- Headline should be testable — run A/B with 2-3 variants
- "Above the fold" = hero only — don't overload
- Social proof is placeholder — fill with real data as it comes
- For fake-door tests: hero + CTA + email capture is enough (2-hour launch)
- Works with /seo-audit — generate content, then audit the deployed page

## Common Issues

### No PRD or product info found
**Cause:** Project lacks `docs/prd.md` or README with product description.
**Fix:** Run `/validate` to generate PRD first, or provide a README with problem/solution/features.

### Headlines too generic
**Cause:** Weak problem statement or missing competitor differentiation.
**Fix:** Add `research.md` with competitive analysis. Specific pain points produce specific headlines.

### Stack not detected for page scaffolding
**Cause:** No `astro.config.*` or `next.config.*` found.
**Fix:** Skill outputs content-only markdown by default. To get actual page files, ensure the project uses astro-static or nextjs-supabase stack.

---

## 中文说明

# /landing-gen

根据项目的 PRD 生成登陆页面内容。产出英雄区（hero section）、功能、社会认同、CTA、SEO 元标记以及 A/B 标题变体。若检测到 astro-static 技术栈，可搭建实际的页面文件。

## MCP 工具（如可用则使用）

- `kb_search(query)` — 查找相关方法论（转化、文案撰写）
- `project_info(name)` — 获取项目技术栈和详情
- `web_search(query)` — 竞品登陆页分析

如果 MCP 工具不可用，则回退到 Glob + Grep + Read。

## 步骤

1. **解析项目** 来自 `$ARGUMENTS`。
   - 读取 PRD、README 或 research.md 以获取产品信息。
   - 若为空：通过 AskUserQuestion 询问。

2. **检测技术栈：**
   - 检查 `astro.config.*` → astro-static（可搭建页面）
   - 检查 `next.config.*` → Next.js（可搭建路由）
   - 否则：仅生成内容型 markdown

3. **从 PRD/README 提取登陆页输入：**
   - **问题：** 一句话痛点陈述
   - **解决方案：** 一句话产品描述
   - **ICP：** 目标用户画像
   - **功能：** 排名前 3-4 的差异化功能及其描述
   - **竞品：** 来自 research.md（如存在）——用于定位
   - **定价：** 如可用

4. **竞品登陆页分析**（可选，如有 MCP/WebSearch 可用）：
   - 搜索排名前 3 的竞品登陆页
   - 记录：标题模式、CTA 措辞、社会认同类型
   - 识别定位空白

5. **强制推理——转化策略：**
   在生成之前，写出：
   - **主要转化：** 唯一的那个行动是什么？（注册 / 下载 / 购买）
   - **异议：** 用户不愿转化的前 3 大原因
   - **信任信号：** 什么能克服每个异议？
   - **首屏内容：** 问题 + 解决方案 + CTA——别无他物

6. **生成登陆页内容：**

   ### 6a. 英雄区（Hero Section）
   - **标题：** 聚焦问题、由利益驱动（8-12 个词）
   - **副标题：** 产品如何解决它（15-25 个词）
   - **CTA 按钮：** 行动动词 + 结果（"Start Free Trial"、"Download Now"）
   - **视觉：** 描述应展示什么图片/截图/演示

   ### 6b. A/B 标题变体（5 个选项）
   生成 5 种不同的标题方法：
   1. 聚焦痛点："Tired of {problem}?"
   2. 聚焦利益："{Outcome} without {hassle}"
   3. 好奇心："The {adjective} way to {action}"
   4. 社会认同："Join {N}+ {users} who {outcome}"
   5. 直接："{Product}: {one-line value prop}"

   ### 6c. 功能区（3-4 个功能）
   对每个功能：
   - 图标建议（emoji 或图标名称）
   - 功能标题（3-5 个词）
   - 功能描述（1-2 句话）
   - 利益框架（用户获得什么，而非产品做什么）

   ### 6d. 社会认同区
   - 推荐语占位符（包含姓名、职位、引言的模板）
   - 指标占位符（"X+ users"、"Y% faster"、"Z countries"）
   - 信任徽章占位符（App Store 评分、奖项、媒体报道）

   ### 6e. CTA 区
   - 重复标题（或其变体）
   - CTA 按钮（与英雄区相同）
   - 风险消除器（"Free forever" / "No credit card" / "Cancel anytime"）

   ### 6f. SEO 元标记
   ```html
   <title>{title — 50-60 chars}</title>
   <meta name="description" content="{description — 150-160 chars}">
   <meta property="og:title" content="{og title}">
   <meta property="og:description" content="{og description}">
   <meta property="og:image" content="{suggest image dimensions 1200x630}">
   <meta property="og:type" content="website">
   ```

7. **写入输出：**

   **若检测到 astro-static：** 在 `src/pages/index.astro` 或新路由处搭建页面。

   **否则：** 写入 `docs/landing-content.md`：

   ```markdown
   # Landing Page Content: {Project Name}

   **Generated:** {YYYY-MM-DD}
   **Primary CTA:** {action}
   **Target ICP:** {persona}

   ## Hero
   **Headline:** {headline}
   **Subheadline:** {subheadline}
   **CTA:** {button text}
   **Visual:** {description}

   ## A/B Headlines
   1. {variant 1}
   2. {variant 2}
   3. {variant 3}
   4. {variant 4}
   5. {variant 5}

   ## Features
   {features with icons and descriptions}

   ## Social Proof
   {templates and placeholders}

   ## Final CTA
   {closing section}

   ## SEO Meta Tags
   {html meta tags}

   ---
   *Generated by /landing-gen. Fill in social proof, add visuals, then publish.*
   ```

8. **输出摘要** — 标题、CTA 以及建议的后续步骤。

## 注意事项

- 标题应当可测试——用 2-3 个变体进行 A/B 测试
- "首屏内容" = 仅英雄区——不要过载
- 社会认同是占位符——随着真实数据到来逐步填充
- 对于假门测试（fake-door tests）：英雄区 + CTA + 邮箱收集就足够了（2 小时上线）
- 与 /seo-audit 配合使用——先生成内容，再审核已部署的页面

## 常见问题

### 未找到 PRD 或产品信息
**原因：** 项目缺少 `docs/prd.md` 或包含产品描述的 README。
**解决：** 先运行 `/validate` 生成 PRD，或提供一个包含问题/解决方案/功能的 README。

### 标题过于泛泛
**原因：** 痛点陈述薄弱或缺少竞品差异化。
**解决：** 添加包含竞争分析的 `research.md`。具体的痛点会产生具体的标题。

### 搭建页面时未检测到技术栈
**原因：** 未找到 `astro.config.*` 或 `next.config.*`。
**解决：** 技能默认输出仅内容型 markdown。要获得实际页面文件，请确保项目使用 astro-static 或 nextjs-supabase 技术栈。
