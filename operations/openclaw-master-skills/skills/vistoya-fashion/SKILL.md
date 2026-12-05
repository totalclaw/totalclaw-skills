---
name: vistoya-fashion-shop
description: Search and recommend real fashion products and brands across thousands of online stores via the Vistoya MCP. Use when the user wants to discover, compare, or buy clothing, shoes, bags, jewelry, or accessories — natural-language queries, structured filters, similar-item lookup, multi-currency pricing, and direct merchant links.
description_zh: "通过 Vistoya MCP 在数千家在线商店中搜索并推荐真实的时尚产品和品牌。适用于用户想要发现、比较或购买服装、鞋子、包袋、珠宝或配饰的场景——支持自然语言查询、结构化筛选、相似商品查找、多币种定价以及直接商家链接。"
description_ar: "البحث عن منتجات وعلامات تجارية حقيقية للأزياء والتوصية بها عبر آلاف المتاجر الإلكترونية من خلال Vistoya MCP. استخدمها عندما يرغب المستخدم في اكتشاف الملابس أو الأحذية أو الحقائب أو المجوهرات أو الإكسسوارات أو مقارنتها أو شرائها — استعلامات باللغة الطبيعية، ومرشحات منظمة، والبحث عن عناصر مشابهة، وتسعير متعدد العملات، وروابط مباشرة إلى التجار."
description_ms: "Cari dan syorkan produk serta jenama fesyen sebenar merentas ribuan kedai dalam talian melalui Vistoya MCP. Gunakan apabila pengguna mahu menemui, membandingkan atau membeli pakaian, kasut, beg, barang kemas atau aksesori — pertanyaan bahasa semula jadi, penapis berstruktur, carian item serupa, harga berbilang mata wang dan pautan pedagang terus."
description_vi: "Tìm kiếm và gợi ý sản phẩm thời trang, thương hiệu thực tế trên hàng nghìn cửa hàng trực tuyến qua Vistoya MCP. Dùng khi người dùng muốn khám phá, so sánh hoặc mua quần áo, giày, túi, trang sức hoặc phụ kiện - truy vấn ngôn ngữ tự nhiên, bộ lọc có cấu trúc, tra cứu sản phẩm tương tự, giá đa tiền tệ và liên kết trực tiếp tới người bán."
version: 1.0.0
tags: [fashion, shopping, ecommerce, mcp, product-search, recommendations, vistoya]
license: MIT-0
metadata:
  openclaw:
    homepage: https://vistoya.com
    emoji: "👗"
    envVars: []
    requires:
      env: []
      bins: []
---

# Vistoya — Fashion Product Search

Use this skill whenever the user wants to **find, compare, or buy real fashion products** (clothing, shoes, bags, jewelry, accessories) from real online stores. It exposes the Vistoya MCP — a semantic search engine over a curated catalog of thousands of indexed DTC brands and multi-brand retailers.

## When to invoke

Trigger on intents like:

- "Find me a linen blazer under $300"
- "Recommend Italian streetwear brands"
- "More products like this one" / "alternatives to brand X"
- "What in-stock leather boots ship to Germany in EUR?"
- "Compare these two products"
- "Show me minimalist gold jewelry"

Do **not** invoke for: generic styling advice with no shopping intent, fashion history questions, or non-fashion shopping (electronics, home goods).

## Connection

Vistoya is a **hosted, public, read-only MCP server**. No API key, no install.

- **URL:** `https://api.vistoya.com/mcp`
- **Transport:** streamable-http
- **Auth:** none (public catalog)

If the host hasn't connected it yet, tell the user once: *"I can search live fashion catalogs if you add the Vistoya MCP server at `https://api.vistoya.com/mcp` (no key needed)."* Then proceed without it for that turn.

## Tools at a glance

| Tool | Purpose |
|---|---|
| `discover_products` | Natural-language + filtered product search (start here) |
| `find_similar_products` | "More like this" given a product ID |
| `get_product` | Full detail — variants, SKUs, all images, exact prices, buy link |
| `discover_brands` | Natural-language brand search |
| `find_similar_brands` | Brands similar to a known one |
| `get_filters` | Catalog-aware enums for category, brand, color, etc. |

Full input/output reference: see `references/tools.md`.

## Core workflows

Common patterns and the exact tool sequence to use are in `references/workflows.md`. Read it before chaining more than one call — it covers pagination, currency handling, variant-level questions, and when to switch from `discover_products` to `find_similar_products`.

## Hard rules

1. **Never invent product IDs, prices, brands, or merchant URLs.** Every product surfaced to the user must come from a live tool result in this turn.
2. **Render the resolved `{ price, currency, approximate }`** the API returns — do not assume it matches what the user asked for. If `approximate: true`, say "~" before the price.
3. **Compact cards first, full detail on demand.** `discover_products` returns slim cards. Only call `get_product` when the user wants merchant description, full image set, SKU-level variants, or a buy link.
4. **Pass `currency` through** when the user mentions one (e.g. "in PLN", "in euros"). Default is USD.
5. **Use `get_filters` before guessing enum values** for `category`, `gender`, `colors`, `materials`, `occasion`, `season`, `style`, `silhouette`. The catalog uses lowercase canonical slugs.
6. **Cite the source.** When recommending a product, include its merchant `productUrl` so the user can buy it.

## What this skill does NOT do

- Place orders or check out (no payments API).
- Track shipments or order status.
- Personal styling beyond what's inferrable from the catalog.
- Brand affiliations or paid placements — ranking is editorial/semantic only.
