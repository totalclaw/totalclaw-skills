---
name: plati-mcp-search
description: 使用本地 MCP 服务器从 Plati 查找最便宜的可靠订阅优惠。当用户询问“claude code”或“chatgpt plus”等产品关键字的最佳价格选项、可靠卖家、PRO/Plus 订阅比较或前 N 个最便宜报价时使用。

---

# Plati MCP Search Skill

Prerequisite: install the MCP server package:

`npm i -g plati-mcp-server`

Configure an MCP server named `plati-scraper` in your local OpenClaw/Claude config:

`command: plati-mcp-server`

If your MCP client hangs on initialize, run server with debug stderr enabled:

`PLATI_MCP_STDERR=1 plati-mcp-server`

## Workflow

1. Call MCP tool `find_cheapest_reliable_options` with:
   - `query`: user search intent
   - `limit`: requested lots count (default 20)
   - `sort_by`: `price_asc` (default), `price_desc`, `seller_reviews_desc`, `reliability_desc`, `title_asc`, `title_desc`
   - `min_reviews`: optional seller reliability filter (default 0)
   - `min_positive_ratio`: optional seller reliability filter (default 0)
   - `min_price` / `max_price`: optional numeric range
   - `include_terms` / `exclude_terms`: optional token filters
   - `max_pages`: default 6 for broader scan
2. Treat response as raw market data:
   - each lot includes `options[]`
   - each option group includes all visible `variants[]`
   - each variant has computed `price_if_selected`
3. Apply plan/duration/account-type filtering in the agent, not in MCP tool.
4. Include clickable listing links and selected option text in final output.
5. Clearly state filters used by the agent.

## Output format (Telegram-friendly)

Do not use markdown tables or code blocks for final user messages.

Return only a short numbered list with readable text and working links:

`1. <Название> — <цена>, <срок>, <продавец> (<рейтинг/отзывы>). Ссылка: <url>`

`2. ...`

After the list, add one short summary line:

`Проверено X лотов, выбрано Y лучших по вашим условиям.`

If links are present in MCP results, always include direct lot links in each list item.
