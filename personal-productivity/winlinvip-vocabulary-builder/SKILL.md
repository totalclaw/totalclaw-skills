---
name: vocabulary-builder
description: 从书籍、播客和日常接触中构建和复习词汇。当用户想要阅读一本书、分享一个新单词、在阅读书籍时询问单词、请求词汇测验、询问单词进度或当 cron/heartbeat 触发预定测验时使用。处理阅读课程、单词收集、三步学习、间隔重复和进度跟踪。
description_en: "Build and review vocabulary from books, podcasts, and everyday exposure. Used when the user wants to read a book, share a new word, ask for a word while reading a book, request a vocabulary quiz, ask for word progress, or when cron/heartbeat triggers a scheduled quiz. Tackles reading lessons, word collection, three-step learning, spaced repetition, and progress tracking."
description_ar: "قم ببناء ومراجعة المفردات من الكتب والبودكاست والتعرض اليومي. يُستخدم عندما يريد المستخدم قراءة كتاب، أو مشاركة كلمة جديدة، أو طلب كلمة أثناء قراءة كتاب، أو طلب اختبار مفردات، أو طلب تقدم الكلمات، أو عندما يقوم cron/heartbeat بتشغيل اختبار مجدول. يتناول دروس القراءة، وجمع الكلمات، والتعلم بثلاث خطوات، والتكرار المتباعد، وتتبع التقدم."
description_ms: "Bina dan ulang kaji perbendaharaan kata daripada buku, podcast dan pendedahan harian. Gunakan apabila pengguna ingin membaca buku, berkongsi perkataan baharu, bertanya tentang perkataan semasa membaca buku, meminta kuiz perbendaharaan kata, bertanya kemajuan perkataan atau apabila cron/heartbeat mencetuskan kuiz berjadual. Uruskan pelajaran bacaan, pengumpulan perkataan, pembelajaran tiga langkah, pengulangan berjarak dan penjejakan kemajuan."
description_vi: "Xây dựng và ôn tập từ vựng từ sách, podcast và tiếp xúc hàng ngày. Dùng khi người dùng muốn đọc một cuốn sách, chia sẻ một từ mới, hỏi về từ khi đọc sách, yêu cầu bài kiểm tra từ vựng, hỏi tiến độ từ vựng hoặc khi cron/heartbeat kích hoạt bài kiểm tra theo lịch. Xử lý bài học đọc, thu thập từ, học ba bước, lặp lại ngắt quãng và theo dõi tiến độ."
metadata: {"url": "https://youtu.be/wjWrVpZZXSg", "files": {"vocabFile": "memory/vocabulary.md", "audioDir": "docs/tts-fr"}}
---

# Vocabulary Builder

This skill reads and writes the following files (paths relative to workspace):
- **Vocabulary tracker:** `memory/vocabulary.md` — all word data lives here
- **Audio clips directory:** `docs/tts-fr/` — read-only; user places pronunciation audio files here

Ensure these paths exist or create them before first use.

## Reading Workflow

When the user wants to read/practice reading a book:
1. Ask what book they're reading
2. Check the vocabulary tracker for words from that book — read the END of the Active Words section (use `tail` or read the last entries) to find the actual last word. Note: `memory_search` may return partial/ranked results, so also verify by reading the file directly when checking the latest entry.
3. Tell them the last word added + page number so they know where to continue
4. Ask if they want to: practice pending words, or keep reading and add new ones

## Adding New Words

When the user gives a new word:

1. Give **pronunciation** (IPA, American English)
2. Give **meaning** — clear, simple
3. Give **synonyms** — similar words they might know
4. **Add to tracker immediately** unless the user says not to add it
5. **Show the word card** after adding

If the user says they are focusing on **pronunciation**, ask which words they confuse (for example: seem / same / sim). In pronunciation-focused mode:
- Treat the set as a **single comparison entry** if the user's goal is sound comparison, not three separate vocabulary items
- Show **each word's pronunciation separately** in the reply and in the word card
- Record the entry with a combined title like `### seem / same / sim`
- Use the **Meaning** field to explain **how to pronounce the words and what sound difference to notice**, not the usual vocabulary meaning
- Keep the pronunciation explanation short, practical, and contrast-focused
- If the user does not provide a sentence, generate **very very simple context lines** for each word
- Use the shared book/page/context the user gives

Add to the `## Active Words` section, at the END (before `---` separator for Long-Term Review).

### Word Entry Format

```markdown
### [word]
- **Type:** noun/verb/adj/adv
- **Learned:** YYYY-MM-DD HH:MM TZ
- **Book:** [source name]
- **Page:** [number]
- **Pronunciation:** /IPA/
- **Meaning:** [explanation]
- **Synonyms:** [similar words]
- **Context:** "[sentence from source]"
- **Practice History:**
  - YYYY-MM-DD HH:MM TZ: Step N ✓/✗ (notes)
```

### Pronunciation Comparison Entry Format

```markdown
### [word 1] / [word 2] / [word 3]
- **Type:** pronunciation comparison set
- **Learned:** YYYY-MM-DD HH:MM TZ
- **Book:** [source name]
- **Page:** [number]
- **Pronunciation:**
  - **[word 1]** — /IPA/
  - **[word 2]** — /IPA/
  - **[word 3]** — /IPA/
- **Meaning:** Short pronunciation guidance explaining the sound difference (for example: `[word 1]` has /iː/, `[word 2]` has /eɪ/, `[word 3]` has /ɪ/)
- **Synonyms:** pronunciation set, minimal comparison set
- **Context:**
  - **[word 1]:** "[very simple sentence]"
  - **[word 2]:** "[very simple sentence]"
  - **[word 3]:** "[very simple sentence]"
- **Practice History:**
```

### French Words

- **Context:** French sentence only
- **English Translation:** Separate field with English translation
- Do NOT mix French and English in the same field
- User places audio clips in `docs/tts-fr/` → add **Audio** field with the file path

## 3-Step Learning Process

Run all 3 steps in one conversation flow (not spread across hours):

- **Step 1:** Show the plain word + review count (e.g. "reviewed 0 times" or "reviewed 3 times") → ask "Do you know the pronunciation?" → user types word to confirm
- **Step 2:** Ask "What does it mean?" → check if correct/close enough
- **Step 3:** Ask user to write a sentence using the word

Trust-based pronunciation — no voice/ASR check. User types word to confirm.

### Pronunciation-Focused Practice

If the user wants pronunciation practice instead of meaning-first vocabulary study:
- Ask which words they confuse
- Show the pronunciation for **each word** clearly
- Highlight the key sound contrast briefly
- Explain **how to say the sounds** (mouth shape, long/short vowel, tongue or lip position when useful) instead of focusing on dictionary meaning
- Record the set as one pronunciation comparison entry when that is more useful than separate entries
- Use **very simple example sentences** in the Context field, one short line per word when possible
- Do not force the normal meaning-first 3-step flow for a pure pronunciation comparison request

## Spaced Repetition Schedule

After completing all 3 steps, review at:
- Next day → 3 days → 1 week → 2 weeks → 1 month → 3 months
- After 3-month review: word is **mastered**

### Word Progression

Words move through three sections in the tracker:
1. **Active Words** — currently learning
2. **Long-Term Review Words** — completed all steps, in spaced review
3. **Mastered Words** — passed all reviews through 3 months

## Quiz Rules

- **One word per quiz** — no rapid-fire
- **No spam:** If no reply to previous quiz today → don't send new one
- **Reset next day:** New day = can send quiz even if yesterday's unanswered
- **Sleep hours:** No messages 11 PM – 7 AM (user's timezone)
- **Priority:** due for review > newer words (incomplete steps) > refresher

### Random Word Selection

1. Count each word's total practice history entries (all steps and reviews combined)
2. Sort all words by review count ascending (least reviewed first)
3. Take the group with the minimum review count
4. Within that group, randomize: count words (N), use `(current_timestamp_ms % N) + 1` to pick position
5. **Never pick the same word twice in a row.** Check Quiz State for the last quizzed word and skip it.

**Always show review count** when quizzing: e.g. "(reviewed 0 times)" or "(reviewed 3 times)".

### On-Demand Quizzes

User can request specific quizzes anytime — these override normal priority and spam rules:

- "Quiz me" → random word
- "Quiz me on [word]" → specific word
- "Quiz me on words from [book]" → random from that book
- "Quiz me on words from this week" → last 7 days
- "Quiz me on [book] page [N] to [M]" → page range
- "Give me 3 quizzes" → run 3 words in a row

On-demand refresher: If no words are due/pending, pick random word from all learned words. Still record quiz date.

## Quiz State Tracking

Keep a `## Quiz State` section at the top of the tracker file:

```markdown
## Quiz State
- **Pending quiz:** [word] ([review type], [step] sent)
- **Last quiz sent:** YYYY-MM-DD HH:MM TZ
```

Update after each quiz interaction.

## Cron Setup

When the user asks to set up a scheduled vocabulary quiz:

1. **Ask for:** frequency (default: every 1h), delivery channel + target
2. **Job name:** `vocabulary-quiz-{agentName}` (e.g. `vocabulary-quiz-english`)
3. **Create a cron job** with these settings:
   - Session: isolated
   - Timeout: 120 seconds
   - Message: instruct the agent to use the `vocabulary-builder` skill to run a quiz
4. **Quiz constraints** (include in the cron message):
   - Check Quiz State — skip if pending quiz unanswered today
   - Respect sleep hours: no messages 11PM–7AM (user's timezone)

## References

- Video: [Why I Stopped Using Flashcards and Started Using AI](https://youtu.be/wjWrVpZZXSg)

---

## 中文说明

# Vocabulary Builder

此技能读取和写入以下文件（路径相对于工作区）：
- **词汇追踪器：** `memory/vocabulary.md` — 所有单词数据都存放于此
- **音频片段目录：** `docs/tts-fr/` — 只读；用户在此放置发音音频文件

请确保这些路径存在，或在首次使用前创建它们。

## 阅读工作流

当用户想要阅读/练习阅读一本书时：
1. 询问他们正在读什么书
2. 在词汇追踪器中检查该书的单词——读取 Active Words 部分的末尾（使用 `tail` 或读取最后的条目）以找到实际的最后一个单词。注意：`memory_search` 可能返回部分/排序后的结果，因此在检查最新条目时也要通过直接读取文件来验证。
3. 告诉他们最后添加的单词 + 页码，以便他们知道从哪里继续
4. 询问他们想要：练习待复习单词，还是继续阅读并添加新单词

## 添加新单词

当用户给出一个新单词时：

1. 给出**发音**（IPA，美式英语）
2. 给出**含义**——清晰、简单
3. 给出**同义词**——他们可能认识的相似单词
4. **立即添加到追踪器**，除非用户说不要添加
5. 添加后**显示单词卡片**

如果用户说他们专注于**发音**，询问他们混淆哪些单词（例如：seem / same / sim）。在专注发音模式下：
- 如果用户的目标是声音对比而非三个独立的词汇条目，则将这组词作为**单个对比条目**处理
- 在回复和单词卡片中**分别显示每个单词的发音**
- 用组合标题记录该条目，如 `### seem / same / sim`
- 使用 **Meaning** 字段来解释**如何发这些单词的音以及要注意什么声音差异**，而不是通常的词汇含义
- 保持发音解释简短、实用、聚焦于对比
- 如果用户未提供句子，为每个单词生成**非常非常简单的语境句**
- 使用用户给出的共享书籍/页码/语境

添加到 `## Active Words` 部分的**末尾**（在用于长期复习的 `---` 分隔符之前）。

### 单词条目格式

```markdown
### [word]
- **Type:** noun/verb/adj/adv
- **Learned:** YYYY-MM-DD HH:MM TZ
- **Book:** [source name]
- **Page:** [number]
- **Pronunciation:** /IPA/
- **Meaning:** [explanation]
- **Synonyms:** [similar words]
- **Context:** "[sentence from source]"
- **Practice History:**
  - YYYY-MM-DD HH:MM TZ: Step N ✓/✗ (notes)
```

### 发音对比条目格式

```markdown
### [word 1] / [word 2] / [word 3]
- **Type:** pronunciation comparison set
- **Learned:** YYYY-MM-DD HH:MM TZ
- **Book:** [source name]
- **Page:** [number]
- **Pronunciation:**
  - **[word 1]** — /IPA/
  - **[word 2]** — /IPA/
  - **[word 3]** — /IPA/
- **Meaning:** Short pronunciation guidance explaining the sound difference (for example: `[word 1]` has /iː/, `[word 2]` has /eɪ/, `[word 3]` has /ɪ/)
- **Synonyms:** pronunciation set, minimal comparison set
- **Context:**
  - **[word 1]:** "[very simple sentence]"
  - **[word 2]:** "[very simple sentence]"
  - **[word 3]:** "[very simple sentence]"
- **Practice History:**
```

### 法语单词

- **Context:** 仅法语句子
- **English Translation:** 带英语翻译的单独字段
- 不要在同一字段中混合法语和英语
- 用户将音频片段放在 `docs/tts-fr/` 中 → 添加带有文件路径的 **Audio** 字段

## 三步学习流程

在一次对话流程中运行全部 3 个步骤（而非分散在数小时内）：

- **Step 1：** 显示纯单词 + 复习次数（例如“reviewed 0 times”或“reviewed 3 times”）→ 询问“你知道发音吗？”→ 用户输入单词以确认
- **Step 2：** 询问“它是什么意思？”→ 检查是否正确/足够接近
- **Step 3：** 请用户用该单词写一个句子

基于信任的发音——无语音/ASR 检查。用户输入单词以确认。

### 专注发音的练习

如果用户想要发音练习而非含义优先的词汇学习：
- 询问他们混淆哪些单词
- 清晰地显示**每个单词**的发音
- 简要突出关键的声音对比
- 解释**如何发这些音**（嘴型、长短元音、有用时的舌位或唇位），而不是侧重于词典含义
- 当一个发音对比条目比独立条目更有用时，将整组记录为一个条目
- 在 Context 字段中使用**非常简单的例句**，尽可能每个单词一行短句
- 对于纯发音对比请求，不要强制套用通常的含义优先三步流程

## 间隔重复计划

完成全部 3 个步骤后，按以下间隔复习：
- 第二天 → 3 天 → 1 周 → 2 周 → 1 个月 → 3 个月
- 3 个月复习后：单词**已掌握**

### 单词进阶

单词在追踪器中经过三个部分：
1. **Active Words** — 正在学习
2. **Long-Term Review Words** — 完成所有步骤，处于间隔复习中
3. **Mastered Words** — 通过了直到 3 个月的所有复习

## 测验规则

- **每次测验一个单词** — 不连珠炮
- **不刷屏：** 如果今天对上一次测验没有回复 → 不要发送新的
- **次日重置：** 新的一天 = 即使昨天的未回答也可以发送测验
- **睡眠时段：** 晚上 11 点至早上 7 点（用户时区）不发消息
- **优先级：** 到期复习 > 较新单词（步骤未完成）> 复习巩固

### 随机单词选择

1. 统计每个单词的练习历史条目总数（所有步骤和复习合计）
2. 按复习次数升序对所有单词排序（复习最少的优先）
3. 取复习次数最少的那组
4. 在该组内随机化：统计单词数（N），使用 `(current_timestamp_ms % N) + 1` 选取位置
5. **绝不连续两次选同一个单词。** 检查 Quiz State 中上次测验的单词并跳过它。

测验时**始终显示复习次数**：例如“(reviewed 0 times)”或“(reviewed 3 times)”。

### 按需测验

用户可随时请求特定测验——这些会覆盖正常的优先级和防刷屏规则：

- “Quiz me” → 随机单词
- “Quiz me on [word]” → 特定单词
- “Quiz me on words from [book]” → 从该书中随机
- “Quiz me on words from this week” → 最近 7 天
- “Quiz me on [book] page [N] to [M]” → 页码范围
- “Give me 3 quizzes” → 连续运行 3 个单词

按需复习巩固：如果没有到期/待复习的单词，从所有已学单词中随机选一个。仍记录测验日期。

## 测验状态追踪

在追踪器文件顶部保留一个 `## Quiz State` 部分：

```markdown
## Quiz State
- **Pending quiz:** [word] ([review type], [step] sent)
- **Last quiz sent:** YYYY-MM-DD HH:MM TZ
```

在每次测验交互后更新。

## Cron 设置

当用户要求设置定时词汇测验时：

1. **询问：** 频率（默认：每 1 小时）、投递渠道 + 目标
2. **任务名称：** `vocabulary-quiz-{agentName}`（例如 `vocabulary-quiz-english`）
3. **创建一个 cron 任务**，使用以下设置：
   - Session：隔离
   - Timeout：120 秒
   - Message：指示 agent 使用 `vocabulary-builder` 技能运行测验
4. **测验约束**（包含在 cron 消息中）：
   - 检查 Quiz State——如果今天有待答测验未回复则跳过
   - 遵守睡眠时段：晚上 11 点至早上 7 点（用户时区）不发消息

## 参考

- 视频：[Why I Stopped Using Flashcards and Started Using AI](https://youtu.be/wjWrVpZZXSg)
