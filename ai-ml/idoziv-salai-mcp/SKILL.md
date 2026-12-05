---
name: salai-mcp
description: Salai MCP 上的以色列杂货购物和价格比较助手。当您需要通过 Salai 远程 MCP 端点进行产品搜索、自动完成、跨零售商价格比较、购物车管理、商店发现、零售商发现和补充产品推荐时使用。
description_en: "Israeli grocery shopping and price comparison assistant on Salai MCP. Use when you need product search, autocomplete, cross-retailer price comparison, cart management, store discovery, retailer discovery, and complementary product recommendations via Salai remote MCP endpoints."
description_ar: "مساعد تسوق بقالة إسرائيلية ومقارنة أسعار على Salai MCP. يُستخدم عندما تحتاج إلى البحث عن المنتجات عبر نقاط نهاية Salai MCP عن بُعد، والإكمال التلقائي، ومقارنة الأسعار بين تجار التجزئة، وإدارة سلة التسوق، واكتشاف المتاجر، واكتشاف تجار التجزئة، وتوصيات المنتجات التكميلية."
description_ms: "Pembantu beli-belah runcit dan perbandingan harga Israel di Salai MCP. Digunakan apabila anda perlu membuat carian produk, autolengkap, perbandingan harga merentas peruncit, pengurusan troli, penemuan kedai, penemuan peruncit dan cadangan produk tambahan melalui titik akhir jauh Salai MCP."
description_vi: "Trợ lý mua sắm tạp hóa và so sánh giá tại Israel trên Salai MCP. Dùng khi bạn cần tìm kiếm sản phẩm, tự động hoàn thành, so sánh giá giữa các nhà bán lẻ, quản lý giỏ hàng, khám phá cửa hàng, khám phá nhà bán lẻ và gợi ý sản phẩm bổ sung qua điểm cuối Salai từ xa MCP."
metadata:
  openclaw:
    primaryEnv: SALAI_API_KEY
    requires:
      env:
        - name: SALAI_API_KEY
          required: true
          secret: true
          description: Salai user API key (available in Profile after beta approval).
---

# Salai MCP Skill

Use Salai's remote MCP server for Israeli grocery discovery, comparison, and cart workflows.

## Access requirements

- Salai MCP is currently in **beta**.
- Users must register to the beta program and be approved.
- Only approved beta users can generate an API key from Salai Profile and use MCP tools.
- Registration: go to `https://app.salai.co.il`, create an account (Sign up), and wait for beta approval.
- Beta access contact: `beta@salai.co.il`

## Connection

- Endpoint: `https://mcp.salai.co.il/mcp`
- Auth: send a user API key from Salai Profile using either:
  - `Authorization: Bearer <SALAI_API_KEY>`
  - `X-API-Key: <SALAI_API_KEY>`

Use the full `/mcp` endpoint directly for best client compatibility.

## Tools

- Discovery:
  - `get_stores`
  - `get_retailers`
- Search:
  - `autocomplete_products`
  - `search_products`
- Pricing and comparison:
  - `get_product_prices`
  - `compare_prices`
  - `cart_of_israel`
- Cart management:
  - `get_cart`
  - `get_my_cart`
  - `update_cart_items`
  - `add_cart_item`
  - `remove_cart_item`
  - `delete_cart`
- Recommendations:
  - `get_complementary_recommendations`

## Recommended workflow

1. Resolve products quickly with `autocomplete_products` (`method: text` first, then `semantic` if empty).
2. Use `search_products` for richer semantic results and recommendations.
3. Build/modify the active user cart with `get_my_cart`, `add_cart_item`, `update_cart_items`, and `remove_cart_item`.
4. Compare total cost across retailers with `compare_prices`.
5. Use `cart_of_israel` for one-shot comparison of the default Cart of Israel list.

## Store scope conventions

When filtering by store, prefer `retailerId + storeId`.

`subChainId` may be accepted by some tools for backward compatibility, but is deprecated for store identity.

## Error handling

- If access is denied, instruct the user to complete beta signup and wait for approval.
- If an auth error occurs, request a valid Salai API key and retry.
- If a product is not found in one store, continue comparison with available alternatives.
- For ambiguous product names, call `autocomplete_products` before cart mutations.

## Security

- Never log or expose API keys in output.
- Treat all API keys as secrets.
