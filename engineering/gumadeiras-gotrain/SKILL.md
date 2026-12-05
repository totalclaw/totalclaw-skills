---
name: gotrain
description: MTA 系统火车出发（纽约地铁、LIRR、Metro-North）。当用户想要了解 MTA 交通的列车时间、时刻表或服务提醒时使用。覆盖整个纽约地区的 MTA 地铁、LIRR 和 Metro-North。
description_en: "MTA system train departures (New York Subway, LIRR, Metro-North). Used when users want to know train times, schedules, or service alerts for MTA Transit. MTA subway, LIRR and Metro-North covering the entire New York area."
description_ar: "مغادرة قطار نظام MTA (مترو أنفاق نيويورك، LIRR، مترو الشمال). يُستخدم عندما يريد المستخدمون معرفة مواعيد القطارات أو الجداول الزمنية أو تنبيهات الخدمة لـ MTA Transit. مترو أنفاق MTA وLIRR وMetro-North يغطيان منطقة نيويورك بأكملها."
description_ms: "Waktu berlepas kereta api sistem MTA (New York Subway, LIRR, Metro-North). Digunakan apabila pengguna ingin mengetahui waktu kereta api, jadual atau makluman perkhidmatan pengangkutan MTA. Meliputi MTA Subway, LIRR dan Metro-North di seluruh kawasan New York."
description_vi: "Giờ tàu khởi hành của hệ thống MTA (tàu điện ngầm New York, LIRR, Metro-North). Dùng khi người dùng muốn biết giờ tàu, lịch trình hoặc thông báo dịch vụ của giao thông MTA. Bao gồm tàu điện ngầm MTA, LIRR và Metro-North trên toàn khu vực New York."
metadata: {"clawdbot":{"requires":{"bins":["gotrain"]},"install":[{"id":"node","kind":"node","package":"gotrain-cli","bins":["gotrain"],"label":"Install gotrain CLI (npm)"}]}}
---

# gotrain

Atomic CLI for NYC transit departures (MTA Subway, LIRR, Metro-North).

## Installation

```bash
npm install -g gotrain-cli
```

## Commands

| Command | Description |
|---------|-------------|
| `gotrain stations [query]` | List/search stations |
| `gotrain departures <station-id>` | Show departures for a station |
| `gotrain alerts` | Active service alerts |
| `gotrain fav <id>` | Toggle favorite station |
| `gotrain favs` | List favorite stations |

## Common Station IDs

- `MNR-149` - New Haven
- `MNR-151` - New Haven-State St
- `MNR-1` - Grand Central
- `MNR-203` - Penn Station (MNR)
- `LIRR-349` - Grand Central
- `SUBWAY-631` - Grand Central-42 St

## Examples

```bash
# Search for Penn Station
gotrain stations penn

# New Haven to Grand Central departures
gotrain departures MNR-149

# Check service alerts
gotrain alerts

# Add favorite station
gotrain fav MNR-149
```

## Source

https://github.com/gumadeiras/gotrain-cli

---

## 中文说明

# gotrain

用于查询纽约市公共交通出发信息（MTA 地铁、LIRR、Metro-North）的原子化 CLI。

## 安装

```bash
npm install -g gotrain-cli
```

## 命令

| 命令 | 说明 |
|---------|-------------|
| `gotrain stations [query]` | 列出/搜索车站 |
| `gotrain departures <station-id>` | 显示某车站的出发信息 |
| `gotrain alerts` | 当前生效的服务提醒 |
| `gotrain fav <id>` | 切换收藏车站 |
| `gotrain favs` | 列出收藏车站 |

## 常用车站 ID

- `MNR-149` - New Haven
- `MNR-151` - New Haven-State St
- `MNR-1` - Grand Central
- `MNR-203` - Penn Station (MNR)
- `LIRR-349` - Grand Central
- `SUBWAY-631` - Grand Central-42 St

## 示例

```bash
# Search for Penn Station
gotrain stations penn

# New Haven to Grand Central departures
gotrain departures MNR-149

# Check service alerts
gotrain alerts

# Add favorite station
gotrain fav MNR-149
```

## 来源

https://github.com/gumadeiras/gotrain-cli
