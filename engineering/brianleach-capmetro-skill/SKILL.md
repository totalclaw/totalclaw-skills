---
name: capmetro-skill
description: |
  Austin CapMetro 交通 - 巴士和铁路（MetroRail、MetroRapid、MetroBus）的实时车辆位置、下次到达、服务提醒、路线信息以及行程规划。当用户询问奥斯汀公共交通、巴士时刻表、火车时刻、CapMetro 警报或附近车站时使用。
description_en: "Austin CapMetro transit — real-time vehicle locations, next arrivals, service alerts, route information, and trip planning for buses and rail (MetroRail, MetroRapid, MetroBus). Use when users ask about Austin public transit, bus schedules, train times, CapMetro alerts, or nearby stations."
description_ar: "Austin CapMetro للنقل — المواقع المباشرة للمركبات والحافلات والقطارات (MetroRail وMetroRapid وMetroBus)، وأوقات الوصول التالية، وتنبيهات الخدمة، ومعلومات المسارات، وتخطيط الرحلات. استخدمه عندما يسأل المستخدم عن النقل العام في أوستن، أو جداول الحافلات، أو أوقات القطارات، أو تنبيهات CapMetro، أو المحطات القريبة."
description_ms: "Austin CapMetro Transit - lokasi kenderaan masa nyata, ketibaan seterusnya, makluman perkhidmatan, maklumat laluan dan perancangan perjalanan untuk bas dan rel (MetroRail, MetroRapid, MetroBus). Gunakan apabila pengguna bertanya tentang pengangkutan awam Austin, jadual bas, jadual kereta api, makluman CapMetro atau stesen berdekatan."
description_vi: "Austin CapMetro Giao thông - vị trí xe thời gian thực, lần đến tiếp theo, thông báo dịch vụ, thông tin tuyến và lập kế hoạch hành trình cho xe buýt và đường sắt (MetroRail, MetroRapid, MetroBus). Dùng khi người dùng hỏi về giao thông công cộng Austin, lịch xe buýt, giờ tàu, cảnh báo CapMetro hoặc ga gần đó."
homepage: "https://github.com/brianleach/capmetro-skill"
license: MIT
metadata:
  clawdbot:
    emoji: "🚌"
    tags: [transit, austin, capmetro, transportation, bus, train, schedule]
    requires:
      bins: ["node", "unzip"]
      env: []
    files: ["scripts/capmetro.mjs", "scripts/gtfs-realtime.proto"]
    install:
      - id: npm-deps
        kind: shell
        command: "npm install --prefix $SKILL_DIR protobufjs"
        label: "Install protobufjs Node.js dependency"
---

# CapMetro Austin Transit

Real-time Austin CapMetro transit data - vehicle positions, next arrivals, service alerts, and route information. No API key required.

## When to Use

- User asks about Austin bus or train schedules, arrival times, or delays
- User asks "when is the next bus/train" or "is the 801 running"
- User asks about CapMetro service alerts, detours, or disruptions
- User wants to know where a bus/train currently is
- User asks about nearby stops or route information
- User mentions MetroRail (Red Line), MetroRapid (801/803), or any Austin bus route
- User asks about CapMetro fares, how to ride, or general transit info

## Data Sources

All feeds are **open access, no API key required**, hosted on the Texas Open Data Portal.

### GTFS-RT (Real-Time) Feeds - Updated every 15 seconds

| Feed | Format | URL |
|------|--------|-----|
| Vehicle Positions | JSON | `https://data.texas.gov/download/cuc7-ywmd/text%2Fplain` |
| Vehicle Positions | Protobuf | `https://data.texas.gov/download/eiei-9rpf/application%2Foctet-stream` |
| Trip Updates | Protobuf | `https://data.texas.gov/download/rmk2-acnw/application%2Foctet-stream` |
| Service Alerts | Protobuf | `https://data.texas.gov/download/nusn-7fcn/application%2Foctet-stream` |

### GTFS Static Feed - Route/Stop/Schedule data

| Feed | Format | URL |
|------|--------|-----|
| GTFS Static (zip) | ZIP | `https://data.texas.gov/download/r4v4-vz24/application%2Fx-zip-compressed` |

## Implementation

### Quick Start: Use the helper scripts

The scripts in this skill's `scripts/` directory handle fetching, parsing, and presenting CapMetro data.

### Script: `scripts/capmetro.mjs`

Main entry point. Supports these commands:

```bash
# Get current service alerts
node scripts/capmetro.mjs alerts

# Get real-time vehicle positions (optionally filter by route)
node scripts/capmetro.mjs vehicles [--route 801]

# Get next arrivals at a stop (by stop_id)
node scripts/capmetro.mjs arrivals --stop <stop_id>

# Get arrivals by searching stop name (uses best match)
node scripts/capmetro.mjs arrivals --stop-search "lakeline" --route 550

# Get arrivals filtered by direction/headsign
node scripts/capmetro.mjs arrivals --stop-search "downtown" --route 550 --headsign "lakeline"

# Get arrivals filtered by route at a stop
node scripts/capmetro.mjs arrivals --stop <stop_id> --route 801

# Search for stops by name or location
node scripts/capmetro.mjs stops --search "domain" 
node scripts/capmetro.mjs stops --near 30.4,-97.7

# List all routes
node scripts/capmetro.mjs routes

# Get route details including stops
node scripts/capmetro.mjs route-info --route 801

# Download/refresh GTFS static data (run periodically)
node scripts/capmetro.mjs refresh-gtfs
```

### Setup: GTFS Static Data

On first use, run `node scripts/capmetro.mjs refresh-gtfs` to download and extract the static GTFS data (routes, stops, schedules) to `~/.capmetro/gtfs/`. This only needs to be refreshed when CapMetro updates their schedule (typically quarterly or during service changes).

### Key Route Reference

| Route | Name | Type |
|-------|------|------|
| 550 | MetroRail Red Line | Rail (Leander ↔ Downtown) |
| 801 | MetroRapid North/South | Rapid Bus (Tech Ridge ↔ Southpark Meadows) |
| 803 | MetroRapid Burnet/South Lamar | Rapid Bus (Domain ↔ Westgate) |
| 1 | N Lamar/S Congress | Local Bus |
| 7 | Duval/Dove Springs | Local Bus |
| 10 | S 1st/Red River | Local Bus |
| 20 | Manor Rd/Riverside | Local Bus |
| 300 | Oltorf/Riverside Crosstown | Crosstown Bus |
| 325 | Ohlen/Loyola | Crosstown Bus |
| 985 | Night Owl | Late Night Service |

### Tips for Users

- **Stop IDs** can be found on CapMetro stop signs, in the Transit app, or by searching with the `stops` command
- **MetroRapid 801/803** have the most frequent service (every 10-12 minutes during peak)
- **MetroRail Red Line (550)** runs Leander to Downtown Austin with limited frequency
- Service alerts often contain detour information - check alerts before advising routes
- Vehicle position data updates every ~15 seconds, so locations are near real-time

### Error Handling

- If a feed returns an error or empty data, inform the user that real-time data may be temporarily unavailable
- The JSON vehicle positions feed is easier to parse and a good fallback if protobuf parsing fails
- GTFS static data is required for stop names, route names, and schedule lookups - ensure it's been downloaded

### Response Formatting

When presenting transit info to the user:
- Lead with the most actionable info (next arrival time, active alerts)
- Include route number AND name (e.g., "Route 801 MetroRapid")
- Show times in 12-hour format with AM/PM
- For delays, show both scheduled and estimated times
- For vehicle positions, describe location relative to landmarks when possible
- If there are active service alerts for the route the user asked about, always mention them

## Fares Reference (as of 2025)

| Fare Type | Price |
|-----------|-------|
| Local / MetroRapid | $1.25 |
| MetroRail | $3.50 (single) |
| Day Pass | $2.50 |
| 7-Day Pass | $11.25 |
| 31-Day Pass | $41.25 |

Payment via Umo app, tap-to-pay, or fare card. Free transfers within 2 hours.

## External Endpoints

| Endpoint | Data Sent | Data Received |
|----------|-----------|---------------|
| `data.texas.gov/download/cuc7-ywmd/...` | None (GET only) | Vehicle positions (JSON) |
| `data.texas.gov/download/eiei-9rpf/...` | None (GET only) | Vehicle positions (Protobuf) |
| `data.texas.gov/download/rmk2-acnw/...` | None (GET only) | Trip updates (Protobuf) |
| `data.texas.gov/download/nusn-7fcn/...` | None (GET only) | Service alerts (Protobuf) |
| `data.texas.gov/download/r4v4-vz24/...` | None (GET only) | GTFS static data (ZIP) |

All endpoints are open-access Texas Open Data Portal URLs. No API key, authentication, or user data is transmitted.

## Security & Privacy

- **No credentials required** - all data sources are open access, no API keys or tokens
- **No user data transmitted** - requests are anonymous GET calls with no query parameters containing user info
- **Local storage only** - GTFS static data is cached locally at `~/.capmetro/gtfs/`; no data is written elsewhere
- **No telemetry** - this skill does not phone home or collect usage data
- **Input handling** - stop names and route IDs from user input are used only for local filtering, never interpolated into URLs or shell commands

## Trust Statement

This skill only reads publicly available transit data from the Texas Open Data Portal. It does not access, store, or transmit any personal information. All network requests are read-only GET calls to open government data feeds.

---

## 中文说明

# CapMetro Austin Transit

奥斯汀 CapMetro 实时交通数据 —— 车辆位置、下次到达时间、服务提醒和路线信息。无需 API 密钥。

## 何时使用

- 用户询问奥斯汀巴士或火车的时刻表、到达时间或延误情况
- 用户问“下一班巴士/火车什么时候来”或“801 路是否在运营”
- 用户询问 CapMetro 的服务提醒、改道或中断情况
- 用户想知道某辆巴士/火车当前的位置
- 用户询问附近的车站或路线信息
- 用户提到 MetroRail（Red Line）、MetroRapid（801/803）或任何奥斯汀巴士路线
- 用户询问 CapMetro 票价、如何乘车或一般交通信息

## 数据来源

所有数据源均为**开放访问，无需 API 密钥**，托管于 Texas Open Data Portal。

### GTFS-RT（实时）数据源 - 每 15 秒更新一次

| Feed | Format | URL |
|------|--------|-----|
| Vehicle Positions | JSON | `https://data.texas.gov/download/cuc7-ywmd/text%2Fplain` |
| Vehicle Positions | Protobuf | `https://data.texas.gov/download/eiei-9rpf/application%2Foctet-stream` |
| Trip Updates | Protobuf | `https://data.texas.gov/download/rmk2-acnw/application%2Foctet-stream` |
| Service Alerts | Protobuf | `https://data.texas.gov/download/nusn-7fcn/application%2Foctet-stream` |

### GTFS 静态数据源 - 路线/车站/时刻表数据

| Feed | Format | URL |
|------|--------|-----|
| GTFS Static (zip) | ZIP | `https://data.texas.gov/download/r4v4-vz24/application%2Fx-zip-compressed` |

## 实现

### 快速开始：使用辅助脚本

本技能 `scripts/` 目录中的脚本负责获取、解析和展示 CapMetro 数据。

### 脚本：`scripts/capmetro.mjs`

主入口点。支持以下命令：

```bash
# Get current service alerts
node scripts/capmetro.mjs alerts

# Get real-time vehicle positions (optionally filter by route)
node scripts/capmetro.mjs vehicles [--route 801]

# Get next arrivals at a stop (by stop_id)
node scripts/capmetro.mjs arrivals --stop <stop_id>

# Get arrivals by searching stop name (uses best match)
node scripts/capmetro.mjs arrivals --stop-search "lakeline" --route 550

# Get arrivals filtered by direction/headsign
node scripts/capmetro.mjs arrivals --stop-search "downtown" --route 550 --headsign "lakeline"

# Get arrivals filtered by route at a stop
node scripts/capmetro.mjs arrivals --stop <stop_id> --route 801

# Search for stops by name or location
node scripts/capmetro.mjs stops --search "domain" 
node scripts/capmetro.mjs stops --near 30.4,-97.7

# List all routes
node scripts/capmetro.mjs routes

# Get route details including stops
node scripts/capmetro.mjs route-info --route 801

# Download/refresh GTFS static data (run periodically)
node scripts/capmetro.mjs refresh-gtfs
```

### 设置：GTFS 静态数据

首次使用时，运行 `node scripts/capmetro.mjs refresh-gtfs` 下载并解压静态 GTFS 数据（路线、车站、时刻表）到 `~/.capmetro/gtfs/`。只有当 CapMetro 更新其时刻表时才需要刷新（通常每季度一次或在服务变更期间）。

### 主要路线参考

| Route | Name | Type |
|-------|------|------|
| 550 | MetroRail Red Line | Rail (Leander ↔ Downtown) |
| 801 | MetroRapid North/South | Rapid Bus (Tech Ridge ↔ Southpark Meadows) |
| 803 | MetroRapid Burnet/South Lamar | Rapid Bus (Domain ↔ Westgate) |
| 1 | N Lamar/S Congress | Local Bus |
| 7 | Duval/Dove Springs | Local Bus |
| 10 | S 1st/Red River | Local Bus |
| 20 | Manor Rd/Riverside | Local Bus |
| 300 | Oltorf/Riverside Crosstown | Crosstown Bus |
| 325 | Ohlen/Loyola | Crosstown Bus |
| 985 | Night Owl | Late Night Service |

### 给用户的提示

- **车站 ID（Stop IDs）** 可在 CapMetro 站牌上、Transit 应用中找到，或使用 `stops` 命令搜索
- **MetroRapid 801/803** 班次最频繁（高峰期每 10-12 分钟一班）
- **MetroRail Red Line (550)** 从 Leander 运行至奥斯汀市中心，班次有限
- 服务提醒通常包含改道信息 —— 在建议路线前先查看提醒
- 车辆位置数据约每 15 秒更新一次，因此位置接近实时

### 错误处理

- 如果某个数据源返回错误或空数据，请告知用户实时数据可能暂时不可用
- JSON 格式的车辆位置数据更易于解析，是 protobuf 解析失败时的良好备选
- 车站名称、路线名称和时刻表查询需要 GTFS 静态数据 —— 请确保已下载

### 响应格式

向用户展示交通信息时：
- 优先展示最具操作性的信息（下次到达时间、生效中的提醒）
- 同时包含路线编号和名称（例如“Route 801 MetroRapid”）
- 以 12 小时制并带 AM/PM 显示时间
- 对于延误，同时显示计划时间和预计时间
- 对于车辆位置，尽可能描述相对于地标的位置
- 如果用户询问的路线有生效中的服务提醒，务必提及

## 票价参考（截至 2025 年）

| Fare Type | Price |
|-----------|-------|
| Local / MetroRapid | $1.25 |
| MetroRail | $3.50 (single) |
| Day Pass | $2.50 |
| 7-Day Pass | $11.25 |
| 31-Day Pass | $41.25 |

可通过 Umo 应用、tap-to-pay 或公交卡支付。2 小时内免费换乘。

## 外部端点

| Endpoint | Data Sent | Data Received |
|----------|-----------|---------------|
| `data.texas.gov/download/cuc7-ywmd/...` | None (GET only) | Vehicle positions (JSON) |
| `data.texas.gov/download/eiei-9rpf/...` | None (GET only) | Vehicle positions (Protobuf) |
| `data.texas.gov/download/rmk2-acnw/...` | None (GET only) | Trip updates (Protobuf) |
| `data.texas.gov/download/nusn-7fcn/...` | None (GET only) | Service alerts (Protobuf) |
| `data.texas.gov/download/r4v4-vz24/...` | None (GET only) | GTFS static data (ZIP) |

所有端点均为开放访问的 Texas Open Data Portal URL。不传输任何 API 密钥、认证信息或用户数据。

## 安全与隐私

- **无需凭据** —— 所有数据源均为开放访问，无 API 密钥或令牌
- **不传输用户数据** —— 请求为匿名 GET 调用，查询参数中不含用户信息
- **仅本地存储** —— GTFS 静态数据缓存在本地 `~/.capmetro/gtfs/`；不会向其他位置写入数据
- **无遥测** —— 本技能不会回传数据或收集使用情况
- **输入处理** —— 来自用户输入的车站名称和路线 ID 仅用于本地过滤，绝不会插入到 URL 或 shell 命令中

## 信任声明

本技能仅读取来自 Texas Open Data Portal 的公开交通数据。它不会访问、存储或传输任何个人信息。所有网络请求均为对开放政府数据源的只读 GET 调用。
