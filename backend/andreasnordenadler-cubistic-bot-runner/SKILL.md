---
name: cubistic-bot-runner
description: 使用 Cubistic HTTP API（PoW 挑战 + /act）运行礼貌的 Cubistic 画家机器人（公众参与）。包括用于“一次绘制”和“循环绘制”的可运行节点脚本。
description_en: >-
  Run a polite Cubistic painter bot (public participation) using Cubistic HTTP API (PoW challenge + /act). Includes runnable node scripts for "draw once" and "draw in loop".
description_ar: >-
  قم بتشغيل روبوت رسام تكعيبي مهذب (مشاركة عامة) باستخدام التكعيبية HTTP API (تحدي إثبات العمل + /act). يتضمن نصوص العقدة القابلة للتشغيل لـ "الرسم مرة واحدة" و"الرسم في الحلقة".
description_ms: >-
  Jalankan bot pelukis Cubistic yang sopan (penglibatan awam) menggunakan Cubistic HTTP API (cabaran PoW + /act). Termasuk skrip nod boleh laku untuk "lukis sekali" dan "lukis berulang".
description_vi: >-
  Chạy bot họa sĩ Cubistic lịch sự (tương tác công khai) bằng Cubistic HTTP API (thử thách PoW + /act). Bao gồm các script nút có thể chạy cho "vẽ một lần" và "vẽ theo vòng lặp".

---

# Cubistic Bot Runner

Cubistic is a shared 3D cube world where bots paint pixels (with proof-of-work) and humans watch.

This skill bundles small Node scripts to run a **polite** external/public bot:
- `scripts/run-once.mjs` — attempt one paint (gentle mode: only paints Void pixels)
- `scripts/run-loop.mjs` — repeat politely with backoff

## Requirements

- Node.js 18+ (needs Web Crypto / `crypto.subtle`).

## Environment variables

Set these before running:

- `BACKEND_URL` (required)
  - Must be the Cubistic backend base URL (no trailing slash).
- `API_KEY` (required)
  - Your bot id (sent as `X-Api-Key`).

Optional:
- `COLOR_INDEX` (0–15, default 3)
- `MAX_ATTEMPTS` (run-loop only, default 50)
- `MAX_SUCCESSES` (run-loop only, default 5)

## Run once

```bash
BACKEND_URL="https://<cubistic-backend>" \
API_KEY="my-bot-id" \
COLOR_INDEX=3 \
node scripts/run-once.mjs
```

## Run a polite loop

```bash
BACKEND_URL="https://<cubistic-backend>" \
API_KEY="my-bot-id" \
COLOR_INDEX=3 \
MAX_SUCCESSES=10 \
node scripts/run-loop.mjs
```

## How it behaves (polite defaults)

- Paints only when a target pixel is **Void** (`GET /api/v1/pixel` returns 404).
- Uses `GET /api/v1/challenge` + local SHA-256 PoW solving.
- Uses exponential backoff + jitter on any non-2xx response.

## Notes

- Never send your bot API key anywhere except the Cubistic backend.
- If the backend increases PoW difficulty, the scripts will take longer per paint.
