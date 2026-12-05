---
name: long-research
description: |
  [BETA] 深入研究，实际阅读页面而不是总结搜索结果。
  告诉它研究多长时间（10 分钟、2 小时、整晚），它就会充分发挥作用
  持续时间——搜索、阅读每个结果、跟踪线索、破解论坛、
  交叉验证发现，并逐步写入研究文件。
  树式探索：每个阅读的页面都会产生新的搜索，就像人类研究人员一样。
  强制读取搜索比率可防止浅层搜索垃圾邮件。挂钟时间
  承诺——它不会提前完成。自我审核门阻止交付直至质量合格
  检查通过。适用于 web_search、web_fetch 和 JS 密集型网站的浏览器使用。
description_en: "[BETA] Deep research that actually reads pages instead of summarizing search results. Tell it how long to research (10 minutes, 2 hours, all night) and it will use the full duration—searching, reading every result, following leads, cracking forums, cross-validating findings, and progressively writing to a research file. Tree-style exploration: every page read generates new searches, just like a human researcher. A forced read-to-search ratio prevents shallow search spam. Wall-clock time commitment—it won't finish early. A self-audit gate blocks delivery until quality checks pass. Works with web_search, web_fetch, and browser use for JS-heavy sites."
description_ar: "[بيتا] بحث معمّق، يقرأ الصفحات فعليًا بدل تلخيص نتائج البحث. أخبره بمدة البحث (10 دقائق، ساعتان، طوال الليل) وسيعمل بكامل طاقته. المدة — يبحث ويقرأ كل نتيجة ويتتبع الخيوط ويخترق المنتديات ويتحقق متقاطعًا من النتائج ويكتب تدريجيًا في ملف البحث. استكشاف شجري: كل صفحة تُقرأ تولّد بحثًا جديدًا، تمامًا كالباحث البشري. نسبة القراءة الإلزامية للبحث تمنع إغراق البحث السطحي. وقت الحائط الملتزم به — لن ينتهي مبكرًا. بوابة المراجعة الذاتية تمنع التسليم حتى تنجح فحوصات الجودة. يعمل مع web_search وweb_fetch واستخدام المتصفح للمواقع كثيفة JS."
description_ms: "[BETA] Penyelidikan mendalam, benar-benar membaca halaman dan bukannya merumuskan hasil carian. Beritahu berapa lama untuk menyelidik (10 minit, 2 jam, sepanjang malam) dan ia akan berfungsi sepenuhnya. Tempoh — mencari, membaca setiap hasil, menjejak petunjuk, menyelongkar forum, mengesahkan silang penemuan, dan menulis ke dalam fail penyelidikan secara berperingkat. Penerokaan gaya pokok: setiap halaman yang dibaca menghasilkan carian baharu, seperti penyelidik manusia. Nisbah bacaan carian yang wajib menghalang spam carian cetek. Masa jam dinding komitmen — ia tidak akan selesai lebih awal. Gerbang semakan kendiri menghalang penghantaran sehingga semakan kualiti lulus. Berfungsi dengan web_search, web_fetch dan penggunaan pelayar untuk laman web berat JS."
description_vi: "[BETA] Nghiên cứu chuyên sâu, thực sự đọc trang thay vì tóm tắt kết quả tìm kiếm. Cho nó biết nghiên cứu trong bao lâu (10 phút, 2 giờ, cả đêm), nó sẽ phát huy hết tác dụng. Thời lượng — tìm kiếm, đọc từng kết quả, theo dõi manh mối, khai thác diễn đàn, kiểm chứng chéo phát hiện và ghi dần vào tệp nghiên cứu. Khám phá dạng cây: mỗi trang đọc được tạo ra tìm kiếm mới, giống như nhà nghiên cứu con người. Tỷ lệ đọc tìm kiếm bắt buộc ngăn chặn spam tìm kiếm hời hợt. Cam kết thời gian thực — nó sẽ không hoàn thành sớm. Cổng tự kiểm duyệt chặn giao hàng cho đến khi kiểm tra chất lượng đạt. Hoạt động với web_search, web_fetch và trình duyệt dùng cho trang web nặng JS."
dependencies:
  - browser-use
---

# Long Research

> ⚠️ **BETA** — This skill works as described but is under active development. Review the notes below before installing.

## Dependencies

- **web_search** — any search provider (Perplexity Sonar, Brave, etc.)
- **web_fetch** — built into most agent frameworks
- **browser-use** (REQUIRED) — install via `pip install browser-use && browser-use install`. Used for JS-heavy sites, login-gated forums, and retailer pricing. The skill will not function fully without it.

## Privacy & Trust Notes

**browser-use remote mode:**
The browser-use cascade tries 3 modes in order: `chromium` (local, free) → `real` (local, free) → `remote` (cloud-hosted, burns API credits). Remote mode sends page content to browser-use.com's cloud infrastructure. If you care about privacy, you can:
- Remove `remote` from the cascade and only use local modes
- Run in Interactive mode so the agent asks before escalating to remote
- The skill works fine with local-only browser modes for most sites

**Login-gated forums and browser profiles:**
The skill includes patterns for extracting content from login-gated forums using `--profile` flags. Profiles persist cookies locally on your machine in browser-use's default profile directory. The agent does NOT attempt automated login — it uses browser-use's cookie persistence from previous manual sessions. If you haven't logged into a forum manually via browser-use before, the agent won't have access. No credentials are stored or transmitted by this skill.

**Filesystem writes:**
Research output is written to `research/[topic]-[date].md` in your agent's working directory. Progressive writes happen every 3-5 tool calls as crash recovery. Files stay on your local machine — nothing is uploaded. If running in a shared environment, configure your agent's working directory to a safe location.

**Sub-agent prompt injection surface:**
The skill mandates pasting full instructions into sub-agent task prompts. This means the entire SKILL.md (including your research query) is sent to whatever model provider your sub-agent uses. If you use external/remote model providers, be aware that your research queries and the full skill text are transmitted to those services. This is standard for any agent skill that delegates to sub-agents — but worth noting if your research topics are sensitive.

**Recommended for first-time users:**
- Run in **Interactive** mode (not Autonomous) until you're comfortable with the skill's behavior
- Start with a short duration (10 min) to see how it works
- Review the research file output before trusting findings

## Activation

When the user invokes this skill (e.g. "do long research", "research X", "pull up long research"), **immediately start the pre-flight checklist**. Do NOT ask "what topic?" separately — go straight into the pre-flight questions. If the user already provided a topic in their message, pre-fill it and ask the remaining questions.

## Pre-Flight Checklist (MANDATORY — NO EXCEPTIONS)

Before starting ANY research, confirm all of these with the user:

1. **Topic** — What exactly to research. Get specific. If not provided yet, ask now.
2. **Duration** — How long to spend. Minimum 10 minutes, can be hours.
3. **Autonomy** — Choose one. Default: Autonomous.
   - **Autonomous** — No questions, log everything, report at end.
   - **Interactive** — May ask clarifying questions during research. Pauses for answers.
   - **Interactive-continue** — May ask clarifying questions, but if user doesn't reply within ~2 minutes, continue research with best judgment. Never block on silence.
4. **Tools** — List in priority order (highest priority first). The plan block MUST reflect this ordering. Default priority:
   1. **web_search** — discovery, overviews, forum consensus
   2. **web_fetch** — reading specific review/forum/article pages
   3. **browser-use** (REQUIRED dependency) — retailer pricing (Amazon, etc.), JS-heavy sites, anything web_fetch can't reach. See `references/browser-use-patterns.md`
   
   User may reorder (e.g., browser-use first for pricing-heavy research). Always include all three in the plan block — never omit browser-use.
5. **Scheduling** — Now or delayed? If delayed, note time + timezone.
6. **Output** — Where to deliver (this chat, specific topic, file only) and format (summary, full report, comparison table).
7. **Clarifying questions** — Ask anything about the user's situation BEFORE starting. Don't assume hardware, location, budget, preferences, etc.

⛔ **GATE: You MUST post the plan block below and receive explicit user approval before making ANY research tool calls.** Do not start research based on implied approval, partial answers, or "just get going" energy. The plan block IS the gate.

Post this and wait for approval:
```
📋 Research Plan
• Topic: [what]
• Duration: [X] minutes/hours
• Mode: Autonomous / Interactive / Interactive-continue
• Tools: [list in priority order, e.g. web_search → web_fetch → browser-use]
• Start: Now / [scheduled time]
• Output: [where and format]
• Questions: [anything unclear about user's situation]

Proceed? (yes to start)
```

If the user answers clarifying questions but doesn't say "proceed/yes/go", re-post the updated plan and ask again.

---

## Spawning (CRITICAL — read this before delegating to a sub-agent)

⛔ **The sub-agent MUST have the full skill instructions in its task prompt.** The root cause of most research failures is the orchestrator paraphrasing the skill instead of injecting it. A sub-agent that doesn't read this file will ignore every gate, every ratio, every enforcement rule.

### How to spawn a research sub-agent:

1. **Read this entire SKILL.md** into context (you're already doing this if you're reading this).
2. **Construct the task prompt** with these MANDATORY sections in this order:

```
TASK PROMPT TEMPLATE (paste in this order — critical rules at TOP and BOTTOM):
─────────────────────────────────────────────────────────────────────────────
## ⛔ CRITICAL RULES (read first, enforce always)
1. READ > SEARCH. After Seed, you cannot search unless you've read something since your last search.
2. NEVER start synthesis while time remains. Run `date +%s` and check END_TS.
3. browser-use cascade: chromium → real → remote. Try ALL 3 before giving up on any source.
4. web_search returns URLS, not answers. Ignore Perplexity's synthesis text. Extract only the citation URLs.
5. "Not found" IS a valid finding. If you can't find what was asked, say so honestly. Do NOT answer an adjacent question.

## Research Task
[The user's EXACT question, quoted verbatim. Do not paraphrase, soften, or broaden it.]

## Task Anchor (re-read every 5 tool calls)
Your job is to answer THIS question: "[exact question again]"
Every 5 tool calls, ask yourself: "Does my last action directly serve THIS question?"
If no → STOP current branch → re-orient.

## User Context
[Any relevant context — location, timeline, constraints. Keep separate from the task.]

## Research Rules
[Paste the FULL Execution section from SKILL.md — the complete Read-Driven Loop,
browser-use Cascade, Forum-Cracking Playbook, Progressive Writing, Time Enforcement,
Negative Results, Self-Audit, etc.]

## ⛔ REMINDER (read last, enforce always)
- You MUST read more pages than you search. Track: reads vs searches.
- You MUST try all 3 browser modes before giving up.
- You MUST NOT start synthesis while time remains.
- You MUST deliver honest negative results, not drift to adjacent questions.
- You MUST run the self-audit before delivering.
─────────────────────────────────────────────────────────────────────────────
```

3. **Never summarize the rules.** Paste them. The sub-agent needs the actual enforcement language.
4. **Quote the user's question verbatim** in both Task and Task Anchor. Do not rephrase "find real life experience where X happened" into "research whether X is common."
5. **Put critical rules at both TOP and BOTTOM** of the prompt — primacy and recency effects in attention mean middle sections get ignored.

### Common spawning mistakes:
- ❌ "Research X for 10 minutes following the long-research skill" — the sub-agent doesn't have the skill
- ❌ Paraphrasing the question — changes what the agent optimizes for
- ❌ Adding your own interpretation — "Focus on category A" when user said "any category"
- ❌ Omitting browser-use cascade details — agent won't know to retry
- ❌ Rules only in the middle of a long prompt — agent attention drops off
- ✅ Critical rules at top AND bottom + full rules in middle + exact question quoted

---

## Execution

### Where to Run
- **Dedicated topic or sub-agent** — never in main session
- Sub-agent for fully autonomous tasks
- Dedicated topic if interactive (so user can engage)

### The Read-Driven Loop (replaces the old "Execution Flow")

The fundamental architecture: **reading pages is the default action. Searching is only allowed when the URL queue is empty.** This prevents the search-addiction pattern where agents fire 15 searches and read 3 pages.

```
1. SETUP
   ├─ START_TS=$(date +%s)
   ├─ END_TS=$((START_TS + DURATION_SECONDS))
   ├─ SEARCH_COUNT=0, READ_COUNT=0, WRITE_COUNT=0
   ├─ Create URL_QUEUE (empty list)
   └─ Post: "🚀 Research started. Deadline: $(date -d @$END_TS '+%H:%M:%S')"

2. SURVEY PHASE (first 30% of committed time — BREADTH before depth)
   ├─ Goal: IDENTIFY as many candidates/angles as possible. Do NOT deep-dive yet.
   ├─ Run 3-5 broad searches with different angles/terminology
   ├─ For each search: extract citation URLs + candidate names/items mentioned
   ├─ Build a CANDIDATE LIST: every distinct option/entity mentioned across all sources
   ├─ ⛔ GATE: Write #1 to file (Task Anchor + FULL candidate list + URL queue)
   ├─ CANDIDATE GATE: You MUST have identified ≥10 candidates before deep-diving ANY of them.
   │   If topic naturally has fewer (e.g., "best 3 X"), adjust to ≥2x the expected answer count.
   ├─ WRITE_COUNT += 1
   └─ Post: "📋 Survey complete. [N] candidates identified: [list]. Now deep-diving."
   
   Example: Don't stop at the first 3 options you find. If researching [Topic], survey should
   uncover at least 10-20 candidates across different categories, brands, or approaches.
   THEN prioritize which to deep-dive based on relevance to the question.

3. MAIN LOOP (repeat until time runs out)
   │
   ├─ IF URL_QUEUE is not empty:
   │   ├─ Pop next URL from queue
   │   ├─ RELEVANCE CHECK: Is this URL likely to contain what the Task Anchor asks for?
   │   │   If clearly irrelevant (e.g., beginner guide when searching for expert anecdotes): SKIP, log as "pruned: [reason]"
   │   ├─ READ it (web_fetch first, browser-use cascade if fails)
   │   ├─ After reading, assess: "Did this page help answer the Task Anchor?" 
   │   │   If yes: READ_COUNT += 1 (productive read)
   │   │   If no: DEAD_END_COUNT += 1 (log as dead end, don't count as productive)
   │   ├─ Extract: findings + new URLs → add new URLs to queue
   │   ├─ If read spawns a question that needs a NEW search:
   │   │   └─ ALLOWED (because you just read something)
   │   │       ├─ web_search → extract citation URLs → add to queue
   │   │       └─ SEARCH_COUNT += 1
   │   └─ Continue to next iteration
   │
   ├─ IF URL_QUEUE is empty AND you need more:
   │   ├─ web_search with NEW terms (not repeating old queries)
   │   ├─ SEARCH_COUNT += 1
   │   ├─ Extract URLs → add to queue
   │   └─ Go back to reading from queue
   │
   ├─ Every 3-5 tool calls: write findings to file, WRITE_COUNT += 1
   │
   ├─ Every 5 tool calls: 
   │   ├─ Re-read Task Anchor — am I still on-target?
   │   ├─ Run: NOW=$(date +%s); REMAINING=$((END_TS - NOW))
   │   ├─ Post: ⏱️ elapsed/committed (remaining) | 🔍 S | 📄 R | 📝 W | 🪦 D (dead ends) | R>S? yes/no
   │   └─ Verify: READ_COUNT > SEARCH_COUNT? If not, STOP searching, READ.
   │
   ├─ ⛔ BROWSER-USE DEADLINE: By 50% of committed time, you MUST have attempted
   │   at least 1 browser-use call. If you reach the halfway mark without one,
   │   STOP everything and run a browser-use cascade on your most promising blocked URL.
   │
   ├─ ⛔ NO IDLE WAITING — NEVER USE `sleep` EXCEPT FOR browser-use PAGE LOADS (max 3s):
   │   If you have time remaining, you MUST be making productive tool calls.
   │   Running `sleep 60` or any sleep > 3s to fill time is a HARD FAIL.
   │   
   │   Before you even think about sleeping, run this MANDATORY checklist:
   │   □ Have I tried the top 3 forums for this domain?
   │   □ Have I tried old.reddit.com web_fetch on at least 1 subreddit?
   │   □ Have I tried Google cache on at least 1 blocked URL?
   │   □ Have I searched YouTube comments?
   │   □ Have I searched in non-English languages (if relevant)?
   │   □ Have I tried older threads (2020, 2021, 2022)?
   │   □ Have I tried alternative community forums beyond the obvious ones?
   │   □ Have I cross-verified my existing findings with a second source?
   │   If ANY box is unchecked → DO THAT instead of sleeping.
   │
   └─ TIME CHECK: if $(date +%s) >= END_TS → exit loop, go to SYNTHESIS

4. SYNTHESIS (only after time is up)
   ├─ ⛔ GATE: Run date +%s. Print result. If NOW < END_TS, go back to step 3.
   ├─ Write final version of research file
   ├─ Include: Task Anchor, Executive Summary, Research Tree, Findings, Sources, Verification
   └─ WRITE_COUNT += 1

5. SELF-AUDIT (hard gate — blocks delivery)
   ├─ Run every checklist item (see Self-Audit section below)
   ├─ Fix any failures
   └─ Write Process Compliance section

6. DELIVER
   ├─ Chat summary (<500 words)
   ├─ Link to research file
   └─ Final elapsed time from date +%s
```

**Why this works better than a ratio rule:**
- The ratio is *architecturally enforced*: you can only search when the queue is empty OR after completing a read.
- Searching is the exception, reading is the default.
- The agent can't chain 5 searches in a row because the loop structure doesn't allow it.
- The READ_COUNT > SEARCH_COUNT check every 5 calls catches any drift.

### The Search Discipline

**web_search returns URLs, not answers.**

When web_search returns a response from Perplexity/Sonar:
1. **Extract ONLY the citation URLs** from the response.
2. **Add those URLs to your queue.**
3. **Ignore the synthesized text.** Do not read it. Do not cite it. Do not base any finding on it.

Why: Perplexity fabricates quotes, hallucinates thread URLs, and presents unverified claims as consensus. If you read its synthesis, you'll unconsciously treat it as a finding. Don't read it. URLs only.

**After Seed phase, you earn each search by reading:**
- ✅ READ → SEARCH → READ → SEARCH (alternating)
- ✅ READ → READ → READ → SEARCH (reading more is always fine)
- ❌ SEARCH → SEARCH (never, unless in Seed)
- ❌ SEARCH → SEARCH → READ (too late, you already chained)

**Hard search cap:** Maximum searches = 1.5x committed minutes. For 10 min = max 15 searches.
If you hit the cap, you are BLOCKED from searching for the rest of the session. Read only.
At any checkpoint: if SEARCH_COUNT > 2x READ_COUNT → BLOCKED from searching until reads catch up.

**PDF URLs:** If a URL ends in `.pdf`, use browser-use to render it. web_fetch returns binary garbage for PDFs. Skip PDFs entirely if browser-use is unavailable.

### Source Balance: User Reports vs Official Research (MANDATORY)

**For grey-area topics** (supplements, nootropics, off-label treatments, emerging tech, anything without large studies or established consensus):
- User reports ARE the data. The person on a forum who's been using a product for 6 months IS a primary source.
- **Hard rule: ≥40% of productive reads must be forum/user-report sources** (not academic papers, not marketing sites, not review articles).
- Track: FORUM_READ_COUNT separately from STUDY_READ_COUNT.
- At every 5-call checkpoint: `Forum reads / Total reads >= 0.4?` If not → next reads MUST be forums.
- Forums to prioritize: Reddit (relevant subreddits), StackExchange, specialized community forums for the topic, niche discussion boards, practitioner blogs with comment sections

**For well-studied topics** (established science, mainstream products):
- Official research takes priority. Forum reads still valuable but ratio can be 30/70.

### Adversarial Thinking (MANDATORY — prevents confirmation bias)

For EVERY candidate/option the research identifies as "good" or "recommended":
1. **Search for the negative case.** Literally search: `"[candidate] dangers" OR "[candidate] problems" OR "[candidate] risks" OR "[candidate] didn't work"`
2. **Follow the mechanism chain.** If something works by mechanism X, ask: "What ELSE does mechanism X do? Could it cause harm?"
   - Example: If X promotes growth/healing via mechanism Y → Does Y also have unwanted side effects? Search it.
   - Example: If X improves metric A → Does it also worsen metric B? Search it.
   - Example: If X suppresses process P → Does that suppression cause downstream problems? Search it.
3. **Devil's advocate search quota:** At least 1 adversarial search per 3 candidates identified. If you found 9 options, you need ≥3 "what could go wrong" searches.
4. **Write a "Risks & Concerns" section** that is at LEAST 25% the length of the "Benefits" section. If your benefits section is 2000 words and risks is 200 words, you're not being honest.

### Task Anchoring (MANDATORY — prevents drift)

The #1 failure mode is **task drift** — answering an adjacent, easier question.

**Mechanism:**
1. Write the user's **exact question** (verbatim) at the top of the research file under `## Task Anchor`.
2. Every 5 tool calls, re-read it and ask: "Does my last action directly help answer THIS question?"
3. If no → STOP the current branch → re-orient.

**Examples of drift:**
- User asks: "find real life experience where [specific event] happened"
- ❌ Drift: researching general requirements (answers "what's needed" not "who experienced it")
- ❌ Drift: reading official policy documents (answers "what's the rule" not "what happened")
- ✅ On-target: finding a forum thread where someone says "this happened to me: [specific event]"

**The test:** If your findings say "according to official policy..." instead of "user X on forum Y reported that..." — you've drifted.

### Negative Results (MANDATORY — don't panic-pivot)

Sometimes the answer is: **"I looked hard and didn't find it."**

This is a VALID research outcome. Do NOT:
- ❌ Pivot to answering an adjacent question to have "something to show"
- ❌ Present policy/official guidance as a substitute for the anecdotes you couldn't find
- ❌ Inflate weak leads into findings
- ❌ Quote Perplexity synthesis as if it were a real source

Instead:
- ✅ Document exactly what you searched for and where (queries + forums + pages read)
- ✅ State clearly: "After [N] searches and [M] page reads across [forums], I found zero anecdotes matching [exact question]"
- ✅ Report adjacent findings separately: "While I didn't find X, I did find Y which is related but distinct"
- ✅ Assess WHY you might not have found it: rare event? wrong search terms? content behind paywalls? topic not discussed publicly?
- ✅ Suggest what would need to happen to find it: "This might require searching [specific forum] with a logged-in account" or "This may be too rare for public discussion"

**The summary for a negative result should lead with the negative.** Don't bury it under adjacent findings.

---

## Tool Rules

### General
- **Retailer sites (Amazon, Best Buy, etc.)**: ALWAYS browser-use with `--profile`. web_fetch cannot scrape Amazon.
- **Forums/reviews**: web_fetch first, browser-use cascade if blocked.
- **Discovery**: web_search (for URLs, not answers).
- **browser-use is a hard requirement.** If not installed: `pip install browser-use && browser-use install`.

### browser-use Cascade (try ALL 3 — no exceptions)

browser-use has 3 browser modes. You MUST try them **in order**. Do NOT give up after one failure.

**Use this exact bash pattern:**
```bash
URL="https://example.com"
SESSION="research"

# Attempt 1: chromium (free)
echo ">>> Trying chromium..."
browser-use --session $SESSION --browser chromium open "$URL" 2>&1 | tail -5
# If "url:" appears in output → SUCCESS

# Attempt 2: real (free)  
echo ">>> Trying real..."
browser-use --session $SESSION --browser real open "$URL" 2>&1 | tail -5

# Attempt 3: remote (paid, last resort)
echo ">>> Trying remote..."
browser-use --session $SESSION --browser remote open "$URL" 2>&1 | tail -5
```

**Run all 3 in sequence. Stop at the first success. Log all attempts:**
```
[BROWSER CASCADE: {url}]
  chromium: SUCCESS/FAIL (reason)
  real: SUCCESS/FAIL (reason)
  remote: SUCCESS/FAIL (reason)
```

⛔ If you get an **import error** (e.g., `BrowserConfig` not found), that's a code bug, not a site block. Fix the code (use `BrowserProfile`) and retry. Do NOT count code bugs as cascade failures.

⛔ NEVER give up after 1 failure. NEVER skip to "find alternative source" without trying all 3 modes. If you log only 1 attempt, the self-audit will fail you.

### web_fetch Failure Escalation
When web_fetch returns 403, empty content, Cloudflare, or broken HTML:
1. Run the **full browser-use cascade** (all 3 modes)
2. Log: `[web_fetch BLOCKED: {url} → cascade: chromium=X, real=Y, remote=Z]`
3. Only after all 3 fail: find an alternative source (but log that you tried)

### Forum-Cracking Playbook

Forums are where real experiences live. They're also the hardest to access. Use these strategies IN ORDER:

**Reddit (NOTE: as of 2026, Reddit blocks most automated access including old.reddit.com):**
1. `old.reddit.com` via web_fetch (try first but expect 403)
2. Google cache: web_search `cache:reddit.com/r/[sub]/comments/[id]`
3. Reddit aggregation sites that compile Reddit reviews by topic
4. browser-use cascade on `reddit.com` (last resort)
5. web_search `site:reddit.com "[exact phrase]"` — use citation URLs, NOT Perplexity synthesis
6. **Fallback forums when Reddit fails:** StackExchange, specialized community forums for the topic, niche discussion boards

**Login-gated forums:**
1. web_fetch (sometimes works for newer threads)
2. browser-use chromium + JavaScript eval to extract post content:
   ```bash
   browser-use --session forum --browser chromium open "https://forum.example.com/thread/[ID]"
   # Wait 2s for page load
   browser-use --session forum --browser chromium eval "Array.from(document.querySelectorAll('[data-role=commentContent], .post-body, .message-content')).map((e,i) => 'POST ' + i + ': ' + e.innerText.substring(0,600)).join('\n===\n')"
   ```
3. This eval pattern extracts post content from login-gated pages — adapt selectors per forum.

**Blocked forums:**
1. web_fetch (may fail — if so, skip to browser-use)
2. browser-use cascade
3. Google cache

**YouTube comments:**
1. web_fetch on the video page (gets description + some comments)
2. browser-use for full comment sections

**Domain-specific community forums:**
1. Identify the top 3-5 forums for the research topic via web_search
2. web_fetch with /threads/ or /topic/ URLs, search via `site:[forum-domain]`
3. browser-use chromium for search, eval to extract post content
4. Look for practitioner blogs, review aggregation sites, and niche wikis
5. Academic databases for study abstracts when relevant (web_fetch works for most)

**Vendor research with browser-use:**
- Use browser-use eval to extract product catalogs with prices
- Example: `document.querySelectorAll('.product-miniature')` → map name + price
- Always capture full catalog, not just target products

**General fallback for any blocked source:**
1. Google `cache:[url]` via web_fetch
2. Wayback Machine: `https://web.archive.org/web/[url]`
3. Google `site:[domain] "[exact phrase]"` to find alternative pages on the same site

### Anecdote-Hunting Searches (for "find real experiences" tasks)

When the user asks for **real-life experiences**, first-person accounts, or anecdotes:

**Use personal-language queries:**
```
"my experience with" [topic] site:[relevant-forum]
"I tried" OR "I switched to" OR "after using" [topic] forum
"my experience" [topic] "what happened" forum
"I had to" OR "they told me" OR "turns out" [topic keywords]
```

**DO NOT use policy-language queries:**
```
"[topic] requirements overview" ← returns official pages, not stories
"what is needed for [topic]" ← returns guides, not experiences
```

**Source priority for anecdotes:**
1. Specialized forums for the topic (use browser-use eval pattern if login-gated)
2. Reddit (old.reddit.com → Google cache → browser-use)
3. Niche community forums and discussion boards
4. Q&A sites (real expert answers to real questions)
5. YouTube comments
6. Google `site:` searches with first-person language

**The test:** Your findings should contain direct quotes from real people, with usernames and thread URLs. If your report says "typically X happens..." instead of "user @JohnDoe42 on [Forum] reported: '...'" — you've answered a different question.

---

## Source Verification (MANDATORY)

- **Never trust Perplexity/Sonar synthesis.** Extract URLs only. Ignore the text.
- When Sonar claims "Reddit users say X": treat it as a LEAD to find URLs, not a source.
- Real user quotes must come from pages you actually fetched.
- If you can't verify a forum claim: mark it `[⚠️ unverified forum consensus]`
- ⛔ **FIREWALL:** Unverified claims CANNOT appear in Recommendation or Executive Summary. They can appear in Detailed Findings with ⚠️ tag only.

---

## Progressive Writing (MANDATORY — even for short sessions)

⛔ **GATE: First write MUST happen after Seed phase.** You CANNOT proceed to tree traversal until you've written initial findings, URL queue, and Task Anchor to the research file.

- **Write #1 (GATE):** After Seed — Task Anchor, URL queue, search terms. No more tool calls until this write lands.
- **Subsequent writes:** Every 3-5 tool calls — append new findings in batches.
- **Final write:** Synthesis phase — executive summary, tree, recommendation.
- ⛔ **NEVER accumulate all findings and write once at the end.** If session crashes, all data is lost.
- **≤15 min sessions:** minimum 3 writes. **>15 min:** minimum 1 write per 5 minutes.
- **Count writes.** Every status update: `📝 [N] file writes`. If N=0 after 4+ tool calls → STOP and write NOW.

---

## Time Enforcement (WALL-CLOCK — NO GUESSING)

**Setup:**
```bash
START_TS=$(date +%s)
END_TS=$((START_TS + DURATION_SECONDS))
echo "START_TS=$START_TS" > /tmp/research_time
echo "END_TS=$END_TS" >> /tmp/research_time
echo "Deadline: $(date -d @$END_TS '+%H:%M:%S UTC')"
```

**Every status check:**
```bash
source /tmp/research_time
NOW=$(date +%s)
echo "Elapsed: $(( (NOW - START_TS) / 60 )) min | Remaining: $(( (END_TS - NOW) / 60 )) min"
```

**Status format:**
```
⏱️ [elapsed] / [committed] ([remaining] left) | 🔍 [S] searches | 📄 [R] reads | 📝 [W] writes | R>S? [yes/no]
```

The `R>S?` field: reads must exceed searches. If it says "no", stop searching and read.

### Synthesis Gate (HARD — prevents finishing early)

⛔ **Before starting synthesis, you MUST run this check:**
```bash
source /tmp/research_time
NOW=$(date +%s)
if [ $NOW -lt $END_TS ]; then
  echo "BLOCKED: $((( END_TS - NOW ) / 60)) minutes remaining. Go back to research."
else
  echo "TIME UP: Proceed to synthesis."
fi
```

**If the check prints "BLOCKED":** You CANNOT synthesize. Go back to the Main Loop. Use the remaining time for:
- New search terms (synonyms, adjacent topics, different languages)
- Older threads (add year ranges: "2020", "2021", etc.)
- Adjacent communities (different forums)
- Cross-verifying existing findings with additional sources
- Following up on leads you deprioritized earlier
- YouTube comments on relevant videos

**If the check prints "TIME UP":** Proceed to synthesis.

---

## Context Management (see `references/context-management.md`)
- Write findings to `research/[topic]-[date].md` progressively.
- Chat context gets summaries only — detail goes to file.
- Write checkpoints every 5-10 minutes (recovery anchors after compaction).
- Long sessions WILL compact — that's expected and fine.
- Never stop research due to context size.

---

## Pricing Data (when applicable)
If the research involves products/purchases:
- **MUST hit at least one retailer** via browser-use for real pricing.
- web_search price summaries are estimates, NOT verified.
- Note currency, tax inclusion (e.g., regional pricing differences such as VAT inclusion vs exclusion), date of check.

---

## Output

### Research File (`research/[topic]-[date].md`)
```markdown
# [Topic] Research
**Date:** [timestamp]
**Duration:** [actual time spent]
**Tools used:** [list]
**Searches:** [count] | **Deep reads:** [count] | **Ratio R:S:** [ratio]

## Task Anchor
> [User's exact question, quoted verbatim]

## Executive Summary
[3-5 bullet points — ONLY ✅ verified findings]
[If negative result: lead with "After X searches and Y page reads, no [specific thing] was found."]

## Research Tree
[SEARCH → READ → spawned → READ → etc. Shows traversal.]

## Detailed Findings
### [Category 1]
[findings with source URLs, ✅/⚠️ markers]

## Comparison Table (if applicable)

## Sources
[numbered list of URLs actually fetched — NOT search result URLs]

## Source Verification
[✅ verified (fetched actual page) | ⚠️ unverified (search synthesis) | 🔗 direct quote]

## Confidence Notes
[what's solid vs uncertain]

## Recommendation
[ONLY ✅ verified sources. If negative result, recommend next steps to find the answer.]

## Process Compliance
[Self-audit pass/fail for each gate + remediation taken]
```

### Chat Summary
Post concise summary (<500 words) when done. Link to full research file.

---

## Post-Research Self-Audit (HARD GATE — blocks delivery)

⛔ **You CANNOT post the chat summary until every box is checked.** Run the audit, fix failures, THEN deliver.

### Process Gates
- [ ] START_TS and END_TS set with `date +%s`
- [ ] All time reports used real `date +%s` (no guessing)
- [ ] Time commitment honored — verify: final `date +%s` ≥ END_TS
- [ ] Synthesis Gate bash check was run and printed "TIME UP"
- [ ] Task Anchor written to file and re-checked every 5 tool calls
- [ ] **No idle waiting** — no sleep loops or timer countdowns. Every minute had active tool calls.

### Read/Search Balance
- [ ] READ_COUNT > SEARCH_COUNT — post actual numbers: `reads: [R] / searches: [S]`
- [ ] No SEARCH→SEARCH chains outside Seed phase
- [ ] Every search after Seed was preceded by at least 1 read
- [ ] **Dead ends tracked** — reads on irrelevant pages logged as dead ends, not counted as productive reads. Post: `🪦 [D] dead ends`

### Writing Gates
- [ ] Write #1 happened after Seed (before tree traversal)
- [ ] ≥3 writes for ≤15 min sessions, or 1/5min for longer
- [ ] Research tree logged in file
- [ ] Every status update included `📝 [N]` and `R>S? [yes/no]`

### Tool Usage Gates (EVIDENCE REQUIRED — not honor system)
⛔ **For each browser-use gate, you must paste the actual command and its output.** Checking a box without evidence is audit fraud.

- [ ] browser-use cascade attempted — **PASTE the 3 commands and outputs below:**
  ```
  chromium attempt: [paste command + result]
  real attempt: [paste command + result]  
  remote attempt: [paste command + result]
  ```
- [ ] browser-use attempted before 50% of committed time (paste timestamp proof)
- [ ] Every web_fetch failure escalated to full cascade — **list each 403 and what you did:**
  ```
  [url] → 403 → cascade: chromium=[result], real=[result], remote=[result]
  ```
- [ ] Reddit 403 → tried old.reddit.com first (paste the web_fetch attempt), then cascade
- [ ] At least 1 successful browser-use interaction in the session

### Source Quality Gates
- [ ] Zero Perplexity synthesis text in Executive Summary or Recommendation
- [ ] All sources have URLs from pages actually fetched
- [ ] Claims marked ✅ verified / ⚠️ unverified — none unmarked
- [ ] Recommendations backed ONLY by ✅ verified sources

### Task Fidelity Gate
- [ ] Re-read Task Anchor. Does the Executive Summary directly answer the exact question?
- [ ] If user asked for anecdotes: report contains direct quotes with usernames + thread URLs
- [ ] If mostly policy/guidance when anecdotes were asked: FAIL → go find stories
- [ ] If negative result: summary LEADS with the negative, doesn't bury it under adjacent findings

### Read Quality Gate
- [ ] Count reads that actually helped answer the Task Anchor vs dead-end reads
- [ ] At least 50% of reads must be on-topic (relevant to the actual question)
- [ ] Dead ends logged with reason: `🪦 [url] — [why irrelevant]`
- [ ] URL queue was filtered for relevance before reading (didn't blindly read every Perplexity citation)

### Survey Breadth Gate
- [ ] Survey Phase completed in first 30% of time
- [ ] Candidate list has ≥10 items (or ≥2x expected answer count for smaller topics)
- [ ] Candidates written to file BEFORE deep-diving any single one
- [ ] Deep-dive prioritization justified (why these candidates over others)

### Source Balance Gate (for grey-area topics)
- [ ] FORUM_READ_COUNT / total reads ≥ 0.4 (40% user reports)
- [ ] Post actual counts: `Forum reads: [F] / Study reads: [S] / Ratio: [F/(F+S)]`
- [ ] Real user quotes with usernames included in findings
- [ ] If ratio < 0.4: explain why (e.g., "no forums exist for this topic")

### Adversarial Thinking Gate
- [ ] At least 1 adversarial search per 3 candidates (e.g., 9 candidates = ≥3 "dangers/risks" searches)
- [ ] Each recommended candidate has a "Risks & Concerns" subsection
- [ ] Mechanism chains explored (if X promotes Y for benefit, does Y also cause Z harm?)
- [ ] Risks section is ≥25% the length of Benefits section
- [ ] Post: `Devil's advocate searches: [N] / Candidates: [M] / Ratio: [N/ceil(M/3)]`

### Remediation (fix before delivering)
| Failure | Fix |
|---------|-----|
| READ_COUNT ≤ SEARCH_COUNT | Read more pages now |
| Missing writes | Write current findings immediately |
| Unverified claims in recommendation | Remove or verify them |
| Time not honored | Continue researching |
| browser-use cascade incomplete | Run remaining modes now |
| Task drift | Re-search with original question terms |
| No anecdotes when requested | Forum searches with first-person language |
| Only 1-2 browser modes tried | Try the remaining modes on any pending source |

---

## Anti-Patterns

### Architecture violations
- ❌ **Search addiction** — firing web_search to "see what comes up" instead of reading pages in the queue. The queue is your job. Search only when it's empty or a read spawns a new question.
- ❌ **Reading Perplexity synthesis** — the synthesized text from web_search is noise. Extract URLs. Ignore text. If your findings cite "according to Perplexity..." you've failed.
- ❌ **SEARCH→SEARCH chains** after Seed — architecturally forbidden. Each search must be earned by a read.
- ❌ **Finishing early** — the Synthesis Gate bash check prevents this. Run it. **TIME IS A HARD CONTRACT.** If committed to 10 minutes, you work for 10 minutes. Finishing at 4 min on a 10-min commitment = CRITICAL FAILURE. If you think you're "done" early, you're NOT — run the mandatory checklist, search deeper, cross-verify, find more threads. Check `date +%s` against END_TS before ANY final output.
- ❌ **Idle waiting / sleep commands** — NEVER use `sleep` for more than 3 seconds (browser-use page loads only). Running `sleep 60` to fill remaining time is a HARD FAIL that the audit WILL catch. The checklist of "things to do when done" is mandatory — run through it before claiming you're out of options.
- ❌ **Garbage reads** — reading irrelevant pages just to inflate READ_COUNT. A beginner tutorial doesn't count as a "read" when researching expert-level anecdotes. Filter the URL queue for relevance BEFORE reading. Dead-end reads must be logged as dead ends, not productive reads.
- ❌ **Audit fraud** — checking self-audit boxes for things you didn't do. If the audit says "browser-use cascade attempted" but you made zero browser-use calls, that's fabrication. The audit requires EVIDENCE (paste commands + outputs), not just checkboxes.

### Content violations
- ❌ **Answering a different question** — if user wants anecdotes, don't deliver policy summaries. Re-read the Task Anchor.
- ❌ **Panic-pivoting on negative results** — "not found" is valid. Don't inflate weak leads.
- ❌ **Unverified claims in recommendations** — if you didn't fetch the page, it can't go in the recommendation.
- ❌ **Marketing claims as benchmarks** — distinguish clearly.
- ❌ **Premature narrowing** — picking 3-5 candidates in Seed and ignoring everything else. The Survey Phase exists to prevent this. You MUST cast a wide net before deep-diving. If you're deep-diving a candidate before identifying ≥10 options, you've narrowed too early.
- ❌ **All-research, no-users** — citing 10 academic papers and 0 forum threads. For grey-area topics, user reports are EQUALLY valuable. The 40% forum-read quota exists for a reason.
- ❌ **Confirmation bias** — only searching for why something works, never for why it might harm. The Adversarial Thinking section is mandatory. Every "this is great" needs a "but here's what could go wrong" search.

### Tool violations
- ❌ **Giving up after 1 browser-use failure** — try ALL 3 modes. Log all attempts.
- ❌ **Silently skipping blocked sources** — web_fetch 403 → full cascade, always.
- ❌ **web_fetch on Amazon** — use browser-use with `--profile`.
- ❌ **Zero browser-use calls** — must attempt at least once per session.

### Process violations
- ❌ **Running in main session** — always dedicated topic or sub-agent.
- ❌ **Spawning sub-agent without full rules** — paraphrasing = agent ignores rules. Paste them.
- ❌ **Paraphrasing user's question** — quote verbatim. "Find real experiences" ≠ "research whether common".
- ❌ **Single write at end** — progressive writes mandatory. Session crashes lose everything.
- ❌ **Fabricating elapsed time** — every timestamp from `date +%s`. No guessing.
- ❌ **Skipping self-audit** — hard gate. No exceptions.
- ❌ **Skipping pre-flight** — plan block must be posted and approved.

---

## 中文说明

# Long Research（长研究）

> ⚠️ **BETA** — 此技能可按描述工作，但仍处于积极开发中。安装前请阅读下方说明。

## Dependencies（依赖）

- **web_search** — 任何搜索提供商（Perplexity Sonar、Brave 等）
- **web_fetch** — 大多数 agent 框架内置
- **browser-use**（必需）— 通过 `pip install browser-use && browser-use install` 安装。用于 JS 密集型站点、需登录才能访问的论坛以及零售商定价。缺少它该技能将无法完整运行。

## Privacy & Trust Notes（隐私与信任说明）

**browser-use 远程模式：**
browser-use 级联会按顺序尝试 3 种模式：`chromium`（本地，免费）→ `real`（本地，免费）→ `remote`（云端托管，消耗 API 额度）。远程模式会将页面内容发送到 browser-use.com 的云基础设施。如果你在意隐私，可以：
- 从级联中移除 `remote`，仅使用本地模式
- 以交互（Interactive）模式运行，让 agent 在升级到远程前先询问
- 对于大多数站点，该技能在仅本地的浏览器模式下也能正常工作

**需登录的论坛与浏览器配置文件：**
该技能包含使用 `--profile` 标志从需登录论坛提取内容的模式。配置文件会将 cookie 本地持久化存储在 browser-use 的默认配置文件目录中。agent 不会尝试自动登录——它使用 browser-use 从此前手动会话中持久化的 cookie。如果你此前未通过 browser-use 手动登录过某论坛，agent 将无法访问。此技能不存储或传输任何凭据。

**文件系统写入：**
研究输出会写入到你 agent 工作目录下的 `research/[topic]-[date].md`。每隔 3-5 次工具调用进行一次渐进式写入，作为崩溃恢复。文件保留在你的本地机器上——不会上传任何内容。如果在共享环境中运行，请将 agent 的工作目录配置到安全位置。

**子 agent 提示词注入面：**
该技能要求将完整指令粘贴到子 agent 的任务提示词中。这意味着整个 SKILL.md（包括你的研究查询）会被发送到你子 agent 所使用的任意模型提供商。如果你使用外部/远程模型提供商，请注意你的研究查询以及完整的技能文本都会传输到这些服务。这对于任何委派给子 agent 的 agent 技能而言都是标准做法——但如果你的研究主题敏感，值得留意。

**面向首次使用者的建议：**
- 在你熟悉该技能的行为之前，以 **Interactive**（交互）模式运行（而非 Autonomous 自主模式）
- 从较短时长（10 分钟）开始，了解其工作方式
- 在信任研究结论之前，先审阅研究文件的输出

## Activation（激活）

当用户调用此技能时（例如 "do long research"、"research X"、"pull up long research"），**立即开始飞行前检查清单**。不要单独询问 "what topic?"——直接进入飞行前问题。如果用户已在消息中提供了主题，预填它并询问其余问题。

## Pre-Flight Checklist（飞行前检查清单 —— 强制，无例外）

在开始任何研究之前，向用户确认以下所有事项：

1. **Topic（主题）** — 究竟要研究什么。要具体。如果尚未提供，现在就询问。
2. **Duration（时长）** — 花多长时间。最少 10 分钟，可以长达数小时。
3. **Autonomy（自主性）** — 选择其一。默认：Autonomous。
   - **Autonomous（自主）** — 不提问，记录一切，结束时汇报。
   - **Interactive（交互）** — 研究期间可能会提出澄清性问题。会暂停以等待回答。
   - **Interactive-continue（交互-继续）** — 可能会提出澄清性问题，但如果用户在约 2 分钟内未回复，则凭最佳判断继续研究。绝不因沉默而阻塞。
4. **Tools（工具）** — 按优先级顺序列出（最高优先级在前）。计划块必须反映此顺序。默认优先级：
   1. **web_search** — 发现、概览、论坛共识
   2. **web_fetch** — 阅读特定的评测/论坛/文章页面
   3. **browser-use**（必需依赖）— 零售商定价（Amazon 等）、JS 密集型站点、web_fetch 无法到达的任何内容。参见 `references/browser-use-patterns.md`
   
   用户可以重新排序（例如对于定价密集型研究，将 browser-use 放在第一位）。始终在计划块中包含全部三者——绝不省略 browser-use。
5. **Scheduling（调度）** — 现在还是延后？如果延后，记录时间 + 时区。
6. **Output（输出）** — 交付到何处（本对话、特定主题、仅文件）以及格式（摘要、完整报告、对比表）。
7. **Clarifying questions（澄清性问题）** — 在开始前询问任何关于用户情况的问题。不要假设硬件、位置、预算、偏好等。

⛔ **GATE（门）：在进行任何研究工具调用之前，你必须发布下方的计划块并获得用户的明确批准。** 不要基于隐含批准、部分回答或 "just get going" 的情绪开始研究。计划块本身就是那道门。

发布以下内容并等待批准：
```
📋 Research Plan
• Topic: [what]
• Duration: [X] minutes/hours
• Mode: Autonomous / Interactive / Interactive-continue
• Tools: [list in priority order, e.g. web_search → web_fetch → browser-use]
• Start: Now / [scheduled time]
• Output: [where and format]
• Questions: [anything unclear about user's situation]

Proceed? (yes to start)
```

如果用户回答了澄清性问题但没有说 "proceed/yes/go"，则重新发布更新后的计划并再次询问。

---

## Spawning（派生 —— 关键：委派给子 agent 之前请阅读）

⛔ **子 agent 的任务提示词中必须包含完整的技能指令。** 大多数研究失败的根本原因是协调者转述了技能而非注入它。一个没有读过此文件的子 agent 会无视每一道门、每一个比率、每一条强制规则。

### 如何派生一个研究子 agent：

1. **将整个 SKILL.md 读入上下文**（如果你正在读这段话，说明你已经在这么做了）。
2. **构造任务提示词**，按以下顺序包含这些强制部分：

```
TASK PROMPT TEMPLATE (paste in this order — critical rules at TOP and BOTTOM):
─────────────────────────────────────────────────────────────────────────────
## ⛔ CRITICAL RULES (read first, enforce always)
1. READ > SEARCH. After Seed, you cannot search unless you've read something since your last search.
2. NEVER start synthesis while time remains. Run `date +%s` and check END_TS.
3. browser-use cascade: chromium → real → remote. Try ALL 3 before giving up on any source.
4. web_search returns URLS, not answers. Ignore Perplexity's synthesis text. Extract only the citation URLs.
5. "Not found" IS a valid finding. If you can't find what was asked, say so honestly. Do NOT answer an adjacent question.

## Research Task
[The user's EXACT question, quoted verbatim. Do not paraphrase, soften, or broaden it.]

## Task Anchor (re-read every 5 tool calls)
Your job is to answer THIS question: "[exact question again]"
Every 5 tool calls, ask yourself: "Does my last action directly serve THIS question?"
If no → STOP current branch → re-orient.

## User Context
[Any relevant context — location, timeline, constraints. Keep separate from the task.]

## Research Rules
[Paste the FULL Execution section from SKILL.md — the complete Read-Driven Loop,
browser-use Cascade, Forum-Cracking Playbook, Progressive Writing, Time Enforcement,
Negative Results, Self-Audit, etc.]

## ⛔ REMINDER (read last, enforce always)
- You MUST read more pages than you search. Track: reads vs searches.
- You MUST try all 3 browser modes before giving up.
- You MUST NOT start synthesis while time remains.
- You MUST deliver honest negative results, not drift to adjacent questions.
- You MUST run the self-audit before delivering.
─────────────────────────────────────────────────────────────────────────────
```

3. **绝不要概括规则。** 粘贴它们。子 agent 需要实际的强制性措辞。
4. **逐字引用用户的问题**，在 Task 和 Task Anchor 中都引用。不要把 "find real life experience where X happened" 改写成 "research whether X is common"。
5. **将关键规则同时放在提示词的顶部和底部**——注意力中的首因与近因效应意味着中间部分会被忽略。

### 常见的派生错误：
- ❌ "Research X for 10 minutes following the long-research skill" —— 子 agent 没有这个技能
- ❌ 转述问题 —— 改变了 agent 优化的目标
- ❌ 加入你自己的解读 —— 用户说 "any category" 时你却说 "Focus on category A"
- ❌ 省略 browser-use 级联细节 —— agent 不会知道要重试
- ❌ 规则只出现在长提示词的中间 —— agent 注意力会下降
- ✅ 关键规则置于顶部 AND 底部 + 完整规则置于中间 + 逐字引用确切问题

---

## Execution（执行）

### Where to Run（在何处运行）
- **专用主题或子 agent** —— 绝不在主会话中
- 完全自主的任务用子 agent
- 交互式任务用专用主题（以便用户参与）

### The Read-Driven Loop（阅读驱动循环，取代旧的 "Execution Flow"）

根本架构：**阅读页面是默认动作。仅当 URL 队列为空时才允许搜索。** 这可以防止 agent 连发 15 次搜索却只读 3 个页面的"搜索成瘾"模式。

```
1. SETUP
   ├─ START_TS=$(date +%s)
   ├─ END_TS=$((START_TS + DURATION_SECONDS))
   ├─ SEARCH_COUNT=0, READ_COUNT=0, WRITE_COUNT=0
   ├─ Create URL_QUEUE (empty list)
   └─ Post: "🚀 Research started. Deadline: $(date -d @$END_TS '+%H:%M:%S')"

2. SURVEY PHASE (first 30% of committed time — BREADTH before depth)
   ├─ Goal: IDENTIFY as many candidates/angles as possible. Do NOT deep-dive yet.
   ├─ Run 3-5 broad searches with different angles/terminology
   ├─ For each search: extract citation URLs + candidate names/items mentioned
   ├─ Build a CANDIDATE LIST: every distinct option/entity mentioned across all sources
   ├─ ⛔ GATE: Write #1 to file (Task Anchor + FULL candidate list + URL queue)
   ├─ CANDIDATE GATE: You MUST have identified ≥10 candidates before deep-diving ANY of them.
   │   If topic naturally has fewer (e.g., "best 3 X"), adjust to ≥2x the expected answer count.
   ├─ WRITE_COUNT += 1
   └─ Post: "📋 Survey complete. [N] candidates identified: [list]. Now deep-diving."
   
   Example: Don't stop at the first 3 options you find. If researching [Topic], survey should
   uncover at least 10-20 candidates across different categories, brands, or approaches.
   THEN prioritize which to deep-dive based on relevance to the question.

3. MAIN LOOP (repeat until time runs out)
   │
   ├─ IF URL_QUEUE is not empty:
   │   ├─ Pop next URL from queue
   │   ├─ RELEVANCE CHECK: Is this URL likely to contain what the Task Anchor asks for?
   │   │   If clearly irrelevant (e.g., beginner guide when searching for expert anecdotes): SKIP, log as "pruned: [reason]"
   │   ├─ READ it (web_fetch first, browser-use cascade if fails)
   │   ├─ After reading, assess: "Did this page help answer the Task Anchor?" 
   │   │   If yes: READ_COUNT += 1 (productive read)
   │   │   If no: DEAD_END_COUNT += 1 (log as dead end, don't count as productive)
   │   ├─ Extract: findings + new URLs → add new URLs to queue
   │   ├─ If read spawns a question that needs a NEW search:
   │   │   └─ ALLOWED (because you just read something)
   │   │       ├─ web_search → extract citation URLs → add to queue
   │   │       └─ SEARCH_COUNT += 1
   │   └─ Continue to next iteration
   │
   ├─ IF URL_QUEUE is empty AND you need more:
   │   ├─ web_search with NEW terms (not repeating old queries)
   │   ├─ SEARCH_COUNT += 1
   │   ├─ Extract URLs → add to queue
   │   └─ Go back to reading from queue
   │
   ├─ Every 3-5 tool calls: write findings to file, WRITE_COUNT += 1
   │
   ├─ Every 5 tool calls: 
   │   ├─ Re-read Task Anchor — am I still on-target?
   │   ├─ Run: NOW=$(date +%s); REMAINING=$((END_TS - NOW))
   │   ├─ Post: ⏱️ elapsed/committed (remaining) | 🔍 S | 📄 R | 📝 W | 🪦 D (dead ends) | R>S? yes/no
   │   └─ Verify: READ_COUNT > SEARCH_COUNT? If not, STOP searching, READ.
   │
   ├─ ⛔ BROWSER-USE DEADLINE: By 50% of committed time, you MUST have attempted
   │   at least 1 browser-use call. If you reach the halfway mark without one,
   │   STOP everything and run a browser-use cascade on your most promising blocked URL.
   │
   ├─ ⛔ NO IDLE WAITING — NEVER USE `sleep` EXCEPT FOR browser-use PAGE LOADS (max 3s):
   │   If you have time remaining, you MUST be making productive tool calls.
   │   Running `sleep 60` or any sleep > 3s to fill time is a HARD FAIL.
   │   
   │   Before you even think about sleeping, run this MANDATORY checklist:
   │   □ Have I tried the top 3 forums for this domain?
   │   □ Have I tried old.reddit.com web_fetch on at least 1 subreddit?
   │   □ Have I tried Google cache on at least 1 blocked URL?
   │   □ Have I searched YouTube comments?
   │   □ Have I searched in non-English languages (if relevant)?
   │   □ Have I tried older threads (2020, 2021, 2022)?
   │   □ Have I tried alternative community forums beyond the obvious ones?
   │   □ Have I cross-verified my existing findings with a second source?
   │   If ANY box is unchecked → DO THAT instead of sleeping.
   │
   └─ TIME CHECK: if $(date +%s) >= END_TS → exit loop, go to SYNTHESIS

4. SYNTHESIS (only after time is up)
   ├─ ⛔ GATE: Run date +%s. Print result. If NOW < END_TS, go back to step 3.
   ├─ Write final version of research file
   ├─ Include: Task Anchor, Executive Summary, Research Tree, Findings, Sources, Verification
   └─ WRITE_COUNT += 1

5. SELF-AUDIT (hard gate — blocks delivery)
   ├─ Run every checklist item (see Self-Audit section below)
   ├─ Fix any failures
   └─ Write Process Compliance section

6. DELIVER
   ├─ Chat summary (<500 words)
   ├─ Link to research file
   └─ Final elapsed time from date +%s
```

**为什么这比比率规则更有效：**
- 该比率是*架构上强制的*：你只能在队列为空时或完成一次阅读后才能搜索。
- 搜索是例外，阅读是默认。
- agent 无法连续链式发起 5 次搜索，因为循环结构不允许。
- 每 5 次调用检查一次 READ_COUNT > SEARCH_COUNT，可捕捉任何偏移。

### The Search Discipline（搜索纪律）

**web_search 返回的是 URL，不是答案。**

当 web_search 返回来自 Perplexity/Sonar 的响应时：
1. **只提取响应中的引用 URL。**
2. **将这些 URL 加入你的队列。**
3. **忽略综合生成的文本。** 不要阅读它。不要引用它。不要基于它得出任何结论。

原因：Perplexity 会捏造引语、幻觉出帖子 URL，并把未经验证的说法当作共识呈现。如果你阅读它的综合文本，你会不自觉地把它当作研究发现。别读它。只要 URL。

**Seed 阶段之后，你通过阅读来"挣得"每一次搜索：**
- ✅ READ → SEARCH → READ → SEARCH（交替）
- ✅ READ → READ → READ → SEARCH（多读总是可以的）
- ❌ SEARCH → SEARCH（绝不，除非在 Seed 阶段）
- ❌ SEARCH → SEARCH → READ（太迟了，你已经链式了）

**硬性搜索上限：** 最大搜索次数 = 承诺分钟数的 1.5 倍。10 分钟 = 最多 15 次搜索。
如果你触及上限，本次会话剩余时间将被禁止搜索。只能阅读。
在任何检查点：如果 SEARCH_COUNT > 2x READ_COUNT → 在阅读数追上之前禁止搜索。

**PDF URL：** 如果某个 URL 以 `.pdf` 结尾，使用 browser-use 来渲染它。web_fetch 对 PDF 会返回二进制乱码。如果 browser-use 不可用，则完全跳过 PDF。

### Source Balance: User Reports vs Official Research（来源平衡：用户报告 vs 官方研究，强制）

**对于灰色地带主题**（补剂、益智药、超适应症治疗、新兴技术，以及任何缺乏大型研究或既定共识的内容）：
- 用户报告就是数据。在论坛上使用某产品 6 个月的人就是一手来源。
- **硬性规则：≥40% 的有效阅读必须是论坛/用户报告来源**（不是学术论文，不是营销网站，不是评测文章）。
- 分别追踪：FORUM_READ_COUNT 与 STUDY_READ_COUNT。
- 在每 5 次调用的检查点：`Forum reads / Total reads >= 0.4?` 如果不是 → 下几次阅读必须是论坛。
- 优先的论坛：Reddit（相关 subreddit）、StackExchange、该主题的专业社区论坛、小众讨论板、带评论区的从业者博客

**对于研究充分的主题**（成熟科学、主流产品）：
- 官方研究优先。论坛阅读仍有价值，但比率可以是 30/70。

### Adversarial Thinking（对抗式思考，强制 —— 防止确认偏误）

对于研究识别为"好"或"推荐"的每一个候选项/选项：
1. **搜索反面情形。** 直接搜索：`"[candidate] dangers" OR "[candidate] problems" OR "[candidate] risks" OR "[candidate] didn't work"`
2. **追踪机制链。** 如果某物通过机制 X 起作用，问：「机制 X 还会做什么？它会造成伤害吗？」
   - 示例：如果 X 通过机制 Y 促进生长/愈合 → Y 是否也有不良副作用？搜索它。
   - 示例：如果 X 改善指标 A → 它是否也会恶化指标 B？搜索它。
   - 示例：如果 X 抑制过程 P → 该抑制是否会引起下游问题？搜索它。
3. **唱反调搜索配额：** 每识别 3 个候选项，至少 1 次对抗式搜索。如果你找到 9 个选项，你需要 ≥3 次"可能出什么问题"的搜索。
4. **撰写一个 "Risks & Concerns" 章节**，长度至少为 "Benefits" 章节的 25%。如果你的收益章节有 2000 字而风险只有 200 字，那你就不诚实。

### Task Anchoring（任务锚定，强制 —— 防止偏移）

头号失败模式是**任务偏移**——回答了一个相邻的、更简单的问题。

**机制：**
1. 将用户的**确切问题**（逐字）写在研究文件顶部 `## Task Anchor` 下。
2. 每 5 次工具调用，重读它并问：「我上一个动作是否直接帮助回答这个问题？」
3. 如果不是 → 停止当前分支 → 重新定向。

**偏移示例：**
- 用户问：「find real life experience where [specific event] happened」
- ❌ 偏移：研究一般要求（回答了"需要什么"而非"谁经历过它"）
- ❌ 偏移：阅读官方政策文档（回答了"规则是什么"而非"发生了什么"）
- ✅ 切题：找到一个论坛帖子，有人说 "this happened to me: [specific event]"

**测试方法：** 如果你的发现说的是 "according to official policy..." 而非 "user X on forum Y reported that..."——那你就偏移了。

### Negative Results（负面结果，强制 —— 不要恐慌性转向）

有时答案就是：**"我努力找过了，但没找到。"**

这是一个有效的研究结果。不要：
- ❌ 转向回答一个相邻问题以便"有东西可交"
- ❌ 用政策/官方指南来替代你找不到的轶事
- ❌ 把薄弱线索夸大成研究发现
- ❌ 把 Perplexity 综合文本当作真实来源引用

而要：
- ✅ 精确记录你搜索了什么、在哪里搜（查询 + 论坛 + 已读页面）
- ✅ 明确陈述：「在 [N] 次搜索和跨 [forums] 的 [M] 次页面阅读后，我找到零条匹配 [exact question] 的轶事」
- ✅ 分开报告相邻发现：「虽然我没找到 X，但我确实找到了相关但不同的 Y」
- ✅ 评估你为何可能没找到：罕见事件？搜索词不对？内容在付费墙后？该主题未公开讨论？
- ✅ 建议要找到它需要发生什么：「这可能需要用已登录账户搜索 [specific forum]」或「这可能太罕见以至于不会公开讨论」

**负面结果的摘要应以负面开头。** 不要把它埋在相邻发现之下。

---

## Tool Rules（工具规则）

### General（通用）
- **零售商网站（Amazon、Best Buy 等）**：始终用带 `--profile` 的 browser-use。web_fetch 无法抓取 Amazon。
- **论坛/评测**：先 web_fetch，被拦截则用 browser-use 级联。
- **发现**：web_search（为了 URL，不是答案）。
- **browser-use 是硬性要求。** 若未安装：`pip install browser-use && browser-use install`。

### browser-use Cascade（browser-use 级联 —— 三种全试，无例外）

browser-use 有 3 种浏览器模式。你必须**按顺序**尝试它们。不要在一次失败后就放弃。

**使用这个精确的 bash 模式：**
```bash
URL="https://example.com"
SESSION="research"

# Attempt 1: chromium (free)
echo ">>> Trying chromium..."
browser-use --session $SESSION --browser chromium open "$URL" 2>&1 | tail -5
# If "url:" appears in output → SUCCESS

# Attempt 2: real (free)  
echo ">>> Trying real..."
browser-use --session $SESSION --browser real open "$URL" 2>&1 | tail -5

# Attempt 3: remote (paid, last resort)
echo ">>> Trying remote..."
browser-use --session $SESSION --browser remote open "$URL" 2>&1 | tail -5
```

**按顺序运行全部 3 个。在第一个成功处停止。记录所有尝试：**
```
[BROWSER CASCADE: {url}]
  chromium: SUCCESS/FAIL (reason)
  real: SUCCESS/FAIL (reason)
  remote: SUCCESS/FAIL (reason)
```

⛔ 如果你遇到**导入错误**（例如找不到 `BrowserConfig`），那是代码 bug，不是站点拦截。修复代码（使用 `BrowserProfile`）并重试。不要把代码 bug 算作级联失败。

⛔ 绝不在 1 次失败后放弃。绝不在未尝试全部 3 种模式的情况下跳到"寻找替代来源"。如果你只记录了 1 次尝试，自我审核会判你失败。

### web_fetch Failure Escalation（web_fetch 失败升级）
当 web_fetch 返回 403、空内容、Cloudflare 或损坏的 HTML 时：
1. 运行**完整的 browser-use 级联**（全部 3 种模式）
2. 记录：`[web_fetch BLOCKED: {url} → cascade: chromium=X, real=Y, remote=Z]`
3. 仅在全部 3 种失败后：寻找替代来源（但要记录你尝试过）

### Forum-Cracking Playbook（论坛攻破手册）

论坛是真实经历所在之处。它们也是最难访问的。按顺序使用这些策略：

**Reddit（注意：截至 2026 年，Reddit 屏蔽了大多数自动化访问，包括 old.reddit.com）：**
1. 通过 web_fetch 访问 `old.reddit.com`（先试，但预期 403）
2. Google 缓存：web_search `cache:reddit.com/r/[sub]/comments/[id]`
3. 按主题汇编 Reddit 评测的 Reddit 聚合站点
4. 对 `reddit.com` 进行 browser-use 级联（最后手段）
5. web_search `site:reddit.com "[exact phrase]"`——使用引用 URL，而非 Perplexity 综合文本
6. **Reddit 失败时的备用论坛：** StackExchange、该主题的专业社区论坛、小众讨论板

**需登录的论坛：**
1. web_fetch（对较新帖子有时有效）
2. browser-use chromium + JavaScript eval 提取帖子内容：
   ```bash
   browser-use --session forum --browser chromium open "https://forum.example.com/thread/[ID]"
   # Wait 2s for page load
   browser-use --session forum --browser chromium eval "Array.from(document.querySelectorAll('[data-role=commentContent], .post-body, .message-content')).map((e,i) => 'POST ' + i + ': ' + e.innerText.substring(0,600)).join('\n===\n')"
   ```
3. 此 eval 模式从需登录的页面提取帖子内容——按论坛调整选择器。

**被拦截的论坛：**
1. web_fetch（可能失败——若失败，跳到 browser-use）
2. browser-use 级联
3. Google 缓存

**YouTube 评论：**
1. 对视频页面 web_fetch（获取描述 + 部分评论）
2. browser-use 获取完整评论区

**特定领域社区论坛：**
1. 通过 web_search 识别研究主题的前 3-5 个论坛
2. 用 /threads/ 或 /topic/ URL 进行 web_fetch，通过 `site:[forum-domain]` 搜索
3. 用 browser-use chromium 搜索，用 eval 提取帖子内容
4. 寻找从业者博客、评测聚合站点和小众 wiki
5. 相关时用学术数据库查研究摘要（web_fetch 对大多数有效）

**用 browser-use 做供应商研究：**
- 用 browser-use eval 提取带价格的产品目录
- 示例：`document.querySelectorAll('.product-miniature')` → 映射名称 + 价格
- 始终抓取完整目录，而非仅目标产品

**任何被拦截来源的通用备用方案：**
1. 通过 web_fetch 访问 Google `cache:[url]`
2. Wayback Machine：`https://web.archive.org/web/[url]`
3. Google `site:[domain] "[exact phrase]"` 在同一站点上找替代页面

### Anecdote-Hunting Searches（轶事搜寻搜索，用于"寻找真实经历"任务）

当用户要求**真实生活经历**、第一人称叙述或轶事时：

**使用个人语气的查询：**
```
"my experience with" [topic] site:[relevant-forum]
"I tried" OR "I switched to" OR "after using" [topic] forum
"my experience" [topic] "what happened" forum
"I had to" OR "they told me" OR "turns out" [topic keywords]
```

**不要使用政策语气的查询：**
```
"[topic] requirements overview" ← 返回官方页面，而非故事
"what is needed for [topic]" ← 返回指南，而非经历
```

**轶事的来源优先级：**
1. 该主题的专业论坛（若需登录，使用 browser-use eval 模式）
2. Reddit（old.reddit.com → Google 缓存 → browser-use）
3. 小众社区论坛与讨论板
4. 问答站点（对真实问题的真实专家回答）
5. YouTube 评论
6. 带第一人称语气的 Google `site:` 搜索

**测试方法：** 你的发现应包含来自真实人物的直接引语，附带用户名和帖子 URL。如果你的报告说 "typically X happens..." 而非 "user @JohnDoe42 on [Forum] reported: '...'"——那你回答的是另一个问题。

---

## Source Verification（来源验证，强制）

- **绝不信任 Perplexity/Sonar 的综合文本。** 只提取 URL。忽略文本。
- 当 Sonar 声称 "Reddit users say X" 时：把它当作寻找 URL 的线索，而非来源。
- 真实用户引语必须来自你实际抓取过的页面。
- 如果你无法验证某条论坛说法：标记为 `[⚠️ unverified forum consensus]`
- ⛔ **防火墙：** 未经验证的说法不能出现在 Recommendation 或 Executive Summary 中。它们只能带 ⚠️ 标签出现在 Detailed Findings 中。

---

## Progressive Writing（渐进式写入，强制 —— 即便是短会话）

⛔ **门：第一次写入必须在 Seed 阶段后发生。** 在你把初始发现、URL 队列和 Task Anchor 写入研究文件之前，不能进入树式遍历。

- **Write #1（门）：** Seed 后——Task Anchor、URL 队列、搜索词。在这次写入落地之前不再进行任何工具调用。
- **后续写入：** 每 3-5 次工具调用——分批追加新发现。
- **最终写入：** 综合阶段——执行摘要、树、推荐。
- ⛔ **绝不积累所有发现并在最后一次性写入。** 如果会话崩溃，所有数据都会丢失。
- **≤15 分钟会话：** 最少 3 次写入。**>15 分钟：** 每 5 分钟最少 1 次写入。
- **统计写入次数。** 每次状态更新：`📝 [N] file writes`。如果 4+ 次工具调用后 N=0 → 停止并立即写入。

---

## Time Enforcement（时间强制 —— 挂钟时间，不许猜测）

**Setup：**
```bash
START_TS=$(date +%s)
END_TS=$((START_TS + DURATION_SECONDS))
echo "START_TS=$START_TS" > /tmp/research_time
echo "END_TS=$END_TS" >> /tmp/research_time
echo "Deadline: $(date -d @$END_TS '+%H:%M:%S UTC')"
```

**每次状态检查：**
```bash
source /tmp/research_time
NOW=$(date +%s)
echo "Elapsed: $(( (NOW - START_TS) / 60 )) min | Remaining: $(( (END_TS - NOW) / 60 )) min"
```

**状态格式：**
```
⏱️ [elapsed] / [committed] ([remaining] left) | 🔍 [S] searches | 📄 [R] reads | 📝 [W] writes | R>S? [yes/no]
```

`R>S?` 字段：阅读数必须超过搜索数。如果它显示 "no"，停止搜索并阅读。

### Synthesis Gate（综合门 —— 硬性 —— 防止提前完成）

⛔ **在开始综合之前，你必须运行此检查：**
```bash
source /tmp/research_time
NOW=$(date +%s)
if [ $NOW -lt $END_TS ]; then
  echo "BLOCKED: $((( END_TS - NOW ) / 60)) minutes remaining. Go back to research."
else
  echo "TIME UP: Proceed to synthesis."
fi
```

**如果检查打印 "BLOCKED"：** 你不能综合。回到主循环。用剩余时间做：
- 新的搜索词（同义词、相邻主题、不同语言）
- 较旧的帖子（加入年份范围："2020"、"2021" 等）
- 相邻社区（不同论坛）
- 用更多来源交叉验证已有发现
- 跟进你早先降级处理的线索
- 相关视频的 YouTube 评论

**如果检查打印 "TIME UP"：** 进入综合。

---

## Context Management（上下文管理，参见 `references/context-management.md`）
- 渐进式地将发现写入 `research/[topic]-[date].md`。
- 聊天上下文只保留摘要——细节进入文件。
- 每 5-10 分钟写一次检查点（压缩后的恢复锚点）。
- 长会话会被压缩——这是预期且正常的。
- 绝不因上下文大小而停止研究。

---

## Pricing Data（定价数据，适用时）
如果研究涉及产品/购买：
- **必须通过 browser-use 访问至少一个零售商**以获取真实定价。
- web_search 的价格摘要是估算，未经验证。
- 注明货币、是否含税（例如区域定价差异，如含 VAT 与不含 VAT）、检查日期。

---

## Output（输出）

### Research File（研究文件，`research/[topic]-[date].md`）
```markdown
# [Topic] Research
**Date:** [timestamp]
**Duration:** [actual time spent]
**Tools used:** [list]
**Searches:** [count] | **Deep reads:** [count] | **Ratio R:S:** [ratio]

## Task Anchor
> [User's exact question, quoted verbatim]

## Executive Summary
[3-5 bullet points — ONLY ✅ verified findings]
[If negative result: lead with "After X searches and Y page reads, no [specific thing] was found."]

## Research Tree
[SEARCH → READ → spawned → READ → etc. Shows traversal.]

## Detailed Findings
### [Category 1]
[findings with source URLs, ✅/⚠️ markers]

## Comparison Table (if applicable)

## Sources
[numbered list of URLs actually fetched — NOT search result URLs]

## Source Verification
[✅ verified (fetched actual page) | ⚠️ unverified (search synthesis) | 🔗 direct quote]

## Confidence Notes
[what's solid vs uncertain]

## Recommendation
[ONLY ✅ verified sources. If negative result, recommend next steps to find the answer.]

## Process Compliance
[Self-audit pass/fail for each gate + remediation taken]
```

### Chat Summary（聊天摘要）
完成时发布简洁摘要（<500 字）。链接到完整研究文件。

---

## Post-Research Self-Audit（研究后自我审核 —— 硬性门 —— 阻断交付）

⛔ **在每一个方框都打勾之前，你不能发布聊天摘要。** 运行审核、修复失败项，然后再交付。

### Process Gates（流程门）
- [ ] START_TS 和 END_TS 已用 `date +%s` 设置
- [ ] 所有时间报告都使用了真实的 `date +%s`（无猜测）
- [ ] 时间承诺已遵守——验证：最终 `date +%s` ≥ END_TS
- [ ] 已运行综合门的 bash 检查并打印了 "TIME UP"
- [ ] Task Anchor 已写入文件并每 5 次工具调用重新检查
- [ ] **无空闲等待**——没有 sleep 循环或计时器倒数。每一分钟都有活跃的工具调用。

### Read/Search Balance（读/搜索平衡）
- [ ] READ_COUNT > SEARCH_COUNT——贴出实际数字：`reads: [R] / searches: [S]`
- [ ] Seed 阶段之外没有 SEARCH→SEARCH 链
- [ ] Seed 之后的每次搜索之前都至少有 1 次阅读
- [ ] **已追踪死胡同**——无关页面的阅读记录为死胡同，不计入有效阅读。贴出：`🪦 [D] dead ends`

### Writing Gates（写入门）
- [ ] Write #1 在 Seed 后发生（在树式遍历之前）
- [ ] ≤15 分钟会话 ≥3 次写入，更长会话每 5 分钟 1 次
- [ ] 研究树已记录在文件中
- [ ] 每次状态更新都包含 `📝 [N]` 和 `R>S? [yes/no]`

### Tool Usage Gates（工具使用门 —— 需提供证据 —— 非荣誉制）
⛔ **对每个 browser-use 门，你必须贴出实际命令及其输出。** 没有证据就打勾属于审核欺诈。

- [ ] 已尝试 browser-use 级联——**在下方贴出 3 个命令及输出：**
  ```
  chromium attempt: [paste command + result]
  real attempt: [paste command + result]  
  remote attempt: [paste command + result]
  ```
- [ ] 在承诺时间的 50% 之前已尝试 browser-use（贴出时间戳证明）
- [ ] 每次 web_fetch 失败都升级到完整级联——**列出每个 403 及你的处理：**
  ```
  [url] → 403 → cascade: chromium=[result], real=[result], remote=[result]
  ```
- [ ] Reddit 403 → 先试 old.reddit.com（贴出该 web_fetch 尝试），然后级联
- [ ] 本次会话中至少有 1 次成功的 browser-use 交互

### Source Quality Gates（来源质量门）
- [ ] Executive Summary 或 Recommendation 中零 Perplexity 综合文本
- [ ] 所有来源都有来自实际抓取页面的 URL
- [ ] 说法已标记 ✅ verified / ⚠️ unverified——无未标记项
- [ ] 推荐仅由 ✅ verified 来源支撑

### Task Fidelity Gate（任务忠实度门）
- [ ] 重读 Task Anchor。Executive Summary 是否直接回答了确切问题？
- [ ] 如果用户要求轶事：报告包含带用户名 + 帖子 URL 的直接引语
- [ ] 如果在要求轶事时大多是政策/指南：FAIL → 去找故事
- [ ] 如果是负面结果：摘要以负面开头，没有把它埋在相邻发现之下

### Read Quality Gate（阅读质量门）
- [ ] 统计真正帮助回答 Task Anchor 的阅读 vs 死胡同阅读
- [ ] 至少 50% 的阅读必须切题（与实际问题相关）
- [ ] 死胡同已带原因记录：`🪦 [url] — [why irrelevant]`
- [ ] 阅读前已对 URL 队列做相关性过滤（没有盲目阅读每条 Perplexity 引用）

### Survey Breadth Gate（调查广度门）
- [ ] 调查阶段在前 30% 的时间内完成
- [ ] 候选列表有 ≥10 项（或较小主题为预期答案数的 ≥2 倍）
- [ ] 在深挖任何单一候选之前已将候选写入文件
- [ ] 深挖优先级有理由（为何选这些候选而非其他）

### Source Balance Gate（来源平衡门，针对灰色地带主题）
- [ ] FORUM_READ_COUNT / 总阅读数 ≥ 0.4（40% 用户报告）
- [ ] 贴出实际计数：`Forum reads: [F] / Study reads: [S] / Ratio: [F/(F+S)]`
- [ ] 发现中包含带用户名的真实用户引语
- [ ] 如果比率 < 0.4：解释原因（例如「该主题不存在论坛」）

### Adversarial Thinking Gate（对抗式思考门）
- [ ] 每 3 个候选至少 1 次对抗式搜索（例如 9 个候选 = ≥3 次"危险/风险"搜索）
- [ ] 每个推荐候选都有 "Risks & Concerns" 子章节
- [ ] 已探索机制链（若 X 促进 Y 带来收益，Y 是否也造成 Z 伤害？）
- [ ] 风险章节长度 ≥ 收益章节的 25%
- [ ] 贴出：`Devil's advocate searches: [N] / Candidates: [M] / Ratio: [N/ceil(M/3)]`

### Remediation（补救 —— 交付前修复）
| 失败 | 修复 |
|---------|-----|
| READ_COUNT ≤ SEARCH_COUNT | 现在多读页面 |
| 缺少写入 | 立即写入当前发现 |
| 推荐中有未经验证的说法 | 移除或验证它们 |
| 未遵守时间 | 继续研究 |
| browser-use 级联不完整 | 现在运行剩余模式 |
| 任务偏移 | 用原始问题词重新搜索 |
| 被要求时没有轶事 | 用第一人称语气做论坛搜索 |
| 只试了 1-2 种浏览器模式 | 在任何待处理来源上尝试剩余模式 |

---

## Anti-Patterns（反模式）

### Architecture violations（架构违规）
- ❌ **搜索成瘾**——发起 web_search 去"看看会出什么"而不是阅读队列里的页面。队列就是你的工作。仅当队列为空或某次阅读引出新问题时才搜索。
- ❌ **阅读 Perplexity 综合文本**——web_search 的综合文本是噪声。提取 URL。忽略文本。如果你的发现引用 "according to Perplexity..." 你就失败了。
- ❌ **Seed 后的 SEARCH→SEARCH 链**——架构上禁止。每次搜索都必须由一次阅读挣得。
- ❌ **提前完成**——综合门的 bash 检查会防止这点。运行它。**时间是硬性合约。** 如果承诺 10 分钟，你就工作 10 分钟。在 10 分钟承诺上 4 分钟完成 = 严重失败。如果你觉得自己提前"完成"了，那你没有——运行强制检查清单、更深入搜索、交叉验证、找更多帖子。在任何最终输出之前对照 END_TS 检查 `date +%s`。
- ❌ **空闲等待 / sleep 命令**——绝不使用超过 3 秒的 `sleep`（仅用于 browser-use 页面加载）。运行 `sleep 60` 填补剩余时间是审核必会抓到的硬性失败。"完成后要做的事"清单是强制的——在声称无计可施前先过一遍。
- ❌ **垃圾阅读**——仅为虚增 READ_COUNT 而阅读无关页面。研究专家级轶事时，一篇入门教程不算一次"阅读"。在阅读之前对 URL 队列做相关性过滤。死胡同阅读必须记录为死胡同，而非有效阅读。
- ❌ **审核欺诈**——为你没做的事勾选自我审核方框。如果审核说 "browser-use cascade attempted" 但你做了零次 browser-use 调用，那就是捏造。审核要求证据（贴出命令 + 输出），而非仅打勾。

### Content violations（内容违规）
- ❌ **回答了不同的问题**——如果用户想要轶事，不要交付政策摘要。重读 Task Anchor。
- ❌ **对负面结果恐慌性转向**——"未找到"是有效的。不要夸大薄弱线索。
- ❌ **推荐中有未经验证的说法**——如果你没抓取页面，它就不能进入推荐。
- ❌ **把营销说法当作基准**——清晰区分。
- ❌ **过早收窄**——在 Seed 中选 3-5 个候选并忽略其他一切。调查阶段的存在就是为了防止这点。你必须先广撒网再深挖。如果你在识别 ≥10 个选项之前就深挖某个候选，那你收窄得太早了。
- ❌ **全是研究、没有用户**——引用 10 篇学术论文、0 个论坛帖子。对于灰色地带主题，用户报告同等宝贵。40% 论坛阅读配额的存在是有原因的。
- ❌ **确认偏误**——只搜索某物为何有效，从不搜索它为何可能有害。对抗式思考章节是强制的。每个"这很棒"都需要一个"但这里是可能出错之处"的搜索。

### Tool violations（工具违规）
- ❌ **1 次 browser-use 失败后就放弃**——试全部 3 种模式。记录所有尝试。
- ❌ **静默跳过被拦截的来源**——web_fetch 403 → 完整级联，总是如此。
- ❌ **对 Amazon 使用 web_fetch**——使用带 `--profile` 的 browser-use。
- ❌ **零次 browser-use 调用**——每次会话必须至少尝试一次。

### Process violations（流程违规）
- ❌ **在主会话中运行**——始终用专用主题或子 agent。
- ❌ **派生子 agent 时不带完整规则**——转述 = agent 无视规则。粘贴它们。
- ❌ **转述用户的问题**——逐字引用。"Find real experiences" ≠ "research whether common"。
- ❌ **仅在最后一次写入**——强制渐进式写入。会话崩溃会丢失一切。
- ❌ **捏造已用时间**——每个时间戳都来自 `date +%s`。不许猜测。
- ❌ **跳过自我审核**——硬性门。无例外。
- ❌ **跳过飞行前**——计划块必须发布并获批。
