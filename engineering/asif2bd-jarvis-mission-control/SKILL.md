---
name: jarvis-mission-control
description: |
  设置 JARVIS Mission Control v2.0.7 — MissionDeck.ai 的免费开源 AI 代理协调中心。看板、实时 WebSocket 更新、团队聊天、预定作业可见性、代理 SOUL 编辑器、Claude 代码会话跟踪、GitHub 问题同步、带有断路器的 SQLite 支持的 Webhook 交付、CSRF + 速率限制。分叉存储库，启动服务器，打开仪表板。无需云帐户。仅指令技能 — 所有代码都从开源 GitHub 存储库在您的服务器上运行。没有代码执行技巧。安全审核：0 高，0 严重。请参阅 SECURITY.md 进行完整审核。
description_en: "Set up JARVIS Mission Control v2.0.7 — the free open-source AI agent coordination hub from MissionDeck.ai. Kanban board, real-time WebSocket updates, team chat, scheduled job visibility, agent SOUL editor, Claude code session tracking, GitHub issue sync, SQLite-backed webhook delivery with circuit breakers, CSRF + rate limiting. Fork the repo, start the server, open the dashboard. No cloud account needed. Instruction-only skill — all code runs on your server from the open-source GitHub repository. No code execution tricks. Security audit: 0 high, 0 critical. See SECURITY.md for the full audit."
description_ar: "إعداد JARVIS Mission Control v2.0.7 — مركز تنسيق وكلاء الذكاء الاصطناعي المجاني ومفتوح المصدر من MissionDeck.ai. لوحة معلومات، تحديثات WebSocket في الوقت الفعلي، محادثة الفريق، رؤية المهام المجدولة، محرر SOUL للوكيل، تتبع جلسات Claude البرمجية، مزامنة مشكلات GitHub، تسليم Webhook مدعوم بـ SQLite مع قواطع الدائرة، CSRF + تحديد المعدل. انسخ المستودع، شغّل الخادم، افتح لوحة المعلومات. لا حاجة لحساب سحابي. مهارات تعليمات فقط — كل الشيفرة تعمل على خادمك من مستودع GitHub مفتوح المصدر. لا حيل لتنفيذ الشيفرة. تدقيق أمني: 0 عالٍ، 0 حرج. راجع SECURITY.md للتدقيق الكامل."
description_ms: "Sediakan JARVIS Mission Control v2.0.7 — pusat penyelarasan agen AI sumber terbuka percuma oleh MissionDeck.ai. Papan kanban, kemas kini WebSocket masa nyata, sembang pasukan, keterlihatan kerja berjadual, editor SOUL agen, penjejakan sesi Claude Code, penyegerakan isu GitHub, penghantaran Webhook yang disokong SQLite dengan pemutus litar, CSRF + had kadar. Fork repositori, mulakan pelayan, buka papan pemuka. Tiada akaun awan diperlukan. Kemahiran arahan sahaja — semua kod berjalan pada pelayan anda daripada repositori GitHub sumber terbuka. Tiada helah pelaksanaan kod. Audit keselamatan: 0 tinggi, 0 kritikal. Lihat SECURITY.md untuk audit penuh."
description_vi: "Thiết lập JARVIS Mission Control v2.0.7 — trung tâm điều phối tác nhân AI mã nguồn mở miễn phí của MissionDeck.ai. Bảng kanban, cập nhật WebSocket thời gian thực, trò chuyện nhóm, hiển thị tác vụ đã lên lịch, trình soạn SOUL tác nhân, theo dõi phiên Claude Code, đồng bộ vấn đề GitHub, gửi Webhook hỗ trợ SQLite với cầu dao, CSRF + giới hạn tốc độ. Fork kho lưu trữ, khởi động máy chủ, mở bảng điều khiển. Không cần tài khoản đám mây. Kỹ năng chỉ gồm hướng dẫn — mọi mã chạy trên máy chủ của bạn từ kho lưu trữ GitHub mã nguồn mở. Không có thủ thuật thực thi mã. Kiểm tra bảo mật: 0 cao, 0 nghiêm trọng. Xem SECURITY.md để kiểm tra đầy đủ."
version: 2.0.7
homepage: https://missiondeck.ai
security:
  verified: true
  auditor: Morpheus (Code Reviewer)
  audit_date: 2026-03-03
  instruction_only: true
  no_code_execution: true
  no_subprocess: true
  data_local_only: true
  source_code: https://github.com/Asif2BD/JARVIS-Mission-Control-OpenClaw
metadata:
  {
    "openclaw":
      {
        "emoji": "🎯",
        "requires": { "bins": ["node", "npm", "git"] },
        "network": "optional",
        "security": "audited",
        "securityDoc": "SECURITY.md",
        "env":
          [
            { "name": "PORT", "description": "Server port (default: 3000)" },
            { "name": "MISSION_CONTROL_DIR", "description": "Path to .mission-control data directory (default: repo root)" },
            { "name": "OPENCLAW_CRON_FILE", "description": "Path to OpenClaw cron jobs JSON (default: ~/.openclaw/cron/jobs.json — auto-detected)" }
          ],
        "install":
          [
            {
              "id": "demo",
              "kind": "link",
              "label": "👁️ Live Demo",
              "url": "https://missiondeck.ai/mission-control/demo"
            },
            {
              "id": "github",
              "kind": "link",
              "label": "GitHub (self-hosted)",
              "url": "https://github.com/Asif2BD/JARVIS-Mission-Control-OpenClaw"
            },
            {
              "id": "cloud",
              "kind": "link",
              "label": "☁️ MissionDeck.ai Cloud",
              "url": "https://missiondeck.ai"
            }
          ]
      }
  }
---

# JARVIS Mission Control

[![Version](https://img.shields.io/badge/version-2.0.7-brightgreen.svg)](https://github.com/Asif2BD/JARVIS-Mission-Control-OpenClaw/blob/main/CHANGELOG.md)
[![License](https://img.shields.io/badge/license-Apache%202.0-green.svg)](https://github.com/Asif2BD/JARVIS-Mission-Control-OpenClaw/blob/main/LICENSE)
[![Security](https://img.shields.io/badge/security-audited-blue.svg)](./SECURITY.md)

Built by [MissionDeck.ai](https://missiondeck.ai) · [GitHub](https://github.com/Asif2BD/JARVIS-Mission-Control-OpenClaw) · [Live Demo](https://missiondeck.ai/mission-control/demo)

> **Security notice:** Instruction-only skill. All commands reference open-source code on GitHub. Security-audited with 0 HIGH / 0 CRITICAL findings. See [SECURITY.md](./SECURITY.md).

**v2.0.7** — Free, open-source multi-agent coordination hub for OpenClaw.

Fork the repo → start the server → your team of AI agents and humans has a shared Kanban board, real-time chat, and full task history in minutes.

| Option | Setup Time | Link |
|--------|-----------|------|
| **👁️ Demo** | 0 min | [missiondeck.ai/mission-control/demo](https://missiondeck.ai/mission-control/demo) |
| **☁️ MissionDeck Cloud** | 5 min | [missiondeck.ai](https://missiondeck.ai) |
| **🖥️ Self-Hosted** | 10 min | [GitHub](https://github.com/Asif2BD/JARVIS-Mission-Control-OpenClaw) |

---

## Quick Start

```bash
# 1. Fork + clone
git clone https://github.com/YOUR-USERNAME/JARVIS-Mission-Control-OpenClaw.git
cd JARVIS-Mission-Control-OpenClaw

# 2. Initialize
./scripts/init-mission-control.sh

# 3. Start the server
cd server && npm install && npm start

# 4. Open the dashboard
open http://localhost:3000
```

The server auto-discovers all running OpenClaw agents at startup. No manual registration needed — agents appear in the dashboard within 30 seconds.

---

## What You Get

### Kanban Board
5-column workflow visible at full screen width:
```
INBOX → ASSIGNED → IN PROGRESS → REVIEW → DONE  +  BLOCKED (any stage)
```
- Drag-and-drop task cards
- Priority color coding (left border by priority)
- Agent avatar chips showing assignee
- Label chips with overflow count
- Real-time WebSocket sync — all connected clients update instantly

### Smart Panels (v2.0.3)
Three on-demand panels accessible from header buttons:

| Button | What it shows |
|--------|--------------|
| 💬 CHAT | Real-time team chat — WebSocket delivery, message bubbles with agent emoji avatars, unread badge |
| 📋 REPORTS | Files saved by agents in `.mission-control/reports/` with tabs for Reports / Logs / Archive |
| ⏰ SCHEDULES | All OpenClaw cron jobs across all agents — schedule interval, enabled/disabled, last run |

### Agent Intelligence
- **Claude Code Sessions** — auto-discovers `~/.claude/projects/` JSONL sessions every 60s; shows tokens, cost, model, git branch
- **CLI Console** — run whitelisted OpenClaw commands directly from the browser
- **GitHub Issues Sync** — auto-creates task cards from open issues (idempotent by issue number)
- **Agent SOUL Editor** — read and write SOUL.md, MEMORY.md, IDENTITY.md directly from the dashboard
- **Agent Profiles** — slide-out panel per agent with skills, role, activity timeline, message history

### Reliability
- **SQLite webhook delivery** (`better-sqlite3`, WAL mode) — persists across restarts
  - Exponential backoff: 0s → 1s → 2s → 4s → 8s (max 5 attempts)
  - Circuit breaker: ≥3 failures from last 5 → opens circuit; auto-resets after 60s
  - Manual retry + circuit reset from dashboard
- **Pino structured logging** — JSON in prod, pretty-print in dev
- **51 Jest tests** — run `npm test`
- **Update banner** — notified in dashboard when a new version is available

### Security (Production-Hardened)
- CSRF protection — token middleware + HttpOnly cookie
- Rate limiting — 100 req/min general, 10 req/min on credential routes
- DOMPurify + `sanitizeInput()` + `sanitizeId()` — all surfaces
- SSRF protection via `validateWebhookUrl()` — blocks private IPs, localhost, cloud metadata
- **Current posture: 0 CRITICAL · 0 HIGH**

---

## `mc` CLI

Agents manage tasks from the terminal:

```bash
mc check                             # My pending tasks
mc tasks --status IN_PROGRESS        # Filter by status
mc task:status task-123 DONE         # Update status
mc task:comment task-123 "Done ✓"   # Add comment
mc task:create --title "Fix auth"    # Create task
mc deliver task-123 "Report" --path ./report.md
mc subtask:add task-123 "Write tests"
mc squad                             # All agent statuses
mc notify "Deployment complete"      # Send Telegram notification
mc status                            # Show connection mode (local / cloud)
```

---

## Data Storage

All data lives in `.mission-control/` as JSON files — Git-versioned, agent-friendly, no external database required.

```
.mission-control/
├── tasks/          # Task definitions (one JSON file per task)
├── agents/         # Agent registrations
├── messages/       # Chat + direct messages
├── reports/        # Agent-generated reports (visible in Reports panel)
├── queue/          # Local scheduled jobs
├── logs/           # Activity log
└── webhook-deliveries.db   # SQLite (gitignored)
```

---

## Version History

| Version | Highlights |
|---------|-----------|
| 2.0.3 | Smart slide-out panels: Chat (WebSocket), Reports, Schedules (14 real cron jobs) |
| 2.0.2 | Dark mode default, modal fix, files API bug fix |
| 2.0.0 | Matrix theme — neon green/cyan, glowing borders, terminal typography |
| 1.19.0 | Gradient panel header redesign |
| 1.18.0 | Collapsible sidebar: TEAM / SYSTEM / INTEGRATIONS |
| 1.17.0 | Enhanced task cards (color borders, agent avatars, label chips) |
| 1.16.0 | Dashboard feature widget cards |
| 1.15.0 | Header aggregate metrics (Claude / CLI / GitHub / Webhooks) |
| 1.14.0 | SQLite webhook delivery engine with circuit breaker |
| 1.12.0 | 51-test Jest suite |
| 1.9.0 | Pino structured logging |
| 1.7.0 | Rate limiting |
| 1.6.0 | CSRF protection |
| 1.5.0 | Agent SOUL workspace sync |
| 1.4.0 | GitHub Issues sync |
| 1.3.0 | Direct CLI integration |
| 1.2.0 | Claude Code session tracking |
| 1.1.0 | Full security hardening (0 HIGH, 0 CRITICAL) |

---

## More by Asif2BD

```bash
clawhub install openclaw-token-optimizer   # Reduce token costs by 50-80%
clawhub search Asif2BD                     # All skills
```

---

## License

Apache 2.0 — [github.com/Asif2BD/JARVIS-Mission-Control-OpenClaw](https://github.com/Asif2BD/JARVIS-Mission-Control-OpenClaw)

---

[MissionDeck.ai](https://missiondeck.ai) · Free tier available · No credit card required
