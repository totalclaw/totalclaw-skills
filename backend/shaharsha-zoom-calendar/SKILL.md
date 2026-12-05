---
name: zoom-calendar
description: |
  创建 Zoom 会议并使用适当的会议数据将其添加到 Google 日历活动
  （图标、视频条目、注释）。使用 Zoom 创建日历事件时使用，将 Zoom 添加到
  现有活动，或任何 Zoom + Google 日历集成。需要 Zoom 服务器到服务器
  OAuth 凭据和 Google 日历 (gog) 身份验证。
description_en: "Create a Zoom meeting and add it to a Google Calendar event with proper meeting data (icon, video entry, notes). Use when creating calendar events with Zoom, adding Zoom to an existing event, or any Zoom + Google Calendar integration. Requires Zoom server-to-server OAuth credentials and Google Calendar (gog) authentication."
description_ar: "إنشاء اجتماع Zoom وإضافته إلى حدث Google Calendar مع بيانات الاجتماع المناسبة (الأيقونة وإدخال الفيديو والملاحظات). يُستخدم عند إنشاء حدث تقويم باستخدام Zoom أو إضافة Zoom إلى حدث موجود أو أي تكامل بين Zoom وGoogle Calendar. يتطلب بيانات اعتماد OAuth من خادم إلى خادم في Zoom ومصادقة Google Calendar (gog)."
description_ms: "Cipta mesyuarat Zoom dan tambahkannya ke acara Google Calendar dengan data mesyuarat yang sesuai (ikon, entri video, nota). Gunakan apabila mencipta acara kalendar dengan Zoom, menambah Zoom pada acara sedia ada, atau sebarang integrasi Zoom + Google Calendar. Memerlukan kelayakan OAuth pelayan-ke-pelayan Zoom dan pengesahan Google Calendar (gog)."
description_vi: "Tạo cuộc họp Zoom và thêm vào sự kiện Google Calendar với dữ liệu cuộc họp phù hợp (biểu tượng, mục video, ghi chú). Sử dụng khi tạo sự kiện lịch bằng Zoom, thêm Zoom vào sự kiện hiện có, hoặc bất kỳ tích hợp Zoom + Google Calendar nào. Cần thông tin xác thực OAuth máy chủ-tới-máy chủ của Zoom và xác thực Google Calendar (gog)."
metadata: {"clawdbot":{"emoji":"📹","version":"1.1.0","author":"Leo 🦁","tags":["zoom","calendar","google-calendar","meetings","video-conference","scheduling"],"requires":{"env":["GOG_KEYRING_PASSWORD","GOG_ACCOUNT"],"credentials":[".credentials/zoom.json","$HOME/.config/gogcli/credentials.json"],"tools":["gog","jq","curl","base64"]}}}
allowed-tools: [exec]
---

# Zoom + Google Calendar 📹

Create Zoom meetings via API and attach them to Google Calendar events — identical to the Zoom for Google Workspace add-on UI.

## Quick Usage

```bash
bash skills/zoom-calendar/scripts/zoom_meeting.sh <event_id> "Meeting Title" "2026-03-01T11:50:00" 60
```

**Parameters:**
| Param | Description | Example |
|-------|-------------|---------|
| `event_id` | Google Calendar event ID | `dgth9d45bb93a0q7ohfnckq88k` |
| `topic` | Meeting title | `"Team Meeting"` |
| `start_time` | ISO format, no timezone (Jerusalem assumed) | `"2026-03-01T11:50:00"` |
| `duration` | Minutes (optional, default 60) | `45` |

**Output:** Join URL, Meeting ID, Password + event patched automatically.

## Typical Workflow

1. Create calendar event with `gog calendar create`
2. Run `zoom_meeting.sh` with the event ID
3. Done — conferenceData with icon, video link, and notes are set

## Critical Rules

| Rule | Detail |
|------|--------|
| **iconUri** | Use EXACTLY the URL in the script — official Zoom Marketplace icon |
| **entryPoints** | ONLY `video` — no phone, no SIP |
| **`passcode`** | Not `pin` — field name matters |
| **`meetingCode`** | Include the meeting ID here too |
| **notes** | Use `<br />` for line breaks (not `\n`) |
| **description** | Leave empty — don't duplicate info |
| **location** | Leave empty — Zoom link lives in conferenceData |
| **Default** | Do NOT add Zoom unless explicitly requested |

## Auth Setup

### Zoom (Server-to-Server OAuth)

Credentials: `.credentials/zoom.json`
```json
{"account_id": "...", "client_id": "...", "client_secret": "..."}
```

Create at marketplace.zoom.us → Develop → Server-to-Server OAuth.
Scopes: `meeting:write:admin`, `meeting:read:admin`.

### Google Calendar

Uses `gog` CLI auth. The script handles token export + refresh automatically.

**Required env vars:**
- `GOG_KEYRING_PASSWORD` — keyring password for gog CLI
- `GOG_ACCOUNT` — Google account email (e.g. `user@gmail.com`)

**Required files:**
- `$HOME/.config/gogcli/credentials.json` — Google OAuth client credentials (created by `gog auth`)
- Override path with `GOG_CREDENTIALS` env var

**Required CLI tools:** `gog`, `jq`, `curl`, `base64`
