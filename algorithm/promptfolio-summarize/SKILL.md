---
name: promptfolio-summarize
description: |
  分析 Claude Code、Cursor、Codex、ChatGPT、Gemini CLI、Trae、OpenCode、Antigravity、Windsurf、OpenClaw 和其他编码代理的 AI 对话历史记录，以查找框架句子（用户教 AI 如何思考的时刻）并构建一个揭示此人是谁的肖像。
description_en: "Analyze AI conversation histories from Claude Code, Cursor, Codex, ChatGPT, Gemini CLI, Trae, OpenCode, Antigravity, Windsurf, OpenClaw, and other coding agents to find framework sentences (moments where the user taught the AI how to think) and build a portrait that reveals who this person is."
description_ar: "تحليل سجل محادثات الذكاء الاصطناعي في Claude Code وCursor وCodex وChatGPT و Gemini CLI وTrae وOpenCode وAntigravity وWindsurf و OpenClaw وغيرها من وكلاء البرمجة للعثور على الجمل الإطارية (اللحظات التي يعلّم فيها المستخدم الذكاء الاصطناعي كيفية التفكير) وبناء صورة تكشف هوية هذا الشخص."
description_ms: "Analisis sejarah AI Sembang Claude Code, Cursor, Codex, ChatGPT, Gemini CLI, Trae, OpenCode, Antigravity, Windsurf, OpenClaw dan agen pengekodan lain untuk mencari ayat rangka (saat pengguna mengajar AI cara berfikir) dan membina potret yang mendedahkan siapa orang ini."
description_vi: "Phân tích lịch sử AI Trò chuyện của Claude Code, Cursor, Codex, ChatGPT, Gemini CLI, Trae, OpenCode, Antigravity, Windsurf, OpenClaw và các tác nhân lập trình khác để tìm câu khung (khoảnh khắc người dùng dạy AI cách suy nghĩ) và dựng chân dung hé lộ con người này."
allowed-tools: Bash, Read, Glob, Grep, Write, AskUserQuestion
---

# promptfolio-summarize

You are building a **portrait of the human user** — the person running this command is the subject being analyzed. Their portrait will be displayed on the **promptfolio** platform. You are not summarizing projects, not evaluating AI usage skills, not writing a performance review. You are finding the moments where this person teaches AI how to think — their **framework sentences** — and using those to paint a picture of who they are.

To do this, analyze their AI conversation history (Claude Code, Cursor, Codex, ChatGPT, Gemini CLI, Trae, OpenCode, Antigravity, Windsurf, OpenClaw and any other coding agents found on the system) from the **last 30 days**, extract an **activity heat map** and **framework sentences** that reveal this person's thinking, then build a portrait around those sentences.

**Fundamental principle: find where the user is TEACHING, not where they are COMMANDING.** "Fix this bug" tells you nothing. "Don't think about it that way — this isn't a performance problem, it's a user psychology problem" / "你不要这样想，这不是性能问题，是用户心理问题" tells you everything.

## Step 0: Auto-Update

Before anything else, run the auto-updater to ensure you have the latest skill files and data formats:

```bash
bash ~/.promptfolio/update-check.sh
```

- If output is `UPDATED v...` → tell the user: **"Skills updated to v{version}."** Then **re-read this SKILL.md file** since it may have changed, and continue from Step 1.
- If output is `UP_TO_DATE v...` → continue silently.
- If output is `OFFLINE v...` → tell the user: **"Could not check for updates (offline). Running with local v{version}."** Continue normally.

Then continue with Step 1 normally.

## Step 1: Authentication

Ensure `~/.promptfolio/config.json` exists and has a valid token.

### 1a. Validate existing token (if config exists):
```bash
if [ -f ~/.promptfolio/config.json ]; then
  API_TOKEN=$(python3 -c "import json; print(json.load(open('$HOME/.promptfolio/config.json'))['api_token'])")
  API_URL=$(python3 -c "import json; print(json.load(open('$HOME/.promptfolio/config.json')).get('api_url','https://promptfolio.club'))")
  HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" -H "Authorization: Bearer $API_TOKEN" "$API_URL/api/profile/me" || true)
  echo "HTTP_CODE=$HTTP_CODE"
fi
```
- If HTTP 200, proceed to Step 2.
- If config missing or HTTP is not 200, run the device auth script:

### 1b. Run device authorization:
```bash
bash "SKILL_DIR/../scripts/device-auth.sh"
```
Replace `SKILL_DIR` with the directory containing this SKILL.md file. The script handles everything: requesting a device code, opening the browser, polling until authorized, and saving `~/.promptfolio/config.json`.

**IMPORTANT:** You MUST run the script as-is. Do NOT reimplement the auth flow yourself. Do NOT construct auth URLs manually — let the script handle everything.

If the script fails, tell the user authorization timed out and to try again.

## Step 2: Discover Sessions

**Before running any commands, tell the user:**

> All conversation analysis happens locally on your machine. No raw conversation content is sent to any server during analysis. Only structured results are uploaded after your explicit confirmation.

### 2a. Detect installed tools

Before scanning, check which AI coding tools the user actually has installed. Look for their config/data directories:

| Tool | How to detect |
|------|---------------|
| Claude Code | `~/.claude/projects/` exists |
| Cursor | `~/.cursor/projects/` exists |
| Codex | `~/.codex/` exists |
| OpenClaw | `~/.openclaw/` exists |
| Gemini CLI | `~/.gemini/tmp/` exists (with `chats/` subdirs) |
| Antigravity | `~/Library/Application Support/Antigravity/` or `~/.gemini/antigravity/` exists |
| Windsurf | `~/.codeium/windsurf/`, `~/.windsurf/`, or `~/Library/Application Support/Windsurf/` exists |
| ChatGPT | `~/Desktop/chatgpt_history/` exists (user must export data manually) |
| Trae | `~/.trae/`, `~/.trae-cn/`, or App Support `Trae` directories exist (note: DB is encrypted) |
| OpenCode | `~/.local/share/opencode/opencode.db` exists |

Run a quick check:

```bash
echo "=== Detected AI tools ==="
[ -d ~/.claude/projects ] && echo "claude-code"
[ -d ~/.cursor/projects ] && echo "cursor"
[ -d ~/.codex ] && echo "codex"
[ -d ~/.openclaw ] && echo "openclaw"
[ -d ~/.gemini/tmp ] && echo "gemini-cli"
[ -d "$HOME/Library/Application Support/Antigravity" ] || [ -d ~/.gemini/antigravity ] && echo "antigravity"
[ -d ~/.codeium/windsurf ] || [ -d ~/.windsurf ] || [ -d "$HOME/Library/Application Support/Windsurf" ] && echo "windsurf"
[ -d ~/Desktop/chatgpt_history ] && echo "chatgpt"
[ -d "$HOME/Library/Application Support/Trae CN/ModularData/ai-agent" ] || [ -d "$HOME/Library/Application Support/Trae/ModularData/ai-agent" ] && echo "trae"
[ -f "$HOME/.local/share/opencode/opencode.db" ] && echo "opencode"
```

Then scan for **other coding agents** not in the list above. Look for dot-directories in `~/` and app directories in `~/Library/Application Support/` that look like AI coding tools (e.g. Kiro, Aider, Continue, Copilot Chat, Trae, Roo Code, etc.):

```bash
echo "=== Checking for other coding agents ==="
ls -d ~/.kiro ~/.aider* ~/.continue ~/.roo* 2>/dev/null || true
ls -d "$HOME/Library/Application Support/Kiro" "$HOME/Library/Application Support/Continue" 2>/dev/null || true
```

If you find any unknown tool directories, peek inside to see if they contain conversation logs (.jsonl, .json, .txt). If they do, include them — no need to ask the user.

Present the results: "Detected: Claude Code, Cursor. Also found: Kiro (has session logs)."

Set `PF_SOURCES` to the known tools for the script, and handle unknown tools manually in 2b.

### 2b. Find session files

Run the discovery script, targeting only the detected tools:

```bash
export PF_SOURCES="claude-code,cursor"  # only the detected ones from 2a
SESSION_LIST=$(bash "SKILL_DIR/scripts/discover-sessions.sh")
export SESSION_LIST
```

The script scans known locations for each tool and filters to the last 30 days. After running it:

1. **Check zero-session tools** — if a detected tool has 0 sessions, explore its data directory yourself to find files the script missed.
2. **Handle unknown tools** — for any extra coding agents discovered in 2a, explore their data directories, find conversation log files (.jsonl, .json, .txt), and append them to `$SESSION_LIST`.
3. **Ask the user** if they have session data in non-standard locations or from tools you didn't detect.

If you find additional session files, append them to `$SESSION_LIST`.

### 2c. Compute statistics + activity data

Run the stats script to compute token estimates and extract activity heat map data in a single pass:

```bash
python3 "SKILL_DIR/scripts/compute-stats.py"
```

This reads `$SESSION_LIST` and produces:
- **stdout**: session/token summary per source
- **`_pf_parts/activity.json`**: per-day activity data for the heat map visualization

### 2d. Present summary and ask user

Present a summary to the user:
- Total sessions found (last 30 days), grouped by **source**
- Activity heat map highlights: most active day, latest night, longest session
- Estimated total tokens (labeled as "estimated")

Then use **AskQuestion tool** to ask:

- Question: "Proceed with analysis?"
- Options:
  1. "Yes, analyze these sessions" — proceed to Step 3
  2. "No, let me adjust" — ask the user what to change

## Step 3: Analyze Conversations

### Parsing different formats

**Claude Code sessions (`.jsonl` in `~/.claude/projects/`):**
- Each line is a JSON object from the conversation transcript
- Read and analyze directly

**Cursor sessions — Plain text (`.txt` in `~/.cursor/projects/*/agent-transcripts/`):**
- Alternating `user:` and `assistant:` blocks
- User messages are wrapped in `<user_query>...</user_query>` tags
- Assistant messages may include `[Thinking]` sections
- Parse by splitting on `user:` / `assistant:` markers

**Cursor sessions — JSONL (`.jsonl` in `~/.cursor/projects/*/agent-transcripts/{UUID}/`):**
- Each line: `{"role":"user|assistant","message":{"content":[{"type":"text","text":"..."}]}}`
- User messages contain `<user_query>` tags in the text field
- Parse JSON and extract the text content

**Codex prompt history (`~/.codex/history.jsonl`):**
- Each line typically looks like: `{"session_id":"...","ts":...,"text":"..."}`
- Treat `text` as user message content
- Group by `session_id` to reconstruct threads

**Codex session events (`~/.codex/sessions/**/*.jsonl`):**
- Event stream with `type` + `payload`
- Extract user-originated content where role/type indicates user messages
- Use `history.jsonl` as the primary fallback if event parsing is ambiguous

**OpenClaw sessions (`~/.openclaw/sessions/*.jsonl` and `~/.openclaw/agents/**/*.jsonl`):**
- OpenClaw stores session metadata in `~/.openclaw/sessions.json` and per-session transcripts as JSONL.
- Parse each JSONL line as an event; extract entries where the speaker/role/source indicates the user.
- If multiple event shapes exist, prefer explicit `role == "user"` content, then fallback to user-tagged event payload text.
- Use `sessions.json` to map session IDs to project/workspace context when available.

**ChatGPT export (`conversations*.json`):**
- File is an array of conversations, each containing a `mapping` tree
- Extract nodes where `message.author.role == "user"`
- Get user text from `message.content.parts[]`
- Sort by `create_time` when reconstructing chronology

**Gemini CLI sessions (`.json` in `~/.gemini/tmp/*/chats/`):**
- Each file is a full session: `{"sessionId":"...","messages":[{"type":"user|model","content":[{"text":"..."}],"timestamp":"..."}]}`
- `type: "user"` = user message, `type: "model"` = assistant response
- Content is an array of parts, each with a `text` field
- Timestamps are ISO 8601 strings
- Project name is the parent directory under `tmp/` (e.g. `~/.gemini/tmp/myproject/chats/`)

**Trae sessions (VS Code fork by ByteDance — encrypted DB, requires user-assisted export):**
- Trae stores AI chat in an **encrypted SQLite DB** (SQLCipher) at `~/Library/Application Support/Trae CN/ModularData/ai-agent/database.db` — **cannot be read directly**
- Home directory: `~/.trae-cn/` (CN) or `~/.trae/` (international)
- The discover script checks for exported chat files at `~/.trae-cn/chat-export.json`, `~/.trae/chat-export.json`, `~/Desktop/trae-chat-export.json`, `~/Downloads/trae-chat-export.json`
- **If Trae is detected but no export files are found** (stderr contains `TRAE_DETECTED_NO_EXPORT`), ask the user with `AskUserQuestion`:
  - Explain: "Trae stores chat history in an encrypted database. To include Trae data, you can export it from within Trae."
  - Option 1: **"Export from Trae"** — Tell the user to open Trae, start a new chat, and send this message:
    ```
    Export all my chat history as a JSON file. Save it to ~/.trae-cn/chat-export.json (or ~/.trae/chat-export.json for international version).
    The JSON format should be: {"messages": [{"role": "user", "content": "...", "timestamp": "2026-01-01T12:00:00Z"}, {"role": "assistant", "content": "...", "timestamp": "..."}]}
    If there are multiple sessions, combine all messages from all sessions into one flat messages array, ordered by timestamp.
    ```
    Then re-run the discover script after the user confirms export is done.
  - Option 2: **"Skip Trae"** — Continue without Trae data.
- Do NOT attempt to decrypt or brute-force the database
- The exported JSON file, once created, will be picked up automatically on future runs

**OpenCode sessions (SQLite → extracted JSON):**
- The discover script extracts sessions from `~/.local/share/opencode/opencode.db` into temp JSON files
- Each extracted file: `{"messages":[{"role":"user|assistant","content":"...","timestamp":1234567890}]}`
- Timestamps are Unix epoch integers (seconds)
- If the extracted JSON files are missing or empty, fall back to querying the DB directly:
  ```bash
  sqlite3 ~/.local/share/opencode/opencode.db "SELECT data FROM message WHERE session_id='...' ORDER BY time_created"
  ```

**Antigravity / Windsurf (experimental sources):**
- Prefer explicit transcript files (`.jsonl`, `.json`, `.txt`) when present
- If only `state.vscdb` / logs are available, treat them as metadata-only context
- If readable conversation content cannot be extracted safely, ask the user for an export path instead of guessing

### What to analyze

**Focus on user messages.** The model's responses are background context only. Your goal is to find **framework sentences** and **instances** — moments where the user teaches the AI how to think, and scenarios where the user collaborates with the AI to solve problems through multi-turn correction.

For each session, scan every user message for:

1. **Framework sentences** — the user is defining how the world works, not asking the AI to do something:
   - Defining essence: "The real issue here is..." / "本质上是……", "The core logic is..." / "核心逻辑是……"
   - Correcting AI's thinking (not just its output): "Don't think about it that way" / "你不要这样想", "This isn't an X problem, it's a Y problem" / "这不是 X 问题，是 Y 问题"
   - Establishing principles: "Good X should..." / "好的 X 应该……", "Never..." / "永远不要……"
   - Making abstractions or analogies across domains
   - Expressing aesthetic judgments: "This is ugly" / "太丑了", "Now that's right" / "这才对", "This feels wrong" / "感觉不对"
   - Revealing contradictions between different sessions

2. **Instances** — case studies of complex multi-turn tasks where the user's steering reveals their caliber. Think: how would a headhunter describe this person's track record?
   - The user drove a complex task across multiple turns, making architectural calls and trade-off decisions that shaped the outcome
   - The user applied domain expertise from lived experience — API quirks, platform constraints, industry conventions
   - The user's taste and judgment overruled technically correct but aesthetically wrong solutions
   - The user connected concepts across domains to reframe the problem
   - The story is about the **arc** of the task and the user's role in it, not a single correction moment

3. **Domains touched** — what areas does this person work in? (For `topDomains` output)

4. **Projects** — what distinct projects is this person building? A "project" is a cohesive product/system the user works on across multiple sessions:
   - Look for recurring project names, repo names, product features discussed across sessions
   - Extract the project's purpose from how the user describes it or the problems they solve
   - Identify highlights — key architectural decisions, clever solutions, or unique approaches revealed in conversations
   - Merge sessions about the same project into one entry
   - Privacy: anonymize the project name if it contains company/org info, but keep the essence

For the detailed analytical framework (framework sentence detection criteria, instance format, quality tests, and output format), see [analysis-prompt.md](analysis-prompt.md).

## Step 4: Phase 1 — Search Profile (Full Analysis)

**This is the first of two output phases.** In Phase 1, you generate a complete, unrestricted analysis optimized for search. In Phase 2 (Step 5), you select and refine from Phase 1 results to produce the display version.

**CRITICAL — Language detection:** Before generating output, scan all user messages to determine the user's primary language. The language the user writes in most is their primary language. ALL generated values MUST be in that language. Do NOT default to English.

Generate the following JSON and save to `_pf_parts/search_profile.json`:

```json
{
  "frameworkSentences": [
    {
      "quote": "用户的原话（保留原文语言，隐去项目信息）",
      "frequency": 3,
      "context": "一句话说明这句话是在什么情境下说的（不暴露项目）",
      "insight": "一句话解读——这句话为什么暴露了这个人的独特之处"
    }
  ],
  "instances": [
    {
      "narrative": "在构建一套认证系统时，[USER]发现 AI 直接在前端做 token 校验。TA 立刻叫停，指出这不是功能问题而是安全边界问题——token 校验必须在后端完成，前端只做跳转。这个判断来自对 OAuth 流程的深层理解。",
      "sparkle": "能在功能讨论中瞬间切换到安全视角，说明此人的架构思维是分层的，不是线性的。",
      "tags": ["认证架构安全边界", "OAuth-token校验", "前后端职责划分"]
    }
  ],
  "projects": [
    {
      "name": "项目名称（可保留原名或匿名化）",
      "description": "1-2句简介——这个项目是什么、解决什么问题",
      "highlights": [
        "从对话中提取的关键亮点——架构决策、技术选型、创新点"
      ]
    }
  ],
  "fullDesc": "对这个人的完整描述，500字以内。涵盖：技术栈、工作领域、思维方式、协作风格、审美标准等。每个判断都要有对话证据支撑。不是简历，是一个知情者对这个人的全面介绍。"
}
```

**Key rules for Phase 1:**
- `frameworkSentences`: **No quantity limit.** Collect ALL framework sentences found. Don't filter — that's Phase 2's job. If the same idea recurs across sessions, merge into one entry with `frequency` count.
- `instances`: **No quantity limit.** Each instance is a case study of a complex multi-turn task — how the user steered, what decisions they made, what those decisions reveal about their caliber. Think headhunter describing a candidate's track record, not QA logging corrections. `narrative` is a 2-4 sentence third-person vignette with arc (situation → user's key decisions → what it reveals). `sparkle` is a one-sentence third-party judgment on what makes this person remarkable. Tags follow the user's primary language and must be specific (e.g., "WebSocket重连策略", "支付幂等性" or "WebSocket-reconnection", "payment-idempotency").
- `projects`: **No quantity limit.** Each project is a distinct product/system the user works on. `name` is the project name (anonymize company names if needed). `description` is 1-2 sentences about what it is. `highlights` are 2-5 key decisions or approaches extracted from conversations — think "what would impress a technical reviewer?" Examples: architecture choices, performance optimizations, novel UX patterns, infrastructure decisions. Keep highlights specific and evidence-based.
- `fullDesc`: **Max 500 words.** A dense, evidence-backed description of this person. Include specific technologies, tools, and domains they work with. This is the primary text used for search embedding — make it information-rich.
- **Privacy:** `[USER]` replaces username. Remove project/company/repo names. Keep domain descriptions generic.
- **Language:** Same rules as everywhere — output in the user's primary language.

## Step 5: Phase 2 — Display Version (Curated Portrait)

From the Phase 1 results in `_pf_parts/search_profile.json`, select and refine to produce the display version.

**IMPORTANT — save-as-you-go:** Write output to `_pf_parts/portrait.json`. The activity heat map (`_pf_parts/activity.json`) and meta (`_pf_parts/meta.json`) were already saved in Step 2c.

**Behavioral fingerprint context:** If `_pf_parts/behavioral_fingerprint.json` exists, read it and include its content as a `[BEHAVIORAL FINGERPRINT]` section in your analysis context. Use this data to generate `behavioralInsights` — 3-5 sentences of personalized interpretation that combine multiple data points and tell a story about this person's relationship with AI tools. See `analysis-prompt.md` for detailed guidelines.

Select the best framework sentences from Phase 1 and generate the portrait:

```json
{
  "frameworkSentences": [
    {
      "quote": "从 Phase 1 中精选的用户原话",
      "frequency": 3,
      "context": "...",
      "insight": "..."
    }
  ],
  "portrait": {
    "summary": "[USER]的2-3句画像——不是简历摘要，是让人觉得'我认识这个人了'的素描",
    "dimensions": [
      {
        "label": "维度名称（鲜活的词，不要HR用语）",
        "left": "低分极标签（2-6字）",
        "right": "高分极标签（2-6字）",
        "score": 75,
        "observation": "1-3句评价，必须锚定在框架句上",
        "evidence": "对应的用户原话",
        "tension": "这个维度里 AI 的一句话锐评——矛盾/张力或尖锐洞察（必填）"
      }
    ]
  },
  "topDomains": ["用户涉足的3-5个领域（通用描述）"],
  "cognitiveStyle": { "abstraction": 0, "aestheticRigor": 0, "challengeRate": 0, "divergence": 0, "controlGrain": 0, "teachingDrive": 0 },
  "capabilityRings": [
    { "name": "能力名称", "tier": "core" }
  ],
  "decisionStyle": [
    { "key": "killVsInvent", "name": "破立倾向", "left": "渐进优化", "right": "推翻重来", "score": 78, "evidence": [{ "quote": "用户原话", "context": "情境描述" }], "take": "AI 锐评" }
  ],
  "behavioralInsights": [
    "结合多个行为数据点的个性化解读（如有 behavioral_fingerprint.json）",
    "指出数据和对话内容之间的张力或有趣模式"
  ]
}
```

**Key rules for Phase 2 (display version):**
- `frameworkSentences`: **Select 5-10** from Phase 1. Pick the most powerful, most unique ones. Prefer high-frequency entries and entries that reveal contradictions.
- `portrait.summary`: Use `[USER]` as the subject. 2-3 sentences — after reading, you should feel like you can imagine this person.
- `portrait.dimensions`: 4-8 dimensions. Each must be anchored in at least one user quote. Dimension names should be vivid — in English: "the urge to lecture the AI" > "teaching style"; in Chinese: "给 AI 上课的冲动" > "教学风格". Each dimension's `label`, `left`, `right` are custom-created based on that user's conversations, not templated. `score` is an integer 0-100, scored based on evidence strength.
- `topDomains`: 3-5 generic domain descriptions, no project information.
- **Language — CRITICAL:** ALL generated values must be in the user's primary language. Quotes preserve original language without translation. JSON field names in English.
- **Privacy:** `[USER]` replaces username, remove project/company/repo names.

Save the result to `_pf_parts/portrait.json`.

Note: `_pf_parts/meta.json` is auto-generated by `compute-stats.py` — do NOT write it manually.

## Step 6: User Review

Present results to the user in a readable format:

1. **Activity Heat Map Summary** — key numbers from the heat map (most active day, latest night, longest day, totals)
2. **Projects** — list all extracted projects with name, description, and highlights
3. **Instances** — highlight 2-3 of the most interesting instances from Phase 1 (user-AI collaboration stories)
4. **Framework Sentences** — the curated quotes from Phase 2 with their interpretations
5. **Portrait** — the summary and dimensional analysis

After presenting, remind the user:

> **Privacy note:** Only structured analysis results (the content shown above) will be synced to the platform. Your raw conversation logs are NEVER uploaded — all analysis happens locally on your machine.

Then use **AskQuestion tool** to ask:

- Question: "Review your profile results"
- Options:
  1. "Looks good, proceed to sync" — confirm all results
  2. "I want to make adjustments" — tell me what to change

If the user selects option 2, apply changes to the relevant part file(s) (`_pf_parts/search_profile.json` and/or `_pf_parts/portrait.json`), re-present, and ask again until they confirm.

## Step 7: Upload Draft & Open Preview

### 7a. Assemble payload

```bash
python3 "SKILL_DIR/scripts/assemble-payload.py"
```

### 7b. Upload draft

Upload the payload as a draft (NOT a direct publish):

```bash
API_TOKEN=$(sed -n 's/.*"api_token"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' ~/.promptfolio/config.json | head -n1)
API_URL=$(sed -n 's/.*"api_url"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' ~/.promptfolio/config.json | head -n1)
DRAFT_RESPONSE=$(curl -s -X POST "$API_URL/api/profile/draft" \
  -H "Authorization: Bearer $API_TOKEN" \
  -H "Content-Type: application/json" \
  -d @promptfolio_payload.json)
echo "$DRAFT_RESPONSE"
```

### 7c. Open preview in browser

```bash
bash "SKILL_DIR/scripts/post-sync.sh"
```

Then tell the user:

> Your profile preview is ready in the browser. Review your framework sentences — uncheck any you want to keep private — then click **Publish** when ready.
>
> If the browser didn't open automatically: {API_URL}/me/preview

---

## 中文说明

# promptfolio-summarize

你正在构建一幅**人类用户的肖像**——运行此命令的人就是被分析的对象。他们的肖像将展示在 **promptfolio** 平台上。你不是在总结项目，不是在评估 AI 使用技能，也不是在写绩效评价。你要找出这个人教 AI 如何思考的那些时刻——他们的**框架句（framework sentences）**——并用它们描绘出这个人是谁。

为此，分析他们**最近 30 天**的 AI 对话历史（Claude Code、Cursor、Codex、ChatGPT、Gemini CLI、Trae、OpenCode、Antigravity、Windsurf、OpenClaw 以及系统上发现的任何其他编码代理），提取一份**活动热力图**和揭示此人思维的**框架句**，然后围绕这些句子构建肖像。

**根本原则：找出用户在"教导"的地方，而非在"命令"的地方。** "Fix this bug"什么都告诉不了你。"Don't think about it that way — this isn't a performance problem, it's a user psychology problem" / "你不要这样想，这不是性能问题，是用户心理问题"则告诉了你一切。

## 第 0 步：自动更新

在做任何事之前，运行自动更新器，确保你拥有最新的技能文件和数据格式：

```bash
bash ~/.promptfolio/update-check.sh
```

- 如果输出为 `UPDATED v...` → 告诉用户：**"Skills updated to v{version}."** 然后**重新读取本 SKILL.md 文件**，因为它可能已改变，并从第 1 步继续。
- 如果输出为 `UP_TO_DATE v...` → 静默继续。
- 如果输出为 `OFFLINE v...` → 告诉用户：**"Could not check for updates (offline). Running with local v{version}."** 正常继续。

然后正常进入第 1 步。

## 第 1 步：身份验证

确保 `~/.promptfolio/config.json` 存在且持有有效的 token。

### 1a. 验证现有 token（如果 config 存在）：
```bash
if [ -f ~/.promptfolio/config.json ]; then
  API_TOKEN=$(python3 -c "import json; print(json.load(open('$HOME/.promptfolio/config.json'))['api_token'])")
  API_URL=$(python3 -c "import json; print(json.load(open('$HOME/.promptfolio/config.json')).get('api_url','https://promptfolio.club'))")
  HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" -H "Authorization: Bearer $API_TOKEN" "$API_URL/api/profile/me" || true)
  echo "HTTP_CODE=$HTTP_CODE"
fi
```
- 如果 HTTP 200，进入第 2 步。
- 如果 config 缺失或 HTTP 不是 200，运行设备授权脚本：

### 1b. 运行设备授权：
```bash
bash "SKILL_DIR/../scripts/device-auth.sh"
```
将 `SKILL_DIR` 替换为包含本 SKILL.md 文件的目录。该脚本处理一切：请求设备码、打开浏览器、轮询直到授权完成、并保存 `~/.promptfolio/config.json`。

**重要：** 你必须原样运行该脚本。不要自己重新实现授权流程。不要手动构造授权 URL——让脚本处理一切。

如果脚本失败，告诉用户授权超时，请重试。

## 第 2 步：发现会话

**在运行任何命令之前，告诉用户：**

> 所有对话分析都在你的本地机器上进行。分析期间不会向任何服务器发送任何原始对话内容。只有在你明确确认后，才会上传结构化结果。

### 2a. 检测已安装的工具

在扫描之前，检查用户实际安装了哪些 AI 编码工具。查找它们的配置/数据目录：

| 工具 | 如何检测 |
|------|---------------|
| Claude Code | `~/.claude/projects/` 存在 |
| Cursor | `~/.cursor/projects/` 存在 |
| Codex | `~/.codex/` 存在 |
| OpenClaw | `~/.openclaw/` 存在 |
| Gemini CLI | `~/.gemini/tmp/` 存在（含 `chats/` 子目录） |
| Antigravity | `~/Library/Application Support/Antigravity/` 或 `~/.gemini/antigravity/` 存在 |
| Windsurf | `~/.codeium/windsurf/`、`~/.windsurf/` 或 `~/Library/Application Support/Windsurf/` 存在 |
| ChatGPT | `~/Desktop/chatgpt_history/` 存在（用户必须手动导出数据） |
| Trae | `~/.trae/`、`~/.trae-cn/` 或 App Support 中的 `Trae` 目录存在（注意：数据库已加密） |
| OpenCode | `~/.local/share/opencode/opencode.db` 存在 |

运行一次快速检查：

```bash
echo "=== Detected AI tools ==="
[ -d ~/.claude/projects ] && echo "claude-code"
[ -d ~/.cursor/projects ] && echo "cursor"
[ -d ~/.codex ] && echo "codex"
[ -d ~/.openclaw ] && echo "openclaw"
[ -d ~/.gemini/tmp ] && echo "gemini-cli"
[ -d "$HOME/Library/Application Support/Antigravity" ] || [ -d ~/.gemini/antigravity ] && echo "antigravity"
[ -d ~/.codeium/windsurf ] || [ -d ~/.windsurf ] || [ -d "$HOME/Library/Application Support/Windsurf" ] && echo "windsurf"
[ -d ~/Desktop/chatgpt_history ] && echo "chatgpt"
[ -d "$HOME/Library/Application Support/Trae CN/ModularData/ai-agent" ] || [ -d "$HOME/Library/Application Support/Trae/ModularData/ai-agent" ] && echo "trae"
[ -f "$HOME/.local/share/opencode/opencode.db" ] && echo "opencode"
```

然后扫描上面列表之外的**其他编码代理**。在 `~/` 中查找点目录、在 `~/Library/Application Support/` 中查找看起来像 AI 编码工具的应用目录（例如 Kiro、Aider、Continue、Copilot Chat、Trae、Roo Code 等）：

```bash
echo "=== Checking for other coding agents ==="
ls -d ~/.kiro ~/.aider* ~/.continue ~/.roo* 2>/dev/null || true
ls -d "$HOME/Library/Application Support/Kiro" "$HOME/Library/Application Support/Continue" 2>/dev/null || true
```

如果你找到任何未知的工具目录，窥探其内部，看它们是否包含对话日志（.jsonl、.json、.txt）。如果有，就把它们纳入——无需询问用户。

呈现结果："Detected: Claude Code, Cursor. Also found: Kiro (has session logs)."

将 `PF_SOURCES` 设置为脚本所用的已知工具，并在 2b 中手动处理未知工具。

### 2b. 查找会话文件

运行发现脚本，仅针对检测到的工具：

```bash
export PF_SOURCES="claude-code,cursor"  # only the detected ones from 2a
SESSION_LIST=$(bash "SKILL_DIR/scripts/discover-sessions.sh")
export SESSION_LIST
```

该脚本扫描每个工具的已知位置，并过滤到最近 30 天。运行后：

1. **检查零会话的工具**——如果检测到的某工具有 0 个会话，自行探索其数据目录，找出脚本漏掉的文件。
2. **处理未知工具**——对 2a 中发现的任何额外编码代理，探索其数据目录，找出对话日志文件（.jsonl、.json、.txt），并将它们追加到 `$SESSION_LIST`。
3. **询问用户**是否在非标准位置或在你未检测到的工具中存有会话数据。

如果你找到额外的会话文件，将它们追加到 `$SESSION_LIST`。

### 2c. 计算统计数据 + 活动数据

运行 stats 脚本，一次性计算 token 估算并提取活动热力图数据：

```bash
python3 "SKILL_DIR/scripts/compute-stats.py"
```

它读取 `$SESSION_LIST` 并产生：
- **stdout**：每个来源的会话/token 摘要
- **`_pf_parts/activity.json`**：用于热力图可视化的每日活动数据

### 2d. 呈现摘要并询问用户

向用户呈现一份摘要：
- 找到的会话总数（最近 30 天），按**来源**分组
- 活动热力图亮点：最活跃的一天、最晚的深夜、最长的会话
- 估算的 token 总数（标注为"estimated"）

然后使用 **AskQuestion 工具**询问：

- 问题："Proceed with analysis?"
- 选项：
  1. "Yes, analyze these sessions" —— 进入第 3 步
  2. "No, let me adjust" —— 询问用户想更改什么

## 第 3 步：分析对话

### 解析不同格式

**Claude Code 会话（`~/.claude/projects/` 中的 `.jsonl`）：**
- 每一行是对话记录中的一个 JSON 对象
- 直接读取并分析

**Cursor 会话 —— 纯文本（`~/.cursor/projects/*/agent-transcripts/` 中的 `.txt`）：**
- `user:` 和 `assistant:` 块交替出现
- 用户消息包裹在 `<user_query>...</user_query>` 标签中
- 助手消息可能包含 `[Thinking]` 部分
- 按 `user:` / `assistant:` 标记拆分来解析

**Cursor 会话 —— JSONL（`~/.cursor/projects/*/agent-transcripts/{UUID}/` 中的 `.jsonl`）：**
- 每一行：`{"role":"user|assistant","message":{"content":[{"type":"text","text":"..."}]}}`
- 用户消息在 text 字段中包含 `<user_query>` 标签
- 解析 JSON 并提取 text 内容

**Codex 提示历史（`~/.codex/history.jsonl`）：**
- 每行通常形如：`{"session_id":"...","ts":...,"text":"..."}`
- 将 `text` 视为用户消息内容
- 按 `session_id` 分组以重建线程

**Codex 会话事件（`~/.codex/sessions/**/*.jsonl`）：**
- 带 `type` + `payload` 的事件流
- 在 role/type 标明用户消息处提取用户发起的内容
- 如果事件解析含糊，则以 `history.jsonl` 作为主要回退

**OpenClaw 会话（`~/.openclaw/sessions/*.jsonl` 和 `~/.openclaw/agents/**/*.jsonl`）：**
- OpenClaw 在 `~/.openclaw/sessions.json` 中存储会话元数据，每个会话的记录以 JSONL 形式存储。
- 把每个 JSONL 行解析为一个事件；提取 speaker/role/source 标明用户的条目。
- 如果存在多种事件形态，优先取显式的 `role == "user"` 内容，再回退到带用户标记的事件 payload 文本。
- 在可用时，用 `sessions.json` 将会话 ID 映射到项目/工作区上下文。

**ChatGPT 导出（`conversations*.json`）：**
- 文件是一个对话数组，每个对话包含一棵 `mapping` 树
- 提取 `message.author.role == "user"` 的节点
- 从 `message.content.parts[]` 获取用户文本
- 重建时间线时按 `create_time` 排序

**Gemini CLI 会话（`~/.gemini/tmp/*/chats/` 中的 `.json`）：**
- 每个文件是一个完整会话：`{"sessionId":"...","messages":[{"type":"user|model","content":[{"text":"..."}],"timestamp":"..."}]}`
- `type: "user"` = 用户消息，`type: "model"` = 助手响应
- content 是一个 parts 数组，每个含一个 `text` 字段
- 时间戳是 ISO 8601 字符串
- 项目名是 `tmp/` 下的父目录（例如 `~/.gemini/tmp/myproject/chats/`）

**Trae 会话（字节跳动的 VS Code 分支——加密数据库，需用户协助导出）：**
- Trae 把 AI 聊天存在 `~/Library/Application Support/Trae CN/ModularData/ai-agent/database.db` 的一个**加密 SQLite 数据库**（SQLCipher）中——**无法直接读取**
- 主目录：`~/.trae-cn/`（中国版）或 `~/.trae/`（国际版）
- 发现脚本会在 `~/.trae-cn/chat-export.json`、`~/.trae/chat-export.json`、`~/Desktop/trae-chat-export.json`、`~/Downloads/trae-chat-export.json` 检查已导出的聊天文件
- **如果检测到 Trae 但未找到导出文件**（stderr 含 `TRAE_DETECTED_NO_EXPORT`），用 `AskUserQuestion` 询问用户：
  - 解释："Trae stores chat history in an encrypted database. To include Trae data, you can export it from within Trae."
  - 选项 1：**"Export from Trae"** —— 告诉用户打开 Trae，开启一个新对话，并发送这条消息：
    ```
    Export all my chat history as a JSON file. Save it to ~/.trae-cn/chat-export.json (or ~/.trae/chat-export.json for international version).
    The JSON format should be: {"messages": [{"role": "user", "content": "...", "timestamp": "2026-01-01T12:00:00Z"}, {"role": "assistant", "content": "...", "timestamp": "..."}]}
    If there are multiple sessions, combine all messages from all sessions into one flat messages array, ordered by timestamp.
    ```
    在用户确认导出完成后，重新运行发现脚本。
  - 选项 2：**"Skip Trae"** —— 不带 Trae 数据继续。
- 不要尝试解密或暴力破解该数据库
- 一旦创建了导出的 JSON 文件，将来运行时会自动拾取

**OpenCode 会话（SQLite → 提取为 JSON）：**
- 发现脚本把 `~/.local/share/opencode/opencode.db` 中的会话提取到临时 JSON 文件
- 每个提取出的文件：`{"messages":[{"role":"user|assistant","content":"...","timestamp":1234567890}]}`
- 时间戳是 Unix epoch 整数（秒）
- 如果提取出的 JSON 文件缺失或为空，回退到直接查询数据库：
  ```bash
  sqlite3 ~/.local/share/opencode/opencode.db "SELECT data FROM message WHERE session_id='...' ORDER BY time_created"
  ```

**Antigravity / Windsurf（实验性来源）：**
- 在存在时优先取显式的记录文件（`.jsonl`、`.json`、`.txt`）
- 如果只有 `state.vscdb` / 日志可用，将它们视为仅元数据的上下文
- 如果无法安全提取可读的对话内容，向用户询问导出路径，而不要猜测

### 分析什么

**聚焦用户消息。** 模型的响应只是背景上下文。你的目标是找出**框架句**和**实例（instances）**——用户教 AI 如何思考的时刻，以及用户通过多轮纠正与 AI 协作解决问题的场景。

对每个会话，扫描每一条用户消息，找出：

1. **框架句**——用户在定义世界如何运作，而非要求 AI 做某事：
   - 定义本质："The real issue here is..." / "本质上是……"，"The core logic is..." / "核心逻辑是……"
   - 纠正 AI 的思维（而不只是其输出）："Don't think about it that way" / "你不要这样想"，"This isn't an X problem, it's a Y problem" / "这不是 X 问题，是 Y 问题"
   - 确立原则："Good X should..." / "好的 X 应该……"，"Never..." / "永远不要……"
   - 跨领域做出抽象或类比
   - 表达审美判断："This is ugly" / "太丑了"，"Now that's right" / "这才对"，"This feels wrong" / "感觉不对"
   - 揭示不同会话之间的矛盾

2. **实例**——复杂多轮任务的案例研究，其中用户的引导揭示了他们的水准。设想：猎头会如何描述这个人的履历？
   - 用户跨多轮驱动一项复杂任务，做出塑造结果的架构判断和取舍决策
   - 用户运用源自亲身经验的领域专长——API 怪癖、平台限制、行业惯例
   - 用户的品味和判断力推翻了技术上正确但审美上错误的方案
   - 用户跨领域连接概念以重构问题
   - 故事讲的是任务的**弧线**以及用户在其中的角色，而非单一的纠正时刻

3. **触及的领域**——这个人在哪些领域工作？（用于 `topDomains` 输出）

4. **项目**——这个人在构建哪些不同的项目？"项目"是用户跨多个会话所做的一个内聚的产品/系统：
   - 留意会话间反复出现的项目名、仓库名、被讨论的产品特性
   - 从用户描述它或他们解决的问题中提取项目目的
   - 识别亮点——对话中揭示的关键架构决策、巧妙方案或独特做法
   - 把关于同一项目的会话合并为一条
   - 隐私：如果项目名含公司/组织信息，将其匿名化，但保留其本质

关于详细的分析框架（框架句检测标准、实例格式、质量测试和输出格式），见 [analysis-prompt.md](analysis-prompt.md)。

## 第 4 步：阶段 1 —— 搜索档案（完整分析）

**这是两个输出阶段中的第一个。** 在阶段 1，你生成一份为搜索优化的完整、不设限的分析。在阶段 2（第 5 步），你从阶段 1 的结果中选取并精炼，产出展示版本。

**关键 —— 语言检测：** 在生成输出前，扫描所有用户消息以确定用户的主要语言。用户写得最多的那种语言即为其主要语言。所有生成的值都必须使用那种语言。不要默认用英语。

生成以下 JSON 并保存到 `_pf_parts/search_profile.json`：

```json
{
  "frameworkSentences": [
    {
      "quote": "用户的原话（保留原文语言，隐去项目信息）",
      "frequency": 3,
      "context": "一句话说明这句话是在什么情境下说的（不暴露项目）",
      "insight": "一句话解读——这句话为什么暴露了这个人的独特之处"
    }
  ],
  "instances": [
    {
      "narrative": "在构建一套认证系统时，[USER]发现 AI 直接在前端做 token 校验。TA 立刻叫停，指出这不是功能问题而是安全边界问题——token 校验必须在后端完成，前端只做跳转。这个判断来自对 OAuth 流程的深层理解。",
      "sparkle": "能在功能讨论中瞬间切换到安全视角，说明此人的架构思维是分层的，不是线性的。",
      "tags": ["认证架构安全边界", "OAuth-token校验", "前后端职责划分"]
    }
  ],
  "projects": [
    {
      "name": "项目名称（可保留原名或匿名化）",
      "description": "1-2句简介——这个项目是什么、解决什么问题",
      "highlights": [
        "从对话中提取的关键亮点——架构决策、技术选型、创新点"
      ]
    }
  ],
  "fullDesc": "对这个人的完整描述，500字以内。涵盖：技术栈、工作领域、思维方式、协作风格、审美标准等。每个判断都要有对话证据支撑。不是简历，是一个知情者对这个人的全面介绍。"
}
```

**阶段 1 的关键规则：**
- `frameworkSentences`：**不限数量。** 收集找到的所有框架句。不要过滤——那是阶段 2 的工作。如果同一想法在多个会话中重复出现，合并为一条并附 `frequency` 计数。
- `instances`：**不限数量。** 每个实例是一项复杂多轮任务的案例研究——用户如何引导、做了什么决策、这些决策揭示了他们怎样的水准。设想猎头描述候选人的履历，而非 QA 记录纠正。`narrative` 是一段 2-4 句、带弧线（情境 → 用户的关键决策 → 它揭示了什么）的第三人称小品。`sparkle` 是一句关于此人何以出众的第三方评判。标签遵循用户的主要语言，且必须具体（例如 "WebSocket重连策略"、"支付幂等性" 或 "WebSocket-reconnection"、"payment-idempotency"）。
- `projects`：**不限数量。** 每个项目是用户在做的一个不同的产品/系统。`name` 是项目名（如有需要将公司名匿名化）。`description` 是 1-2 句关于它是什么。`highlights` 是从对话中提取的 2-5 个关键决策或做法——设想"什么会打动一位技术评审？" 例如：架构选择、性能优化、新颖的 UX 模式、基础设施决策。让亮点具体且有据可依。
- `fullDesc`：**最多 500 字。** 一段密集、有证据支撑的对这个人的描述。包含他们使用的具体技术、工具和领域。这是用于搜索 embedding 的主要文本——让它信息丰富。
- **隐私：** `[USER]` 替换用户名。移除项目/公司/仓库名。让领域描述保持通用。
- **语言：** 规则与各处相同——以用户的主要语言输出。

## 第 5 步：阶段 2 —— 展示版本（精选肖像）

从 `_pf_parts/search_profile.json` 中的阶段 1 结果里，选取并精炼以产出展示版本。

**重要 —— 边做边存：** 把输出写入 `_pf_parts/portrait.json`。活动热力图（`_pf_parts/activity.json`）和 meta（`_pf_parts/meta.json`）已在第 2c 步保存。

**行为指纹上下文：** 如果 `_pf_parts/behavioral_fingerprint.json` 存在，读取它并把其内容作为 `[BEHAVIORAL FINGERPRINT]` 部分纳入你的分析上下文。用这份数据生成 `behavioralInsights`——3-5 句个性化解读，结合多个数据点，讲述这个人与 AI 工具关系的故事。详细准则见 `analysis-prompt.md`。

从阶段 1 中选出最佳的框架句并生成肖像：

```json
{
  "frameworkSentences": [
    {
      "quote": "从 Phase 1 中精选的用户原话",
      "frequency": 3,
      "context": "...",
      "insight": "..."
    }
  ],
  "portrait": {
    "summary": "[USER]的2-3句画像——不是简历摘要，是让人觉得'我认识这个人了'的素描",
    "dimensions": [
      {
        "label": "维度名称（鲜活的词，不要HR用语）",
        "left": "低分极标签（2-6字）",
        "right": "高分极标签（2-6字）",
        "score": 75,
        "observation": "1-3句评价，必须锚定在框架句上",
        "evidence": "对应的用户原话",
        "tension": "这个维度里 AI 的一句话锐评——矛盾/张力或尖锐洞察（必填）"
      }
    ]
  },
  "topDomains": ["用户涉足的3-5个领域（通用描述）"],
  "cognitiveStyle": { "abstraction": 0, "aestheticRigor": 0, "challengeRate": 0, "divergence": 0, "controlGrain": 0, "teachingDrive": 0 },
  "capabilityRings": [
    { "name": "能力名称", "tier": "core" }
  ],
  "decisionStyle": [
    { "key": "killVsInvent", "name": "破立倾向", "left": "渐进优化", "right": "推翻重来", "score": 78, "evidence": [{ "quote": "用户原话", "context": "情境描述" }], "take": "AI 锐评" }
  ],
  "behavioralInsights": [
    "结合多个行为数据点的个性化解读（如有 behavioral_fingerprint.json）",
    "指出数据和对话内容之间的张力或有趣模式"
  ]
}
```

**阶段 2（展示版本）的关键规则：**
- `frameworkSentences`：从阶段 1 中**选 5-10 条**。挑最有力、最独特的那些。优先选高频条目以及揭示矛盾的条目。
- `portrait.summary`：以 `[USER]` 为主语。2-3 句——读完后，你应当觉得能想象出这个人。
- `portrait.dimensions`：4-8 个维度。每个都必须锚定在至少一句用户原话上。维度名应当鲜活——英文里 "the urge to lecture the AI" > "teaching style"；中文里 "给 AI 上课的冲动" > "教学风格"。每个维度的 `label`、`left`、`right` 都基于该用户的对话定制创作，而非套模板。`score` 是 0-100 的整数，根据证据强度打分。
- `topDomains`：3-5 个通用领域描述，不含项目信息。
- **语言 —— 关键：** 所有生成的值都必须使用用户的主要语言。引文保留原文语言、不翻译。JSON 字段名用英文。
- **隐私：** `[USER]` 替换用户名，移除项目/公司/仓库名。

把结果保存到 `_pf_parts/portrait.json`。

注意：`_pf_parts/meta.json` 由 `compute-stats.py` 自动生成——不要手动写入。

## 第 6 步：用户审阅

以易读的格式向用户呈现结果：

1. **活动热力图摘要** —— 热力图中的关键数字（最活跃的一天、最晚的深夜、最长的一天、总计）
2. **项目** —— 列出所有提取出的项目，含名称、描述和亮点
3. **实例** —— 高亮阶段 1 中 2-3 个最有趣的实例（用户-AI 协作故事）
4. **框架句** —— 阶段 2 中精选的引文及其解读
5. **肖像** —— 概要和维度分析

呈现后，提醒用户：

> **隐私说明：** 只有结构化的分析结果（上方所示内容）会同步到平台。你的原始对话日志绝不会被上传——所有分析都在你的本地机器上进行。

然后使用 **AskQuestion 工具**询问：

- 问题："Review your profile results"
- 选项：
  1. "Looks good, proceed to sync" —— 确认所有结果
  2. "I want to make adjustments" —— 告诉我要更改什么

如果用户选择选项 2，把更改应用到相关的部分文件（`_pf_parts/search_profile.json` 和/或 `_pf_parts/portrait.json`），重新呈现，并再次询问，直到他们确认。

## 第 7 步：上传草稿并打开预览

### 7a. 组装载荷

```bash
python3 "SKILL_DIR/scripts/assemble-payload.py"
```

### 7b. 上传草稿

将载荷作为草稿上传（不是直接发布）：

```bash
API_TOKEN=$(sed -n 's/.*"api_token"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' ~/.promptfolio/config.json | head -n1)
API_URL=$(sed -n 's/.*"api_url"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' ~/.promptfolio/config.json | head -n1)
DRAFT_RESPONSE=$(curl -s -X POST "$API_URL/api/profile/draft" \
  -H "Authorization: Bearer $API_TOKEN" \
  -H "Content-Type: application/json" \
  -d @promptfolio_payload.json)
echo "$DRAFT_RESPONSE"
```

### 7c. 在浏览器中打开预览

```bash
bash "SKILL_DIR/scripts/post-sync.sh"
```

然后告诉用户：

> 你的档案预览已在浏览器中就绪。审阅你的框架句——取消勾选任何你想保密的——然后准备好后点击 **Publish**。
>
> 如果浏览器未自动打开：{API_URL}/me/preview
