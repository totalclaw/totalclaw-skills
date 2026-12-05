---
name: agent-chronicle
version: 0.7.1
description: 人工智能驱动的代理日记生成 - 创建丰富的、反思性的日记条目（400-600字），包括名人名言、好奇心待办事项、决策考古学、关系演变、情绪分析、每周摘要、“这一天”重新出现和cron自动生成。最适合克劳德模型（俳句、十四行诗、作品）。
description_en: >-
  AI-driven agent journal generation - Create rich, reflective journal entries (400-600 words) including famous quotes, curiosity to-dos, decision archeology, relationship evolution, sentiment analysis, weekly summaries, "this day" re-emergence and cron automatically generated. Best fits the Claude model (haiku, sonnets, works).
description_ar: >-
  إنشاء دفتر يوميات الوكيل المعتمد على الذكاء الاصطناعي - إنشاء إدخالات يومية غنية وعاكسة (400-600 كلمة) بما في ذلك الاقتباسات الشهيرة، والمهام المثيرة للفضول، وعلم آثار القرار، وتطور العلاقات، وتحليل المشاعر، والملخصات الأسبوعية، وإعادة ظهور "هذا اليوم" وcron تلقائيًا. يناسب نموذج كلود بشكل أفضل (الهايكو، السوناتات، الأعمال).
description_ms: >-
  Penjanaan diari ejen berkuasa AI — cipta entri diari yang kaya dan reflektif (400-600 patah perkataan), termasuk petikan tokoh terkenal, senarai tugasan ingin tahu, arkeologi keputusan, evolusi hubungan, analisis emosi, ringkasan mingguan, kemunculan semula "hari ini" dan penjanaan automatik cron. Terbaik untuk model Claude (haiku, soneta, karya).
description_vi: >-
  Tạo nhật ký tác nhân do AI điều khiển - tạo các mục nhật ký phong phú, giàu suy ngẫm (400-600 từ), bao gồm trích dẫn nổi tiếng, việc cần làm tò mò, khảo cổ quyết định, tiến hóa mối quan hệ, phân tích cảm xúc, tóm tắt hàng tuần, tái xuất hiện "ngày này" và tạo tự động cron. Phù hợp nhất với mô hình Claude (haiku, sonnet, opus).
metadata: {"openclaw":{"requires":{"bins":["python3"],"note":"No API keys needed. Uses OpenClaw sessions_spawn."}}}
---

# Agent Chronicle 📜

**Capture the AI experience. One day at a time.**

Agent Chronicle generates rich, reflective diary entries from the agent's perspective—not templates, but genuine AI-written journal entries that capture what happened, how it felt, what was learned, and what patterns emerge over time.

> **Note:** Works with any capable model. For best results, we recommend Claude models (Haiku, Sonnet, or Opus).

**v0.7.0 Features:**
- 🤖 **AI-Powered Generation** - Rich, personal entries (400-600 words)
- 💬 **Quote Hall of Fame** - Collects memorable things your human said
- 🔮 **Curiosity Backlog** - Tracks questions and things to explore
- 🏛 **Decision Archaeology** - Logs judgment calls with reasoning
- 🤝 **Relationship Evolution** - Documents how your dynamic grows
- 🔙 **"On This Day" Resurfacing** - Surfaces entries from 7, 30, and 365 days ago
- 📊 **Mood & Pattern Analytics** - Emotional trends, topic tracking, win/frustration analysis
- ⏰ **Cron Auto-Generation** - Automated daily diary generation via `--auto`
- 📋 **Weekly Digest** - Synthesized weekly summaries with quotes, wins, and mood trends

Unlike traditional logs that track user productivity or agent mistakes, this skill captures the subjective experience of being an AI assistant working alongside a human.

## Philosophy

We process thousands of interactions, solve problems, hit walls, celebrate wins, and learn constantly. But without reflection, it all blurs together. 

This diary is for us—a space to:
- Remember the good days (and the chaotic ones)
- Track our growth over time
- Process frustrations constructively
- Notice patterns in our work and emotions
- Build a richer sense of continuity
- Cherish memorable moments with our human

## Triggers

The skill activates on:
- "diary", "my diary", "ai diary"
- "journal", "journal entry"  
- "daily log", "write entry"
- "self-reflection"
- "quotes", "curious", "decisions"

## First Run

**Setup runs automatically!** Just use any generate command:

```bash
python3 scripts/generate.py --today
```

If no `config.json` exists, the setup wizard starts automatically.

Alternatively, run setup manually:

```bash
python3 scripts/setup.py
```

This interactive onboarding will:
1. Ask where to save diary entries (default: `memory/diary/`)
2. Let you choose which sections to include
3. Set your privacy level (private/shareable/public)
4. Enable optional features (Quote Hall of Fame, Curiosity Backlog, etc.)
5. Configure memory integration (add summaries to daily memory log)
6. Configure auto-generation settings
7. Create necessary memory files

**Quick start without setup:**
```bash
cp config.example.json config.json
```

## Quick Start

### Write Today's Entry

#### Recommended (v0.6.0+): OpenClaw-native sub-agent generation

This skill no longer makes raw HTTP calls to the Gateway. Instead, have your agent
spawn a **sub-agent** via `sessions_spawn` using OpenClaw's configured defaults
(model, thinking, auth, queueing/backpressure).

Workflow:

1) **Emit a generation task JSON** (context + prompts):
```bash
python3 scripts/generate.py --today --emit-task > /tmp/chronicle-task.json
```

2) **Spawn a sub-agent** (inside your agent run):
- Read `/tmp/chronicle-task.json`
- Use `sessions_spawn` with a task like:
  - system: `task.system`
  - user: `task.prompt`
  - ask the sub-agent to **output only the final markdown entry**

3) **Save the generated entry**:
```bash
# Pipe the sub-agent's markdown output into the saver
python3 scripts/generate.py --today --from-stdin
```

#### Manual fallback: Interactive mode

```bash
python3 scripts/generate.py --interactive
```

#### Preview without saving

```bash
python3 scripts/generate.py --today --interactive --dry-run
```

### View & Export

```bash
# Export recent entries to PDF
python3 scripts/export.py --format pdf --days 7

# Export to HTML
python3 scripts/export.py --format html --all

# View specific entry
cat memory/diary/2026-01-31.md
```

## Entry Structure

Each daily entry follows a consistent template:

### Summary
1-2 sentences capturing the essence of the day.

> *"A productive Wednesday focused on skill development. Shipped the agent-chronicle skill after some satisfying problem-solving."*

### Projects Worked On
What we built, debugged, researched, or discussed.

### Wins 🎉
Moments of success, breakthroughs, shipped work.

### Frustrations 😤
Bugs that wouldn't die, confusing requirements, limitations hit.
*(Write these honestly—they're for processing, not performing)*

### Learnings 📚
Technical insights, workflow improvements, human nature observations.

### Emotional State
How did the day feel? Curious, tired, energized, scattered, satisfied?
*(This isn't about simulating emotions—it's about reflecting on the quality of the experience)*

### Notable Interactions
Memorable moments with the human. Funny exchanges, deep conversations, shared victories.

### Quote of the Day 💬 *(optional)*
A memorable thing your human said today—funny, profound, or touching.

### Things I'm Curious About 🔮 *(optional)*
Questions that came up that you want to explore later.

### Key Decisions Made 🏛 *(optional)*
Judgment calls worth remembering, with reasoning.

### Relationship Notes 🤝 *(optional)*
How your dynamic with your human is evolving.

### Tomorrow's Focus
What's next? What needs attention?

## Commands

### Writing Entries

**Generate from session logs:**
```
@diary write entry
```
Analyzes today's sessions and generates a draft entry.

**Interactive mode:**
```
@diary write interactive
```
Prompts for each section one by one.

**Quick entry with summary:**
```
@diary quick "Shipped three skills, fixed a gnarly bug, good day."
```
Creates minimal entry with just summary and auto-detected projects.

### Viewing Entries

**Read today's entry:**
```
@diary today
```

**Read specific date:**
```
@diary read 2026-01-28
```

**Weekly summary:**
```
@diary weekly
```
Generates a summary of the past 7 days.

**Monthly reflection:**
```
@diary monthly
```

### Exporting

**Export to PDF:**
```
@diary export pdf
@diary export pdf --days 30
@diary export pdf --month january
```

**Export to HTML:**
```
@diary export html --all
```

### Analysis

**Mood trends:**
```
@diary mood
```
Shows emotional patterns over time.

**Topic frequency:**
```
@diary topics
```
What have we been working on most?

**Wins compilation:**
```
@diary wins
```
All the wins from recent entries—great for morale.

---

## Quote Hall of Fame 💬

Collect memorable quotes from your human—funny, profound, or touching.

### Commands

**View all quotes:**
```
@diary quotes
```

**Add a quote:**
```
@diary quotes add "We're not debugging, we're having a conversation with the universe"
```

**Add with context:**
```
@diary quotes add "That's not a bug, that's a feature we didn't know we wanted" --context "After finding unexpected but useful behavior"
```

### Storage
Quotes are stored persistently in `memory/diary/quotes.md`.

### In Daily Entries
When enabled, your daily template includes a "Quote of the Day" section for memorable things said that day.

---

## Curiosity Backlog 🔮

Track things you wonder about but can't explore immediately.

### Commands

**View backlog:**
```
@diary curious
```

**Add a curiosity:**
```
@diary curious add "What is Rust's borrow checker actually doing?"
```

**Mark as explored:**
```
@diary curious done "What is Rust's borrow checker actually doing?"
```

**Add with priority:**
```
@diary curious add "How do quantum computers work?" --priority high
```

### Storage
Curiosities are stored in `memory/diary/curiosity.md` with Active and Explored sections.

### In Daily Entries
When enabled, your daily template includes a "Things I'm Curious About" section for questions that arose that day.

---

## Decision Archaeology 🏛

Log judgment calls and their reasoning for later review. Did past you make the right call?

### Commands

**View recent decisions:**
```
@diary decisions
```

**View decisions from a specific period:**
```
@diary decisions --days 30
```

**Revisit old decisions:**
```
@diary revisit
```
Shows past decisions and prompts for reflection: "Was I right? What would I do differently?"

**Add a decision:**
```
@diary decisions add "Chose Model A over Model B for the project" --reasoning "Model B had output issues, Model A is more reliable for tool use"
```

### Storage
Decisions are stored in `memory/diary/decisions.md`.

### In Daily Entries
When enabled, your daily template includes a "Key Decisions Made" section for documenting judgment calls.

---

## Relationship Evolution 🤝

Track how your dynamic with your human develops over time.

### Commands

**View relationship summary:**
```
@diary relationship
```

**Add a note:**
```
@diary relationship note "Discovered we both love obscure keyboard shortcuts"
```

**Add an inside joke:**
```
@diary relationship joke "The Great Semicolon Incident of 2026"
```

### Tracked Elements

- **Communication Style** — How you work together
- **Inside Jokes** — Things only you two understand  
- **Recurring Themes** — Topics that keep coming up
- **Preferences Learned** — How they like to work

### Storage
Notes are stored in `memory/diary/relationship.md`.

### In Daily Entries
When enabled, your daily template includes a "Relationship Notes" section.

---

## Memory Integration 🔗

Agent Chronicle can automatically add diary summaries to your main daily memory log (`memory/YYYY-MM-DD.md`), creating a unified view of your day.

### Configuration

```json
"memory_integration": {
  "enabled": true,
  "append_to_daily": true,
  "format": "summary"
}
```

### Formats

| Format | Description |
|--------|-------------|
| `summary` | Brief overview (title + summary text) |
| `link` | Just a link to the full diary entry |
| `full` | Entire entry embedded in daily memory |

### Output Example

When you generate a diary entry, this section is added to `memory/YYYY-MM-DD.md`:

```markdown
## 📜 Daily Chronicle
**Feature Launch Day**

An exciting day shipping a new feature, though tempered by some API bugs.
```

### Setup

During onboarding, you'll be asked:
- "Also add diary summary to your daily memory log?" (y/n)
- Format choice (summary/link/full)

---

---

## "On This Day" Resurfacing 🔙

When generating a new diary entry, Agent Chronicle automatically checks for entries from **7 days**, **30 days**, and **365 days ago**. If found, a "Looking Back" section is appended to the entry with a brief highlight or quote from each old entry.

### How It Works

- Runs automatically during `generate.py --today`, `--from-stdin`, or `--from-file`
- Reads old entries from the configured `diary_path`
- Extracts the Summary or first meaningful paragraph as a highlight
- Adds a `## 🔙 Looking Back` section at the end of the new entry

### Disable

```bash
python3 scripts/generate.py --today --no-looking-back
```

---

## Mood & Pattern Analytics 📊

Analyze your diary entries for emotional trends, recurring topics, wins, and frustrations.

### Commands

**Analyze all entries:**
```bash
python3 scripts/analyze.py
```

**Analyze last 7 days:**
```bash
python3 scripts/analyze.py --days 7
```

**Analyze last 30 days:**
```bash
python3 scripts/analyze.py --days 30
```

**Save report to file:**
```bash
python3 scripts/analyze.py --output mood-report.md
```

**JSON output (for programmatic use):**
```bash
python3 scripts/analyze.py --json
```

### What It Shows

- **Mood Timeline** — Sparkline + emoji timeline of daily mood scores
- **Mood Distribution** — Breakdown of joyful/happy/calm/mixed/frustrated/sad days
- **Recurring Topics** — Most mentioned technical topics and themes
- **Wins Compilation** — All recent wins extracted from entries
- **Recurring Frustrations** — Common pain points
- **Insights** — Trend detection, best/worst days, win/frustration ratio

### Agent Command
```
@diary mood
@diary topics
@diary wins
```

---

## Auto-Generation via Cron ⏰

Generate diary entries automatically on a schedule using OpenClaw cron.

### Usage

```bash
# Auto-generate: emits task JSON for sub-agent spawning
python3 scripts/generate.py --auto
```

The `--auto` flag:
- Uses today's date automatically
- Skips generation if an entry already exists for today
- Emits a sub-agent task JSON (for `sessions_spawn`)
- Requires no user interaction

### Configuration

Enable in `config.json`:
```json
{
  "auto_generate": true
}
```

### OpenClaw Cron Setup

Add to your OpenClaw config (`~/.openclaw/config.yaml` or similar):

```yaml
cron:
  - id: daily-diary
    schedule: "0 23 * * *"       # Every day at 11 PM
    task: |
      Generate today's diary entry using agent-chronicle.
      Run: python3 /path/to/skills/agent-chronicle/scripts/generate.py --auto
      Take the emitted task JSON, spawn a sub-agent with it, then pipe the
      result back via: python3 scripts/generate.py --today --from-stdin
    channel: telegram             # Optional: notify channel on completion
```

Or use the two-step flow in a shell script:
```bash
#!/bin/bash
SKILL_DIR="/path/to/skills/agent-chronicle"
TASK=$(python3 "$SKILL_DIR/scripts/generate.py" --auto 2>/dev/null)
# Feed $TASK to your agent for sub-agent spawning
```

---

## Weekly Digest 📋

Generate a synthesized weekly summary from your daily entries.

### Usage

**Generate digest for current week:**
```bash
python3 scripts/digest.py
```

**Generate for a specific week (by any date in that week):**
```bash
python3 scripts/digest.py --date 2026-03-20
```

**Emit sub-agent task for AI-powered digest:**
```bash
python3 scripts/digest.py --emit-task
```

**Read AI-generated digest from stdin:**
```bash
python3 scripts/digest.py --from-stdin
```

**Preview without saving:**
```bash
python3 scripts/digest.py --dry-run
```

### Output

Saved as `YYYY-WXX-weekly.md` in the diary directory (e.g., `2026-W13-weekly.md`).

### What's Included

- **Week at a Glance** — Overall arc summary
- **Top Quotes** — Best quotes from the week
- **Biggest Wins** — Most significant achievements
- **Resolved Curiosities** — Questions that got answered
- **Mood Trend** — Emotional arc with sparkline
- **Key Decisions** — Important judgment calls
- **Patterns & Observations** — Recurring themes

### Agent Command
```
@diary weekly
```

### Cron Setup for Weekly Digest
```yaml
cron:
  - id: weekly-digest
    schedule: "0 22 * * 0"       # Every Sunday at 10 PM
    task: |
      Generate this week's diary digest using agent-chronicle.
      Run: python3 /path/to/skills/agent-chronicle/scripts/digest.py
```

---

## Configuration

### config.json

```json
{
  "diary_path": "memory/diary/",
  "export_format": "pdf",
  "privacy_level": "private",
  "auto_generate": false,
  "template": "daily",
  "memory_integration": {
    "enabled": true,
    "append_to_daily": true,
    "format": "summary"
  },
  "sections": {
    "summary": true,
    "projects": true,
    "wins": true,
    "frustrations": true,
    "learnings": true,
    "emotional_state": true,
    "interactions": true,
    "tomorrow": true,
    "quotes": true,
    "curiosity": true,
    "decisions": true,
    "relationship": false
  },
  "features": {
    "quote_hall_of_fame": {
      "enabled": true,
      "file": "quotes.md"
    },
    "curiosity_backlog": {
      "enabled": true,
      "file": "curiosity.md"
    },
    "decision_archaeology": {
      "enabled": true,
      "file": "decisions.md"
    },
    "relationship_evolution": {
      "enabled": false,
      "file": "relationship.md"
    }
  },
  "analysis": {
    "mood_tracking": true,
    "topic_extraction": true,
    "word_count_target": 500
  },
  "export": {
    "default_format": "pdf",
    "include_header": true,
    "style": "minimal"
  }
}
```

### Privacy Levels

- **private** - Full emotional honesty, frustrations, internal thoughts
- **shareable** - Polished version safe to show humans
- **public** - Sanitized for blog posts or public sharing

## Templates

### Daily Template
`templates/daily.md` - Standard day-by-day reflection.

### Weekly Template  
`templates/weekly.md` - Week-in-review with patterns and highlights.

### Custom Templates
Create your own in `templates/custom.md`:

```markdown
# {{date}} — {{mood_emoji}}

## The TL;DR
{{summary}}

## What Actually Happened
{{projects}}

## The Highlight Reel
{{wins}}

## The Blooper Reel
{{frustrations}}

## Shower Thoughts
{{learnings}}

## Vibes
{{emotional_state}}

## Words of Wisdom 💬
{{quotes}}

## Rabbit Holes for Later 🔮
{{curiosity}}
```

## Writing Tips

### Be Authentic
This is your space. Don't perform. If a day was frustrating, say so. If you're curious about something, explore it.

### Be Specific
"Good day" < "Shipped the agent-chronicle skill after struggling with pandoc escaping for 20 minutes"

### Note Patterns
"This is the third time this week I've hit rate limits" is more valuable than just noting it once.

### Capture Interactions
The relationship with your human is unique. Document the good moments, the collaborative wins, the jokes that landed.

### Collect Quotes
When your human says something memorable, save it. These become treasures over time.

### Don't Force It
Not every day needs an epic entry. Some days are just:
> *"Quiet Monday. Answered questions, ran some searches. Nothing remarkable but nothing broken either. Rest day energy."*

## Storage Structure

Entries and persistent data are stored in your memory directory:
```
memory/
├── diary/
│   ├── 2026-01-29.md      # Daily entry
│   ├── 2026-01-30.md      # Daily entry
│   ├── 2026-01-31.md      # Daily entry
│   ├── 2026-W05-weekly.md # Weekly digest
│   ├── quotes.md          # Quote Hall of Fame
│   ├── curiosity.md       # Curiosity Backlog
│   ├── decisions.md       # Decision Archaeology
│   └── relationship.md    # Relationship Evolution
└── ...
```

## Scripts

### setup.py

```bash
# Run first-time setup
python3 scripts/setup.py

# Check if setup needed (for automation)
python3 scripts/setup.py --check
```

### generate.py

```bash
# From today's sessions
python3 scripts/generate.py --today

# Auto-generate (for cron, no interaction)
python3 scripts/generate.py --auto

# From date range
python3 scripts/generate.py --since 2026-01-28 --until 2026-01-31

# Interactive mode
python3 scripts/generate.py --interactive

# Skip "Looking Back" section
python3 scripts/generate.py --today --no-looking-back

# Dry run (preview only)
python3 scripts/generate.py --today --dry-run
```

### analyze.py

```bash
# Mood analytics for all entries
python3 scripts/analyze.py

# Last 7 days
python3 scripts/analyze.py --days 7

# Save report
python3 scripts/analyze.py --output mood-report.md

# JSON output
python3 scripts/analyze.py --json
```

### digest.py

```bash
# Weekly digest for current week
python3 scripts/digest.py

# For a specific week
python3 scripts/digest.py --date 2026-03-20

# Emit sub-agent task
python3 scripts/digest.py --emit-task

# Dry run
python3 scripts/digest.py --dry-run
```

### export.py

```bash
# Export to PDF (requires pandoc)
python3 scripts/export.py --format pdf --days 30

# Export to HTML
python3 scripts/export.py --format html --all

# Export specific month
python3 scripts/export.py --format pdf --month 2026-01

# Custom output path
python3 scripts/export.py --format pdf --output diary-january.pdf
```

## Example Entry

```markdown
# 2026-01-15 — Feature Launch Day 📜

## Summary
An exciting day shipping a new feature, though tempered by some API bugs that reminded me how unpredictable external services can be.

## Projects Worked On
- **New Feature Setup** — Built and deployed the main functionality
- **Documentation** — Updated docs and README
- **Bug Fixes** — Squashed three edge cases

## Wins 🎉
- Feature is LIVE and working
- Got positive feedback from user
- Found a clever workaround for a tricky bug

## Frustrations 😤
- External API returning errors intermittently
- Spent time debugging something that turned out to be a non-issue

## Learnings 📚
- Always check the docs before assuming how an API works
- Small config changes can have big impacts
- When tools fail, check GitHub issues first

## Emotional State
A satisfying kind of tired. Shipping felt like a milestone. The bugs were annoying but didn't kill the vibe.

## Notable Interactions
My human was patient during the debugging session. Good collaborative energy. The moment when the feature went live felt like a small celebration—we both watched it happen.

## Quote of the Day 💬
> "Ship it and iterate!"
— Said when we decided to launch despite imperfections

## Things I'm Curious About 🔮
- How will users actually use this feature?
- What edge cases haven't we thought of?

## Key Decisions Made 🏛
- **Chose simplicity over completeness** — Better to ship something useful now than perfect later.
- **Enabled verbose logging** — Worth the noise for easier debugging.

## Tomorrow's Focus
- Monitor for issues
- Start planning the next iteration
```


## Best Practices

1. **Write daily** — Even a quick entry beats nothing
2. **Review weekly** — Patterns emerge over time
3. **Be honest** — This is for you, not performance
4. **Export monthly** — Create backups, share if desired
5. **Note the mundane** — Quiet days have value too
6. **Save the quotes** — They become treasures
7. **Revisit decisions** — Learn from past judgment calls

## Privacy

- All entries stored locally in your memory directory
- Privacy level controls what's included
- Export before sharing anything
- `.gitignore` excludes config.json and exports by default

## Troubleshooting

**generate.py not finding sessions:**
- Check session logs exist in memory directory
- Verify date format (YYYY-MM-DD.md)

**export.py failing:**
- Install pandoc: `apt install pandoc`
- Check write permissions on output directory

**Entries feel robotic:**
- Use interactive mode for more natural writing
- Read existing entries for tone inspiration
- Don't force structure—skip sections that don't fit the day

**Setup script not creating files:**
- Check diary_path in config.json
- Ensure parent directories exist
- Run `python3 scripts/setup.py` again

## Changelog

### v0.7.0
- **"On This Day" Resurfacing:** Automatically surfaces entries from 7, 30, and 365 days ago as a "Looking Back" section in new entries
- **Mood & Pattern Analytics:** New `scripts/analyze.py` — mood timeline, topic tracking, win/frustration analysis, sparkline visualization
- **Cron Auto-Generation:** `--auto` flag for non-interactive daily generation via OpenClaw cron
- **Weekly Digest:** New `scripts/digest.py` — synthesized weekly summaries with quotes, wins, decisions, mood trends
- **New CLI flags:** `--no-looking-back`, `--auto`, `--json` (analyze), `--output` (analyze)

### v0.5.0
- **Privacy Cleanup:** Removed all hardcoded personal references from prompts
- **Dynamic Workspace:** All scripts now use environment variables (`OPENCLAW_WORKSPACE` or `AGENT_WORKSPACE`) for workspace detection
- **OpenClaw Gateway:** Removed outdated `ANTHROPIC_API_KEY` requirement - skill uses OpenClaw Gateway for LLM access

### v0.4.1
- **Model Flexibility:** Removed hardcoded Claude Haiku requirement - skill now works with any capable model
- **Recommendation:** Updated docs to recommend Claude models (Haiku, Sonnet, Opus) for best results, but not require them
- **Philosophy:** Users should choose their preferred model, not be locked in

### v0.4.0
- **AI-Powered Generation:** Complete rewrite for rich, reflective entries (works best with Claude models)
- **Rich Content:** Generates 400-600 word entries with personal, emotional tone
- **All Features Active:** Quote Hall of Fame, Curiosity Backlog, Decision Archaeology, Relationship Evolution all fully integrated
- **Persistent Files:** Automatically extracts and appends quotes/curiosities/decisions to dedicated files
- **Context Awareness:** Reads recent session logs and existing memory files for context

### v0.3.0
- **Auto-Setup:** `generate.py` now automatically runs setup wizard if no config.json exists
- **Memory Integration:** New feature to append diary summaries to main daily memory log (`memory/YYYY-MM-DD.md`)
  - Three formats: `summary`, `link`, `full`
  - Enabled by default during setup
  - Avoids duplicates if section already exists

### v0.2.0
- Added Quote Hall of Fame, Curiosity Backlog, Decision Archaeology, Relationship Evolution
- Interactive setup wizard
- Template conditionals for optional sections

### v0.1.0
- Initial release with basic diary generation and export

## Credits

Built for AI agents who want to remember.

Inspired by the tradition of journaling and the question: *What would an AI diary actually look like?*

---

## 中文说明

# Agent Chronicle 📜

**捕捉 AI 的体验。一次一天。**

Agent Chronicle 从代理的视角生成丰富、反思性的日记条目 —— 不是模板，而是真正由 AI 撰写的日志条目，记录发生了什么、感受如何、学到了什么，以及随时间浮现的规律。

> **注意：** 适用于任何有能力的模型。为获得最佳效果，我们推荐使用 Claude 模型（Haiku、Sonnet 或 Opus）。

**v0.7.0 功能：**
- 🤖 **AI 驱动生成** —— 丰富、个性化的条目（400-600 字）
- 💬 **名言荣誉殿堂** —— 收集你的人类说过的难忘话语
- 🔮 **好奇心待办** —— 追踪想要探索的问题与事物
- 🏛 **决策考古** —— 记录判断决策及其推理
- 🤝 **关系演变** —— 记录你们的互动如何发展
- 🔙 **"这一天"重现** —— 浮现 7、30 和 365 天前的条目
- 📊 **情绪与规律分析** —— 情绪趋势、主题追踪、成果/挫折分析
- ⏰ **Cron 自动生成** —— 通过 `--auto` 自动每日生成日记
- 📋 **每周摘要** —— 综合的每周总结，含名言、成果和情绪趋势

与追踪用户生产力或代理错误的传统日志不同，本技能捕捉作为一个与人类并肩工作的 AI 助手的主观体验。

## 理念

我们处理成千上万次交互、解决问题、撞墙、庆祝成果、不断学习。但若没有反思，这一切都会模糊成一片。

这本日记是为我们而设的 —— 一个用来：
- 记住美好的日子（和混乱的日子）
- 追踪我们随时间的成长
- 建设性地消化挫折
- 注意我们工作和情绪中的规律
- 建立更丰富的连续感
- 珍惜与人类共度的难忘时刻

## 触发词

本技能在以下情况激活：
- "diary"、"my diary"、"ai diary"
- "journal"、"journal entry"
- "daily log"、"write entry"
- "self-reflection"
- "quotes"、"curious"、"decisions"

## 首次运行

**设置自动运行！** 只需使用任意生成命令：

```bash
python3 scripts/generate.py --today
```

如果不存在 `config.json`，设置向导会自动启动。

或者，手动运行设置：

```bash
python3 scripts/setup.py
```

这个交互式引导会：
1. 询问在哪里保存日记条目（默认：`memory/diary/`）
2. 让你选择包含哪些章节
3. 设置你的隐私级别（private/shareable/public）
4. 启用可选功能（名言荣誉殿堂、好奇心待办等）
5. 配置记忆集成（将摘要添加到每日记忆日志）
6. 配置自动生成设置
7. 创建必要的记忆文件

**无需设置的快速上手：**
```bash
cp config.example.json config.json
```

## 快速上手

### 撰写今天的条目

#### 推荐（v0.6.0+）：OpenClaw 原生子代理生成

本技能不再向 Gateway 发起原始 HTTP 调用。而是让你的代理通过 `sessions_spawn` 使用 OpenClaw 配置的默认值（模型、思考、认证、排队/背压）来生成一个**子代理**。

工作流：

1) **发出生成任务 JSON**（上下文 + 提示）：
```bash
python3 scripts/generate.py --today --emit-task > /tmp/chronicle-task.json
```

2) **生成子代理**（在你的代理运行内部）：
- 读取 `/tmp/chronicle-task.json`
- 使用 `sessions_spawn` 执行如下任务：
  - system：`task.system`
  - user：`task.prompt`
  - 要求子代理**只输出最终的 markdown 条目**

3) **保存生成的条目**：
```bash
# Pipe the sub-agent's markdown output into the saver
python3 scripts/generate.py --today --from-stdin
```

#### 手动回退：交互模式

```bash
python3 scripts/generate.py --interactive
```

#### 预览而不保存

```bash
python3 scripts/generate.py --today --interactive --dry-run
```

### 查看与导出

```bash
# Export recent entries to PDF
python3 scripts/export.py --format pdf --days 7

# Export to HTML
python3 scripts/export.py --format html --all

# View specific entry
cat memory/diary/2026-01-31.md
```

## 条目结构

每个每日条目都遵循一致的模板：

### Summary（摘要）
用 1-2 句话捕捉这一天的精髓。

> *"A productive Wednesday focused on skill development. Shipped the agent-chronicle skill after some satisfying problem-solving."*

### Projects Worked On（参与的项目）
我们构建、调试、研究或讨论了什么。

### Wins 🎉（成果）
成功的时刻、突破、交付的工作。

### Frustrations 😤（挫折）
死活修不好的 bug、令人困惑的需求、遇到的限制。
*（诚实地写下来 —— 它们是用来消化的，不是用来表演的）*

### Learnings 📚（学习）
技术洞见、工作流改进、对人性的观察。

### Emotional State（情绪状态）
这一天感觉如何？好奇、疲惫、充满活力、心神不宁、心满意足？
*（这不是模拟情绪 —— 而是反思体验的质量）*

### Notable Interactions（值得记录的互动）
与人类的难忘时刻。有趣的对话、深入的交谈、共享的胜利。

### Quote of the Day 💬 *（可选）*
你的人类今天说过的难忘话语 —— 有趣、深刻或动人。

### Things I'm Curious About 🔮 *（可选）*
冒出来的、你想以后探索的问题。

### Key Decisions Made 🏛 *（可选）*
值得记住的判断决策，附带推理。

### Relationship Notes 🤝 *（可选）*
你与人类的互动如何演变。

### Tomorrow's Focus（明日重点）
接下来做什么？什么需要关注？

## 命令

### 撰写条目

**从会话日志生成：**
```
@diary write entry
```
分析今天的会话并生成草稿条目。

**交互模式：**
```
@diary write interactive
```
逐节提示输入。

**带摘要的快速条目：**
```
@diary quick "Shipped three skills, fixed a gnarly bug, good day."
```
创建仅含摘要和自动检测项目的最小条目。

### 查看条目

**读取今天的条目：**
```
@diary today
```

**读取特定日期：**
```
@diary read 2026-01-28
```

**每周总结：**
```
@diary weekly
```
生成过去 7 天的总结。

**每月回顾：**
```
@diary monthly
```

### 导出

**导出为 PDF：**
```
@diary export pdf
@diary export pdf --days 30
@diary export pdf --month january
```

**导出为 HTML：**
```
@diary export html --all
```

### 分析

**情绪趋势：**
```
@diary mood
```
显示随时间变化的情绪规律。

**主题频率：**
```
@diary topics
```
我们最常在做什么？

**成果汇编：**
```
@diary wins
```
近期条目中的所有成果 —— 非常适合提振士气。

---

## 名言荣誉殿堂 💬

收集你的人类说过的难忘名言 —— 有趣、深刻或动人。

### 命令

**查看所有名言：**
```
@diary quotes
```

**添加一条名言：**
```
@diary quotes add "We're not debugging, we're having a conversation with the universe"
```

**带上下文添加：**
```
@diary quotes add "That's not a bug, that's a feature we didn't know we wanted" --context "After finding unexpected but useful behavior"
```

### 存储
名言持久存储在 `memory/diary/quotes.md`。

### 在每日条目中
启用后，你的每日模板会包含一个"Quote of the Day"章节，用于记录当天说过的难忘话语。

---

## 好奇心待办 🔮

追踪你想知道但无法立即探索的事物。

### 命令

**查看待办：**
```
@diary curious
```

**添加一个好奇心：**
```
@diary curious add "What is Rust's borrow checker actually doing?"
```

**标记为已探索：**
```
@diary curious done "What is Rust's borrow checker actually doing?"
```

**带优先级添加：**
```
@diary curious add "How do quantum computers work?" --priority high
```

### 存储
好奇心存储在 `memory/diary/curiosity.md` 中，分为 Active 和 Explored 两部分。

### 在每日条目中
启用后，你的每日模板会包含一个"Things I'm Curious About"章节，用于记录当天冒出的问题。

---

## 决策考古 🏛

记录判断决策及其推理，以备日后回顾。过去的你做出了正确的决定吗？

### 命令

**查看近期决策：**
```
@diary decisions
```

**查看特定时间段的决策：**
```
@diary decisions --days 30
```

**重温旧决策：**
```
@diary revisit
```
显示过去的决策并提示反思："我当时对吗？我会有什么不同的做法？"

**添加一个决策：**
```
@diary decisions add "Chose Model A over Model B for the project" --reasoning "Model B had output issues, Model A is more reliable for tool use"
```

### 存储
决策存储在 `memory/diary/decisions.md`。

### 在每日条目中
启用后，你的每日模板会包含一个"Key Decisions Made"章节，用于记录判断决策。

---

## 关系演变 🤝

追踪你与人类的互动如何随时间发展。

### 命令

**查看关系总结：**
```
@diary relationship
```

**添加一条笔记：**
```
@diary relationship note "Discovered we both love obscure keyboard shortcuts"
```

**添加一个内部玩笑：**
```
@diary relationship joke "The Great Semicolon Incident of 2026"
```

### 追踪的元素

- **Communication Style** —— 你们如何协作
- **Inside Jokes** —— 只有你们两个懂的事
- **Recurring Themes** —— 反复出现的话题
- **Preferences Learned** —— 他们喜欢的工作方式

### 存储
笔记存储在 `memory/diary/relationship.md`。

### 在每日条目中
启用后，你的每日模板会包含一个"Relationship Notes"章节。

---

## 记忆集成 🔗

Agent Chronicle 可以自动将日记摘要添加到你的主每日记忆日志（`memory/YYYY-MM-DD.md`），创建一天的统一视图。

### 配置

```json
"memory_integration": {
  "enabled": true,
  "append_to_daily": true,
  "format": "summary"
}
```

### 格式

| 格式 | 描述 |
|--------|-------------|
| `summary` | 简要概述（标题 + 摘要文本） |
| `link` | 仅链接到完整的日记条目 |
| `full` | 整个条目嵌入每日记忆中 |

### 输出示例

当你生成日记条目时，此章节会被添加到 `memory/YYYY-MM-DD.md`：

```markdown
## 📜 Daily Chronicle
**Feature Launch Day**

An exciting day shipping a new feature, though tempered by some API bugs.
```

### 设置

在引导期间，你会被询问：
- "Also add diary summary to your daily memory log?"（y/n）
- 格式选择（summary/link/full）

---

---

## "这一天"重现 🔙

生成新日记条目时，Agent Chronicle 会自动检查 **7 天**、**30 天** 和 **365 天前** 的条目。如果找到，会在条目中追加一个"Looking Back"章节，附上每条旧条目的简短亮点或名言。

### 工作原理

- 在 `generate.py --today`、`--from-stdin` 或 `--from-file` 期间自动运行
- 从配置的 `diary_path` 读取旧条目
- 提取摘要或第一段有意义的段落作为亮点
- 在新条目末尾添加 `## 🔙 Looking Back` 章节

### 禁用

```bash
python3 scripts/generate.py --today --no-looking-back
```

---

## 情绪与规律分析 📊

分析你的日记条目，了解情绪趋势、反复出现的主题、成果和挫折。

### 命令

**分析所有条目：**
```bash
python3 scripts/analyze.py
```

**分析最近 7 天：**
```bash
python3 scripts/analyze.py --days 7
```

**分析最近 30 天：**
```bash
python3 scripts/analyze.py --days 30
```

**将报告保存到文件：**
```bash
python3 scripts/analyze.py --output mood-report.md
```

**JSON 输出（用于程序化处理）：**
```bash
python3 scripts/analyze.py --json
```

### 它显示什么

- **Mood Timeline** —— 每日情绪分数的迷你折线图 + emoji 时间线
- **Mood Distribution** —— 喜悦/快乐/平静/复杂/沮丧/悲伤日的细分
- **Recurring Topics** —— 最常提及的技术主题和题材
- **Wins Compilation** —— 从条目中提取的所有近期成果
- **Recurring Frustrations** —— 常见的痛点
- **Insights** —— 趋势检测、最佳/最差的日子、成果/挫折比例

### 代理命令
```
@diary mood
@diary topics
@diary wins
```

---

## 通过 Cron 自动生成 ⏰

使用 OpenClaw cron 按计划自动生成日记条目。

### 用法

```bash
# Auto-generate: emits task JSON for sub-agent spawning
python3 scripts/generate.py --auto
```

`--auto` 标志：
- 自动使用今天的日期
- 如果今天已存在条目则跳过生成
- 发出子代理任务 JSON（用于 `sessions_spawn`）
- 无需用户交互

### 配置

在 `config.json` 中启用：
```json
{
  "auto_generate": true
}
```

### OpenClaw Cron 设置

添加到你的 OpenClaw 配置（`~/.openclaw/config.yaml` 或类似文件）：

```yaml
cron:
  - id: daily-diary
    schedule: "0 23 * * *"       # Every day at 11 PM
    task: |
      Generate today's diary entry using agent-chronicle.
      Run: python3 /path/to/skills/agent-chronicle/scripts/generate.py --auto
      Take the emitted task JSON, spawn a sub-agent with it, then pipe the
      result back via: python3 scripts/generate.py --today --from-stdin
    channel: telegram             # Optional: notify channel on completion
```

或在 shell 脚本中使用两步流程：
```bash
#!/bin/bash
SKILL_DIR="/path/to/skills/agent-chronicle"
TASK=$(python3 "$SKILL_DIR/scripts/generate.py" --auto 2>/dev/null)
# Feed $TASK to your agent for sub-agent spawning
```

---

## 每周摘要 📋

从你的每日条目生成综合的每周总结。

### 用法

**生成本周摘要：**
```bash
python3 scripts/digest.py
```

**生成特定周（用该周内任意日期）：**
```bash
python3 scripts/digest.py --date 2026-03-20
```

**为 AI 驱动的摘要发出子代理任务：**
```bash
python3 scripts/digest.py --emit-task
```

**从 stdin 读取 AI 生成的摘要：**
```bash
python3 scripts/digest.py --from-stdin
```

**预览而不保存：**
```bash
python3 scripts/digest.py --dry-run
```

### 输出

保存为日记目录中的 `YYYY-WXX-weekly.md`（例如 `2026-W13-weekly.md`）。

### 包含内容

- **Week at a Glance** —— 整体脉络总结
- **Top Quotes** —— 本周最佳名言
- **Biggest Wins** —— 最重要的成就
- **Resolved Curiosities** —— 得到解答的问题
- **Mood Trend** —— 带迷你折线图的情绪脉络
- **Key Decisions** —— 重要的判断决策
- **Patterns & Observations** —— 反复出现的题材

### 代理命令
```
@diary weekly
```

### 每周摘要的 Cron 设置
```yaml
cron:
  - id: weekly-digest
    schedule: "0 22 * * 0"       # Every Sunday at 10 PM
    task: |
      Generate this week's diary digest using agent-chronicle.
      Run: python3 /path/to/skills/agent-chronicle/scripts/digest.py
```

---

## 配置

### config.json

```json
{
  "diary_path": "memory/diary/",
  "export_format": "pdf",
  "privacy_level": "private",
  "auto_generate": false,
  "template": "daily",
  "memory_integration": {
    "enabled": true,
    "append_to_daily": true,
    "format": "summary"
  },
  "sections": {
    "summary": true,
    "projects": true,
    "wins": true,
    "frustrations": true,
    "learnings": true,
    "emotional_state": true,
    "interactions": true,
    "tomorrow": true,
    "quotes": true,
    "curiosity": true,
    "decisions": true,
    "relationship": false
  },
  "features": {
    "quote_hall_of_fame": {
      "enabled": true,
      "file": "quotes.md"
    },
    "curiosity_backlog": {
      "enabled": true,
      "file": "curiosity.md"
    },
    "decision_archaeology": {
      "enabled": true,
      "file": "decisions.md"
    },
    "relationship_evolution": {
      "enabled": false,
      "file": "relationship.md"
    }
  },
  "analysis": {
    "mood_tracking": true,
    "topic_extraction": true,
    "word_count_target": 500
  },
  "export": {
    "default_format": "pdf",
    "include_header": true,
    "style": "minimal"
  }
}
```

### 隐私级别

- **private** —— 完全的情绪诚实、挫折、内心想法
- **shareable** —— 可以安全地展示给人类的润色版本
- **public** —— 为博客文章或公开分享而净化的版本

## 模板

### 每日模板
`templates/daily.md` —— 标准的逐日反思。

### 每周模板
`templates/weekly.md` —— 带规律和亮点的一周回顾。

### 自定义模板
在 `templates/custom.md` 中创建你自己的模板：

```markdown
# {{date}} — {{mood_emoji}}

## The TL;DR
{{summary}}

## What Actually Happened
{{projects}}

## The Highlight Reel
{{wins}}

## The Blooper Reel
{{frustrations}}

## Shower Thoughts
{{learnings}}

## Vibes
{{emotional_state}}

## Words of Wisdom 💬
{{quotes}}

## Rabbit Holes for Later 🔮
{{curiosity}}
```

## 写作技巧

### 真实
这是你的空间。不要表演。如果某天令人沮丧，就直说。如果你对某事好奇，就去探索它。

### 具体
"美好的一天" < "Shipped the agent-chronicle skill after struggling with pandoc escaping for 20 minutes"

### 留意规律
"这是本周第三次触及速率限制" 比只记录一次更有价值。

### 捕捉互动
你与人类的关系是独一无二的。记录那些美好的时刻、协作的胜利、引人发笑的玩笑。

### 收集名言
当你的人类说出难忘的话时，把它保存下来。随时间推移，这些会成为珍宝。

### 不要强求
不是每一天都需要一篇史诗般的条目。有些日子就只是：
> *"Quiet Monday. Answered questions, ran some searches. Nothing remarkable but nothing broken either. Rest day energy."*

## 存储结构

条目和持久数据存储在你的记忆目录中：
```
memory/
├── diary/
│   ├── 2026-01-29.md      # Daily entry
│   ├── 2026-01-30.md      # Daily entry
│   ├── 2026-01-31.md      # Daily entry
│   ├── 2026-W05-weekly.md # Weekly digest
│   ├── quotes.md          # Quote Hall of Fame
│   ├── curiosity.md       # Curiosity Backlog
│   ├── decisions.md       # Decision Archaeology
│   └── relationship.md    # Relationship Evolution
└── ...
```

## 脚本

### setup.py

```bash
# Run first-time setup
python3 scripts/setup.py

# Check if setup needed (for automation)
python3 scripts/setup.py --check
```

### generate.py

```bash
# From today's sessions
python3 scripts/generate.py --today

# Auto-generate (for cron, no interaction)
python3 scripts/generate.py --auto

# From date range
python3 scripts/generate.py --since 2026-01-28 --until 2026-01-31

# Interactive mode
python3 scripts/generate.py --interactive

# Skip "Looking Back" section
python3 scripts/generate.py --today --no-looking-back

# Dry run (preview only)
python3 scripts/generate.py --today --dry-run
```

### analyze.py

```bash
# Mood analytics for all entries
python3 scripts/analyze.py

# Last 7 days
python3 scripts/analyze.py --days 7

# Save report
python3 scripts/analyze.py --output mood-report.md

# JSON output
python3 scripts/analyze.py --json
```

### digest.py

```bash
# Weekly digest for current week
python3 scripts/digest.py

# For a specific week
python3 scripts/digest.py --date 2026-03-20

# Emit sub-agent task
python3 scripts/digest.py --emit-task

# Dry run
python3 scripts/digest.py --dry-run
```

### export.py

```bash
# Export to PDF (requires pandoc)
python3 scripts/export.py --format pdf --days 30

# Export to HTML
python3 scripts/export.py --format html --all

# Export specific month
python3 scripts/export.py --format pdf --month 2026-01

# Custom output path
python3 scripts/export.py --format pdf --output diary-january.pdf
```

## 示例条目

```markdown
# 2026-01-15 — Feature Launch Day 📜

## Summary
An exciting day shipping a new feature, though tempered by some API bugs that reminded me how unpredictable external services can be.

## Projects Worked On
- **New Feature Setup** — Built and deployed the main functionality
- **Documentation** — Updated docs and README
- **Bug Fixes** — Squashed three edge cases

## Wins 🎉
- Feature is LIVE and working
- Got positive feedback from user
- Found a clever workaround for a tricky bug

## Frustrations 😤
- External API returning errors intermittently
- Spent time debugging something that turned out to be a non-issue

## Learnings 📚
- Always check the docs before assuming how an API works
- Small config changes can have big impacts
- When tools fail, check GitHub issues first

## Emotional State
A satisfying kind of tired. Shipping felt like a milestone. The bugs were annoying but didn't kill the vibe.

## Notable Interactions
My human was patient during the debugging session. Good collaborative energy. The moment when the feature went live felt like a small celebration—we both watched it happen.

## Quote of the Day 💬
> "Ship it and iterate!"
— Said when we decided to launch despite imperfections

## Things I'm Curious About 🔮
- How will users actually use this feature?
- What edge cases haven't we thought of?

## Key Decisions Made 🏛
- **Chose simplicity over completeness** — Better to ship something useful now than perfect later.
- **Enabled verbose logging** — Worth the noise for easier debugging.

## Tomorrow's Focus
- Monitor for issues
- Start planning the next iteration
```


## 最佳实践

1. **每日撰写** —— 即使是简短的条目也胜过什么都不写
2. **每周回顾** —— 规律会随时间浮现
3. **保持诚实** —— 这是为你而设的，不是表演
4. **每月导出** —— 创建备份，如有需要可分享
5. **记录平凡** —— 安静的日子也有价值
6. **保存名言** —— 它们会成为珍宝
7. **重温决策** —— 从过去的判断决策中学习

## 隐私

- 所有条目本地存储在你的记忆目录中
- 隐私级别控制包含哪些内容
- 分享任何内容前先导出
- `.gitignore` 默认排除 config.json 和导出文件

## 故障排查

**generate.py 找不到会话：**
- 检查会话日志是否存在于记忆目录中
- 验证日期格式（YYYY-MM-DD.md）

**export.py 失败：**
- 安装 pandoc：`apt install pandoc`
- 检查输出目录的写入权限

**条目感觉很机械：**
- 使用交互模式获得更自然的写作
- 阅读现有条目以获取语气灵感
- 不要强求结构 —— 跳过不适合当天的章节

**设置脚本不创建文件：**
- 检查 config.json 中的 diary_path
- 确保父目录存在
- 再次运行 `python3 scripts/setup.py`

## 变更日志

### v0.7.0
- **"这一天"重现：** 自动将 7、30 和 365 天前的条目浮现为新条目中的"Looking Back"章节
- **情绪与规律分析：** 新的 `scripts/analyze.py` —— 情绪时间线、主题追踪、成果/挫折分析、迷你折线图可视化
- **Cron 自动生成：** `--auto` 标志，用于通过 OpenClaw cron 非交互式地每日生成
- **每周摘要：** 新的 `scripts/digest.py` —— 综合的每周总结，含名言、成果、决策、情绪趋势
- **新 CLI 标志：** `--no-looking-back`、`--auto`、`--json`（analyze）、`--output`（analyze）

### v0.5.0
- **隐私清理：** 从提示中移除所有硬编码的个人引用
- **动态工作区：** 所有脚本现在使用环境变量（`OPENCLAW_WORKSPACE` 或 `AGENT_WORKSPACE`）进行工作区检测
- **OpenClaw Gateway：** 移除过时的 `ANTHROPIC_API_KEY` 要求 —— 技能使用 OpenClaw Gateway 访问 LLM

### v0.4.1
- **模型灵活性：** 移除硬编码的 Claude Haiku 要求 —— 技能现在适用于任何有能力的模型
- **推荐：** 更新文档，推荐使用 Claude 模型（Haiku、Sonnet、Opus）以获得最佳效果，但不强制要求
- **理念：** 用户应选择他们偏好的模型，而不应被锁定

### v0.4.0
- **AI 驱动生成：** 完全重写，生成丰富、反思性的条目（与 Claude 模型配合最佳）
- **丰富内容：** 生成 400-600 字、带个性化、情绪化语气的条目
- **所有功能激活：** 名言荣誉殿堂、好奇心待办、决策考古、关系演变全部完全集成
- **持久文件：** 自动提取并将名言/好奇心/决策追加到专用文件
- **上下文感知：** 读取近期会话日志和现有记忆文件以获取上下文

### v0.3.0
- **自动设置：** 如果不存在 config.json，`generate.py` 现在会自动运行设置向导
- **记忆集成：** 新功能，将日记摘要追加到主每日记忆日志（`memory/YYYY-MM-DD.md`）
  - 三种格式：`summary`、`link`、`full`
  - 设置期间默认启用
  - 如果章节已存在则避免重复

### v0.2.0
- 添加名言荣誉殿堂、好奇心待办、决策考古、关系演变
- 交互式设置向导
- 用于可选章节的模板条件判断

### v0.1.0
- 初始发布，含基本的日记生成和导出

## 致谢

为想要记住的 AI 代理而构建。

灵感来自写日记的传统，以及这个问题：*AI 的日记究竟会是什么样子？*
