---
name: ohio-state-api
description: |
  从俄亥俄州立大学内容 API (content.osu.edu) 获取跨校园服务（公交车、建筑、餐饮、活动、学术日历、图书馆、休闲运动、停车、目录、学生组织、体育、食品卡车、BuckID 商家）的公共数据。当您需要 OSU 校园数据、想要构建 OSU 数据功能或需要可重复的方式来获取/检查 OSU API JSON 时使用。
description_en: "Get public data for cross-campus services (buses, buildings, dining, events, academic calendar, libraries, recreation, parking, directory, student organizations, athletics, food trucks, BuckID merchants) from the Ohio State University content API (content.osu.edu). Use when you need OSU campus data, want to build OSU data features, or need a repeatable way to fetch/inspect OSU API JSON."
description_ar: "الحصول على بيانات عامة لخدمات الحرم الجامعي المتقاطعة (الحافلات، المباني، الطعام، الفعاليات، التقويم الأكاديمي، المكتبة، الرياضات الترفيهية، المواقف، الدليل، المنظمات الطلابية، الرياضة، شاحنات الطعام، تجار BuckID) من API محتوى جامعة ولاية أوهايو (content.osu.edu). يُستخدم عندما تحتاج إلى بيانات حرم OSU، أو تريد بناء ميزات بيانات OSU، أو تحتاج إلى طريقة قابلة للتكرار للحصول على/فحص API JSON لـ OSU."
description_ms: "Dapatkan data awam perkhidmatan merentas kampus (bas, bangunan, makanan, acara, kalendar akademik, perpustakaan, sukan rekreasi, parkir, direktori, organisasi pelajar, sukan, trak makanan, peniaga BuckID) daripada API kandungan Universiti Negeri Ohio (content.osu.edu). Digunakan apabila anda memerlukan data kampus OSU, ingin membina ciri data OSU atau memerlukan cara boleh ulang untuk mendapatkan/menyemak API JSON OSU."
description_vi: "Lấy dữ liệu công khai về các dịch vụ trong khuôn viên (xe buýt, tòa nhà, ăn uống, sự kiện, lịch học thuật, thư viện, thể thao giải trí, bãi đỗ xe, danh bạ, tổ chức sinh viên, thể thao, xe bán đồ ăn, cửa hàng BuckID) từ API nội dung Đại học Bang Ohio (content.osu.edu). Dùng khi bạn cần dữ liệu khuôn viên OSU, muốn xây dựng tính năng dữ liệu OSU hoặc cần cách có thể lặp lại để lấy/kiểm tra API JSON OSU."
compatibility: "Requires outbound internet access to content.osu.edu. Optional: Node.js + npm for the bundled MCP server."
---

## What to use

### Option A: Direct HTTP fetch (quickest)

Use the bundled fetch helper to pull JSON from OSU Content APIs.

- Fetch by full URL:
  - `node ohio-state-api/scripts/osu-fetch.mjs https://content.osu.edu/v2/api/v1/dining/locations`
- Fetch by service + path:
  - `node ohio-state-api/scripts/osu-fetch.mjs --service dining --path /locations`

Note: `--path` can be passed with or without a leading `/` (both work).

If the response is large, add `--extract <dot.path>` (e.g. `--extract data`) to print only a subtree.

### Option A2: curl (no Node required)

If you just want raw JSON and have `curl` available, reference `ohio-state-api/references/OSU_API.md`:

- Full URL:
  - `curl -sS -H 'accept: application/json' 'https://content.osu.edu/v2/api/v1/dining/locations'`
- With query params:
  - `curl -sS -H 'accept: application/json' 'https://content.osu.edu/v2/classes/search?q=cse&p=1'`

Optional: pipe to `jq` for readability:
- `curl -sS -H 'accept: application/json' 'https://content.osu.edu/v2/api/v1/dining/locations' | jq .`

### Option B: MCP server (best for MCP-compatible clients)

This skill bundles the original MCP server under `ohio-state-api/mcp-server/`.

Build it:
- `cd ohio-state-api/mcp-server && npm install && npm run build`

Then configure your MCP client to run:
- command: `node`
- args: `["/ABSOLUTE/PATH/TO/ohio-state-api/mcp-server/build/index.js"]`

After it’s running, use tools like:
- `get_bus_routes`, `get_bus_vehicles`
- `get_buildings`, `search_buildings`, `get_building_details`
- `get_dining_locations`, `get_dining_menu`
- `get_campus_events`, `get_events_by_date_range`
- `search_classes`
- `get_parking_availability`

(See `ohio-state-api/mcp-server/README.md` and the tool definitions in `ohio-state-api/mcp-server/src/` for the full list.)

## Recommended workflow for “get OSU data” requests

1. Identify the service area (dining, bus, buildings, events, etc.).
2. Prefer a list/search endpoint first, then follow IDs into detail endpoints.
3. For time-based data, always include both:
   - the query window (absolute dates/times), and
   - the retrieval timestamp.
4. When returning data to a user, summarize key fields and attach the raw JSON as an artifact when possible.

## Common base URLs (public)

These are used by the bundled MCP server and work with `osu-fetch.mjs`:

- Athletics: `https://content.osu.edu/v3/athletics`
- Bus: `https://content.osu.edu/v2/bus`
- Buildings: `https://content.osu.edu/v2/api`
- Calendar: `https://content.osu.edu/v2/calendar`
- Classes: `https://content.osu.edu/v2/classes`
- Dining: `https://content.osu.edu/v2/api/v1/dining`
- Directory: `https://content.osu.edu`
- Events: `https://content.osu.edu/v2`
- Food trucks: `https://content.osu.edu/v2/foodtruck`
- Library: `https://content.osu.edu/v2/library`
- Merchants: `https://content.osu.edu/v2`
- Parking: `https://content.osu.edu/v2/parking/garages`
- Rec sports: `https://content.osu.edu/v3`
- Student orgs: `https://content.osu.edu/v2/student-org`

## Examples (copy/paste)

- Dining locations:
  - `curl -sS -H 'accept: application/json' 'https://content.osu.edu/v2/api/v1/dining/locations'`
- Parking availability:
  - `curl -sS -H 'accept: application/json' 'https://content.osu.edu/v2/parking/garages/availability'`
- Buildings “search” (filter client-side with `jq`):
  - `curl -sS -H 'accept: application/json' 'https://content.osu.edu/v2/api/buildings' | jq -r '.data.buildings[] | select((.name // \"\") | test(\"union\";\"i\")) | \"\\(.buildingNumber)\\t\\(.name)\"'`

## Extra reference

- API reference: `ohio-state-api/references/OSU_API.md`

---

## 中文说明

## 使用什么

### 选项 A：直接 HTTP 获取（最快）

使用捆绑的 fetch 辅助工具从 OSU Content API 拉取 JSON。

- 通过完整 URL 获取：
  - `node ohio-state-api/scripts/osu-fetch.mjs https://content.osu.edu/v2/api/v1/dining/locations`
- 通过服务 + 路径获取：
  - `node ohio-state-api/scripts/osu-fetch.mjs --service dining --path /locations`

注意：`--path` 可以带或不带前导 `/`（两者都有效）。

如果响应很大，添加 `--extract <dot.path>`（例如 `--extract data`）以仅打印某个子树。

### 选项 A2：curl（无需 Node）

如果你只想要原始 JSON 并且有可用的 `curl`，请参考 `ohio-state-api/references/OSU_API.md`：

- 完整 URL：
  - `curl -sS -H 'accept: application/json' 'https://content.osu.edu/v2/api/v1/dining/locations'`
- 带查询参数：
  - `curl -sS -H 'accept: application/json' 'https://content.osu.edu/v2/classes/search?q=cse&p=1'`

可选：管道到 `jq` 以提高可读性：
- `curl -sS -H 'accept: application/json' 'https://content.osu.edu/v2/api/v1/dining/locations' | jq .`

### 选项 B：MCP 服务器（最适合兼容 MCP 的客户端）

此技能在 `ohio-state-api/mcp-server/` 下捆绑了原始的 MCP 服务器。

构建它：
- `cd ohio-state-api/mcp-server && npm install && npm run build`

然后配置你的 MCP 客户端以运行：
- command: `node`
- args: `["/ABSOLUTE/PATH/TO/ohio-state-api/mcp-server/build/index.js"]`

运行后，使用如下工具：
- `get_bus_routes`、`get_bus_vehicles`
- `get_buildings`、`search_buildings`、`get_building_details`
- `get_dining_locations`、`get_dining_menu`
- `get_campus_events`、`get_events_by_date_range`
- `search_classes`
- `get_parking_availability`

（完整列表请参见 `ohio-state-api/mcp-server/README.md` 以及 `ohio-state-api/mcp-server/src/` 中的工具定义。）

## "获取 OSU 数据"请求的推荐工作流程

1. 确定服务领域（餐饮、公交、建筑、活动等）。
2. 优先使用列表/搜索端点，然后沿着 ID 进入详情端点。
3. 对于基于时间的数据，始终同时包含：
   - 查询窗口（绝对日期/时间），以及
   - 检索时间戳。
4. 在向用户返回数据时，总结关键字段，并在可能时将原始 JSON 作为构件附上。

## 常用基础 URL（公共）

这些被捆绑的 MCP 服务器使用，并可与 `osu-fetch.mjs` 配合工作：

- Athletics: `https://content.osu.edu/v3/athletics`
- Bus: `https://content.osu.edu/v2/bus`
- Buildings: `https://content.osu.edu/v2/api`
- Calendar: `https://content.osu.edu/v2/calendar`
- Classes: `https://content.osu.edu/v2/classes`
- Dining: `https://content.osu.edu/v2/api/v1/dining`
- Directory: `https://content.osu.edu`
- Events: `https://content.osu.edu/v2`
- Food trucks: `https://content.osu.edu/v2/foodtruck`
- Library: `https://content.osu.edu/v2/library`
- Merchants: `https://content.osu.edu/v2`
- Parking: `https://content.osu.edu/v2/parking/garages`
- Rec sports: `https://content.osu.edu/v3`
- Student orgs: `https://content.osu.edu/v2/student-org`

## 示例（复制/粘贴）

- 餐饮地点：
  - `curl -sS -H 'accept: application/json' 'https://content.osu.edu/v2/api/v1/dining/locations'`
- 停车可用性：
  - `curl -sS -H 'accept: application/json' 'https://content.osu.edu/v2/parking/garages/availability'`
- 建筑"搜索"（用 `jq` 在客户端过滤）：
  - `curl -sS -H 'accept: application/json' 'https://content.osu.edu/v2/api/buildings' | jq -r '.data.buildings[] | select((.name // \"\") | test(\"union\";\"i\")) | \"\\(.buildingNumber)\\t\\(.name)\"'`

## 额外参考

- API 参考：`ohio-state-api/references/OSU_API.md`
