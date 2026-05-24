---
name: gotrain
description: MTA 系统火车出发（纽约地铁、LIRR、Metro-North）。当用户想要了解 MTA 交通的列车时间、时刻表或服务提醒时使用。覆盖整个纽约地区的 MTA 地铁、LIRR 和 Metro-North。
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
