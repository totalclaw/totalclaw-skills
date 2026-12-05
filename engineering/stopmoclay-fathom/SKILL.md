---
name: fathom
description: 连接到 Fathom AI 以获取通话录音、文字记录和摘要。当用户询问他们的会议、通话历史记录或想要搜索过去的对话时使用。
description_en: "Connect to Fathom AI for call recordings, transcripts, and summaries. Used when users are asking about their meetings, call history or want to search past Chat."
description_ar: "اتصل بـ Fathom AI لتسجيلات المكالمات والنصوص والملخصات. يُستخدم عندما يسأل المستخدمون عن اجتماعاتهم أو سجل المكالمات أو يريدون البحث فيما بعد المحادثة."
description_ms: "Sambung ke Fathom AI untuk mendapatkan rakaman panggilan, transkrip dan ringkasan. Gunakan apabila pengguna bertanya tentang mesyuarat mereka, sejarah panggilan atau ingin mencari Sembang lepas."
description_vi: "Kết nối tới Fathom AI để lấy bản ghi âm cuộc gọi, bản ghi văn bản và tóm tắt. Dùng khi người dùng hỏi về cuộc họp, lịch sử cuộc gọi hoặc muốn tìm kiếm Trò chuyện trước đây."
read_when:
  - User asks about their Fathom calls or meetings
  - User wants to search call transcripts
  - User needs a call summary or action items
  - User wants to set up Fathom integration
metadata:
  clawdbot:
    emoji: "📞"
    requires:
      bins: ["curl", "jq"]
---

# Fathom Skill

Connect to [Fathom AI](https://fathom.video) to fetch call recordings, transcripts, and summaries.

## Setup

### 1. Get Your API Key
1. Go to [developers.fathom.ai](https://developers.fathom.ai)
2. Create an API key
3. Copy the key (format: `v1XDx...`)

### 2. Configure
```bash
# Option A: Store in file (recommended)
echo "YOUR_API_KEY" > ~/.fathom_api_key
chmod 600 ~/.fathom_api_key

# Option B: Environment variable
export FATHOM_API_KEY="YOUR_API_KEY"
```

### 3. Test Connection
```bash
./scripts/setup.sh
```

---

## Commands

### List Recent Calls
```bash
./scripts/list-calls.sh                    # Last 10 calls
./scripts/list-calls.sh --limit 20         # Last 20 calls
./scripts/list-calls.sh --after 2026-01-01 # Calls after date
./scripts/list-calls.sh --json             # Raw JSON output
```

### Get Transcript
```bash
./scripts/get-transcript.sh 123456789      # By recording ID
./scripts/get-transcript.sh 123456789 --json
./scripts/get-transcript.sh 123456789 --text-only
```

### Get Summary
```bash
./scripts/get-summary.sh 123456789         # By recording ID
./scripts/get-summary.sh 123456789 --json
```

### Search Calls
```bash
./scripts/search-calls.sh "product launch" # Search transcripts
./scripts/search-calls.sh --speaker "Lucas"
./scripts/search-calls.sh --after 2026-01-01 --before 2026-01-15
```

---

## API Reference

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/meetings` | GET | List meetings with filters |
| `/recordings/{id}/transcript` | GET | Full transcript with speakers |
| `/recordings/{id}/summary` | GET | AI summary + action items |
| `/webhooks` | POST | Register webhook for auto-sync |

**Base URL:** `https://api.fathom.ai/external/v1`  
**Auth:** `X-API-Key` header

---

## Filters for list-calls

| Filter | Description | Example |
|--------|-------------|---------|
| `--limit N` | Number of results | `--limit 20` |
| `--after DATE` | Calls after date | `--after 2026-01-01` |
| `--before DATE` | Calls before date | `--before 2026-01-15` |
| `--cursor TOKEN` | Pagination cursor | `--cursor eyJo...` |

---

## Output Formats

| Flag | Description |
|------|-------------|
| `--json` | Raw JSON from API |
| `--table` | Formatted table (default for lists) |
| `--text-only` | Plain text (transcripts only) |

---

## Examples

### Get your last call's summary
```bash
# Get latest call ID
CALL_ID=$(./scripts/list-calls.sh --limit 1 --json | jq -r '.[0].recording_id')

# Get summary
./scripts/get-summary.sh $CALL_ID
```

### Export all calls from last week
```bash
./scripts/list-calls.sh --after $(date -d '7 days ago' +%Y-%m-%d) --json > last_week_calls.json
```

### Find calls mentioning a topic
```bash
./scripts/search-calls.sh "quarterly review"
```

---

## Troubleshooting

| Error | Solution |
|-------|----------|
| "No API key found" | Run setup or set `FATHOM_API_KEY` |
| "401 Unauthorized" | Check API key is valid |
| "429 Rate Limited" | Wait and retry |
| "Recording not found" | Verify recording ID exists |

---

## Webhook Setup (Advanced)

For automatic transcript ingestion, see the webhook setup guide:
```bash
./scripts/setup-webhook.sh --url https://your-endpoint.com/webhook
```

Requires a publicly accessible HTTPS endpoint.
