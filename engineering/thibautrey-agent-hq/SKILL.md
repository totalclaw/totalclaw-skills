---
name: agent-hq
description: 部署 Agent HQ 任务控制堆栈（Express + React + Telegram 通知程序/Jarvis 摘要），以便其他 Clawdbot 团队可以启动相同的板、高优先级观察程序和警报自动化。包括设置、遥测和自动化挂钩。
description_en: "Deploy the Agent HQ mission control stack (Express + React + Telegram Notifier/Jarvis summary) so that other Clawdbot teams can launch the same boards, high priority watchers and alert automation. Includes Settings, telemetry and automation hooks."
description_ar: "انشر حزمة التحكم في مهمة Agent HQ (Express + React + Telegram ملخص Notifier/Jarvis) حتى تتمكن فرق Clawdbot الأخرى من إطلاق نفس اللوحات والمراقبين ذوي الأولوية العالية وأتمتة التنبيه. يتضمن الإعدادات وخطافات القياس عن بعد والأتمتة."
description_ms: "Deploy timbunan kawalan tugas Agent HQ (Express + React + pemberitahuan Telegram/ringkasan Jarvis) supaya pasukan Clawdbot lain boleh melancarkan papan, pemerhati keutamaan tinggi dan automasi amaran yang sama. Termasuk Tetapan, telemetri dan cangkuk automasi."
description_vi: "Triển khai ngăn xếp điều khiển nhiệm vụ Agent HQ (Express + React + trình thông báo Telegram/tóm tắt Jarvis) để các nhóm Clawdbot khác có thể khởi chạy cùng bảng, chương trình quan sát ưu tiên cao và tự động hóa cảnh báo. Bao gồm Cài đặt, đo từ xa và các móc tự động hóa."

---

# Agent HQ Installation

## Summary

- **Backend + frontend**: Express API with SQLite board + Vite/React UI served from `frontend-react/dist`.
- **Automation pieces**: Jarvis summary (`scripts/jarvis-connector.js`), Telegram notifier (`scripts/notify-jarvis-telegram.js` + cron), plus a high-priority watcher inside `backend/server.js`.
- **Data**: `data/board.json` seeds missions/agents/cards; the board persists in `data/mission.db`.
- **Notifications**: `config/telegram.json` (or `AGENT_HQ_TELEGRAM_*` env vars) lets you send alerts to Telegram.

## Setup steps

1. Clone the repo and install deps:
   ```bash
   git clone https://github.com/thibautrey/agent-hq.git
   cd agent-hq
   npm install
   npm --prefix frontend-react install
   ```
2. Edit `config/telegram.json` with your `botToken`/`chatId` (or set `AGENT_HQ_TELEGRAM_TOKEN`/`AGENT_HQ_TELEGRAM_CHAT_ID`). Keep this file secret.
3. Build the UI and start the server:
   ```bash
   npm --prefix frontend-react run build
   npm run start:agent-hq
   ```
   The UI is served on `/` and the API lives under `/api` (default port 4000).
4. Configure cron jobs (Heartbeats + Telegram):
   - Jarvis summary: `node scripts/jarvis-connector.js` or `scripts/notify-jarvis-telegram.js --force` as needed.
   - Telegram notifier cron (see `run-telegram-notifier.sh`).
5. Use the UI to create cards or `POST /api/cards`/`/api/cards/quick` to keep Jarvis busy.

## Runtime commands

- **View board**: `curl http://localhost:4000/api/board`
- **Trigger Telegram alert**: `curl -X POST http://localhost:4000/api/notify-telegram`
- **Quick card**: `curl -X POST http://localhost:4000/api/cards/quick -H "Content-Type: application/json" -d '{"text":"Design review needed"}'`
- **Jarvis summary**: `node scripts/jarvis-connector.js`

## Tips

- Drop cards directly into `data/board.json` before first run for a seeded mission.
- `high_priority_jobs` table in SQLite prevents duplicate Telegram alerts.
- `AGENT_HQ_API_TOKEN` protects mutating endpoints for scripted integrations.

## Release notes

- **2026-02-09** – Mission-control stack created, README translated to English, changelog added, and the Clawdhub installer skill `agent-hq@1.0.0` published (now mirrored with this manifest).

Enjoy running your own Mission Control.
