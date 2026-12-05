---
name: overseerr
description: 通过 Overseerr API 请求电影/电视并监控请求状态（稳定的 Overseerr，而不是 Beta Seerr 重写）。
description_en: "Request movies/TV via Overseerr API and monitor request status (stable Overseerr, not Beta Seerr rewrite)."
description_ar: "اطلب الأفلام/البرامج التلفزيونية عبر Overserr API وراقب حالة الطلب (Overseerr المستقر، وليس إعادة كتابة Beta Seerr)."
description_ms: "Minta filem/TV dan pantau status permintaan melalui Overseerr API (Overseerr stabil, bukan tulis semula Beta Seerr)."
description_vi: "Yêu cầu phim/TV và theo dõi trạng thái yêu cầu qua Overseerr API (Overseerr ổn định, không phải bản viết lại Beta Seerr)."
homepage: https://overseerr.dev/
metadata: {"clawdbot":{"emoji":"🍿","requires":{"bins":["node"],"env":["OVERSEERR_URL","OVERSEERR_API_KEY"]},"primaryEnv":"OVERSEERR_API_KEY"}}
---

# Overseerr

Interact with a local/self-hosted Overseerr instance (search + request + status).

Note: This skill targets **Overseerr** (the current stable project), not the newer "Seerr" rewrite that is in beta.

## Setup

Set env vars (recommended via your Clawdbot config):

- `OVERSEERR_URL` (example: `http://localhost:5055`)
- `OVERSEERR_API_KEY` (Settings → General → API Key)

## Search

```bash
node {baseDir}/scripts/search.mjs "the matrix"
node {baseDir}/scripts/search.mjs "bluey" --type tv
node {baseDir}/scripts/search.mjs "dune" --limit 5
```

## Request

```bash
# movie
node {baseDir}/scripts/request.mjs "Dune" --type movie

# tv (optionally all seasons, default)
node {baseDir}/scripts/request.mjs "Bluey" --type tv --seasons all

# request specific seasons
node {baseDir}/scripts/request.mjs "Severance" --type tv --seasons 1,2

# 4K request
node {baseDir}/scripts/request.mjs "Oppenheimer" --type movie --is4k
```

## Status

```bash
node {baseDir}/scripts/requests.mjs --filter pending
node {baseDir}/scripts/requests.mjs --filter processing --limit 20
node {baseDir}/scripts/request-by-id.mjs 123
```

## Monitor (polling)

```bash
node {baseDir}/scripts/monitor.mjs --interval 30 --filter pending
```

Notes:
- This skill uses `X-Api-Key` auth.
- Overseerr can also push updates via webhooks; polling is a simple baseline.
