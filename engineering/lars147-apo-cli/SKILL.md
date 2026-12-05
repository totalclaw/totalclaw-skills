---
name: apo-cli
description: |
  通过 apo-cli 从 apohealth.de 搜索并订购药品。用于药物搜索（按名称或 PZN）、产品详细信息、类别浏览和购物车管理。当用户提及 Apotheke、pharmacy、Medikament、medicine、PZN、apohealth 或 health products 时触发。
description_en: "Search and order medicines from apohealth.de via apo-cli. Use for medicine search (by name or PZN), product details, category browsing and cart management. Triggers when the user mentions Apotheke, pharmacy, Medikament, medicine, PZN, apohealth or health products."
description_ar: "البحث عن الأدوية وطلبها من apohealth.de عبر apo-cli. تُستخدم للبحث عن الأدوية (بالاسم أو PZN) وتفاصيل المنتجات وتصفح الفئات وإدارة سلة التسوق. تُفعّل عند ذكر المستخدم Apotheke أو pharmacy أو Medikament أو medicine أو PZN أو apohealth أو health products."
description_ms: "Cari dan pesan ubat dari apohealth.de melalui apo-cli. Untuk carian ubat (mengikut nama atau PZN), butiran produk, semakan kategori dan pengurusan troli. Dicetuskan apabila pengguna menyebut Apotheke, farmasi, Medikament, ubat, PZN, apohealth atau produk kesihatan."
description_vi: "Tìm kiếm và đặt thuốc từ apohealth.de qua apo-cli. Dùng để tìm thuốc (theo tên hoặc PZN), xem chi tiết sản phẩm, duyệt danh mục và quản lý giỏ hàng. Kích hoạt khi người dùng nhắc đến Apotheke, pharmacy, Medikament, medicine, PZN, apohealth hoặc health products."

---

# apohealth.de / apo-cli Skill

Search pharmacy products and manage cart on apohealth.de using `apo-cli` — a pure-Python CLI bundled in this skill at `{baseDir}/apo_cli.py`.

## Setup

1. **Python 3.9+** required (no external dependencies)
2. No login needed — apohealth.de works without authentication

## Critical Rules

1. **NEVER complete a purchase** — Only build cart. User must checkout themselves.
2. **Always provide the cart URL** when interacting via chat: `https://www.apohealth.de/cart/<variant_id>:<qty>,<variant_id>:<qty>,...` — the user cannot open a browser from the agent, so they need a clickable link.
3. **Confirm before destructive actions** (cart clear).
4. **Show prices** when adding to cart so the user stays informed.
5. **PZN search** — Users may provide a PZN (Pharmazentralnummer) directly; pass it as the search query.

## CLI Usage

```
python3 {baseDir}/apo_cli.py <resource> <action> [options]
```

## Core Workflows

### Search Products
```bash
python3 {baseDir}/apo_cli.py search "Ibuprofen 400"       # by name
python3 {baseDir}/apo_cli.py search "04114918"             # by PZN
python3 {baseDir}/apo_cli.py search "Nasenspray" -n 20     # more results
```

### Product Details
```bash
python3 {baseDir}/apo_cli.py product <handle>   # prices, variants, description
```

### Browse Categories
```bash
python3 {baseDir}/apo_cli.py categories                        # list all
python3 {baseDir}/apo_cli.py list --category bestseller         # browse category
python3 {baseDir}/apo_cli.py list --category schmerzen -n 10    # with limit
```

### Cart
```bash
python3 {baseDir}/apo_cli.py cart                    # show cart
python3 {baseDir}/apo_cli.py cart add <variant_id>   # add product
python3 {baseDir}/apo_cli.py cart remove <variant_id> # remove product
python3 {baseDir}/apo_cli.py cart clear              # clear cart ⚠️
python3 {baseDir}/apo_cli.py cart checkout           # open browser for checkout
```

### Status
```bash
python3 {baseDir}/apo_cli.py status                  # CLI status info
```

## Full Command Reference

For all commands, options, and flags see `{baseDir}/references/commands.md`.
