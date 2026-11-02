# avoid-ai-writing

[![GitHub stars](https://img.shields.io/github/stars/conorbronsdon/avoid-ai-writing?style=social)](https://github.com/conorbronsdon/avoid-ai-writing/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A portable writing skill for [Claude Code](https://docs.anthropic.com/en/docs/claude-code), [OpenClaw](https://github.com/openclaw/openclaw), and any [agentskills.io](https://agentskills.io)-compatible agent. Audits and rewrites content to remove AI writing patterns ("AI-isms").

Paste any text or run against a file, get back a clean version with every AI tell identified, fixed, and explained. A built-in second pass re-reads the rewrite to catch patterns that survived the first edit.

## Quick demo

**Input:**
> Certainly! Acme Analytics, a vibrant startup nestled in the heart of Boulder's thriving tech ecosystem, has secured $40M in Series B funding — marking a watershed moment for the observability landscape. The platform serves as a unified hub, featuring real-time dashboards, boasting sub-second queries, and presenting a seamless integration layer. Moreover, experts believe Acme is poised to disrupt the market. In conclusion, the future looks bright!

**Output:**
> Acme Analytics raised a $40M Series B led by Sequoia. The Boulder-based startup makes an observability platform that runs queries in under a second and plugs into existing monitoring stacks without custom integration work.

**What it caught:** chatbot opener ("Certainly!"), promotional language ("vibrant," "nestled," "thriving"), significance inflation ("watershed moment"), copula avoidance ("serves as," "featuring," "boasting"), 4 word replacements, vague attribution ("experts believe"), filler ("Moreover"), generic conclusion ("the future looks bright"). 15+ AI tells in one paragraph.

## Why a skill, not just a prompt

A one-shot "make this sound human" prompt catches the obvious stuff. This skill is different:

- **Structured audit** — returns identified issues with quoted text, the rewrite, a change summary, and a second-pass audit in four discrete sections. You see exactly what changed and why.
- **Two-pass detection** — the second pass re-reads the rewrite and catches patterns that survive the first edit: recycled transitions, lingering inflation, copula swaps that snuck through.
- **103-entry word replacement table across 3 tiers** — not vibes-based. Every flagged word has a specific, plainer alternative. "Leverage" → "use." "Commence" → "start." Tier 1 words are always flagged, Tier 2 words flag when they cluster, Tier 3 words flag only at high density. This reduces false positives while catching real AI tells.
- **30 pattern categories** — see the full list below, each with before/after examples. Includes rhythm/uniformity checks and a rewrite-vs-patch threshold.
- **Works with Claude Code and OpenClaw** — single `SKILL.md` with compatible frontmatter for both platforms.

## Installation & Usage

### Claude Code

**Option 1: Clone into skills directory**

```bash
git clone https://github.com/conorbronsdon/avoid-ai-writing ~/.claude/skills/avoid-ai-writing
```

**Option 2: Copy the file directly**

Download `SKILL.md` and place it in any directory that Claude Code can read. Reference it in your `CLAUDE.md`:

```markdown
- Editing for AI patterns → read `path/to/avoid-ai-writing/SKILL.md`
```

**Option 3: Use as a slash command**

Create a command file (e.g., `~/.claude/commands/clean-ai-writing.md`):

```markdown
---
description: Audit and rewrite content to remove AI writing patterns
---

$ARGUMENTS

Read and follow the instructions in ~/.claude/skills/avoid-ai-writing/SKILL.md
```

Then use `/clean-ai-writing <your text>` in Claude Code.

### OpenClaw

**Option 1: Install from ClawHub**

```bash
clawhub install avoid-ai-writing
```

**Option 2: Clone into skills directory**

```bash
git clone https://github.com/conorbronsdon/avoid-ai-writing ~/.openclaw/skills/avoid-ai-writing
```

### Triggering the skill

Once installed, ask your assistant to clean up AI writing:

- "Remove AI-isms from this post"
- "Audit this draft for AI tells"
- "Make this sound less like AI"
- "Clean up AI writing in this paragraph"

The skill returns four sections:

1. **Issues found** — every AI-ism identified, with the text quoted
2. **Rewritten version** — clean version with all AI-isms removed
3. **What changed** — summary of the major edits
4. **Second-pass audit** — re-reads the rewrite and catches any surviving tells

## 30 Patterns Detected

### Content Patterns

| # | Pattern | Before | After |
|---|---------|--------|-------|
| 1 | **Significance inflation** | "marking a pivotal moment in the evolution of..." | "was founded in 2019 to solve X" |
| 2 | **Notability name-dropping** | "cited in NYT, BBC, and Wired" | "In a 2024 NYT interview, she argued..." |
| 3 | **Superficial -ing analyses** | "symbolizing... reflecting... showcasing..." | Replace with specific facts or cut |
| 4 | **Promotional language** | "nestled within the breathtaking region" | "is a town in the Gonder region" |
| 5 | **Vague attributions** | "Experts believe it plays a crucial role" | "according to a 2019 survey by Gartner" |
| 6 | **Formulaic challenges** | "Despite challenges... continues to thrive" | Name the challenge and the response |

### Language Patterns

| # | Pattern | Before | After |
|---|---------|--------|-------|
| 7 | **Word/phrase replacements (3 tiers)** | "leverage... robust... seamless... utilize" | "use... reliable... smooth... use" |
| 8 | **Copula avoidance** | "serves as... features... boasts" | "is... has" |
| 9 | **Synonym cycling** | "developers... engineers... practitioners... builders" | "developers" (repeat the clear word) |
| 10 | **Template phrases** | "a [adj] step towards [adj] infrastructure" | Describe the specific outcome |
| 11 | **Filler phrases** | "In order to," "Due to the fact that" | "To," "Because" |
| 12 | **False ranges** | "from the Big Bang to dark matter" | List the actual topics |

### Structure Patterns

| # | Pattern | Before | After |
|---|---------|--------|-------|
| 13 | **Formatting** | Em dashes (— and --), bold overuse, emoji headers, bullet-heavy | Commas/periods, prose paragraphs |
| 14 | **Sentence structure** | "It's not X, it's Y" + hollow intensifiers + hedging | Direct positive statements |
| 15 | **Structural issues** | Uniform paragraphs, formulaic openings, too-clean grammar | Varied length, lead with the point |
| 16 | **Transition phrases** | "Moreover," "Furthermore," "In today's [X]" | "and," "also," or restructure |
| 17 | **Inline-header lists** | "**Speed:** Speed improved by..." | Write the point directly |
| 18 | **Title case headings** | "Strategic Negotiations And Partnerships" | "Strategic negotiations and partnerships" |

### Communication Patterns

| # | Pattern | Before | After |
|---|---------|--------|-------|
| 19 | **Chatbot artifacts** | "I hope this helps! Let me know if..." | Remove entirely |
| 20 | **"Let's" constructions** | "Let's explore," "Let's break this down" | Just start with the point |
| 21 | **Cutoff disclaimers** | "While details are limited in available sources..." | Find sources or remove |
| 22 | **Generic conclusions** | "The future looks bright," "Only time will tell" | Specific closing thought or cut |
| 23 | **Emotional flatline** | "What surprised me most," "I was fascinated to discover" | Earn the emotion or cut the claim |
| 24 | **Reasoning chain artifacts** | "Let me think step by step," "Breaking this down" | State conclusion, then evidence |
| 25 | **Sycophantic tone** | "Great question!", "You're absolutely right!" | Remove entirely |
| 26 | **Acknowledgment loops** | "You're asking about," "To answer your question" | Just answer directly |
| 27 | **Confidence calibration** | "It's worth noting," "Interestingly," "Surprisingly" | Let the fact speak for itself |

### Meta Patterns

| # | Pattern | Before | After |
|---|---------|--------|-------|
| 28 | **Excessive structure** | 5 headers in 200 words, "Overview:", "Key Points:" | Merge sections, use specific headers |
| 29 | **Rhythm and uniformity** | All sentences 15–25 words, all paragraphs same length | Mix short/long, fragments, questions |
| 30 | **Rewrite-vs-patch threshold** | 5+ vocabulary flags + 3+ pattern categories + uniform rhythm | Advise full rewrite, not patching |

## Full Example

**Before (AI-generated):**

> Certainly! Here's a comprehensive overview of Acme's Series B.
>
> Acme Analytics, a vibrant startup nestled in the heart of Boulder's thriving tech ecosystem, has secured $40M in Series B funding — marking a watershed moment for the company and the observability landscape at large. The round was led by Sequoia, with participation from Andreessen Horowitz, Y Combinator, and Index Ventures, underscoring the robust investor confidence in Acme's vision.
>
> The platform serves as a unified hub for engineering teams, featuring real-time dashboards, boasting sub-second query performance, and presenting a seamless integration layer. It's not just another monitoring tool — it's a paradigm shift in how organizations navigate complex distributed systems. Experts believe Acme is poised to disrupt the $15B observability market. Studies show that companies utilizing comprehensive monitoring solutions can ascertain issues 40% faster.
>
> - 🚀 **Performance:** The platform streamlines incident response, empowering engineers to resolve issues faster.
> - 💡 **Scale:** Acme fosters collaboration across teams, from frontend developers to SRE practitioners to platform builders to infrastructure engineers.
> - ✅ **Adoption:** Customer adoption continues to accelerate, reflecting broader industry trends.
>
> Moreover, Acme's approach showcases the potential of modern observability — symbolizing a shift toward proactive monitoring, reflecting years of R&D investment, and highlighting the intricate interplay between data collection and actionable intelligence. Despite challenges common in the crowded monitoring space, Acme continues to thrive. In order to fully capitalize on this momentum, the company plans to expand its go-to-market endeavors.
>
> In conclusion, the future looks bright for Acme Analytics. Only time will tell how this game-changer will reshape the observability paradigm. Feel free to reach out if you'd like more details!

**After (cleaned up):**

> Acme Analytics raised a $40M Series B led by Sequoia. The Boulder-based startup makes an observability platform that runs queries in under a second and plugs into existing monitoring stacks without custom integration work.
>
> The pitch is speed. Their median time-to-resolution is 12 minutes, compared to the 45-minute industry average that Datadog reported in 2024. That gap is why 380 companies are paying for it.
>
> They'll use the money to hire sales reps in EMEA and add log management. The monitoring market is crowded, but Acme's bet is that most teams still stitch together three or four tools and lose time switching between them.

**What the skill caught:** chatbot artifacts (Certainly!, Feel free to reach out), 3 em dashes, promotional language (vibrant, nestled, thriving), significance inflation (watershed moment), copula avoidance (serves as, featuring, boasting, presenting), 10 word replacements (landscape, robust, seamless, paradigm, streamline, empower, foster, utilize, ascertain, endeavor), synonym cycling (developers/practitioners/builders/engineers), negative parallelism (It's not just X, it's Y), notability name-dropping (Sequoia, a16z, YC, Index stacked for credibility), vague attributions (Experts believe, Studies show), filler phrases (In order to, Moreover), inline-header list with emoji, superficial -ing analysis (symbolizing... reflecting... highlighting...), formulaic challenges (Despite challenges... continues to thrive), generic conclusion (the future looks bright, only time will tell), false range implied in the adoption bullet.

That's 35+ AI tells.

## Credits

Pattern research informed by:
- Wikipedia's [Signs of AI-generated text](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) documentation — the canonical reference for AI writing tells, maintained by Wikipedia editors
- [blader/humanizer](https://github.com/blader/humanizer) Claude Code skill
- [brandonwise/humanizer](https://github.com/brandonwise/humanizer) — tiered vocabulary system, statistical analysis research (burstiness, sentence length variation, trigram repetition), and rewrite philosophy
- [OpenClaw](https://github.com/openclaw/openclaw) humanizer skill ecosystem — community patterns and vocabulary research

## License

MIT

---

## 中文说明

# avoid-ai-writing

[![GitHub stars](https://img.shields.io/github/stars/conorbronsdon/avoid-ai-writing?style=social)](https://github.com/conorbronsdon/avoid-ai-writing/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

一个可移植的写作技能，适用于 [Claude Code](https://docs.anthropic.com/en/docs/claude-code)、[OpenClaw](https://github.com/openclaw/openclaw) 以及任何兼容 [agentskills.io](https://agentskills.io) 的代理。它会审查并改写内容，去除 AI 写作套路（即"AI 腔"）。

粘贴任意文本或对某个文件运行，即可得到一份干净的版本，每一处 AI 痕迹都会被识别、修复并加以说明。内置的第二轮检查会重新阅读改写后的文本，捕捉第一轮编辑后残留的套路。

## 快速演示

**输入：**
> Certainly! Acme Analytics, a vibrant startup nestled in the heart of Boulder's thriving tech ecosystem, has secured $40M in Series B funding — marking a watershed moment for the observability landscape. The platform serves as a unified hub, featuring real-time dashboards, boasting sub-second queries, and presenting a seamless integration layer. Moreover, experts believe Acme is poised to disrupt the market. In conclusion, the future looks bright!

**输出：**
> Acme Analytics raised a $40M Series B led by Sequoia. The Boulder-based startup makes an observability platform that runs queries in under a second and plugs into existing monitoring stacks without custom integration work.

**它捕捉到的问题：** 聊天机器人式开场（"Certainly!"）、宣传性措辞（"vibrant"、"nestled"、"thriving"）、意义夸大（"watershed moment"）、回避系动词（"serves as"、"featuring"、"boasting"）、4 处词语替换、含糊的来源归属（"experts believe"）、填充词（"Moreover"）、套话式结尾（"the future looks bright"）。一段话里就有 15 处以上的 AI 痕迹。

## 为什么用技能，而不只是一条提示词

一条"让这段话听起来像人写的"一次性提示词只能抓住明显的问题。这个技能不同：

- **结构化审查** —— 返回带引用原文的已识别问题、改写后的版本、改动摘要，以及第二轮审查，分为四个独立部分。你能清楚看到改了什么、为什么改。
- **两轮检测** —— 第二轮会重新阅读改写后的文本，捕捉第一轮编辑后残留的套路：重复使用的过渡词、残余的夸大表述、漏网的系动词替换。
- **跨 3 个层级的 103 条词语替换表** —— 不是凭感觉。每个被标记的词都有具体、更朴素的替代项。"Leverage" → "use"，"Commence" → "start"。第 1 层的词总是被标记，第 2 层的词在聚集出现时被标记，第 3 层的词只有在高密度时才被标记。这样既减少误报，又能抓住真正的 AI 痕迹。
- **30 个套路类别** —— 完整列表见下方，每一项都附有改写前后示例。包括节奏／均一性检查，以及"整段重写还是局部修补"的阈值判断。
- **同时适配 Claude Code 和 OpenClaw** —— 单个 `SKILL.md`，附带可兼容两个平台的 frontmatter。

## 安装与使用

### Claude Code

**方式一：克隆到 skills 目录**

```bash
git clone https://github.com/conorbronsdon/avoid-ai-writing ~/.claude/skills/avoid-ai-writing
```

**方式二：直接复制文件**

下载 `SKILL.md`，放到任意 Claude Code 可读取的目录。然后在你的 `CLAUDE.md` 中引用它：

```markdown
- Editing for AI patterns → read `path/to/avoid-ai-writing/SKILL.md`
```

**方式三：作为斜杠命令使用**

创建一个命令文件（例如 `~/.claude/commands/clean-ai-writing.md`）：

```markdown
---
description: Audit and rewrite content to remove AI writing patterns
---

$ARGUMENTS

Read and follow the instructions in ~/.claude/skills/avoid-ai-writing/SKILL.md
```

然后在 Claude Code 中使用 `/clean-ai-writing <your text>`。

### OpenClaw

**方式一：从 ClawHub 安装**

```bash
clawhub install avoid-ai-writing
```

**方式二：克隆到 skills 目录**

```bash
git clone https://github.com/conorbronsdon/avoid-ai-writing ~/.openclaw/skills/avoid-ai-writing
```

### 触发该技能

安装完成后，让你的助手清理 AI 写作痕迹：

- "Remove AI-isms from this post"
- "Audit this draft for AI tells"
- "Make this sound less like AI"
- "Clean up AI writing in this paragraph"

该技能返回四个部分：

1. **发现的问题** —— 每一处被识别出的 AI 腔，并引用原文
2. **改写后的版本** —— 去除所有 AI 腔的干净版本
3. **改动内容** —— 主要编辑的摘要
4. **第二轮审查** —— 重新阅读改写文本，捕捉任何残留的痕迹

## 可检测的 30 种套路

### 内容类套路

| # | 套路 | 改写前 | 改写后 |
|---|---------|--------|-------|
| 1 | **意义夸大** | "marking a pivotal moment in the evolution of..." | "was founded in 2019 to solve X" |
| 2 | **罗列知名度** | "cited in NYT, BBC, and Wired" | "In a 2024 NYT interview, she argued..." |
| 3 | **浮于表面的 -ing 分析** | "symbolizing... reflecting... showcasing..." | 替换为具体事实，或直接删除 |
| 4 | **宣传性措辞** | "nestled within the breathtaking region" | "is a town in the Gonder region" |
| 5 | **含糊的来源归属** | "Experts believe it plays a crucial role" | "according to a 2019 survey by Gartner" |
| 6 | **套路化的"挑战"** | "Despite challenges... continues to thrive" | 点明具体的挑战及其应对 |

### 语言类套路

| # | 套路 | 改写前 | 改写后 |
|---|---------|--------|-------|
| 7 | **词语／短语替换（3 个层级）** | "leverage... robust... seamless... utilize" | "use... reliable... smooth... use" |
| 8 | **回避系动词** | "serves as... features... boasts" | "is... has" |
| 9 | **同义词轮换** | "developers... engineers... practitioners... builders" | "developers"（重复使用清晰的那个词） |
| 10 | **模板化短语** | "a [adj] step towards [adj] infrastructure" | 描述具体的结果 |
| 11 | **填充短语** | "In order to," "Due to the fact that" | "To," "Because" |
| 12 | **虚假的范围列举** | "from the Big Bang to dark matter" | 列出真正的主题 |

### 结构类套路

| # | 套路 | 改写前 | 改写后 |
|---|---------|--------|-------|
| 13 | **格式** | 破折号（— 和 --）、加粗滥用、emoji 标题、过多项目符号 | 逗号／句号、散文式段落 |
| 14 | **句式结构** | "It's not X, it's Y" + 空洞的强调词 + 模棱两可 | 直接的肯定陈述 |
| 15 | **结构问题** | 段落整齐划一、套路化开头、过于工整的语法 | 长短交替，先抛出要点 |
| 16 | **过渡短语** | "Moreover," "Furthermore," "In today's [X]" | "and," "also," 或重新组织 |
| 17 | **行内标题式列表** | "**Speed:** Speed improved by..." | 直接写出要点 |
| 18 | **标题首字母大写** | "Strategic Negotiations And Partnerships" | "Strategic negotiations and partnerships" |

### 沟通类套路

| # | 套路 | 改写前 | 改写后 |
|---|---------|--------|-------|
| 19 | **聊天机器人式痕迹** | "I hope this helps! Let me know if..." | 完全删除 |
| 20 | **"Let's" 句式** | "Let's explore," "Let's break this down" | 直接从要点开始 |
| 21 | **知识截止声明** | "While details are limited in available sources..." | 找到来源，或删除 |
| 22 | **套话式结尾** | "The future looks bright," "Only time will tell" | 具体的收尾观点，或删除 |
| 23 | **情感空洞** | "What surprised me most," "I was fascinated to discover" | 让情感站得住脚，否则删除该说法 |
| 24 | **推理链痕迹** | "Let me think step by step," "Breaking this down" | 先给结论，再给证据 |
| 25 | **谄媚语气** | "Great question!", "You're absolutely right!" | 完全删除 |
| 26 | **复述确认循环** | "You're asking about," "To answer your question" | 直接回答 |
| 27 | **置信度修饰** | "It's worth noting," "Interestingly," "Surprisingly" | 让事实自己说话 |

### 元层面套路

| # | 套路 | 改写前 | 改写后 |
|---|---------|--------|-------|
| 28 | **结构过度** | 200 词里 5 个标题，"Overview:"，"Key Points:" | 合并小节，使用具体的标题 |
| 29 | **节奏与均一性** | 所有句子 15–25 词，所有段落一样长 | 长短句混用、句子片段、疑问句 |
| 30 | **"整段重写还是局部修补"阈值** | 5 个以上词汇标记 + 3 个以上套路类别 + 均一节奏 | 建议整段重写，而非局部修补 |

## 完整示例

**改写前（AI 生成）：**

> Certainly! Here's a comprehensive overview of Acme's Series B.
>
> Acme Analytics, a vibrant startup nestled in the heart of Boulder's thriving tech ecosystem, has secured $40M in Series B funding — marking a watershed moment for the company and the observability landscape at large. The round was led by Sequoia, with participation from Andreessen Horowitz, Y Combinator, and Index Ventures, underscoring the robust investor confidence in Acme's vision.
>
> The platform serves as a unified hub for engineering teams, featuring real-time dashboards, boasting sub-second query performance, and presenting a seamless integration layer. It's not just another monitoring tool — it's a paradigm shift in how organizations navigate complex distributed systems. Experts believe Acme is poised to disrupt the $15B observability market. Studies show that companies utilizing comprehensive monitoring solutions can ascertain issues 40% faster.
>
> - 🚀 **Performance:** The platform streamlines incident response, empowering engineers to resolve issues faster.
> - 💡 **Scale:** Acme fosters collaboration across teams, from frontend developers to SRE practitioners to platform builders to infrastructure engineers.
> - ✅ **Adoption:** Customer adoption continues to accelerate, reflecting broader industry trends.
>
> Moreover, Acme's approach showcases the potential of modern observability — symbolizing a shift toward proactive monitoring, reflecting years of R&D investment, and highlighting the intricate interplay between data collection and actionable intelligence. Despite challenges common in the crowded monitoring space, Acme continues to thrive. In order to fully capitalize on this momentum, the company plans to expand its go-to-market endeavors.
>
> In conclusion, the future looks bright for Acme Analytics. Only time will tell how this game-changer will reshape the observability paradigm. Feel free to reach out if you'd like more details!

**改写后（已清理）：**

> Acme Analytics raised a $40M Series B led by Sequoia. The Boulder-based startup makes an observability platform that runs queries in under a second and plugs into existing monitoring stacks without custom integration work.
>
> The pitch is speed. Their median time-to-resolution is 12 minutes, compared to the 45-minute industry average that Datadog reported in 2024. That gap is why 380 companies are paying for it.
>
> They'll use the money to hire sales reps in EMEA and add log management. The monitoring market is crowded, but Acme's bet is that most teams still stitch together three or four tools and lose time switching between them.

**技能捕捉到的问题：** 聊天机器人式痕迹（Certainly!、Feel free to reach out）、3 个破折号、宣传性措辞（vibrant、nestled、thriving）、意义夸大（watershed moment）、回避系动词（serves as、featuring、boasting、presenting）、10 处词语替换（landscape、robust、seamless、paradigm、streamline、empower、foster、utilize、ascertain、endeavor）、同义词轮换（developers/practitioners/builders/engineers）、否定对仗（It's not just X, it's Y）、罗列知名度（堆砌 Sequoia、a16z、YC、Index 来增加可信度）、含糊的来源归属（Experts believe、Studies show）、填充短语（In order to、Moreover）、带 emoji 的行内标题式列表、浮于表面的 -ing 分析（symbolizing... reflecting... highlighting...）、套路化的"挑战"（Despite challenges... continues to thrive）、套话式结尾（the future looks bright、only time will tell），以及采用率项目符号中暗含的虚假范围列举。

总共有 35 处以上的 AI 痕迹。

## 致谢

套路研究参考了：
- 维基百科的 [Signs of AI-generated text](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) 文档 —— AI 写作痕迹的权威参考，由维基百科编辑维护
- [blader/humanizer](https://github.com/blader/humanizer) Claude Code 技能
- [brandonwise/humanizer](https://github.com/brandonwise/humanizer) —— 分层词汇系统、统计分析研究（突发性、句长变化、三元组重复）以及改写理念
- [OpenClaw](https://github.com/openclaw/openclaw) humanizer 技能生态 —— 社区套路与词汇研究

## 许可证

MIT
