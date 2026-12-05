---
name: bot-status-api
description: |
  部署轻量级状态 API，公开 OpenClaw 机器人的运行时运行状况、服务连接、cron 作业、技能、系统指标等。在为 OpenClaw 代理设置监控仪表板、运行状况端点或状态页面时使用。通过配置支持任何服务（HTTP 检查、CLI 命令、文件检查）。零依赖——仅限 Node.js。
description_en: "Deploy a lightweight status API exposing the OpenClaw bot's runtime health, service connections, cron jobs, skills, system metrics, and more. Use when setting up a monitoring dashboard, health endpoint, or status page for a OpenClaw agent. Supports any service via configuration (HTTP checks, CLI commands, file checks). Zero dependencies - Node.js only."
description_ar: "نشر API حالة خفيف يعرض صحة تشغيل روبوت OpenClaw واتصالات الخدمات ومهام cron والمهارات ومقاييس النظام وغيرها. يُستخدم عند إعداد لوحة مراقبة أو نقاط نهاية للصحة أو صفحة حالة لوكيل OpenClaw. يدعم أي خدمة عبر الإعداد (فحوصات HTTP، أوامر CLI، فحوصات الملفات). بلا اعتماديات — Node.js فقط."
description_ms: "Deploy status ringan API, dedahkan kesihatan masa jalan, sambungan perkhidmatan, kerja cron, Kemahiran, metrik sistem dan lain-lain bagi bot OpenClaw. Gunakan semasa membuat papan pemuka pemantauan, titik akhir kesihatan atau halaman status untuk ejen OpenClaw. Menyokong mana-mana perkhidmatan melalui konfigurasi (semakan HTTP, arahan CLI, semakan fail). Sifar kebergantungan — hanya Node.js."
description_vi: "Triển khai trạng thái nhẹ API, công khai tình trạng vận hành thời gian chạy, kết nối dịch vụ, tác vụ cron, Kỹ năng, chỉ số hệ thống, v.v. của bot OpenClaw. Sử dụng khi tạo bảng điều khiển giám sát, điểm cuối tình trạng hoặc trang trạng thái cho tác nhân OpenClaw. Hỗ trợ mọi dịch vụ qua cấu hình (kiểm tra HTTP, lệnh CLI, kiểm tra tệp). Không phụ thuộc —— chỉ Node.js."

---

# Bot Status API

A configurable HTTP service that exposes your OpenClaw bot's operational status as JSON. Designed for dashboard integration, monitoring, and transparency.

## What It Provides

- **Bot Core:** Online status, model, context usage, uptime, heartbeat timing
- **Services:** Health checks for any HTTP endpoint, CLI tool, or file path
- **Email:** Unread counts from any email provider (himalaya, gog, etc.)
- **Cron Jobs:** Reads directly from OpenClaw's `cron/jobs.json`
- **Docker:** Container health via Portainer API
- **Dev Servers:** Auto-detects running dev servers by process grep
- **Skills:** Lists installed and available OpenClaw skills
- **System:** CPU, RAM, Disk metrics from `/proc`

## Setup

### 1. Copy the service files

Copy `server.js`, `collectors/`, and `package.json` to your desired location.

### 2. Create config.json

Copy `config.example.json` to `config.json` and customize:

```json
{
  "port": 3200,
  "name": "MyBot",
  "workspace": "/path/to/.openclaw/workspace",
  "openclawHome": "/path/to/.openclaw",
  "cache": { "ttlMs": 10000 },
  "model": "claude-sonnet-4-20250514",
  "skillDirs": ["/path/to/openclaw/skills"],
  "services": [
    { "name": "myservice", "type": "http", "url": "http://...", "healthPath": "/health" }
  ]
}
```

### Service Check Types

| Type | Description | Config |
|------|-------------|--------|
| `http` | Fetch URL, check HTTP 200 | `url`, `healthPath`, `method`, `headers`, `body` |
| `command` | Run shell command, check exit 0 | `command`, `timeout` |
| `file-exists` | Check path exists | `path` |

### 3. Run

```bash
node server.js
```

### 4. Persist (systemd user service)

```ini
# ~/.config/systemd/user/bot-status.service
[Unit]
Description=Bot Status API
After=network.target

[Service]
Type=simple
WorkingDirectory=/path/to/bot-status
ExecStart=/usr/bin/node server.js
Restart=always
RestartSec=5
Environment=PORT=3200
Environment=HOME=/home/youruser
Environment=PATH=/usr/local/bin:/usr/bin:/bin

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now bot-status
loginctl enable-linger $USER  # survive logout
```

### 5. Context/Vitals from OpenClaw

The bot should periodically write vitals to `heartbeat-state.json` in its workspace:

```json
{
  "vitals": {
    "contextPercent": 62,
    "contextUsed": 124000,
    "contextMax": 200000,
    "model": "claude-opus-4-5",
    "updatedAt": 1770304500000
  }
}
```

Add this to your HEARTBEAT.md so the bot updates it each heartbeat cycle.

## Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /status` | Full status JSON (cached) |
| `GET /health` | Simple `{"status":"ok"}` |

## Architecture

- **Zero dependencies** — Node.js built-ins only (`http`, `fs`, `child_process`)
- **Non-blocking** — All shell commands use async `exec`, never `execSync`
- **Background refresh** — Cache refreshes on interval, requests always served from cache instantly (~10ms)
- **Config-driven** — Everything in `config.json`, no hardcoded values
