---
name: food-order
description: 重新订购 Foodora 订单 + 使用 ordercli 跟踪预计到达时间/状态。未经用户明确批准，切勿确认。触发因素：订餐、重新订购、跟踪预计到达时间。
description_en: "Reorder Foodora orders + track ETA/status using ordercli. Never confirm without explicit approval from the user. Triggers: Order food, reorder, track ETA."
description_ar: "إعادة ترتيب طلبات Foodora + تتبع الوقت المتوقع/الحالة باستخدام ordercli. لا تؤكد أبدًا دون موافقة صريحة من المستخدم. المحفزات: طلب الطعام، وإعادة الطلب، وتتبع الوقت المتوقع للوصول."
description_ms: "Pesan semula pesanan Foodora + gunakan ordercli untuk menjejak ETA/status. Jangan sahkan tanpa kelulusan jelas pengguna. Pencetus: pesan makanan, pesan semula, jejak ETA."
description_vi: "Đặt lại đơn hàng Foodora + theo dõi ETA/trạng thái bằng ordercli. Không xác nhận khi chưa có sự chấp thuận rõ ràng của người dùng. Kích hoạt: đặt món, đặt lại, theo dõi ETA."
homepage: https://ordercli.sh
metadata: {"clawdbot":{"emoji":"🥡","requires":{"bins":["ordercli"]},"install":[{"id":"go","kind":"go","module":"github.com/steipete/ordercli/cmd/ordercli@latest","bins":["ordercli"],"label":"Install ordercli (go)"}]}}
---

# Food order (Foodora via ordercli)

Goal: reorder a previous Foodora order safely (preview first; confirm only on explicit user “yes/confirm/place the order”).

Hard safety rules
- Never run `ordercli foodora reorder ... --confirm` unless user explicitly confirms placing the order.
- Prefer preview-only steps first; show what will happen; ask for confirmation.
- If user is unsure: stop at preview and ask questions.

Setup (once)
- Country: `ordercli foodora countries` → `ordercli foodora config set --country AT`
- Login (password): `ordercli foodora login --email you@example.com --password-stdin`
- Login (no password, preferred): `ordercli foodora session chrome --url https://www.foodora.at/ --profile "Default"`

Find what to reorder
- Recent list: `ordercli foodora history --limit 10`
- Details: `ordercli foodora history show <orderCode>`
- If needed (machine-readable): `ordercli foodora history show <orderCode> --json`

Preview reorder (no cart changes)
- `ordercli foodora reorder <orderCode>`

Place reorder (cart change; explicit confirmation required)
- Confirm first, then run: `ordercli foodora reorder <orderCode> --confirm`
- Multiple addresses? Ask user for the right `--address-id` (take from their Foodora account / prior order data) and run:
  - `ordercli foodora reorder <orderCode> --confirm --address-id <id>`

Track the order
- ETA/status (active list): `ordercli foodora orders`
- Live updates: `ordercli foodora orders --watch`
- Single order detail: `ordercli foodora order <orderCode>`

Debug / safe testing
- Use a throwaway config: `ordercli --config /tmp/ordercli.json ...`
