---
version: 4.1.0
name: codecast
description: |
  通过 webhook 将编码代理会话（Claude Code、Codex、Gemini CLI 等）实时流式传输到 Discord 频道。当调用编码代理并想要透明、可观察的开发会话时使用——没有黑匣子。将 Claude Code 的 Stream-json 输出解析为干净格式的 Discord 消息，显示工具调用、文件写入、bash 命令和零 AI 令牌烧毁的结果。当被要求“流式传输到 Discord”、“中继代理输出”或“使开发会话可见”时使用。
description_en: >-
  Stream coding agent sessions (Claude Code, Codex, Gemini CLI, etc.) to a Discord channel in real time via webhook. Use when invoking coding agents and wanting transparent, observable dev sessions — no black box. Parses Claude Code's stream-json output into cleanly formatted Discord messages showing tool calls, file writes, bash commands and results with zero AI token burn. Use when asked to "stream to Discord", "relay agent output" or "make dev sessions visible".
description_ar: >-
  بث جلسات وكلاء الترميز (Claude Code وCodex و Gemini CLI وغيرها) في الوقت الفعلي إلى قناة Discord عبر webhook. استخدمها عند استدعاء وكيل ترميز وتريد جلسات تطوير شفافة وقابلة للمراقبة — دون صندوق أسود. تحلل مخرجات Stream-json من Claude Code إلى رسائل Discord منسقة نظيفة تعرض استدعاءات الأدوات وكتابة الملفات وأوامر bash والنتائج دون إهدار أي رموز AI. استخدمها عند الطلب "بث إلى Discord" أو "تمرير مخرجات الوكيل" أو "جعل جلسة التطوير مرئية".
description_ms: >-
  Strim Sesi ejen pengekodan (Claude Code, Codex, Gemini CLI dsb.) secara masa nyata ke saluran Discord melalui webhook. Gunakan apabila memanggil ejen pengekodan dan ingin Sesi pembangunan yang telus dan boleh diperhatikan—tiada kotak hitam. Huraikan output Stream-json Claude Code kepada mesej Discord berformat bersih, memaparkan panggilan alat, penulisan fail, arahan bash dan hasil tanpa pembakaran token AI. Gunakan apabila diminta untuk "strim ke Discord", "sampaikan output ejen" atau "jadikan Sesi pembangunan kelihatan".
description_vi: "Truyền trực tiếp Phiên của tác nhân lập trình (Claude Code, Codex, Gemini CLI, v.v.) đến kênh Discord qua webhook. Sử dụng khi gọi tác nhân lập trình và muốn Phiên phát triển minh bạch, có thể quan sát — không hộp đen. Phân tích đầu ra Stream-json của Claude Code thành tin nhắn Discord được định dạng gọn gàng, hiển thị lệnh gọi công cụ, ghi tệp, lệnh bash và kết quả không đốt token AI. Sử dụng khi được yêu cầu “truyền trực tiếp đến Discord”, “chuyển tiếp đầu ra tác nhân” hoặc “làm cho Phiên phát triển hiển thị”."
metadata: {"openclaw":{"emoji":"🎬","requires":{"anyBins":["unbuffer","python3"]}}}
---

# Codecast

Live-stream coding agent sessions to Discord. Zero AI tokens burned.

## Setup

First-time setup: see [references/setup.md](references/setup.md) for webhook creation, unbuffer install, bot token, and smoke test.

## Invocation

Launch with `exec background:true`. Background exec sessions survive agent turns and OpenClaw fires `notifyOnExit` automatically when the process ends.

```bash
exec background:true command:"{baseDir}/scripts/dev-relay.sh -w ~/projects/myapp -- claude -p --dangerously-skip-permissions --output-format stream-json --verbose 'Your task here'"
```

Note the session ID from the response — use it to monitor via `process`.

### Options

| Flag | Description | Default |
|------|------------|---------|
| `-w <dir>` | Working directory | Current dir |
| `-t <sec>` | Timeout | 1800 |
| `-h <sec>` | Hang threshold | 120 |
| `-n <name>` | Agent display name | Auto-detected |
| `-r <n>` | Rate limit (posts/60s) | 25 |
| `--thread` | Post into a Discord thread | Off |
| `--skip-reads` | Hide Read tool events | Off |
| `--review <url>` | PR review mode | — |
| `--parallel <file>` | Parallel tasks mode | — |
| `--resume <dir>` | Replay session | — |

For PR review, parallel tasks, Discord bridge, and Codex structured output: see [references/advanced-modes.md](references/advanced-modes.md).

## Agent Launch Checklist

1. **Start background session** → note session ID and PID from response
2. **Post to dev channel** → announce agent name, workdir, task
3. **Write breadcrumb** for completion routing:
   ```bash
   echo '{"channel":"<invoking-channel-id>","relayDir":"<relay-dir>","pid":<PID>}' > /tmp/codecast-pending-<PID>.json
   ```
4. **Log to daily memory** → session ID, relay dir, invoking channel

The breadcrumb file tells the heartbeat precheck where to post results when the session completes. It auto-detects completion by checking if the PID is still alive.

That's it. When the process ends, OpenClaw's `notifyOnExit` fires a system event + heartbeat request. The heartbeat handler reads the result from the relay dir's `stream.jsonl` and posts to the invoking channel.

## Completion Detection

OpenClaw handles this natively:
- `tools.exec.notifyOnExit: true` (default) — system event + heartbeat on process exit
- Heartbeat precheck script detects completed sessions via `/tmp/dev-relay-sessions/`
- No cron watcher needed

**Backup:** Append this to the inner agent's prompt for an additional signal:
```
When completely finished, run: openclaw system event --text "Done: <brief summary>" --mode now
```

## Monitoring

```
process poll sessionId:<id>        # Check status
process log sessionId:<id>         # View recent output
process kill sessionId:<id>        # Stop session
```

## Agent Support

| Agent | Output Mode | Status |
|-------|------------|--------|
| Claude Code | stream-json | Full support |
| Codex | --json JSONL | Full support |
| Any CLI | Raw ANSI | Basic support |

## Session Tracking

- **Active sessions:** `/tmp/dev-relay-sessions/<PID>.json` (auto-removed on end)
- **Event logs:** `/tmp/dev-relay.XXXXXX/stream.jsonl` (7-day auto-cleanup)
- **Interactive input:** `process submit sessionId:<id> data:"message"`

## Reference Docs

- [Setup guide](references/setup.md) — first-time install, webhook, bot token
- [Advanced modes](references/advanced-modes.md) — PR review, parallel tasks, Discord bridge, Codex
- [Discord output](references/discord-output.md) — message formats, architecture, env vars, troubleshooting
