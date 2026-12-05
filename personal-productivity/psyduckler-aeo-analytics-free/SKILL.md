---
name: aeo-analytics-free
description: |
  跟踪人工智能可见度——衡量一个品牌是否被人工智能助手提及和引用
  （Gemini、ChatGPT、Perplexity）用于目标提示。运行扫描，跟踪提及/引用
  随时间变化的速率、检测趋势并识别机会。使用 Gemini API 免费层
  （有基础）作为主要方法，网络搜索作为备用方法。
  当用户想要执行以下操作时使用：检查 AI 模型是否提及其品牌、跟踪 AI 引用
  随着时间的推移发生变化，衡量 AEO 内容有效性，监控竞争对手 AI 可见性，
  或审核其品牌在人工智能生成的答案中的存在。
  与 aeo-prompt-research-free（识别提示）和 aeo-content-free 配对
  （创建/刷新内容）。这项技能通过测量结果来闭合循环。
description_en: "Track AI visibility — measure whether a brand is mentioned and cited by AI assistants (Gemini, ChatGPT, Perplexity) for target prompts. Run scans, track mention/citation rates over time, detect trends, and identify opportunities. Uses the Gemini API free tier (with basics) as the primary method, with web search as a fallback. Use when the user wants to: check whether AI models mention their brand, track AI citation changes over time, measure AEO content effectiveness, monitor competitor AI visibility, or audit their brand's presence in AI-generated answers. Pairs with aeo-prompt-research-free (identify prompts) and aeo-content-free (create/refresh content). This skill closes the loop by measuring results."
description_ar: "تتبع ظهور الذكاء الاصطناعي — قياس ما إذا كانت علامة تجارية تُذكر وتُستشهد بها من قبل مساعدي الذكاء الاصطناعي (Gemini، ChatGPT، Perplexity) للاستعلامات المستهدفة. شغّل الفحص، وتتبع معدل الإشارات/الاستشهادات بمرور الوقت، واكتشف الاتجاهات وحدد الفرص. استخدم الطبقة المجانية من Gemini API (مع الأساس) كطريقة رئيسية، والبحث عبر الويب كطريقة احتياطية. استخدمها عندما يريد المستخدم: التحقق مما إذا كانت نماذج الذكاء الاصطناعي تذكر علامته التجارية، أو تتبع تغير استشهادات الذكاء الاصطناعي بمرور الوقت، أو قياس فعالية محتوى AEO، أو مراقبة ظهور المنافسين في الذكاء الاصطناعي، أو تدقيق حضور علامته التجارية في الإجابات المولدة بالذكاء الاصطناعي. تُقرن مع aeo-prompt-research-free (تحديد الاستعلامات) وaeo-content-free (إنشاء/تحديث المحتوى). تُغلق هذه المهارة الحلقة بقياس النتائج."
description_ms: "Jejak keterlihatan AI — ukur sama ada jenama disebut dan dipetik oleh pembantu AI (Gemini, ChatGPT, Perplexity) untuk gesaan sasaran. Jalankan imbasan, jejak kadar sebutan/petikan dari semasa ke semasa, kesan trend dan kenal pasti peluang. Gunakan Gemini API lapisan percuma (dengan asas) sebagai kaedah utama, carian web sebagai kaedah sandaran. Gunakan apabila pengguna ingin: menyemak sama ada model AI menyebut jenama mereka, menjejak perubahan petikan AI dari semasa ke semasa, mengukur keberkesanan kandungan AEO, memantau keterlihatan AI pesaing, atau mengaudit kehadiran jenama mereka dalam jawapan janaan AI. Berpasangan dengan aeo-prompt-research-free (mengenal pasti gesaan) dan aeo-content-free (mencipta/menyegarkan kandungan). Kemahiran ini menutup gelung dengan mengukur hasil."
description_vi: "Theo dõi mức độ hiển thị với AI — đo xem một thương hiệu có được trợ lý AI nhắc đến và trích dẫn (Gemini, ChatGPT, Perplexity) cho các gợi ý mục tiêu hay không. Chạy quét, theo dõi tỷ lệ nhắc đến/trích dẫn theo thời gian, phát hiện xu hướng và nhận diện cơ hội. Dùng gói miễn phí Gemini API (có cơ bản) làm phương pháp chính, tìm kiếm web làm phương pháp dự phòng. Dùng khi người dùng muốn: kiểm tra mô hình AI có nhắc đến thương hiệu của họ không, theo dõi trích dẫn AI thay đổi theo thời gian, đo hiệu quả nội dung AEO, giám sát mức hiển thị AI của đối thủ, hoặc kiểm tra sự hiện diện thương hiệu trong câu trả lời do AI tạo. Kết hợp với aeo-prompt-research-free (nhận diện gợi ý) và aeo-content-free (tạo/làm mới nội dung). Kỹ năng này khép kín vòng lặp bằng cách đo kết quả."

---

# AEO Analytics (Free)

> **Source:** [github.com/psyduckler/aeo-skills](https://github.com/psyduckler/aeo-skills/tree/main/aeo-analytics-free)
> **Part of:** [AEO Skills Suite](https://github.com/psyduckler/aeo-skills) — [Prompt Research](https://github.com/psyduckler/aeo-skills/tree/main/aeo-prompt-research-free) → [Content](https://github.com/psyduckler/aeo-skills/tree/main/aeo-content-free) → Analytics

Track whether AI assistants mention and cite your brand — and how that changes over time.

## Requirements

- **Primary:** Gemini API key (free from aistudio.google.com) — enables grounding with source data
- **Fallback:** `web_search` only — weaker signal but zero API keys needed
- `web_fetch` — optional, for deeper analysis of cited pages

## Input

- **Domain** (required) — the brand's website (e.g., `tabiji.ai`)
- **Brand names** (required) — names to search for in responses (e.g., `["tabiji", "tabiji.ai"]`)
- **Prompts** (required for first scan) — list of target prompts to track. Can come from `aeo-prompt-research-free` output.
- **Data file path** (optional) — where to store scan history. Default: `aeo-analytics/<domain>.json`

## Commands

The skill supports three commands:

### `scan` — Run a new visibility scan

Execute all tracked prompts against the AI model and record results.

### `report` — Generate a visibility report

Analyze accumulated scan data and produce a formatted report.

### `add-prompts` / `remove-prompts` — Manage tracked prompts

Add or remove prompts from the tracking list.

---

## Scan Workflow

### Step 1: Load or Initialize Data

Check if a data file exists for this domain. If yes, load it. If no, create a new one.
See `references/data-schema.md` for the full JSON schema.

### Step 2: Run Prompts

For each tracked prompt:

**Method A — Gemini API with grounding (preferred):**
See `references/gemini-grounding.md` for API details.

1. Send prompt to Gemini API with `googleSearch` tool enabled
2. From the response, extract:
   - **Response text** — the AI's answer
   - **Grounding chunks** — the web sources cited (URLs + titles)
   - **Web search queries** — what the AI searched for

3. Analyze the response:
   - **Mentioned?** — Search response text for brand names (case-insensitive, word-boundary match)
   - **Mention excerpt** — Extract the sentence(s) containing the brand name
   - **Cited?** — Check if brand's domain appears in any grounding chunk URI
   - **Cited URLs** — List the specific brand URLs cited
   - **Sentiment** — Classify the mention context as positive/neutral/negative
   - **Competitors** — Extract other brand names and domains from response + citations

**Method B — Web search fallback (if no Gemini API key):**
1. `web_search` the exact prompt text
2. Check if brand's domain appears in search results
3. Record as "web-proxy" method (less direct than grounding)

### Step 3: Save Results

Append the scan results to the data file. Never overwrite previous scans — history is the whole point.

### Step 4: Quick Summary

After scanning, output a brief summary:
- Prompts scanned
- Current mention rate and citation rate
- Change vs. last scan (if applicable)
- Any notable changes (new mentions, lost citations)

---

## Report Workflow

### Per-Prompt Detail

For each tracked prompt, show:

```
1. "[prompt text]"
   Scans: [total] (since [first scan date])
   Mentioned: [count]/[total] ([%]) — [trend arrow] [trend description]
   Cited: [count]/[total] ([%])
   Latest: [✅/❌ Mentioned] + [✅/❌ Cited]
   Sentiment: [positive/neutral/negative]
   Competitors mentioned: [list]
```

If mentioned in latest scan, include the mention excerpt.
If not mentioned, note which sources were cited instead and rate the opportunity (HIGH/MEDIUM/LOW).

### Summary Section

```
VISIBILITY SCORE
  Brand mentioned: [X]/[total] prompts ([%]) in latest scan
  Brand cited: [X]/[total] prompts ([%]) in latest scan

TRENDS (last [N] days, [N] scans)
  Mention rate: [%] → [trend]
  Citation rate: [%] → [trend]
  Most improved: [prompt] ([old rate] → [new rate])
  Most volatile: [prompt] (mentioned [X]/[N] scans)
  Consistently absent: [list of prompts never mentioned]

COMPETITOR SHARE OF VOICE
  [Competitor 1] — mentioned in [X]/[total] prompts
  [Competitor 2] — mentioned in [X]/[total] prompts
  [Brand] — mentioned in [X]/[total] prompts

NEXT ACTIONS
  → [Prioritized recommendations based on gaps and trends]
```

### Recommendations Logic

- **High opportunity:** Prompt has 0% mention rate + no strong owner in citations → create content
- **Close to winning:** Prompt has mentions but no citations → refresh content for citation-worthiness
- **Volatile:** Mention rate between 20-60% → content exists but needs strengthening
- **Won:** Mention rate >80% + citation rate >50% → maintain, monitor for decay

---

## Data Management

- Data file location: `aeo-analytics/<domain>.json`
- Schema: see `references/data-schema.md`
- Each scan appends to the `scans` array — never delete history
- Prompts can be added/removed without affecting historical data
- When adding new prompts, they start with 0 scans (no backfill)

## Tips

- Run scans at consistent intervals (weekly or biweekly) for meaningful trend data
- After publishing new AEO content, wait 2-4 weeks for indexing before expecting changes
- Gemini's grounding results can vary run-to-run — that's normal. Aggregate data over multiple scans is more reliable than any single result
- Track 10-20 prompts max for a focused view. Too many dilutes the signal
- This skill completes the AEO loop: Research (aeo-prompt-research-free) → Create/Refresh (aeo-content-free) → Measure (this skill) → repeat
