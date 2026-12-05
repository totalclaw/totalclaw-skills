---
name: coingecko
description: 从 CoinGecko 免费 API 获取加密货币价格、市场数据和代币信息。当用户询问加密货币价格、市值、24 小时变化、趋势币或代币查找时使用。涵盖 BTC、ETH、SOL 和数千种山寨币。还支持通过合约地址查找 Solana 代币。
description_en: "Fetch cryptocurrency prices, market data, and token information from the free CoinGecko API. Use when users ask about crypto prices, market cap, 24-hour changes, trending coins, or token lookups. Covers BTC, ETH, SOL, and thousands of altcoins. Also supports Solana token lookup by contract address."
description_ar: "الحصول على أسعار العملات المشفرة وبيانات السوق ومعلومات الرموز من واجهة CoinGecko المجانية. استخدمها عندما يسأل المستخدم عن أسعار العملات المشفرة أو القيمة السوقية أو التغير خلال 24 ساعة أو العملات الرائجة أو البحث عن رمز. تغطي BTC وETH وSOL وآلاف العملات البديلة. تدعم أيضًا البحث عن رموز Solana عبر عنوان العقد."
description_ms: "Dapatkan harga mata wang kripto, data pasaran dan maklumat token daripada API percuma CoinGecko. Gunakan apabila pengguna bertanya tentang harga mata wang kripto, permodalan pasaran, perubahan 24 jam, token trending atau carian token. Meliputi BTC, ETH, SOL dan ribuan altcoin. Turut menyokong carian token Solana melalui alamat kontrak."
description_vi: "Lấy giá tiền mã hóa, dữ liệu thị trường và thông tin token từ API miễn phí của CoinGecko. Dùng khi người dùng hỏi về giá tiền mã hóa, vốn hóa thị trường, thay đổi 24 giờ, token xu hướng hoặc tra cứu token. Bao gồm BTC, ETH, SOL và hàng nghìn altcoin. Cũng hỗ trợ tra cứu token Solana qua địa chỉ hợp đồng."

---

# CoinGecko Crypto Price Skill

Fetches crypto market data from the CoinGecko free API (no key required, ~30 req/min rate limit).

## Commands

### Price check (one or more coins)
```bash
python3 scripts/price.py bitcoin ethereum solana
```
Returns: price, 24h change, market cap, volume for each coin.

### Search for a coin by name/ticker
```bash
python3 scripts/search.py "pepe"
```
Returns: matching coin IDs, symbols, and market cap ranks.

### Token lookup by contract address (Solana, Ethereum, etc.)
```bash
python3 scripts/token.py solana <contract_address>
```
Returns: token name, price, 24h change, market cap, liquidity info.

### Trending coins
```bash
python3 scripts/trending.py
```
Returns: top trending coins on CoinGecko.

## Coin IDs
CoinGecko uses slug IDs (e.g., `bitcoin`, `ethereum`, `solana`, `dogecoin`). Use `search.py` to find the correct ID if unsure.

## Rate Limits
Free API: ~30 calls/min. Cache results when doing bulk lookups. Avoid calling in tight loops.
