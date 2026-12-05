---
name: bahn
description: 使用 bahn-cli 工具搜索 Deutsche Bahn 火车连接。当您需要查找德国车站之间的火车连接、检查出发时间或帮助制定旅行计划时使用。适用于“Berlin Hbf”、“München”、“Hannover”等车站名称。
description_en: >-
  Use the bahn-cli tool to search for Deutsche Bahn train connections. Use when you need to find train connections between stations in Germany, check departure times or help with travel plans. Applies to station names such as "Berlin Hbf", "München", "Hannover" etc.
description_ar: >-
  استخدم أداة bahn-cli للبحث عن وصلات قطار Deutsche Bahn. استخدمها عندما تحتاج إلى العثور على رحلات القطارات بين المحطات في ألمانيا، أو التحقق من أوقات المغادرة أو المساعدة في خطط السفر. ينطبق على أسماء المحطات مثل "Berlin Hbf" و"München" و"Hannover" وما إلى ذلك.
description_ms: >-
  Gunakan alat bahn-cli untuk mencari sambungan kereta api Deutsche Bahn. Gunakan apabila anda perlu mencari sambungan kereta api antara stesen di Jerman, menyemak masa berlepas atau membantu merancang perjalanan. Sesuai untuk nama stesen seperti "Berlin Hbf", "München", "Hannover".
description_vi: "Sử dụng công cụ bahn-cli để tìm kiếm kết nối tàu Deutsche Bahn. Dùng khi bạn cần tìm kết nối tàu giữa các ga ở Đức, kiểm tra giờ khởi hành hoặc hỗ trợ lập kế hoạch chuyến đi. Phù hợp với tên ga như “Berlin Hbf”, “München”, “Hannover”."

---

# Deutsche Bahn CLI

Search train connections using the `bahn-cli` tool.

## Installation

The tool should be installed globally or in the workspace. If not installed:

```bash
cd ~/Code/bahn-cli && npm install
```

## Usage

Search train connections:

```bash
cd ~/Code/bahn-cli && node index.js search "<from>" "<to>" [options]
```

### Options

- `--date YYYY-MM-DD` - Departure date (default: today)
- `--time HH:MM` - Departure time (default: current time)
- `--results <number>` - Number of results to show (default: 5)

### Examples

Search connections from Hannover to Bonn:
```bash
cd ~/Code/bahn-cli && node index.js search "Hannover Hbf" "Bonn Hbf" --results 3
```

Search with specific date and time:
```bash
cd ~/Code/bahn-cli && node index.js search "Berlin" "München" --date 2026-02-05 --time 14:30
```

## Station Names

- Use common German station names
- "Hbf" means Hauptbahnhof (main station)
- Examples: "Berlin Hbf", "München Hbf", "Frankfurt(Main)Hbf", "Köln Hbf"
- Station names are case-insensitive

## Output

The tool shows:
- Departure and arrival times
- Platform numbers
- Duration
- Number of changes
- Intermediate stops for connections with changes
- Train numbers (ICE, IC, RE, etc.)

## Notes

- The CLI uses the db-vendo-client library
- Some station names in output may show "undefined" (cosmetic issue, doesn't affect functionality)
- Direct connections are listed first
- Times are in 24-hour format
