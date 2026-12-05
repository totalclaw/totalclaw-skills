---
name: naver-shopping
description: 在 Naver Shopping 上搜索产品。当用户想要查找产品价格、链接或比较韩国市场上的商品时使用。
description_en: "Search for products on Naver Shopping. Used when users want to find product prices, links, or compare items on the Korean market."
description_ar: "ابحث عن المنتجات على Naver Shopping. يتم استخدامه عندما يريد المستخدمون العثور على أسعار المنتجات أو الروابط أو مقارنة العناصر في السوق الكورية."
description_ms: "Cari produk di Naver Shopping. Gunakan apabila pengguna ingin mencari harga produk, pautan, atau membandingkan item dalam pasaran Korea."
description_vi: "Tìm kiếm sản phẩm trên Naver Shopping. Sử dụng khi người dùng muốn tìm giá sản phẩm, liên kết hoặc so sánh hàng hóa trên thị trường Hàn Quốc."

---

# Naver Shopping Search

Use this skill to search for products on Naver Shopping using the Naver Search API.

## Usage

Run the search script with a query:

```bash
/Users/dryoo/.openclaw/workspace/skills/naver-shopping/scripts/search_shopping.py "상품명"
```

### Options

- `--display <number>`: Number of results to show (default: 5, max: 100)
- `--sort <sim|date|asc|dsc>`: Sort order (sim: similarity, date: date, asc: price ascending, dsc: price descending)

### Example

```bash
/Users/dryoo/.openclaw/workspace/skills/naver-shopping/scripts/search_shopping.py "아이폰 16" --display 3 --sort asc
```

## Environment Variables

Requires the following in `.env`:
- `NAVER_Client_ID`
- `NAVER_Client_Secret`
