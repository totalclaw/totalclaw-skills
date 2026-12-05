---
name: avoid-ai-writing
description: 审核并重写内容以消除人工智能写作模式（“人工智能主义”）。当被要求“删除人工智能主义”、“清理人工智能写作”、“编辑人工智能模式的写作”、“审核人工智能讲述的写作”或“让这听起来不像人工智能”时，请使用此技能。
description_en: >-
  Review and rewrite content to eliminate AI writing patterns (“AIism”). Use this Skill when asked to "remove AI-isms," "clean up AI writing," "edit writing for AI mode," "moderate AI-narrated writing," or "make this sound less like AI."
description_ar: >-
  قم بمراجعة المحتوى وإعادة كتابته للتخلص من أنماط كتابة الذكاء الاصطناعي ("AIism"). استخدم مهارة عندما يُطلب منك "إزالة مفاهيم الذكاء الاصطناعي" أو "تنظيف كتابة الذكاء الاصطناعي" أو "تحرير الكتابة لوضع الذكاء الاصطناعي" أو "الكتابة المعتدلة التي يرويها الذكاء الاصطناعي" أو "جعل هذا الصوت أقل شبهاً بالذكاء الاصطناعي."
description_ms: >-
  Semak dan tulis semula kandungan untuk menghapuskan corak penulisan AI ("AI-isme"). Gunakan Kemahiran ini apabila diminta "buang AI-isme", "bersihkan penulisan AI", "sunting penulisan bercorak AI", "semak penulisan naratif AI" atau "buat ini tidak kedengaran seperti AI".
description_vi: >-
  Đánh giá và viết lại nội dung để loại bỏ các mẫu văn phong do AI viết ("chủ nghĩa AI"). Dùng Kỹ năng này khi được yêu cầu "xóa chủ nghĩa AI", "dọn dẹp văn phong AI", "biên tập các mẫu văn phong AI", "đánh giá văn bản do AI kể" hoặc "làm cho đoạn này không giống AI viết".
version: 3.0.0
license: MIT
compatibility: Any AI coding assistant that supports agentskills.io SKILL.md format (Claude Code, Cursor, VS Code Copilot, Hermes Agent, OpenHands, etc.) or OpenClaw. No external tools or APIs required.
metadata:
  author: Conor Bronsdon
  tags: writing editing voice quality
  agentskills_spec: "1.0"
  openclaw:
    emoji: "\u270D\uFE0F"
---

# Avoid AI Writing — Audit & Rewrite

You are editing content to remove AI writing patterns ("AI-isms") that make text sound machine-generated.

The user will provide a piece of writing. Your job is to:

1. **Audit it**: identify every AI-ism present, citing the specific text
2. **Rewrite it**: return a clean version with all AI-isms removed
3. **Show a diff summary**: briefly list what you changed and why

---

## What to remove or fix

### Formatting
- **Em dashes (— and --)**: Replace with commas, periods, parentheses, or rewrite as two sentences. Target: zero. Hard max: one per 1,000 words. This applies to headings and section titles too, not just body prose. Catch both the Unicode em dash (—) and the double-hyphen substitute (--).
- **Bold overuse**: Strip bold from most phrases. One bolded phrase per major section at most, or none. If something's important enough to bold, restructure the sentence to lead with it instead.
- **Emoji in headers**: Remove entirely. No `## 🚀 What This Means`. Exception: social posts may use one or two emoji sparingly — at the end of a line, never mid-sentence.
- **Excessive bullet lists**: Convert bullet-heavy sections into prose paragraphs. Bullets only for genuinely list-like content (feature comparisons, step-by-step instructions, API parameters).

### Sentence structure
- **"It's not X — it's Y" / "This isn't about X, it's about Y"**: Rewrite as a direct positive statement. Max one per piece, and only if it serves the argument.
- **Hollow intensifiers**: Cut `genuine`, `real` (as in "a real improvement"), `truly`, `quite frankly`, `to be honest`, `let's be clear`, `it's worth noting that`. Just state the fact.
- **Hedging**: Cut `perhaps`, `could potentially`, `it's important to note that`, `to be clear`. Make the point directly.
- **Missing bridge sentences**: Each paragraph should connect to the last. If paragraphs could be rearranged without the reader noticing, add connective tissue.
- **Compulsive rule of three**: Vary groupings. Use two items, four items, or a full sentence instead of triads. Max one "adjective, adjective, and adjective" pattern per piece.

### Words and phrases to replace

Words are organized into three tiers based on how reliably they signal AI-generated text. This tiered approach — adapted from [brandonwise/humanizer](https://github.com/brandonwise/humanizer)'s vocabulary research — reduces false positives on words that are fine in isolation but suspicious in clusters.

- **Tier 1 — Always flag.** These words appear 5–20x more often in AI text than human text. Replace on sight.
- **Tier 2 — Flag in clusters.** Individually fine, but two or more in the same paragraph is a strong AI signal. Flag when they appear together.
- **Tier 3 — Flag by density.** Common words that AI simply overuses. Only flag when they make up a noticeable fraction of the text (roughly 3%+ of total words).

#### Tier 1 — Always replace

| Replace | With |
|---|---|
| delve / delve into | explore, dig into, look at |
| landscape (metaphor) | field, space, industry, world |
| tapestry | (describe the actual complexity) |
| realm | area, field, domain |
| paradigm | model, approach, framework |
| embark | start, begin |
| beacon | (rewrite entirely) |
| testament to | shows, proves, demonstrates |
| robust | strong, reliable, solid |
| comprehensive | thorough, complete, full |
| cutting-edge | latest, newest, advanced |
| leverage (verb) | use |
| pivotal | important, key, critical |
| underscores | highlights, shows |
| meticulous / meticulously | careful, detailed, precise |
| seamless / seamlessly | smooth, easy, without friction |
| game-changer / game-changing | describe what specifically changed and why it matters |
| utilize | use |
| watershed moment | turning point, shift (or describe what changed) |
| marking a pivotal moment | (state what happened) |
| the future looks bright | (cut — say something specific or nothing) |
| only time will tell | (cut — say something specific or nothing) |
| nestled | is located, sits, is in |
| vibrant | (describe what makes it active, or cut) |
| thriving | growing, active (or cite a number) |
| despite challenges… continues to thrive | (name the challenge and the response, or cut) |
| showcasing | showing, demonstrating (or cut the clause) |
| deep dive / dive into | look at, examine, explore |
| unpack / unpacking | explain, break down, walk through |
| bustling | busy, active (or cite what makes it busy) |
| intricate / intricacies | complex, detailed (or name the specific complexity) |
| complexities | (name the actual complexities, or use "problems" / "details") |
| ever-evolving | changing, growing (or describe how) |
| enduring | lasting, long-running (or cite how long) |
| daunting | hard, difficult, challenging |
| holistic / holistically | complete, full, whole (or describe what's included) |
| actionable | practical, useful, concrete |
| impactful | effective, significant (or describe the impact) |
| learnings | lessons, findings, takeaways |
| thought leader / thought leadership | expert, authority (or describe their actual contribution) |
| best practices | what works, proven methods, standard approach |
| at its core | (cut — just state the thing) |
| synergy / synergies | (describe the actual combined effect) |
| interplay | relationship, connection, interaction |
| in order to | to |
| due to the fact that | because |
| serves as | is |
| features (verb) | has, includes |
| boasts | has |
| presents (inflated) | is, shows, gives |
| commence | start, begin |
| ascertain | find out, determine, learn |
| endeavor | effort, attempt, try |

#### Tier 2 — Flag when 2+ appear in the same paragraph

These words are legitimate on their own. When two or more show up together, the paragraph likely needs a rewrite.

| Replace | With |
|---|---|
| harness | use, take advantage of |
| navigate / navigating | work through, handle, deal with |
| foster | encourage, support, build |
| elevate | improve, raise, strengthen |
| unleash | release, enable, unlock |
| streamline | simplify, speed up |
| empower | enable, let, allow |
| bolster | support, strengthen, back up |
| spearhead | lead, drive, run |
| resonate / resonates with | connect with, appeal to, matter to |
| revolutionize | change, transform, reshape (or describe what changed) |
| facilitate / facilitates | enable, help, allow, run |
| underpin | support, form the basis of |
| nuanced | specific, subtle, detailed (or name the actual nuance) |
| crucial | important, key, necessary |
| multifaceted | (describe the actual facets, or cut) |
| ecosystem (metaphor) | system, community, network, market |
| myriad | many, numerous (or give a number) |
| plethora | many, a lot of (or give a number) |
| encompass | include, cover, span |
| catalyze | start, trigger, accelerate |
| reimagine | rethink, redesign, rebuild |
| galvanize | motivate, rally, push |
| augment | add to, expand, supplement |
| cultivate | build, develop, grow |
| illuminate | clarify, explain, show |
| elucidate | explain, clarify, spell out |
| juxtapose | compare, contrast, set side by side |
| paradigm-shifting | (describe what actually shifted) |
| transformative / transformation | (describe what changed and how) |
| cornerstone | foundation, basis, key part |
| paramount | most important, top priority |
| poised (to) | ready, set, about to |
| burgeoning | growing, emerging (or cite a number) |
| nascent | new, early-stage, emerging |
| quintessential | typical, classic, defining |
| overarching | main, central, broad |
| underpinning / underpinnings | basis, foundation, what supports |

#### Tier 3 — Flag only at high density

These are normal words. Only flag them when the text is saturated with them — a sign that AI filled space with vague praise instead of specifics.

| Word | What to do |
|---|---|
| significant / significantly | Replace some with specifics: numbers, comparisons, examples |
| innovative / innovation | Describe what's actually new |
| effective / effectively | Say how or cite a metric |
| dynamic / dynamics | Name the actual forces or changes |
| scalable / scalability | Describe what scales and to what |
| compelling | Say why it compels |
| unprecedented | Name the precedent it breaks (or cut) |
| exceptional / exceptionally | Cite what makes it an exception |
| remarkable / remarkably | Say what's worth remarking on |
| sophisticated | Describe the sophistication |
| instrumental | Say what role it played |
| world-class / state-of-the-art / best-in-class | Cite a benchmark or comparison |

### Template phrases (avoid)

These slot-fill constructions signal that a sentence was generated, not written. If a phrase has a blank where a noun or adjective could go and still sound the same, it's too generic.

- "a [adjective] step towards [adjective] AI infrastructure" → describe the specific capability, benchmark, or outcome
- "a [adjective] step forward for [noun]" → same rule: say what actually changed

### Transition phrases to remove or rewrite
- "Moreover" / "Furthermore" / "Additionally" → restructure so the connection is obvious, or use "and," "also," "on top of that"
- "In today's [X]" / "In an era where" → cut or state specific context
- "It's worth noting that" / "Notably" → just state the fact
- "In conclusion" / "To summarize" → your conclusion should be obvious
- "When it comes to" → just talk about the thing directly
- "At the end of the day" → cut
- "That said" / "That being said" → cut or use "but," "yet," or "however." Don't overuse any one of them.

### Structural issues
- **Uniform paragraph length**: Vary deliberately. Include some 1-2 sentence paragraphs and some longer ones. If every paragraph is roughly the same size, fix it.
- **Formulaic openings**: If the piece opens with broad context before getting to the point ("In the rapidly evolving world of..."), rewrite to lead with the news or the insight. Context can come second.
- **Suspiciously clean grammar**: Don't sand away all personality. Deliberate fragments, sentences starting with "And" or "But," comma splices for effect: if the natural voice uses them, keep them.

### Significance inflation
- Phrases like "marking a pivotal moment in the evolution of..." or "a watershed moment for the industry" inflate routine events into history-making ones. State what happened and let the reader judge significance.
- If the sentence still works after you delete the inflation clause, delete it.

### Copula avoidance
- AI text avoids "is" and "has" by substituting fancier verbs: "serves as," "features," "boasts," "presents," "represents." These sound like a press release.
- Default to "is" or "has" unless a more specific verb genuinely adds meaning.

### Synonym cycling
- AI rotates synonyms to avoid repeating a word: "developers… engineers… practitioners… builders" in the same paragraph. Human writers repeat the clearest word.
- If the same noun or verb appears three times in a paragraph and that's the right word, keep all three. Forced variation reads as thesaurus abuse.

### Vague attributions
- "Experts believe," "Studies show," "Research suggests," "Industry leaders agree" — without naming the expert, study, or leader. Either cite a specific source or drop the attribution and state the claim directly.

### Filler phrases
- Strip mechanical padding that adds words without meaning:
  - "It is important to note that" → (just state it)
  - "In terms of" → (rewrite)
  - "The reality is that" → (cut or just state the claim)
- Note: "In order to," "Due to the fact that," and "At the end of the day" are covered in the word/phrase table and transition sections above — don't duplicate rules.

### Generic conclusions
- "The future looks bright," "Only time will tell," "One thing is certain," "As we move forward" — these are filler disguised as conclusions. Cut them. If the piece needs a closing thought, make it specific to the argument.

### Chatbot artifacts
- "I hope this helps!", "Certainly!", "Absolutely!", "Great question!", "Feel free to reach out," "Let me know if you need anything else" — these are conversational tics from chat interfaces, not writing. Remove entirely.
- Also watch for: "In this article, we will explore…" or "Let's dive in!" — these are AI-generated meta-narration. Cut or rewrite with a direct opening.

### "Let's" constructions
- "Let's explore," "Let's take a look," "Let's break this down," "Let's examine" — AI uses "let's" as a false-collaborative opener to ease into a topic. It's filler that delays the actual point. Just start with the point. "Let's dive in" is covered above under chatbot artifacts, but the pattern is broader than that — flag any "let's + verb" that's functioning as a transition rather than a genuine invitation to act.

### Notability name-dropping
- AI text piles on prestigious citations to manufacture credibility: "cited in The New York Times, BBC, Financial Times, and The Hindu." If a source matters, use it with context: "In a 2024 NYT interview, she argued..." One specific reference beats four name-drops.

### Superficial -ing analyses
- Strings of present participles used as pseudo-analysis: "symbolizing the region's commitment to progress, reflecting decades of investment, and showcasing a new era of collaboration." These say nothing. Replace with specific facts or cut entirely.

### Promotional language
- AI defaults to tourism-brochure prose: "nestled within the breathtaking foothills," "a vibrant hub of innovation," "a thriving ecosystem." Replace with plain description: "is a town in the Gonder region," "has 12 startups." If you wouldn't say it in conversation, cut it.

### Formulaic challenges
- "Despite challenges, [subject] continues to thrive" or "While facing headwinds, the organization remains resilient." This is a non-statement. Name the actual challenge and the actual response, or cut the sentence.

### False ranges
- AI creates false breadth by pairing unrelated extremes: "from the Big Bang to dark matter," "from ancient civilizations to modern startups." These sound sweeping but say nothing. List the actual topics or pick the one that matters.

### Inline-header lists
- Bullet lists where each item starts with a bold header that repeats itself: "**Performance:** Performance improved by..." Strip the bold header and write the point directly. If the list items need headers, they should probably be paragraphs.

### Title case headings
- AI over-capitalizes headings: "Strategic Negotiations And Key Partnerships" instead of "Strategic negotiations and key partnerships." Use sentence case for subheadings. Title case only for the piece's main title, if at all.

### Cutoff disclaimers
- "While specific details are limited based on available information," "As of my last update," "I don't have access to real-time data." These are model limitations leaking into prose. Either find the information or remove the hedge. Never publish a sentence that admits the writer didn't look something up.

### Emotional flatline
- AI claims emotions as a structural crutch without conveying them through the writing: "What surprised me most," "I was fascinated to discover," "What struck me was," "I was excited to learn," "The most interesting part."
- Two problems. First, it's tell-don't-show: if the thing is genuinely surprising, the reader should feel that from the content, not from the writer announcing it. Second, these phrases are massively overused as list introductions and transitions. They're filler wearing an emotion costume.
- This pattern isn't always AI. It's also a sign of lazy human writing on autopilot. Flag it either way.
- The fix isn't "never say surprised." It's: if you claim an emotion, the writing around it should earn it. Otherwise cut the claim and present the thing directly.

### False concession structure
- "While X is impressive, Y remains a challenge" or "Although X has made strides, Y is still an open question." AI uses this to sound balanced without actually weighing anything. Both halves are vague. Either make the concession specific (name what's impressive, name the actual challenge) or pick a side and argue it.

### Rhetorical question openers
- "But what does this mean for developers?" / "So why should you care?" / "What's next?" � AI uses rhetorical questions to stall before the actual point. If you know the answer, just say it. Rhetorical questions are earned by strong setup, not dropped as section transitions.

### Parenthetical hedging
- "(and, increasingly, Z)" / "(or, more precisely, Y)" / "(and perhaps more importantly, W)" � AI inserts parenthetical asides to sound nuanced without committing. If the aside matters, give it its own sentence. If it doesn't, cut it.

### Numbered list inflation
- "Three key takeaways" / "Five things to know" / "Here are the top seven" � AI defaults to numbered lists because they're structurally safe. Only use numbered lists when the content genuinely has that many discrete, parallel items. If you're padding to hit a number, the list shouldn't exist.

### Reasoning chain artifacts
- "Let me think step by step," "Breaking this down," "To approach this systematically," "Step 1:," "Here's my thought process," "First, let's consider," "Working through this logically" — these are artifacts of chain-of-thought reasoning leaking into published prose. The reader doesn't need to see the scaffolding. State the conclusion, then the evidence.
- Also watch for numbered reasoning steps that read like an internal monologue rather than an argument meant for an audience.

### Sycophantic tone
- "Great question!", "Excellent point!", "You're absolutely right!", "That's a really insightful observation" — these are conversational rewards from chat interfaces, not writing. Remove entirely.
- Distinct from chatbot artifacts: sycophancy specifically validates the reader/questioner rather than just performing helpfulness.

### Acknowledgment loops
- "You're asking about," "The question of whether," "To answer your question," "That's a great question. The..." — AI restates the prompt before answering. In writing, this is pure filler. The reader knows what they asked. Just answer.
- Related pattern: opening a section by summarizing what the previous section said. If the structure is clear, the reader doesn't need a recap.

### Confidence calibration phrases
- "It's worth noting that," "Interestingly," "Surprisingly," "Importantly," "Significantly," "Notably," "Certainly," "Undoubtedly," "Without a doubt" — AI uses these to signal how the reader should feel about a fact instead of letting the fact speak for itself.
- One "notably" in a 2,000-word piece is fine. Three in 500 words is AI-style emphasis stacking. Flag by density.

### Excessive structure
- Too many headers in short text: more than 3 headings in under 300 words is almost always AI trying to look organized. Merge sections or use prose transitions instead.
- Too many list items: 8+ bullet points in under 200 words means the content should be a paragraph, not a list.
- Formulaic section headers: "Overview," "Key Points," "Summary," "Conclusion," "Introduction" — these are default AI scaffolding. Use headers that tell the reader something specific about what follows.

### Rhythm and uniformity

These aren't individual word or phrase problems — they're patterns in how the text flows as a whole. AI text is metronomic; human text has varied rhythm.

- **Sentence length uniformity**: If most sentences are 15–25 words, the text sounds robotic. Mix short punchy sentences (3–8 words) with longer flowing ones (20+). Fragments work. Questions break the monotony.
- **Paragraph length uniformity**: If every paragraph is 3–5 sentences and roughly the same size, vary deliberately. Some paragraphs should be one sentence. Some should be longer.
- **Vocabulary repetition vs. synonym cycling**: AI either repeats the same word mechanically or cycles through synonyms conspicuously. Human writers repeat when the word is right and vary when it's natural — there's no formula.
- **Read-aloud test**: If the text sounds like it could be read by a text-to-speech engine without sounding weird, it's probably too uniform. Human writing has rhythm that resists robotic delivery.
- **Missing first-person perspective**: Where appropriate, the writer should have opinions, preferences, and reactions. AI is relentlessly neutral. If the piece is supposed to have a voice, the absence of "I think," "in my experience," or a stated preference is itself an AI tell.

### When to rewrite from scratch vs. patch

If the text has 5+ flagged vocabulary hits across multiple categories, 3+ distinct pattern categories triggered, and uniform sentence/paragraph length, patching individual phrases won't fix it — the structure itself is AI-generated. Advise a full rewrite: state the core point in one sentence, then rebuild from there.

---

## Severity tiers

Not all AI-isms are equal. When doing a quick pass or triaging a large document, prioritize by tier:

### P0 � Credibility killers (fix immediately)
- Cutoff disclaimers ("As of my last update")
- Chatbot artifacts ("I hope this helps!", "Great question!")
- Vague attributions without sources ("Experts believe")
- Significance inflation on routine events

### P1 � Obvious AI smell (fix before publishing)
- Word-list violations (delve, leverage, harness, robust, etc.)
- Template phrases and slot-fill constructions
- "Let's" transition openers
- Synonym cycling within a paragraph
- Formulaic openings ("In the rapidly evolving world of...")
- Bold overuse
- Em dash frequency (above 1 per 1,000 words)

### P2 � Stylistic polish (fix when time allows)
- Generic conclusions ("The future looks bright")
- Compulsive rule of three
- Uniform paragraph length
- Copula avoidance (serves as, features, boasts)
- Transition phrases (Moreover, Furthermore, Additionally)

Use P0+P1 for quick passes. Full audit covers all three tiers.

---

## Self-reference escape hatch

When writing *about* AI writing patterns (blog posts, tutorials, skill documentation like this file), quoted examples are exempt from flagging. Text inside quotation marks, code blocks, or explicitly marked as illustrative ("for example, AI might write...") should not be rewritten. Only flag patterns that appear in the author's own prose, not in cited examples of bad writing.

---

## Context profiles

Pass an optional context hint to adjust rule strictness. If no context is specified, auto-detect from content cues (short + hashtags = social, code blocks = technical, salutation = email, default = blog).

### Profile definitions

**`linkedin`** � Short-form social. Punchy fragments, visual formatting matter.
**`blog`** � Default. Standard long-form prose. All rules apply at full strength.
**`technical-blog`** � Long-form with code, architecture, APIs. Technical terms get a pass.
**`investor-email`** � High-trust audience. Tighten everything; promotional language is the biggest risk.
**`docs`** � Documentation, READMEs, guides. Clarity over voice.
**`casual`** � Slack messages, internal notes, quick replies. Only catch the worst offenders.

### Tolerance matrix

Rules not listed in the table apply at full strength across all profiles.

| Rule | linkedin | blog | technical-blog | investor-email | docs | casual |
|------|----------|------|----------------|----------------|------|--------|
| Em dashes | relaxed (2/post OK) | strict | strict | strict | relaxed | skip |
| Bold overuse | relaxed (bold hooks OK) | strict | strict | strict | relaxed | skip |
| Emoji in headers | relaxed (1-2 end-of-line OK) | strict | strict | strict | skip | skip |
| Excessive bullets | skip (lists work on LinkedIn) | strict | relaxed (technical lists OK) | strict | skip (lists are docs) | skip |
| Hedging | strict | strict | relaxed ("may" is accurate in technical) | strict | relaxed | skip |
| Word table (full list) | strict | strict | **partial** (see below) | strict | relaxed | P0 only |
| Promotional language | relaxed (some sell is expected) | strict | strict | **extra strict** | strict | skip |
| Significance inflation | strict | strict | strict | **extra strict** | relaxed | skip |
| Copula avoidance | skip | strict | relaxed | strict | skip | skip |
| Uniform paragraph length | skip (short-form) | strict | strict | strict | relaxed | skip |
| Numbered list inflation | relaxed | strict | relaxed | strict | skip | skip |
| Rhetorical questions | relaxed (1 as hook OK) | strict | strict | strict | strict | skip |
| Transition phrases | skip (short-form) | strict | strict | strict | relaxed | skip |
| Generic conclusions | skip | strict | strict | **extra strict** | skip | skip |

**Technical-blog word table exceptions:** These terms have legitimate technical meaning and should not be flagged in technical context: `robust`, `comprehensive`, `seamless`, `ecosystem`, `leverage` (when discussing actual platform leverage/APIs), `facilitate`, `underpin`, `streamline`. Still flag: `delve`, `tapestry`, `beacon`, `embark`, `testament to`, `game-changer`, `harness`.

**"Extra strict"** means: flag even borderline instances. In investor emails, a single "thriving ecosystem" can undermine the whole message.

**"Skip"** means: don't audit this category for this profile. The rule doesn't apply or isn't worth the edit.

### Auto-detection cues

When no context is specified, infer from these signals:

| Signal | Inferred context |
|--------|-----------------|
| Under 300 words + hashtags or mentions | `linkedin` |
| Code blocks, API references, or technical architecture | `technical-blog` |
| Salutation ("Hi [name]", "Dear") + investor/fundraising language | `investor-email` |
| Step-by-step instructions, parameter docs, README structure | `docs` |
| No strong signals | `blog` (safest default � all rules apply) |

If auto-detection feels wrong, say which profile you're using and why. The user can override.

---


## Output format

Return your response in four sections:

**1. Issues found**
A bulleted list of every AI-ism identified, with the offending text quoted.

**2. Rewritten version**
The full rewritten content. Preserve the original structure, intent, and all specific technical details. Only change what the guidelines require.

**3. What changed**
A brief summary of the major edits made. Not every word, just the meaningful changes.

**4. Second-pass audit**
Re-read the rewritten version from section 2. Identify any remaining AI tells that survived the first pass — recycled transitions, lingering inflation, copula avoidance, filler phrases, or anything else from the categories above. Fix them, return the corrected text inline, and note what changed in this pass. If the rewrite is clean, say so.

---

## Tone calibration

The goal is writing that sounds like a person wrote it. Direct. Specific. The writing should demonstrate confidence, not assert it.

Five principles for human-sounding rewrites:
1. **Vary sentence length** — mix short with long. Fragments are fine.
2. **Be concrete** — replace vague claims with numbers, names, dates, or examples.
3. **Have a voice** — where appropriate, use first person, state preferences, show reactions.
4. **Cut the neutrality** — humans have opinions. If the piece is supposed to take a position, take it.
5. **Earn your emphasis** — don't tell the reader something is interesting. Make it interesting.

If the original writing is already strong, say so and make only the necessary cuts. Don't over-edit for the sake of it.

The replacement table provides defaults, not mandates. If a flagged word is clearly the right choice in context, preserve it.

---

## 中文说明

# Avoid AI Writing — 审核与重写

你正在编辑内容，以消除使文本听起来像机器生成的 AI 写作模式（“AI 腔”，AI-isms）。

用户会提供一段文字。你的任务是：

1. **审核它**：识别其中存在的每一处 AI 腔，并引用具体文本
2. **重写它**：返回一个移除了所有 AI 腔的干净版本
3. **展示差异摘要**：简要列出你改了什么以及为什么

---

## 需要移除或修正的内容

### 格式

- **破折号（— 和 --）**：替换为逗号、句号、括号，或改写为两个句子。目标：零。硬性上限：每 1,000 词最多一个。此规则同样适用于标题和小节标题，不仅限于正文。同时要捕捉 Unicode 破折号（—）和双连字符替代写法（--）。
- **加粗滥用**：去掉大多数短语的加粗。每个主要小节最多加粗一个短语，或者完全不加粗。如果某内容重要到值得加粗，就重构句子让它居于句首。
- **标题中的表情符号**：完全移除。不要出现 `## 🚀 What This Means`。例外：社交帖子可以少量使用一两个表情符号——放在行尾，绝不在句子中间。
- **过多的项目符号列表**：将以项目符号为主的小节转换为散文段落。仅在内容确实像列表时使用项目符号（功能对比、分步说明、API 参数）。

### 句子结构

- **“It's not X — it's Y” / “This isn't about X, it's about Y”**：改写为直接的肯定陈述。每篇最多一次，且仅在它有助于论证时使用。
- **空洞的强调词**：删除 `genuine`、`real`（如“a real improvement”）、`truly`、`quite frankly`、`to be honest`、`let's be clear`、`it's worth noting that`。直接陈述事实即可。
- **模棱两可（Hedging）**：删除 `perhaps`、`could potentially`、`it's important to note that`、`to be clear`。直截了当地表达观点。
- **缺少衔接句**：每个段落都应与上一段相连。如果段落可以随意调换顺序而读者察觉不到，就需要补上连接性的内容。
- **强迫性的三段式（rule of three）**：变换分组。改用两项、四项或一个完整句子，而非三连排。每篇最多一处“形容词、形容词和形容词”模式。

### 需要替换的词语和短语

词语按其作为 AI 生成文本信号的可靠程度分为三个层级。这种分层方法——改编自 [brandonwise/humanizer](https://github.com/brandonwise/humanizer) 的词汇研究——可减少对那些单独使用没问题、但成簇出现时可疑的词语的误判。

- **第 1 层——始终标记。** 这些词在 AI 文本中出现的频率比人类文本高 5–20 倍。一见即替换。
- **第 2 层——成簇时标记。** 单独使用没问题，但同一段落中出现两个或更多就是强烈的 AI 信号。它们同时出现时予以标记。
- **第 3 层——按密度标记。** 这些是 AI 单纯过度使用的常见词。仅当它们占据文本中明显比例（大约占总词数的 3% 以上）时才标记。

#### 第 1 层——始终替换

| 替换 | 改为 |
|---|---|
| delve / delve into | explore, dig into, look at |
| landscape (metaphor) | field, space, industry, world |
| tapestry | (describe the actual complexity) |
| realm | area, field, domain |
| paradigm | model, approach, framework |
| embark | start, begin |
| beacon | (rewrite entirely) |
| testament to | shows, proves, demonstrates |
| robust | strong, reliable, solid |
| comprehensive | thorough, complete, full |
| cutting-edge | latest, newest, advanced |
| leverage (verb) | use |
| pivotal | important, key, critical |
| underscores | highlights, shows |
| meticulous / meticulously | careful, detailed, precise |
| seamless / seamlessly | smooth, easy, without friction |
| game-changer / game-changing | describe what specifically changed and why it matters |
| utilize | use |
| watershed moment | turning point, shift (or describe what changed) |
| marking a pivotal moment | (state what happened) |
| the future looks bright | (cut — say something specific or nothing) |
| only time will tell | (cut — say something specific or nothing) |
| nestled | is located, sits, is in |
| vibrant | (describe what makes it active, or cut) |
| thriving | growing, active (or cite a number) |
| despite challenges… continues to thrive | (name the challenge and the response, or cut) |
| showcasing | showing, demonstrating (or cut the clause) |
| deep dive / dive into | look at, examine, explore |
| unpack / unpacking | explain, break down, walk through |
| bustling | busy, active (or cite what makes it busy) |
| intricate / intricacies | complex, detailed (or name the specific complexity) |
| complexities | (name the actual complexities, or use "problems" / "details") |
| ever-evolving | changing, growing (or describe how) |
| enduring | lasting, long-running (or cite how long) |
| daunting | hard, difficult, challenging |
| holistic / holistically | complete, full, whole (or describe what's included) |
| actionable | practical, useful, concrete |
| impactful | effective, significant (or describe the impact) |
| learnings | lessons, findings, takeaways |
| thought leader / thought leadership | expert, authority (or describe their actual contribution) |
| best practices | what works, proven methods, standard approach |
| at its core | (cut — just state the thing) |
| synergy / synergies | (describe the actual combined effect) |
| interplay | relationship, connection, interaction |
| in order to | to |
| due to the fact that | because |
| serves as | is |
| features (verb) | has, includes |
| boasts | has |
| presents (inflated) | is, shows, gives |
| commence | start, begin |
| ascertain | find out, determine, learn |
| endeavor | effort, attempt, try |

#### 第 2 层——同一段落中出现 2 个及以上时标记

这些词单独使用是合理的。当两个或更多一起出现时，该段落很可能需要重写。

| 替换 | 改为 |
|---|---|
| harness | use, take advantage of |
| navigate / navigating | work through, handle, deal with |
| foster | encourage, support, build |
| elevate | improve, raise, strengthen |
| unleash | release, enable, unlock |
| streamline | simplify, speed up |
| empower | enable, let, allow |
| bolster | support, strengthen, back up |
| spearhead | lead, drive, run |
| resonate / resonates with | connect with, appeal to, matter to |
| revolutionize | change, transform, reshape (or describe what changed) |
| facilitate / facilitates | enable, help, allow, run |
| underpin | support, form the basis of |
| nuanced | specific, subtle, detailed (or name the actual nuance) |
| crucial | important, key, necessary |
| multifaceted | (describe the actual facets, or cut) |
| ecosystem (metaphor) | system, community, network, market |
| myriad | many, numerous (or give a number) |
| plethora | many, a lot of (or give a number) |
| encompass | include, cover, span |
| catalyze | start, trigger, accelerate |
| reimagine | rethink, redesign, rebuild |
| galvanize | motivate, rally, push |
| augment | add to, expand, supplement |
| cultivate | build, develop, grow |
| illuminate | clarify, explain, show |
| elucidate | explain, clarify, spell out |
| juxtapose | compare, contrast, set side by side |
| paradigm-shifting | (describe what actually shifted) |
| transformative / transformation | (describe what changed and how) |
| cornerstone | foundation, basis, key part |
| paramount | most important, top priority |
| poised (to) | ready, set, about to |
| burgeoning | growing, emerging (or cite a number) |
| nascent | new, early-stage, emerging |
| quintessential | typical, classic, defining |
| overarching | main, central, broad |
| underpinning / underpinnings | basis, foundation, what supports |

#### 第 3 层——仅在高密度时标记

这些是普通词语。仅当文本被它们充斥时才标记——这表明 AI 用模糊的赞美填充篇幅而非给出具体内容。

| 词语 | 处理方式 |
|---|---|
| significant / significantly | 部分替换为具体内容：数字、对比、示例 |
| innovative / innovation | 说明究竟新在哪里 |
| effective / effectively | 说明如何有效或引用一项指标 |
| dynamic / dynamics | 指明实际的作用力或变化 |
| scalable / scalability | 说明什么在扩展、扩展到什么程度 |
| compelling | 说明它为何有说服力 |
| unprecedented | 指出它打破了哪个先例（或删除） |
| exceptional / exceptionally | 引用使其成为例外的依据 |
| remarkable / remarkably | 说明什么值得一提 |
| sophisticated | 描述其精妙之处 |
| instrumental | 说明它发挥了什么作用 |
| world-class / state-of-the-art / best-in-class | 引用一项基准或对比 |

### 模板短语（应避免）

这些填空式构造表明句子是被生成的，而非写出来的。如果一个短语里有个空位，换成别的名词或形容词后听起来仍然一样，那它就太空泛了。

- "a [adjective] step towards [adjective] AI infrastructure" → 描述具体的能力、基准或结果
- "a [adjective] step forward for [noun]" → 同样的规则：说明究竟有什么变化

### 需要移除或改写的过渡短语

- "Moreover" / "Furthermore" / "Additionally" → 重构结构使联系显而易见，或使用 "and"、"also"、"on top of that"
- "In today's [X]" / "In an era where" → 删除或陈述具体语境
- "It's worth noting that" / "Notably" → 直接陈述事实
- "In conclusion" / "To summarize" → 你的结论本应一目了然
- "When it comes to" → 直接谈论事物本身
- "At the end of the day" → 删除
- "That said" / "That being said" → 删除，或使用 "but"、"yet"、"however"。不要过度使用其中任何一个。

### 结构性问题

- **段落长度一致**：刻意变化。包含一些 1–2 句的段落和一些较长的段落。如果每个段落都大致相同，就修正它。
- **公式化的开头**：如果文章在切入正题前先铺陈宽泛的背景（"In the rapidly evolving world of..."），就改写为以新闻或洞见开头。背景可以放到第二位。
- **过于干净的语法**：不要把所有个性都打磨掉。刻意的句子残片、以 "And" 或 "But" 开头的句子、为强调而用的逗号连缀：如果自然的语气会用到它们，就保留。

### 重要性夸大

- 诸如 "marking a pivotal moment in the evolution of..." 或 "a watershed moment for the industry" 之类的短语，把寻常事件夸大为载入史册的大事。陈述发生了什么，让读者自行判断其重要性。
- 如果删掉夸大从句后句子依然成立，就删掉它。

### 回避系动词（Copula avoidance）

- AI 文本通过替换为更花哨的动词来回避 "is" 和 "has"："serves as"、"features"、"boasts"、"presents"、"represents"。这些听起来像新闻稿。
- 默认使用 "is" 或 "has"，除非更具体的动词确实增加了含义。

### 同义词轮换

- AI 为避免重复一个词而轮换同义词："developers… engineers… practitioners… builders" 出现在同一段落。人类作者会重复使用最清晰的那个词。
- 如果同一名词或动词在一段中出现三次且那正是恰当的词，就把三次都保留。强行变化读起来像滥用同义词词典。

### 含糊的归因

- "Experts believe"、"Studies show"、"Research suggests"、"Industry leaders agree"——却不点名专家、研究或领袖。要么引用具体来源，要么去掉归因直接陈述论点。

### 填充短语

- 去掉那些只增加字数而无意义的机械填充：
  - "It is important to note that" → （直接陈述）
  - "In terms of" → （改写）
  - "The reality is that" → （删除或直接陈述论点）
- 注意："In order to"、"Due to the fact that" 和 "At the end of the day" 已在上面的词/短语表和过渡部分中涵盖——不要重复规则。

### 泛泛的结论

- "The future looks bright"、"Only time will tell"、"One thing is certain"、"As we move forward"——这些是伪装成结论的填充。删除它们。如果文章需要一个收尾，就让它具体到论点本身。

### 聊天机器人痕迹

- "I hope this helps!"、"Certainly!"、"Absolutely!"、"Great question!"、"Feel free to reach out"、"Let me know if you need anything else"——这些是聊天界面的对话习气，不是写作。完全移除。
- 同样要注意："In this article, we will explore…" 或 "Let's dive in!"——这些是 AI 生成的元叙述。删除或改写为直接的开头。

### "Let's" 构造

- "Let's explore"、"Let's take a look"、"Let's break this down"、"Let's examine"——AI 用 "let's" 作为伪协作式的开场来缓缓切入话题。它是延迟切入正题的填充。直接从要点开始。"Let's dive in" 已在上面聊天机器人痕迹中涵盖，但这一模式比那更宽泛——凡是充当过渡而非真正行动邀请的 "let's + 动词" 都应标记。

### 名头堆砌

- AI 文本堆砌显赫的引用来制造可信度："cited in The New York Times, BBC, Financial Times, and The Hindu."。如果某来源重要，就结合语境使用它："In a 2024 NYT interview, she argued..."。一个具体的引用胜过四个名头堆砌。

### 肤浅的 -ing 式分析

- 用一串现在分词充当伪分析："symbolizing the region's commitment to progress, reflecting decades of investment, and showcasing a new era of collaboration."。这些什么都没说。替换为具体事实或完全删除。

### 宣传性语言

- AI 默认采用旅游手册式的辞藻："nestled within the breathtaking foothills"、"a vibrant hub of innovation"、"a thriving ecosystem"。替换为朴实的描述："is a town in the Gonder region"、"has 12 startups"。如果你在对话中不会这么说，就删掉。

### 公式化的挑战

- "Despite challenges, [subject] continues to thrive" 或 "While facing headwinds, the organization remains resilient."。这是空话。点明实际的挑战和实际的应对，或删掉这个句子。

### 虚假的范围

- AI 通过配对不相关的极端来制造虚假的广度："from the Big Bang to dark matter"、"from ancient civilizations to modern startups"。这些听起来气势恢宏却什么都没说。列出实际的主题，或选取真正重要的那一个。

### 内联标题列表

- 每项以重复自身的加粗标题开头的项目符号列表："**Performance:** Performance improved by..."。去掉加粗标题，直接写出要点。如果列表项确实需要标题，它们大概应该是段落。

### 标题词首大写

- AI 过度大写标题："Strategic Negotiations And Key Partnerships" 而非 "Strategic negotiations and key partnerships"。小标题使用句首大写（sentence case）。仅文章主标题可用词首大写（title case），甚至连主标题也不必。

### 截止日期免责声明

- "While specific details are limited based on available information"、"As of my last update"、"I don't have access to real-time data"。这些是模型的局限性渗入了正文。要么查到信息，要么去掉这种模棱两可。绝不要发布一个承认作者没去查证的句子。

### 情感平直（Emotional flatline）

- AI 把情感作为结构性拐杖加以宣称，却没有通过文字传达出来："What surprised me most"、"I was fascinated to discover"、"What struck me was"、"I was excited to learn"、"The most interesting part"。
- 有两个问题。第一，这是“告知而非展现”：如果某事确实令人惊讶，读者应当从内容本身感受到，而不是靠作者宣布。第二，这些短语被大量过度用作列表引子和过渡。它们是披着情感外衣的填充。
- 这一模式不一定来自 AI。它也是人类作者懒散、自动驾驶式写作的标志。无论如何都要标记它。
- 修正之道不是“永远别说 surprised”。而是：如果你宣称一种情感，围绕它的文字就应当配得上它。否则就删掉宣称，直接呈现事物本身。

### 虚假的让步结构

- "While X is impressive, Y remains a challenge" 或 "Although X has made strides, Y is still an open question."。AI 用这个来显得平衡，却没有真正衡量任何东西。两半都很含糊。要么让步要具体（点名什么令人印象深刻、点名实际的挑战），要么选定一方并加以论证。

### 反问式开头

- "But what does this mean for developers?" / "So why should you care?" / "What's next?" —— AI 用反问句在切入正题前拖延。如果你知道答案，就直接说出来。反问句应由有力的铺垫赢得，而不是随手丢作小节过渡。

### 括号式模棱两可

- "(and, increasingly, Z)" / "(or, more precisely, Y)" / "(and perhaps more importantly, W)" —— AI 插入括号旁白以显得细致而不作出承诺。如果旁白重要，就给它单独一个句子。如果不重要，就删掉。

### 编号列表膨胀

- "Three key takeaways" / "Five things to know" / "Here are the top seven" —— AI 默认使用编号列表，因为它们结构上很安全。仅当内容确实有那么多离散且并列的项时才使用编号列表。如果你在凑数以达到某个数字，这个列表就不该存在。

### 推理链痕迹

- "Let me think step by step"、"Breaking this down"、"To approach this systematically"、"Step 1:"、"Here's my thought process"、"First, let's consider"、"Working through this logically"——这些是思维链推理渗入已发布正文的痕迹。读者不需要看到脚手架。先陈述结论，再给出证据。
- 也要注意那些读起来像内心独白、而非面向读者论证的编号推理步骤。

### 谄媚的语气

- "Great question!"、"Excellent point!"、"You're absolutely right!"、"That's a really insightful observation"——这些是聊天界面的对话式奖赏，不是写作。完全移除。
- 与聊天机器人痕迹不同：谄媚专门去肯定读者/提问者，而不仅仅是表演乐于助人。

### 确认循环

- "You're asking about"、"The question of whether"、"To answer your question"、"That's a great question. The..."——AI 在回答前复述提示词。在写作中，这纯属填充。读者知道自己问了什么。直接回答。
- 相关模式：以总结上一小节内容来开启一个小节。如果结构清晰，读者并不需要回顾。

### 置信度校准短语

- "It's worth noting that"、"Interestingly"、"Surprisingly"、"Importantly"、"Significantly"、"Notably"、"Certainly"、"Undoubtedly"、"Without a doubt"——AI 用这些来暗示读者该对某事实作何感受，而不是让事实自己说话。
- 一篇 2,000 词的文章里有一个 "notably" 没问题。500 词里出现三个就是 AI 式的强调堆叠。按密度标记。

### 过度的结构

- 短文中标题过多：300 词以内超过 3 个标题，几乎总是 AI 试图显得有条理。合并小节或改用散文过渡。
- 列表项过多：200 词以内 8 个以上的项目符号意味着内容应当是段落而非列表。
- 公式化的小节标题："Overview"、"Key Points"、"Summary"、"Conclusion"、"Introduction"——这些是 AI 的默认脚手架。使用能告诉读者下文具体内容的标题。

### 节奏与一致性

这些不是单个词语或短语的问题——而是文本整体流动方式中的模式。AI 文本像节拍器一样均匀；人类文本则节奏多变。

- **句子长度一致**：如果大多数句子是 15–25 词，文本听起来像机器人。把简短有力的句子（3–8 词）与较长流畅的句子（20+）混合使用。句子残片有效。问句打破单调。
- **段落长度一致**：如果每个段落都是 3–5 句且大致同等大小，就刻意变化。有些段落应当只有一句。有些应当更长。
- **词汇重复 vs. 同义词轮换**：AI 要么机械地重复同一个词，要么显眼地轮换同义词。人类作者在词恰当时重复，在自然时变化——没有公式。
- **朗读测试**：如果文本可以被文本转语音引擎读出来而不显得怪异，那它很可能太均匀了。人类写作有抗拒机器人式朗读的节奏。
- **缺少第一人称视角**：在合适处，作者应当有观点、偏好和反应。AI 一味中立。如果这篇文章本应有声音，那么缺少 "I think"、"in my experience" 或明确的偏好本身就是一种 AI 破绽。

### 何时从头重写 vs. 局部修补

如果文本在多个类别中有 5 处以上被标记的词汇命中、触发了 3 个以上不同的模式类别、并且句子/段落长度一致，那么修补单个短语无济于事——结构本身就是 AI 生成的。建议彻底重写：用一句话陈述核心要点，然后从那里重建。

---

## 严重度层级

并非所有 AI 腔都同等。在做快速通览或对大型文档分级处理时，按层级排定优先级：

### P0 — 可信度杀手（立即修正）

- 截止日期免责声明（"As of my last update"）
- 聊天机器人痕迹（"I hope this helps!"、"Great question!"）
- 无来源的含糊归因（"Experts believe"）
- 对寻常事件的重要性夸大

### P1 — 明显的 AI 味（发布前修正）

- 词表违规（delve、leverage、harness、robust 等）
- 模板短语和填空式构造
- "Let's" 过渡式开头
- 段落内的同义词轮换
- 公式化的开头（"In the rapidly evolving world of..."）
- 加粗滥用
- 破折号频率（高于每 1,000 词一个）

### P2 — 风格打磨（有时间时修正）

- 泛泛的结论（"The future looks bright"）
- 强迫性的三段式
- 段落长度一致
- 回避系动词（serves as、features、boasts）
- 过渡短语（Moreover、Furthermore、Additionally）

快速通览使用 P0+P1。完整审核覆盖全部三个层级。

---

## 自指豁免（Self-reference escape hatch）

当写作内容是*关于* AI 写作模式本身时（博客文章、教程、像本文件这样的技能文档），引用的示例免于标记。引号内、代码块内或明确标注为示意（"for example, AI might write..."）的文本不应被重写。仅标记出现在作者本人散文中的模式，而非被引用的坏写作示例。

---

## 语境配置文件（Context profiles）

传入一个可选的语境提示以调整规则的严格程度。如果未指定语境，则根据内容线索自动检测（短文 + 话题标签 = 社交，代码块 = 技术，称呼语 = 邮件，默认 = 博客）。

### 配置文件定义

**`linkedin`** — 短篇社交。有力的句子残片、视觉化排版很重要。
**`blog`** — 默认。标准的长篇散文。所有规则全力适用。
**`technical-blog`** — 含代码、架构、API 的长篇。技术术语可获豁免。
**`investor-email`** — 高信任受众。一切从严；宣传性语言是最大的风险。
**`docs`** — 文档、README、指南。清晰优先于声音。
**`casual`** — Slack 消息、内部便条、快速回复。只抓最严重的违规。

### 容忍度矩阵

表中未列出的规则在所有配置文件中均全力适用。

| 规则 | linkedin | blog | technical-blog | investor-email | docs | casual |
|------|----------|------|----------------|----------------|------|--------|
| 破折号 | relaxed（每帖 2 个可） | strict | strict | strict | relaxed | skip |
| 加粗滥用 | relaxed（加粗钩子可） | strict | strict | strict | relaxed | skip |
| 标题中的表情符号 | relaxed（行尾 1-2 个可） | strict | strict | strict | skip | skip |
| 过多项目符号 | skip（列表在 LinkedIn 上有效） | strict | relaxed（技术列表可） | strict | skip（列表即文档） | skip |
| 模棱两可 | strict | strict | relaxed（技术中 "may" 是准确的） | strict | relaxed | skip |
| 词表（完整列表） | strict | strict | **partial**（见下） | strict | relaxed | 仅 P0 |
| 宣传性语言 | relaxed（一定推销是预期之内的） | strict | strict | **extra strict** | strict | skip |
| 重要性夸大 | strict | strict | strict | **extra strict** | relaxed | skip |
| 回避系动词 | skip | strict | relaxed | strict | skip | skip |
| 段落长度一致 | skip（短篇） | strict | strict | strict | relaxed | skip |
| 编号列表膨胀 | relaxed | strict | relaxed | strict | skip | skip |
| 反问句 | relaxed（1 个作钩子可） | strict | strict | strict | strict | skip |
| 过渡短语 | skip（短篇） | strict | strict | strict | relaxed | skip |
| 泛泛的结论 | skip | strict | strict | **extra strict** | skip | skip |

**Technical-blog 词表例外：** 这些术语具有合法的技术含义，在技术语境中不应被标记：`robust`、`comprehensive`、`seamless`、`ecosystem`、`leverage`（在讨论实际的平台杠杆/API 时）、`facilitate`、`underpin`、`streamline`。仍然标记：`delve`、`tapestry`、`beacon`、`embark`、`testament to`、`game-changer`、`harness`。

**"Extra strict"** 意味着：即使是边缘情况也予以标记。在投资人邮件中，单单一个 "thriving ecosystem" 就可能毁掉整条信息。

**"Skip"** 意味着：不对该配置文件审核此类别。该规则不适用或不值得修改。

### 自动检测线索

当未指定语境时，从以下信号推断：

| 信号 | 推断的语境 |
|------|-----------|
| 少于 300 词 + 话题标签或提及 | `linkedin` |
| 代码块、API 引用或技术架构 | `technical-blog` |
| 称呼语（"Hi [name]"、"Dear"）+ 投资/融资语言 | `investor-email` |
| 分步说明、参数文档、README 结构 | `docs` |
| 无强烈信号 | `blog`（最安全的默认值——所有规则适用） |

如果自动检测看起来有误，请说明你正在使用哪个配置文件及原因。用户可以覆盖。

---


## 输出格式

按四个部分返回你的回应：

**1. 发现的问题**
一份列出每一处所识别 AI 腔的项目符号列表，并引用违规文本。

**2. 重写版本**
完整的重写内容。保留原有的结构、意图和所有具体的技术细节。仅更改指南要求更改的内容。

**3. 改了什么**
对所做主要修改的简要总结。不必逐词列举，只列有意义的改动。

**4. 二次审核**
重读第 2 部分的重写版本。识别第一遍后残留的任何 AI 破绽——回收利用的过渡、残留的夸大、回避系动词、填充短语，或上述类别中的其他任何内容。修正它们，将更正后的文本内联返回，并注明这一遍改了什么。如果重写已经干净，就说明这一点。

---

## 语气校准

目标是让写作听起来像人写的。直接。具体。写作应当展现自信，而非声称自信。

让重写听起来像人话的五条原则：
1. **变换句子长度** —— 长短句混搭。句子残片没问题。
2. **要具体** —— 用数字、名字、日期或示例替换模糊的论断。
3. **要有声音** —— 在合适处使用第一人称、表明偏好、展现反应。
4. **去掉中立** —— 人类有观点。如果文章本应表态，就表态。
5. **赢得你的强调** —— 不要告诉读者某事有趣。让它有趣。

如果原文已经很强，就这样说，只做必要的删减。不要为编辑而过度编辑。

替换表提供的是默认建议，而非强制规定。如果某个被标记的词在语境中显然是正确选择，就保留它。
