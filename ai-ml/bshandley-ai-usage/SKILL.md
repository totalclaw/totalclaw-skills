---
name: ai-usage
description: |
  检查 Anthropic 和其他提供商的 AI 使用情况。
  使用时：
  1. 用户询问AI使用情况、代币使用情况或配额
  2. 用户说“我的人工智能使用情况是多少”或“我使用了多少”
  3. 用户询问 Anthropic/Claude 的使用或限制
  4. 用户询问人工智能的成本或支出
  5. 心跳期间监控使用情况（每日检查）
description_en: >-
  Check AI usage for Anthropic and other providers. Use when: 1. Users ask about AI usage, token usage, or quota 2. Users say "what's my AI usage" or "how much have I used" 3. Users ask about Anthropic/Claude usage or limits 4. Users ask about AI cost or spending 5. Monitoring usage during heartbeat (daily check)
description_ar: "فحص استخدام الذكاء الاصطناعي في Anthropic ومزودين آخرين. متى يُستخدم: 1. يسأل المستخدم عن استخدام الذكاء الاصطناعي أو استخدام الرموز أو الحصة 2. يقول المستخدم «ما مقدار استخدامي للذكاء الاصطناعي» أو «كم استخدمت» 3. يسأل المستخدم عن استخدام أو حدود Anthropic/Claude 4. يسأل المستخدم عن تكلفة الذكاء الاصطناعي أو الإنفاق 5. مراقبة الاستخدام أثناء نبضة القلب (فحص يومي)"
description_ms: >-
  Semak penggunaan AI Anthropic dan pembekal lain. Guna apabila: 1. Pengguna bertanya tentang penggunaan AI, penggunaan token atau kuota 2. Pengguna berkata "berapa penggunaan AI saya" atau "berapa banyak saya guna" 3. Pengguna bertanya tentang penggunaan atau had Anthropic/Claude 4. Pengguna bertanya tentang kos atau perbelanjaan AI 5. Pantau penggunaan semasa denyutan jantung (semakan harian)
description_vi: >-
  Kiểm tra mức sử dụng AI của Anthropic và các nhà cung cấp khác. Dùng khi: 1. Người dùng hỏi về mức sử dụng AI, mức sử dụng token hoặc hạn ngạch 2. Người dùng nói "mức sử dụng AI của tôi là bao nhiêu" hoặc "tôi đã dùng bao nhiêu" 3. Người dùng hỏi về mức sử dụng hoặc giới hạn của Anthropic/Claude 4. Người dùng hỏi về chi phí hoặc chi tiêu AI 5. Giám sát mức sử dụng trong nhịp tim (kiểm tra hàng ngày)

---

# AI Usage Check

## Quick Start

```bash
python3 scripts/usage_check.py           # Pretty report with gauges
python3 scripts/usage_check.py --json    # JSON output for scripting
```

## Requirements

- **Python 3.10+** (no pip dependencies — stdlib only)
- **Claude Code** installed and authenticated (`claude` CLI in PATH) — for Anthropic quota
- **OpenClaw** installed — for session log token/cost stats

## What It Shows

**Anthropic (real quota from OAuth API):**
- Weekly utilization % with reset countdown
- 5-hour rolling window %
- Model-specific weekly (Sonnet, Opus) when available
- Extra usage spend vs monthly limit

**Other Providers (from OpenClaw session logs):**
- Token counts and call counts per model
- Auto-detects any provider OpenClaw routes through (Ollama, OpenAI, etc.)

**OpenClaw Anthropic breakdown:**
- Per-model token counts and equivalent API cost

## How It Works

- **Anthropic quota:** `GET https://api.anthropic.com/api/oauth/usage` using Claude Code's OAuth token from `~/.claude/.credentials.json` (requires `user:profile` scope)
- **Token auto-refresh:** If the token is expired, the script automatically refreshes it by invoking `claude --print -p "ok"` (Claude Code refreshes its own OAuth token on any invocation), then re-reads the updated credentials file. If Claude Code isn't installed, Anthropic quota is skipped gracefully.
- **Session stats:** Parses `~/.openclaw/agents/main/sessions/*.jsonl` for per-provider/model token and cost data

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENCLAW_SESSIONS_DIR` | `~/.openclaw/agents/main/sessions` | OpenClaw session log directory |
| `CLAUDE_CREDENTIALS_PATH` | `~/.claude/.credentials.json` | Claude Code credentials file |

## Tips

- Run via **Haiku** or a lightweight model for heartbeat/background checks — the script just needs to execute, no reasoning required
- Use `--json` for programmatic consumption (cron jobs, dashboards, alerts)
- Works with any Anthropic subscription tier (Pro, Max, Team, etc.)
