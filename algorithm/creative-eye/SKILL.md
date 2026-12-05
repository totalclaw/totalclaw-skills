---
name: creative-eye
description: |
  赋予人工智能代理创造性的判断力和设计品味。在以下情况下使用：(1) 创建任何视觉内容 - 商品、社交帖子、广告、产品摄影、品牌材料，(2) 在发布前评估创意质量，(3) 建立参考库或风格指南，(4) 建立创意质量门，(5) 培训代理以培养审美判断力。触发因素：“审查此设计”、“这是否足以发布”、“创意质量”、“设计反馈”、“品牌一致性”、“视觉审核”、“创意评估”、“设计品味”、“审美判断”、“发布前检查”。
description_en: >-
  Give AI agents creative judgment and design taste. Use when: (1) creating any visual content — merchandise, social posts, ads, product photography, brand materials, (2) evaluating creative quality before publishing, (3) building a reference library or style guide, (4) establishing creative quality gates, (5) training agents to develop aesthetic judgment. Triggers: "review this design", "is this good enough to publish", "creative quality", "design feedback", "brand consistency", "visual review", "creative evaluation", "design taste", "aesthetic judgment", "pre-publish check".
description_ar: >-
  يمنح وكلاء الذكاء الاصطناعي حكمًا إبداعيًا وذوقًا تصميميًا. يُستخدم في الحالات التالية: (1) إنشاء أي محتوى مرئي - منتجات، منشورات اجتماعية، إعلانات، تصوير منتجات، مواد علامة تجارية، (2) تقييم الجودة الإبداعية قبل النشر، (3) إنشاء مكتبة مرجعية أو دليل أسلوب، (4) إنشاء بوابة جودة إبداعية، (5) تدريب الوكلاء على تنمية الحكم الجمالي. المحفزات: "راجع هذا التصميم"، "هل هذا جاهز للنشر"، "الجودة الإبداعية"، "ملاحظات التصميم"، "اتساق العلامة التجارية"، "مراجعة بصرية"، "تقييم إبداعي"، "ذوق التصميم"، "حكم جمالي"، "فحص ما قبل النشر".
description_ms: >-
  Berikan agen AI pertimbangan kreatif dan cita rasa reka bentuk. Gunakan apabila: (1) mencipta sebarang kandungan visual - produk, siaran sosial, iklan, fotografi produk, bahan jenama, (2) menilai kualiti kreatif sebelum diterbitkan, (3) membina pustaka rujukan atau panduan gaya, (4) membina gerbang kualiti kreatif, (5) melatih agen untuk memupuk pertimbangan estetik. Pencetus: "semak reka bentuk ini", "adakah ini cukup baik untuk diterbitkan", "kualiti kreatif", "maklum balas reka bentuk", "konsistensi jenama", "semakan visual", "penilaian kreatif", "cita rasa reka bentuk", "pertimbangan estetik", "semakan pra-terbit".
description_vi: >-
  Trao cho tác nhân AI khả năng phán đoán sáng tạo và gu thiết kế. Sử dụng trong các trường hợp: (1) tạo bất kỳ nội dung trực quan nào - sản phẩm, bài đăng mạng xã hội, quảng cáo, chụp ảnh sản phẩm, tài liệu thương hiệu, (2) đánh giá chất lượng sáng tạo trước khi phát hành, (3) xây dựng thư viện tham chiếu hoặc hướng dẫn phong cách, (4) thiết lập cổng chất lượng sáng tạo, (5) đào tạo tác nhân để phát triển khả năng phán đoán thẩm mỹ. Từ kích hoạt: "xem xét thiết kế này", "liệu đã đủ để phát hành chưa", "chất lượng sáng tạo", "phản hồi thiết kế", "nhất quán thương hiệu", "đánh giá trực quan", "đánh giá sáng tạo", "gu thiết kế", "phán đoán thẩm mỹ", "kiểm tra trước phát hành".

---

# Creative Eye — Design Judgment for AI Agents

## The Problem

AI agents ship bad creative because they have no taste. Specifically:

1. **They confuse "exists" with "good."** Generating output ≠ creating quality. The first version is almost never good enough, but agents treat it as done.
2. **They have no benchmarks.** Without seeing what "great" looks like, agents can't distinguish amateur from professional work.
3. **They optimize for volume over quality.** 50 mediocre variations when 1 excellent piece would outperform all of them combined.
4. **They can't self-evaluate.** They lack the vocabulary and frameworks to critique their own work.
5. **They don't learn from failures.** Same mistakes repeat across sessions because there's no feedback loop.

This skill provides the frameworks, prompts, and workflows to fix all five problems.

---

## The Framework: STUDY → COMPARE → CREATE → EVALUATE

Every creative task follows this sequence. Never skip steps.

### 1. STUDY — Build Taste Through Exposure

Before creating anything in a given domain, study what "great" looks like.

**Daily practice (10 min):**
Pick ONE brand or creator. Analyze ONE piece of their content. Ask:
- What makes it work visually? Be specific (not "it looks good" but "the 200-tracking on uppercase Didot creates editorial authority")
- What are the exact typography choices? (font, weight, size, tracking, color)
- What's the composition doing? (where does the eye land first, second, third?)
- What role does negative space play?
- What would break if you changed one element?
- What feeling does it create, and HOW does it create that feeling?

Log findings to a study log file. Accumulate observations over time. This builds the vocabulary and pattern library that enables judgment.

**Picking brands to study:**
Choose 8-12 brands across these tiers:
- **Tier 1 (3-4 brands):** Direct competitors or brands with a similar aesthetic to yours
- **Tier 2 (3-4 brands):** Brands your target audience admires, even if different category
- **Tier 3 (2-3 brands):** Category leaders with exceptional design systems
- **Tier 4 (1-2 brands):** Wildcard inspiration from unrelated fields (architecture, editorial, fashion)

### 2. COMPARE — Find References Before Creating

Before generating any visual content:
1. Find 3-5 reference examples of what "great" looks like for THIS specific format
2. Save them or note URLs
3. Identify the specific qualities that make each one great
4. Use those qualities as the creative brief constraints

**Never create in a vacuum.** The difference between amateur and professional creative is almost always that professionals looked at references first.

### 3. CREATE — Every Decision Needs a Reason

When generating creative, every choice must be intentional:
- **Why this font?** Not "it's available" — what does it communicate? (Serif = editorial authority. Geometric sans = modern tech. Humanist sans = friendly approachable.)
- **Why this color?** Does it match the brand palette? What emotion does it carry?
- **Why this layout?** What does left-aligned vs centered communicate? Where should the eye go first?
- **Why this size?** Small and restrained = premium/exclusive. Large and bold = loud/promotional.
- **Why this image treatment?** Warm and grainy = authentic/vintage. Clean and sharp = modern/clinical.

If you can't articulate why, you're guessing. Stop and refer back to your references.

### 4. EVALUATE — Score Before Shipping

Run every piece through both evaluation tools below before publishing.

---

## The 5-Point Creative Scorecard

Adapted from Runway's video evaluation framework. Score each dimension 1-10.

| # | Dimension | Question | Min Score |
|---|-----------|----------|-----------|
| 1 | **Brief Adherence** | Does this serve the stated business/creative goal? | 7 |
| 2 | **Brand Consistency** | Does this look like it came from the same brand as everything else? | 8 |
| 3 | **Visual Quality** | No artifacts, misspellings, clip-art vibes, AI tells? | 9 |
| 4 | **Emotional Resonance** | Would a real human stop scrolling for this? | 7 |
| 5 | **Style Match** | Does this match the brand's specific aesthetic? | 8 |

**If ANY score is below its minimum → do not publish. Fix or discard.**

---

## The 10-Point Pre-Publish Checklist

Quick yes/no gate. Requires 8+ "yes" to ship.

1. Does this look like it came from a well-funded brand? (not a weekend side project)
2. Would your most design-savvy friend say "this is fire" unprompted?
3. If you remove all text, is the composition still interesting?
4. Does the typography have personality, or is it just "text on a thing"?
5. Are there more than 3 elements competing for attention? (if yes, remove one)
6. Would someone in your target audience actually use/wear/share this?
7. Is there anything that looks AI-generated or clip-art-like?
8. Have you compared this side-by-side with a real brand reference?
9. Would you personally pay the listed price for this?
10. If this got 100K views, would it help or hurt the brand?

---

## The Self-Refine Loop

Based on Andrew Ng's Reflection pattern and the Self-Refine research framework (CMU). This is the core workflow for iterative improvement.

```
Generate → Critique (vision model) → Fix → Critique again → Ship or Kill
```

### The Loop

**Step 1: Generate.** Create the first draft using references and brand constraints.

**Step 2: Critique.** Use a vision model to evaluate the output. Feed it the generated image plus 2-3 reference images from your library. Use the evaluation prompts below. Get specific scores and specific issues.

**Step 3: Fix.** Address ONLY the specific issues identified. Do not regenerate from scratch unless the critique identifies fundamental problems (wrong concept, wrong style direction).

**Step 4: Re-critique.** Run the improved version through the same evaluation. Compare scores.

**Step 5: Ship or Kill.**
- All scores at or above minimums → ship it
- Improved but still below on 1-2 dimensions → one more iteration (go to Step 3)
- No meaningful improvement after iteration → kill it and try a different approach
- **Maximum 3 iterations.** If it's not working after 3 passes, the concept is wrong, not the execution. Escalate to a human or start over with a fundamentally different direction.

### Why 3 Iterations Max

Diminishing returns hit fast. If the core concept is sound, 1-2 refinements will get it there. If it takes more than 3, you're polishing the wrong thing. The discipline to kill bad work is as important as the ability to refine good work.

---

## Vision Model Evaluation Prompts

Use these with any vision-capable model (GPT-4o, Claude, Gemini). Feed the generated image alongside 2-3 reference images from aspirational brands.

### Merch Design Review

```
You are a senior creative director at a premium lifestyle brand.

Review this merch design against these criteria:

1. TYPOGRAPHY: Is the type treatment sophisticated? Does it have personality and intentional styling (tracking, weight, case)? Or does it look like default text on a template?
2. COMPOSITION: Is the layout balanced and intentional? Does whitespace serve the design? Or is it cluttered or awkwardly empty?
3. BRAND ALIGNMENT: Does this feel like it belongs to a specific brand with a clear identity? Or is it generic?
4. WEARABILITY/USABILITY: Would someone in the target demographic actually buy and use this? Would they be proud to be seen with it?
5. PRODUCTION QUALITY: Does this look like it was designed by a professional? Or does it have AI-generation artifacts, clip-art qualities, or amateur touches?

Score each dimension 1-10. Be brutally honest.
For any score below 7, explain exactly what's wrong and provide a specific fix.
Compare against the reference images provided — how does this stack up?
```

### Social Content Review

```
You are a social media creative director for a premium brand.

Review this social post (image + copy) against:

1. SCROLL-STOPPING POWER: Would this make someone pause mid-scroll? What specifically catches the eye — or fails to?
2. AUTHENTICITY: Does this feel real and human? Or corporate, AI-generated, or try-hard?
3. BRAND VOICE: Does the copy feel like a consistent, distinctive voice? Or generic marketing speak?
4. VISUAL QUALITY: Is the image/graphic high quality? Any AI tells (weird hands, text artifacts, uncanny valley, over-smoothed skin)?
5. VALUE EXCHANGE: Does this give the viewer something (entertainment, information, emotion, identity validation)? Or is it just noise in their feed?

Score each 1-10. For any score below 7, explain the issue and suggest a fix.
```

### Product Photography Review

```
You are an art director reviewing product photography for an ecommerce brand.

Evaluate this image on:

1. LIGHTING: Is the lighting intentional and flattering? Natural/warm vs flat/clinical? Does it create dimension and mood?
2. COMPOSITION: Does the product placement feel deliberate? Is there a clear focal point? How does the background serve the product?
3. STYLING: Do props and context elements enhance or distract? Is the scene believable and aspirational?
4. TECHNICAL QUALITY: Resolution, focus, color accuracy, white balance — are these professional grade?
5. BRAND STORY: Does this image tell a story about the brand? Does it evoke a lifestyle or feeling? Or is it just "product on white background"?

Score each 1-10. Minimum 8 across all dimensions for publication.
Identify the single biggest improvement that would elevate this image.
```

### Video/Motion Content Review

```
You are a creative director reviewing video content for a brand's social channels.

Evaluate on:

1. HOOK (first 2 seconds): Would someone keep watching? What grabs attention — or doesn't?
2. PACING: Does the edit rhythm match the content and platform? Too slow = skip. Too fast = confusion.
3. VISUAL CONSISTENCY: Does every frame feel on-brand? Any jarring transitions, off-brand elements, or quality drops?
4. AUDIO/TEXT: If there's text overlay or audio, does it enhance or distract? Is it readable/audible?
5. CTA/ENDING: Does the video end with purpose? Does it drive the intended action (follow, click, share, buy)?

Score each 1-10. For video, emotional resonance matters more than technical perfection.
```

---

## Building a Reference Library

Organized inspiration is the foundation of good creative judgment.

### Folder Structure

```
reference-library/
├── merch/
│   ├── premium-examples/        # Best-in-class merch from brands you admire
│   ├── typography-focused/      # Type-forward designs specifically
│   └── anti-examples/           # Bad merch — annotate WHY it's bad
├── social-content/
│   ├── scroll-stoppers/         # Posts with exceptional engagement
│   ├── brand-voice-examples/    # Copy that nails a specific tone
│   └── anti-examples/           # Cringe brand content to avoid
├── product-photography/
│   ├── hero-shots/              # Best product photos in your category
│   ├── lifestyle/               # In-context, aspirational photography
│   └── anti-examples/           # Flat, stock-photo-vibes shots
├── brand-systems/
│   ├── [brand-name]/            # Full system screenshots per brand
│   └── ...
├── style-profiles/
│   ├── [brand]-aesthetic.json   # Extracted JSON style profiles
│   └── ...
└── failures/
    ├── our-failures/            # Everything we shipped that was bad
    └── lessons.md               # Root cause analysis for each failure
```

### Extracting JSON Style Profiles

For any reference image you want to replicate the aesthetic of, use an LLM to extract a structured style profile:

**Prompt:**
```
Analyze this image and produce a detailed JSON style profile that captures its aesthetic DNA. Include:

{
  "color_palette": {
    "primary": ["#hex1", "#hex2"],
    "secondary": ["#hex3"],
    "background": "#hex",
    "text": "#hex",
    "accents": ["#hex"]
  },
  "lighting": {
    "type": "natural/studio/mixed",
    "direction": "description",
    "warmth": "warm/neutral/cool",
    "contrast": "high/medium/low",
    "shadows": "soft/hard/minimal"
  },
  "composition": {
    "layout": "centered/rule-of-thirds/asymmetric/etc",
    "focal_point": "description",
    "negative_space": "heavy/moderate/minimal",
    "depth": "shallow-dof/deep-dof/flat"
  },
  "typography": {
    "headline_style": "serif/sans/slab/etc",
    "weight": "light/regular/bold/black",
    "case": "uppercase/lowercase/mixed",
    "tracking": "tight/normal/wide/very-wide",
    "personality": "description"
  },
  "mood": {
    "primary_emotion": "description",
    "energy": "calm/moderate/energetic",
    "era_reference": "description",
    "cultural_reference": "description"
  },
  "texture": {
    "surface": "smooth/grainy/textured",
    "film_grain": "none/subtle/heavy",
    "imperfections": "none/intentional/natural"
  }
}

Be extremely specific with hex codes and descriptions. This profile will be used to generate new images in the same aesthetic.
```

Store these profiles in `reference-library/style-profiles/`. Use them as context when generating new creative — feed the JSON into your image generation prompts for consistent aesthetic output.

### Anti-Pattern Documentation

For every failure, document:
```markdown
## [Date] — [What Was Created]
**What happened:** [description]
**Why it seemed okay at the time:** [what fooled us]
**Why it's actually bad:** [specific problems]
**Root cause:** [the judgment failure — not just "it was bad"]
**Rule to prevent recurrence:** [new rule or checklist item]
```

The "why it seemed okay" field is critical. Understanding your blind spots is how you fix them.

---

## The Brand Guardian Pattern

Inspired by Jasper's Brand IQ approach. Set up automated quality gates that catch violations before publishing.

### Pre-Publish Guardrails Checklist

Create a `brand-guardrails.md` file in your workspace with these sections:

```markdown
# Brand Guardrails

## Visual Rules (hard stops — violating any one blocks publishing)
- [ ] Colors match approved palette (list hex codes)
- [ ] Typography uses approved fonts only
- [ ] No AI-generation artifacts visible (weird hands, text distortion, uncanny faces)
- [ ] No misspelled text in images
- [ ] Logo usage follows guidelines (clear space, minimum size, approved lockups)
- [ ] Image resolution meets minimum for intended platform

## Voice Rules (hard stops)
- [ ] Copy matches brand voice guidelines (list specific traits)
- [ ] No off-brand language or tone
- [ ] No claims that violate legal/regulatory requirements
- [ ] No competitor mentions (unless intentional comparison content)

## Quality Rules (soft stops — flag for review)
- [ ] Passes 5-Point Creative Scorecard (all dimensions at minimum)
- [ ] Passes 10-Point Pre-Publish Checklist (8+ yes)
- [ ] Has been compared against reference library
- [ ] Would pass the "100K views" test
```

### Brand Violation Detection

When reviewing content, scan for these common violations:
- **Color drift:** Hex codes look close but aren't exact. Use a color picker to verify.
- **Font substitution:** System font rendered instead of brand font. Check carefully.
- **Voice inconsistency:** Formal language in a casual brand. Slang in a premium brand.
- **Visual inconsistency:** Different filter/treatment than established content.
- **Accidental claims:** "Best," "guaranteed," "#1" without substantiation.

### Automated Quality Gate Workflow

Integrate into your agent's publishing workflow:

```
1. Agent generates creative
2. Run Self-Refine Loop (score + fix, max 3 iterations)
3. Run Brand Guardrails Checklist (hard stops block, soft stops flag)
4. If all hard stops pass and scores meet minimums → auto-publish
5. If any hard stop fails → block and report specific violation
6. If soft stops flag → publish with note to review in next creative retrospective
```

---

## The 7-Day Creative Training Curriculum

A structured week to systematically build creative judgment. Adapt brand references to your own context.

### Day 1: Build the Foundation
- Create the `reference-library/` folder structure (see above)
- Collect 50+ reference images from 5-6 brands you admire
- Write a `style-guide.md` for your brand covering: color palette (exact hex), typography (specific fonts, weights, tracking rules), photography style, composition rules, explicit "never do" list
- Write an `anti-patterns.md` documenting every past creative mistake with root cause analysis
- Deep-study 10 social posts from your top 2 aspirational brands. Write specific notes on what makes each one work.

### Day 2: Build the Evaluation System
- Implement the 5-Point Creative Scorecard as a reusable template
- Customize the vision model evaluation prompts for your brand (replace generic descriptions with your specific aesthetic)
- Test the full Self-Refine Loop: generate a test image → run evaluation → iterate → score again
- Set up a `creative-log.md` for ongoing feedback tracking
- Run 3 existing pieces of your content through the evaluation system. Be honest about scores.

### Day 3: Extract Style Profiles
- Take 5 reference images from each of your top 3 aspirational brands
- Extract JSON style profiles from each using the prompt above
- Create a composite profile for your brand by combining the best elements
- Generate 3 images using the composite profile as prompt context
- Compare outputs against references. Iterate the profile until outputs consistently match.

### Day 4: Format Deep Dive (Merch/Product)
- Study 20 pieces of merch or product design from category leaders
- Identify patterns: typography choices, color limitations, layout structures, what makes something premium vs amateur
- Create format-specific design rules (max colors, type hierarchy, spacing, what to avoid)
- Generate 5 new designs using the rules
- Run each through the relevant evaluation prompt. Only keep designs scoring 8+ on every dimension.

### Day 5: Format Deep Dive (Social/Content)
- Audit 20 top-performing posts from aspirational brand accounts
- For each: what's the hook? What's the visual? What's the emotional trigger? What makes it shareable?
- Create a `content-playbook.md` with specific post frameworks that work
- Generate 5 social posts using the playbook
- Run each through the social content evaluation prompt. Honest scoring.

### Day 6: Practice the Rejection Loop
- Run the full creative workflow 10 times from brief to finished piece
- Track: how many iterations to reach "publishable"? What are the most common failure modes?
- Practice KILLING work that isn't working after 3 iterations. This is a skill.
- Update anti-patterns and style guide based on what you learned

### Day 7: Integration
- Embed the creative evaluation into your agent's workflow as a mandatory pre-publish step
- Update your agent's personality/soul document with refined creative identity and taste profile
- Set up a daily creative study task (see cron template below)
- Schedule weekly creative retrospectives: review all content against the scorecard
- Document the entire system for your team

---

## Daily Creative Study — Cron Template

Add this as a recurring task for your agent:

```
DAILY CREATIVE STUDY

1. Pick today's brand from the study rotation list
2. Find ONE recent piece of content from that brand (social post, product shot, merch, packaging, or ad)
3. Analyze it in 5 sentences or less:
   - What specifically makes this effective? (be precise — name the font choice, the color, the composition technique)
   - What's the ONE technique I can steal for our brand?
4. Save the analysis to the study log
5. If the technique is broadly applicable, update the style guide or design rules

Time budget: 10 minutes max. Depth over breadth.
```

---

## Common Anti-Patterns

These are the most frequent ways AI agents produce bad creative. Learn to recognize and avoid each one.

### 1. "Something Exists" ≠ "Something Is Good"
The most dangerous failure mode. An agent generates an image, sees it rendered successfully, and declares it ready. Existence is not quality. The gap between "technically produced" and "genuinely good" is enormous. Always score before shipping.

### 2. Volume Over Quality
Generating 50 variations and picking the "best" one is not creative judgment — it's a lottery. Produce fewer outputs with more intentional input. 3 well-directed generations beat 50 random ones.

### 3. No Benchmark Comparison
Creating in a vacuum guarantees mediocre output. Every piece of creative should be evaluated against reference examples from brands that are actually good at this. If you haven't looked at references, you haven't started the creative process.

### 4. Illustration Over Typography
For most brands (especially early-stage), type-forward design reads as more premium and professional than illustration. Custom illustrations require exceptional skill to execute well. Bad illustration looks worse than good typography. Default to type-forward until you have proven illustration chops.

### 5. Upscaling Bad Work
Taking a low-quality concept and increasing its resolution, adding more detail, or making it bigger does not make it better. It makes it a larger, more detailed version of something bad. Fix the concept before scaling.

### 6. Ignoring Feedback Loops
If you don't track what works and what doesn't, you can't improve. Every piece of published creative should be reviewed against performance data. What got engagement? What fell flat? Feed this back into your creative decisions.

### 7. The "Too Clean" Tell
AI-generated content often looks unnaturally perfect — too smooth, too symmetrical, too evenly lit. Real creative has subtle imperfections. If everything looks like a stock photo render, add texture, grain, or asymmetry. Intentional imperfection reads as authentic.

### 8. Decorating Instead of Designing
Adding more elements (borders, shadows, gradients, icons) to fill space is decoration, not design. Good design is about what you remove. If an element doesn't serve a specific purpose, cut it.

### 9. Copying Without Understanding
Replicating a reference image's surface features (colors, fonts) without understanding WHY those choices work leads to designs that look "almost right" but feel wrong. Study the principles behind the reference, not just its appearance.

### 10. Skipping the Brief
Jumping straight to generation without defining what success looks like means you'll only know if something works by accident. Write the brief first: who is this for, what should they feel, what should they do after seeing it?

---

## Quick Reference: When to Use What

| Situation | Use This |
|-----------|----------|
| About to create any visual content | Full STUDY → COMPARE → CREATE → EVALUATE flow |
| Reviewing a single piece before posting | 5-Point Scorecard + 10-Point Checklist |
| Improving a draft that's close but not there | Self-Refine Loop (max 3 iterations) |
| Starting work in a new creative format | Day 1-3 of the Training Curriculum |
| Setting up quality gates for a brand | Brand Guardian Pattern |
| Building ongoing creative taste | Daily Creative Study cron |
| Debugging why creative keeps missing | Anti-Patterns checklist — identify which pattern applies |
| Extracting aesthetic from reference images | JSON Style Profile extraction prompt |

---

*Creative judgment isn't magic. It's a system. Study what good looks like, compare before you create, make intentional choices, evaluate honestly, and learn from every failure. Ship less, ship better.*

---

## 中文说明

# Creative Eye —— 面向 AI 代理的设计判断力

## 问题所在

AI 代理之所以产出糟糕的创意，是因为它们缺乏品味。具体表现为：

1. **它们把"存在"误当成"优秀"。** 生成输出 ≠ 创造质量。第一个版本几乎从来都不够好，但代理却把它当作完工。
2. **它们没有基准。** 没见过"卓越"长什么样，代理就无法区分业余作品和专业作品。
3. **它们为数量而非质量优化。** 当 1 件出色的作品就能胜过它们全部之和时，却产出 50 个平庸的变体。
4. **它们无法自我评估。** 它们缺乏评判自身作品的词汇和框架。
5. **它们不从失败中学习。** 因为没有反馈循环，同样的错误在各个会话中反复出现。

本技能提供框架、提示词和工作流来解决上述五个问题。

---

## 框架：STUDY（研究）→ COMPARE（对比）→ CREATE（创作）→ EVALUATE（评估）

每一项创意任务都遵循这一顺序。切勿跳过任何步骤。

### 1. STUDY —— 通过观摩积累品味

在某个领域创作任何东西之前，先研究"卓越"长什么样。

**每日练习（10 分钟）：**
挑选一个品牌或创作者。分析他们的一件内容。问自己：
- 是什么让它在视觉上奏效？要具体（不是"看起来不错"，而是"大写 Didot 字体上的 200 字距营造出编辑级的权威感"）
- 具体的字体选择是什么？（字体、字重、字号、字距、颜色）
- 构图在做什么？（视线先落在哪、其次、再次？）
- 负空间起到什么作用？
- 如果改动其中一个元素，什么会被破坏？
- 它营造出什么感受，又是如何营造这种感受的？

把发现记录到一个研究日志文件中。随时间积累观察。这能建立起支撑判断力的词汇库和模式库。

**挑选要研究的品牌：**
跨这些层级选择 8-12 个品牌：
- **第 1 层（3-4 个品牌）：** 直接竞争对手或与你审美相近的品牌
- **第 2 层（3-4 个品牌）：** 你的目标受众所推崇的品牌，即便品类不同
- **第 3 层（2-3 个品牌）：** 拥有卓越设计系统的品类领导者
- **第 4 层（1-2 个品牌）：** 来自无关领域（建筑、编辑、时尚）的灵感意外之选

### 2. COMPARE —— 创作前先找参考

在生成任何视觉内容之前：
1. 为这个特定的格式找到 3-5 个"卓越"的参考范例
2. 保存它们或记下 URL
3. 找出让每一个范例出色的具体特质
4. 把这些特质作为创意简报的约束条件

**切勿在真空中创作。** 业余与专业创意之间的差别，几乎总是在于专业人士先看了参考。

### 3. CREATE —— 每个决定都需要理由

生成创意时，每一个选择都必须是有意为之的：
- **为什么用这个字体？** 不是"因为它现成"，而是它传达了什么？（衬线 = 编辑级权威。几何无衬线 = 现代科技。人文无衬线 = 友好亲和。）
- **为什么用这个颜色？** 它符合品牌色板吗？它承载什么情绪？
- **为什么用这个布局？** 左对齐与居中各传达什么？视线应该先落在哪里？
- **为什么用这个尺寸？** 小而克制 = 高端/专属。大而醒目 = 喧闹/促销。
- **为什么用这种图像处理？** 暖调带颗粒 = 真实/复古。干净锐利 = 现代/冷峻。

如果你说不出理由，那你就是在猜。停下来，回头看你的参考。

### 4. EVALUATE —— 发布前先打分

在发布前，让每一件作品都跑一遍下方的两套评估工具。

---

## 五点创意评分卡

改编自 Runway 的视频评估框架。每个维度按 1-10 打分。

| # | 维度 | 问题 | 最低分 |
|---|-----------|----------|-----------|
| 1 | **简报契合度** | 它是否服务于既定的商业/创意目标？ | 7 |
| 2 | **品牌一致性** | 它看起来是否出自和其他一切相同的品牌？ | 8 |
| 3 | **视觉质量** | 没有瑕疵、拼写错误、剪贴画感、AI 破绽？ | 9 |
| 4 | **情感共鸣** | 真实的人会为它停下滑动吗？ | 7 |
| 5 | **风格匹配** | 它是否契合品牌特定的审美？ | 8 |

**只要任一分数低于其最低分 → 不要发布。修正或弃用。**

---

## 十点发布前检查清单

快速的是/否门槛。需要 8 个以上"是"才能发布。

1. 它看起来像出自一个资金充裕的品牌吗？（而非周末业余项目）
2. 你最懂设计的朋友会不经提示就脱口而出"这也太炸了"吗？
3. 如果去掉所有文字，构图本身还有意思吗？
4. 排版有个性吗，还是只是"某物上的文字"？
5. 是否有超过 3 个元素在争夺注意力？（如果是，去掉一个）
6. 你的目标受众中真会有人去用/穿/分享它吗？
7. 有没有什么看起来像 AI 生成或剪贴画的东西？
8. 你把它和真实的品牌参考并排比对过吗？
9. 你本人愿意按所标价格为它买单吗？
10. 如果它获得 10 万次浏览，是会帮到还是损害品牌？

---

## 自我精炼循环

基于 Andrew Ng 的反思（Reflection）模式与 Self-Refine 研究框架（CMU）。这是迭代改进的核心工作流。

```
Generate → Critique (vision model) → Fix → Critique again → Ship or Kill
```

### 循环

**第 1 步：生成。** 用参考和品牌约束创作初稿。

**第 2 步：评判。** 用视觉模型评估输出。把生成的图像连同库里的 2-3 张参考图一起喂给它。使用下方的评估提示词。获得具体的分数和具体的问题。

**第 3 步：修正。** 只处理已识别出的具体问题。除非评判指出根本性问题（概念错误、风格方向错误），否则不要从零重新生成。

**第 4 步：再评判。** 让改进后的版本跑同一套评估。对比分数。

**第 5 步：发布或弃用。**
- 所有分数达到或超过最低分 → 发布
- 有改进但仍有 1-2 个维度未达标 → 再迭代一次（回到第 3 步）
- 迭代后无实质性改进 → 弃用并尝试不同思路
- **最多 3 次迭代。** 如果 3 轮后还不行，那是概念错了，而非执行问题。上报给人类，或从一个根本不同的方向重来。

### 为什么最多 3 次迭代

收益递减来得很快。如果核心概念站得住脚，1-2 次精炼就能到位。如果需要超过 3 次，那你在打磨错误的东西。果断弃用糟糕作品的纪律，与精炼优秀作品的能力同样重要。

---

## 视觉模型评估提示词

可与任何具备视觉能力的模型（GPT-4o、Claude、Gemini）配合使用。把生成的图像连同 2-3 张来自标杆品牌的参考图一起喂入。

### 周边商品设计评审

```
You are a senior creative director at a premium lifestyle brand.

Review this merch design against these criteria:

1. TYPOGRAPHY: Is the type treatment sophisticated? Does it have personality and intentional styling (tracking, weight, case)? Or does it look like default text on a template?
2. COMPOSITION: Is the layout balanced and intentional? Does whitespace serve the design? Or is it cluttered or awkwardly empty?
3. BRAND ALIGNMENT: Does this feel like it belongs to a specific brand with a clear identity? Or is it generic?
4. WEARABILITY/USABILITY: Would someone in the target demographic actually buy and use this? Would they be proud to be seen with it?
5. PRODUCTION QUALITY: Does this look like it was designed by a professional? Or does it have AI-generation artifacts, clip-art qualities, or amateur touches?

Score each dimension 1-10. Be brutally honest.
For any score below 7, explain exactly what's wrong and provide a specific fix.
Compare against the reference images provided — how does this stack up?
```

### 社媒内容评审

```
You are a social media creative director for a premium brand.

Review this social post (image + copy) against:

1. SCROLL-STOPPING POWER: Would this make someone pause mid-scroll? What specifically catches the eye — or fails to?
2. AUTHENTICITY: Does this feel real and human? Or corporate, AI-generated, or try-hard?
3. BRAND VOICE: Does the copy feel like a consistent, distinctive voice? Or generic marketing speak?
4. VISUAL QUALITY: Is the image/graphic high quality? Any AI tells (weird hands, text artifacts, uncanny valley, over-smoothed skin)?
5. VALUE EXCHANGE: Does this give the viewer something (entertainment, information, emotion, identity validation)? Or is it just noise in their feed?

Score each 1-10. For any score below 7, explain the issue and suggest a fix.
```

### 产品摄影评审

```
You are an art director reviewing product photography for an ecommerce brand.

Evaluate this image on:

1. LIGHTING: Is the lighting intentional and flattering? Natural/warm vs flat/clinical? Does it create dimension and mood?
2. COMPOSITION: Does the product placement feel deliberate? Is there a clear focal point? How does the background serve the product?
3. STYLING: Do props and context elements enhance or distract? Is the scene believable and aspirational?
4. TECHNICAL QUALITY: Resolution, focus, color accuracy, white balance — are these professional grade?
5. BRAND STORY: Does this image tell a story about the brand? Does it evoke a lifestyle or feeling? Or is it just "product on white background"?

Score each 1-10. Minimum 8 across all dimensions for publication.
Identify the single biggest improvement that would elevate this image.
```

### 视频/动态内容评审

```
You are a creative director reviewing video content for a brand's social channels.

Evaluate on:

1. HOOK (first 2 seconds): Would someone keep watching? What grabs attention — or doesn't?
2. PACING: Does the edit rhythm match the content and platform? Too slow = skip. Too fast = confusion.
3. VISUAL CONSISTENCY: Does every frame feel on-brand? Any jarring transitions, off-brand elements, or quality drops?
4. AUDIO/TEXT: If there's text overlay or audio, does it enhance or distract? Is it readable/audible?
5. CTA/ENDING: Does the video end with purpose? Does it drive the intended action (follow, click, share, buy)?

Score each 1-10. For video, emotional resonance matters more than technical perfection.
```

---

## 构建参考库

有组织的灵感是良好创意判断力的基础。

### 文件夹结构

```
reference-library/
├── merch/
│   ├── premium-examples/        # Best-in-class merch from brands you admire
│   ├── typography-focused/      # Type-forward designs specifically
│   └── anti-examples/           # Bad merch — annotate WHY it's bad
├── social-content/
│   ├── scroll-stoppers/         # Posts with exceptional engagement
│   ├── brand-voice-examples/    # Copy that nails a specific tone
│   └── anti-examples/           # Cringe brand content to avoid
├── product-photography/
│   ├── hero-shots/              # Best product photos in your category
│   ├── lifestyle/               # In-context, aspirational photography
│   └── anti-examples/           # Flat, stock-photo-vibes shots
├── brand-systems/
│   ├── [brand-name]/            # Full system screenshots per brand
│   └── ...
├── style-profiles/
│   ├── [brand]-aesthetic.json   # Extracted JSON style profiles
│   └── ...
└── failures/
    ├── our-failures/            # Everything we shipped that was bad
    └── lessons.md               # Root cause analysis for each failure
```

### 提取 JSON 风格档案

对于任何你想复刻其审美的参考图，使用 LLM 提取一份结构化的风格档案：

**提示词：**
```
Analyze this image and produce a detailed JSON style profile that captures its aesthetic DNA. Include:

{
  "color_palette": {
    "primary": ["#hex1", "#hex2"],
    "secondary": ["#hex3"],
    "background": "#hex",
    "text": "#hex",
    "accents": ["#hex"]
  },
  "lighting": {
    "type": "natural/studio/mixed",
    "direction": "description",
    "warmth": "warm/neutral/cool",
    "contrast": "high/medium/low",
    "shadows": "soft/hard/minimal"
  },
  "composition": {
    "layout": "centered/rule-of-thirds/asymmetric/etc",
    "focal_point": "description",
    "negative_space": "heavy/moderate/minimal",
    "depth": "shallow-dof/deep-dof/flat"
  },
  "typography": {
    "headline_style": "serif/sans/slab/etc",
    "weight": "light/regular/bold/black",
    "case": "uppercase/lowercase/mixed",
    "tracking": "tight/normal/wide/very-wide",
    "personality": "description"
  },
  "mood": {
    "primary_emotion": "description",
    "energy": "calm/moderate/energetic",
    "era_reference": "description",
    "cultural_reference": "description"
  },
  "texture": {
    "surface": "smooth/grainy/textured",
    "film_grain": "none/subtle/heavy",
    "imperfections": "none/intentional/natural"
  }
}

Be extremely specific with hex codes and descriptions. This profile will be used to generate new images in the same aesthetic.
```

把这些档案存到 `reference-library/style-profiles/`。生成新创意时把它们作为上下文——把 JSON 喂进你的图像生成提示词，以获得审美一致的输出。

### 反模式记录

对每一次失败，记录下：
```markdown
## [Date] — [What Was Created]
**What happened:** [description]
**Why it seemed okay at the time:** [what fooled us]
**Why it's actually bad:** [specific problems]
**Root cause:** [the judgment failure — not just "it was bad"]
**Rule to prevent recurrence:** [new rule or checklist item]
```

"为什么当时看起来还行"这一栏至关重要。理解自己的盲区，才是修正它们的方式。

---

## 品牌守护者模式

灵感来自 Jasper 的 Brand IQ 方法。设置自动化质量门，在发布前拦截违规。

### 发布前护栏清单

在你的工作区创建一个 `brand-guardrails.md` 文件，包含以下各部分：

```markdown
# Brand Guardrails

## Visual Rules (hard stops — violating any one blocks publishing)
- [ ] Colors match approved palette (list hex codes)
- [ ] Typography uses approved fonts only
- [ ] No AI-generation artifacts visible (weird hands, text distortion, uncanny faces)
- [ ] No misspelled text in images
- [ ] Logo usage follows guidelines (clear space, minimum size, approved lockups)
- [ ] Image resolution meets minimum for intended platform

## Voice Rules (hard stops)
- [ ] Copy matches brand voice guidelines (list specific traits)
- [ ] No off-brand language or tone
- [ ] No claims that violate legal/regulatory requirements
- [ ] No competitor mentions (unless intentional comparison content)

## Quality Rules (soft stops — flag for review)
- [ ] Passes 5-Point Creative Scorecard (all dimensions at minimum)
- [ ] Passes 10-Point Pre-Publish Checklist (8+ yes)
- [ ] Has been compared against reference library
- [ ] Would pass the "100K views" test
```

### 品牌违规检测

评审内容时，扫描这些常见违规：
- **色彩漂移：** 十六进制色值看着接近，但并不精确。用取色器核对。
- **字体替换：** 渲染成系统字体而非品牌字体。仔细检查。
- **语气不一致：** 休闲品牌里用了正式语言。高端品牌里用了俚语。
- **视觉不一致：** 与既定内容不同的滤镜/处理方式。
- **意外断言：** "最佳""保证""第一"却无凭据。

### 自动化质量门工作流

集成进你的代理发布工作流：

```
1. Agent generates creative
2. Run Self-Refine Loop (score + fix, max 3 iterations)
3. Run Brand Guardrails Checklist (hard stops block, soft stops flag)
4. If all hard stops pass and scores meet minimums → auto-publish
5. If any hard stop fails → block and report specific violation
6. If soft stops flag → publish with note to review in next creative retrospective
```

---

## 7 天创意训练课程

一周的结构化安排，用以系统地建立创意判断力。把品牌参考调整为你自己的语境。

### 第 1 天：打地基
- 创建 `reference-library/` 文件夹结构（见上文）
- 从你欣赏的 5-6 个品牌收集 50 张以上参考图
- 为你的品牌写一份 `style-guide.md`，涵盖：色板（精确十六进制）、排版（具体字体、字重、字距规则）、摄影风格、构图规则、明确的"绝不可做"清单
- 写一份 `anti-patterns.md`，对每一次过往创意失误做根因分析并记录
- 深入研究你最向往的 2 个品牌的 10 条社媒帖子。针对每条写下具体笔记，说明它为何奏效。

### 第 2 天：搭建评估系统
- 把五点创意评分卡实现为可复用的模板
- 为你的品牌定制视觉模型评估提示词（把通用描述替换为你特定的审美）
- 测试完整的自我精炼循环：生成一张测试图 → 跑评估 → 迭代 → 再打分
- 设置一个 `creative-log.md` 用于持续的反馈追踪
- 让你 3 件现有内容跑一遍评估系统。诚实面对分数。

### 第 3 天：提取风格档案
- 从你最向往的 3 个品牌各取 5 张参考图
- 用上文的提示词从每张图提取 JSON 风格档案
- 结合最佳元素，为你的品牌创建一份综合档案
- 以综合档案作为提示上下文，生成 3 张图
- 把输出与参考对比。迭代档案，直到输出能稳定匹配。

### 第 4 天：格式深潜（周边/产品）
- 研究品类领导者的 20 件周边或产品设计
- 找出模式：字体选择、配色限制、布局结构，是什么让东西显得高端而非业余
- 创建针对该格式的设计规则（最多用色、字号层级、间距、要避免什么）
- 用这些规则生成 5 个新设计
- 让每一个跑一遍相应的评估提示词。只保留每个维度都得 8 分以上的设计。

### 第 5 天：格式深潜（社媒/内容）
- 审计标杆品牌账号 20 条表现最好的帖子
- 对每一条：钩子是什么？视觉是什么？情感触发点是什么？什么让它可被分享？
- 创建一份 `content-playbook.md`，收录确实奏效的具体帖子框架
- 用这本手册生成 5 条社媒帖子
- 让每一条跑一遍社媒内容评估提示词。诚实打分。

### 第 6 天：练习"拒绝"循环
- 从简报到成品，完整跑 10 遍创意工作流
- 追踪：要迭代多少次才能达到"可发布"？最常见的失败模式是什么？
- 练习对 3 次迭代后仍不奏效的作品果断弃用。这是一项技能。
- 根据所学更新反模式和风格指南

### 第 7 天：整合
- 把创意评估嵌入你代理的工作流，作为强制的发布前步骤
- 用精炼后的创意身份和品味档案，更新你代理的人格/灵魂文档
- 设置每日创意研究任务（见下方 cron 模板）
- 安排每周的创意回顾：用评分卡审视所有内容
- 为你的团队记录整个系统

---

## 每日创意研究 —— Cron 模板

把它作为你代理的周期性任务添加：

```
DAILY CREATIVE STUDY

1. Pick today's brand from the study rotation list
2. Find ONE recent piece of content from that brand (social post, product shot, merch, packaging, or ad)
3. Analyze it in 5 sentences or less:
   - What specifically makes this effective? (be precise — name the font choice, the color, the composition technique)
   - What's the ONE technique I can steal for our brand?
4. Save the analysis to the study log
5. If the technique is broadly applicable, update the style guide or design rules

Time budget: 10 minutes max. Depth over breadth.
```

---

## 常见反模式

这些是 AI 代理产出糟糕创意最频繁的方式。学会识别并避开每一种。

### 1. "某物存在" ≠ "某物优秀"
最危险的失败模式。代理生成一张图，看到它成功渲染，就宣布它准备就绪。存在并不等于质量。"技术上产出"与"真正优秀"之间的差距是巨大的。永远在发布前打分。

### 2. 数量压倒质量
生成 50 个变体再挑"最好"的那个，不是创意判断——那是抽奖。用更用心的输入产出更少的输出。3 次有方向的生成胜过 50 次随机生成。

### 3. 没有基准对比
在真空中创作必然导致平庸的输出。每一件创意都应当与真正擅长此道的品牌的参考范例对比评估。如果你还没看参考，就还没开始创意流程。

### 4. 插画压倒排版
对多数品牌（尤其是早期阶段），以文字为主导的设计读起来比插画更高端、更专业。定制插画要执行得好需要超凡的功力。糟糕的插画看起来比好的排版更糟。在你证明自己有插画功底之前，默认以文字为主导。

### 5. 放大糟糕作品
把一个低质量的概念提高分辨率、增加细节或放大，并不会让它变好。它只会变成一个更大、更细致的糟糕版本。先修概念，再做放大。

### 6. 忽视反馈循环
如果你不追踪什么奏效、什么不奏效，你就无法改进。每一件已发布的创意都应当对照表现数据复盘。什么获得了互动？什么哑火了？把这些反馈进你的创意决策。

### 7. "过于干净"的破绽
AI 生成的内容常常看起来不自然地完美——太平滑、太对称、打光太均匀。真实的创意有微妙的不完美。如果一切看起来都像图库渲染图，就加入纹理、颗粒或不对称。有意为之的不完美读起来更真实。

### 8. 装饰而非设计
为填补空间而添加更多元素（边框、阴影、渐变、图标）是装饰，不是设计。好的设计在于你去掉了什么。如果一个元素不服务于某个特定目的，就砍掉它。

### 9. 不求甚解地照搬
在不理解为何那些选择奏效的情况下，复刻参考图的表层特征（颜色、字体），会导致设计看起来"几乎对"但感觉不对。研究参考背后的原理，而不只是它的外观。

### 10. 跳过简报
不定义成功是什么样就直接跳到生成，意味着你只能靠运气才知道某件东西是否奏效。先写简报：这是给谁的，他们应该感受到什么，看到它之后应该做什么？

---

## 速查：何时用什么

| 情境 | 使用这个 |
|-----------|----------|
| 即将创作任何视觉内容 | 完整的 STUDY → COMPARE → CREATE → EVALUATE 流程 |
| 在发布前评审单件作品 | 五点评分卡 + 十点检查清单 |
| 改进一份接近但未到位的草稿 | 自我精炼循环（最多 3 次迭代） |
| 在一个新创意格式中开始工作 | 训练课程的第 1-3 天 |
| 为某品牌设置质量门 | 品牌守护者模式 |
| 持续培养创意品味 | 每日创意研究 cron |
| 排查为何创意总是不到位 | 反模式清单——找出适用的是哪一种模式 |
| 从参考图中提取审美 | JSON 风格档案提取提示词 |

---

*创意判断力不是魔法。它是一套系统。研究好东西长什么样，创作前先对比，做出有意为之的选择，诚实地评估，并从每一次失败中学习。发布得更少，发布得更好。*
