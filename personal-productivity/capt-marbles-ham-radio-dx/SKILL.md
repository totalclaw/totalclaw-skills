---
name: ham-radio-dx
description: 监控 DX 集群中的稀有电台点、跟踪活跃的 DX 探险并获取业余无线电操作员的每日频段活动摘要。
description_en: "Monitor rare radio spots in DX Cluster, track active DX expeditions and get daily band activity summaries for amateur radio operators."
description_ar: "راقب نقاط الراديو النادرة في DX العنقود، وتتبع حملات DX النشطة واحصل على ملخصات يومية لأنشطة النطاق لمشغلي الراديو الهواة."
description_ms: "Pantau titik stesen radio jarang dalam DX Kluster, jejak ekspedisi DX yang aktif dan dapatkan ringkasan aktiviti jalur harian untuk pengendali radio amatur."
description_vi: "Giám sát các điểm đài phát thanh hiếm trong DX Cụm, theo dõi các chuyến thám hiểm DX đang hoạt động và nhận tóm tắt hoạt động băng tần hàng ngày cho người vận hành vô tuyến nghiệp dư."
version: 1.0.0
author: captmarbles
---

# Ham Radio DX Monitor 📻

Monitor DX clusters in real-time, get notified of rare DX stations, and track active DX expeditions. Perfect for ham radio operators who want to catch rare contacts!

## Features

📡 **Live DX Spots** - Connect to global DX cluster network  
🌍 **Rare DX Alerts** - Notify when rare stations appear  
📊 **Daily Digest** - Band activity summary  
🗺️ **DX Expeditions** - Track active expeditions  
⏰ **Automated Monitoring** - Run via cron for alerts  

## Quick Start

### Watch Live Spots

```bash
# Get latest DX spots
python3 dx-monitor.py watch

# Specific cluster node
python3 dx-monitor.py watch --cluster ea7jxh

# Use your callsign
python3 dx-monitor.py watch --callsign KN4XYZ

# Only show NEW spots (filters duplicates)
python3 dx-monitor.py watch --new-only
```

**Output:**
```
📡 Latest DX Spots from EA7JXH

   20m   SSB      14.195   K1ABC        - CQ Contest
   40m   CW        7.015   VP8/G3XYZ    - Falklands
   15m   FT8      21.074   ZL2ABC       - New Zealand
```

### Daily Digest

```bash
python3 dx-monitor.py digest
```

**Output:**
```
# 📡 DX Digest - 2026-01-27

## Band Activity (last 100 spots)

   20m   ████████████ 24
   40m   ████████ 16
   15m   ██████ 12
   10m   ████ 8

## Rare DX Spotted

   🌍 VP8/G3XYZ    40m      7.015 - Falklands Expedition
   🌍 ZL2ABC       15m     21.074 - New Zealand
```

## DX Cluster Nodes

Available clusters:
- **ea7jxh** - dx.ea7jxh.eu:7373 (Europe)
- **om0rx** - cluster.om0rx.com:7300 (Europe)
- **oh2aq** - oh2aq.kolumbus.fi:7373 (Finland)
- **ab5k** - ab5k.net:7373 (USA)
- **w6rk** - telnet.w6rk.com:7373 (USA West Coast)

## Automated Monitoring

### Real-Time Alerts (Check Every 5 Minutes)

```bash
# Add to crontab
*/5 * * * * cd ~/clawd && python3 skills/ham-radio-dx/dx-monitor.py watch --new-only --callsign YOUR_CALL >> /tmp/dx-alerts.log
```

This checks for new DX spots every 5 minutes and logs them.

### Daily Digest (9am Every Day)

```bash
# Add to crontab
0 9 * * * cd ~/clawd && python3 skills/ham-radio-dx/dx-monitor.py digest >> ~/dx-digest-$(date +\%Y-\%m-\%d).txt
```

### Telegram Notifications

Integrate with Clawdbot message tool:

```bash
# When rare DX appears, send Telegram alert
python3 dx-monitor.py watch --new-only | grep -E "(VP8|ZL|VK|ZS|P5)" && \
  echo "🚨 Rare DX spotted!" | # Send via Clawdbot message tool
```

## Example Prompts for Clawdbot

- *"Check the DX cluster for new spots"*
- *"What's active on 20 meters?"*
- *"Show me today's DX digest"*
- *"Any rare DX on the air?"*
- *"Monitor for VP8 or ZL prefixes"*

## Rare DX Prefixes to Watch

**Most Wanted:**
- **VP8** - Falkland Islands
- **VK0** - Heard Island
- **3Y0** - Bouvet Island
- **FT5** - Amsterdam & St. Paul Islands
- **P5** - North Korea
- **BS7** - Scarborough Reef

**Other Rare:**
- **ZL** - New Zealand
- **VK** - Australia
- **ZS** - South Africa
- **9G** - Ghana
- **S9** - São Tomé and Príncipe

## DX Expedition Resources

Track active expeditions:
- **NG3K Calendar:** https://www.ng3k.com/misc/adxo.html
- **DX News:** https://www.dx-world.net/
- **425 DX News:** http://www.425dxn.org/

## Band Plans

Common DX frequencies:
- **160m:** 1.830-1.840 (CW), 1.840-1.850 (Digital)
- **80m:** 3.500-3.600 (CW), 3.790-3.800 (Digital)
- **40m:** 7.000-7.040 (CW), 7.070-7.080 (Digital)
- **30m:** 10.100-10.140 (CW/Digital only)
- **20m:** 14.000-14.070 (CW), 14.070-14.100 (Digital)
- **17m:** 18.068-18.100 (CW), 18.100-18.110 (Digital)
- **15m:** 21.000-21.070 (CW), 21.070-21.120 (Digital)
- **12m:** 24.890-24.920 (CW), 24.920-24.930 (Digital)
- **10m:** 28.000-28.070 (CW), 28.070-28.120 (Digital)

## Tips

1. **Use Your Callsign** - Some clusters require valid callsigns
2. **Check Multiple Clusters** - Coverage varies by region
3. **Filter by Band** - Focus on bands you can work
4. **Track Rare Prefixes** - Set up alerts for most-wanted
5. **Morning Check** - Best DX often in early morning

## Technical Details

- **Protocol:** Telnet to DX cluster nodes
- **Format:** Standard PacketCluster/AR-Cluster format
- **State Tracking:** `/tmp/dx-monitor-state.json`
- **Dependencies:** Python 3.6+ (stdlib only)

## Future Ideas

- Band-specific filtering
- DXCC entity tracking
- Propagation prediction integration
- Log integration (check if you need that one)
- Contest mode (filter contest stations)
- FT8/FT4 integration via PSKReporter

73 and good DX! 📻🌍

---

## 中文说明

# Ham Radio DX Monitor 📻

实时监控 DX 集群，在出现稀有 DX 电台时收到通知，并跟踪活跃的 DX 探险活动。对于想要捕获稀有联络的业余无线电操作员来说是完美之选！

## 功能特性

📡 **实时 DX 点** - 连接到全球 DX 集群网络
🌍 **稀有 DX 警报** - 出现稀有电台时通知
📊 **每日摘要** - 频段活动汇总
🗺️ **DX 探险** - 跟踪活跃的探险活动
⏰ **自动监控** - 通过 cron 运行以获取警报

## 快速开始

### 监视实时点

```bash
# Get latest DX spots
python3 dx-monitor.py watch

# Specific cluster node
python3 dx-monitor.py watch --cluster ea7jxh

# Use your callsign
python3 dx-monitor.py watch --callsign KN4XYZ

# Only show NEW spots (filters duplicates)
python3 dx-monitor.py watch --new-only
```

**输出：**
```
📡 Latest DX Spots from EA7JXH

   20m   SSB      14.195   K1ABC        - CQ Contest
   40m   CW        7.015   VP8/G3XYZ    - Falklands
   15m   FT8      21.074   ZL2ABC       - New Zealand
```

### 每日摘要

```bash
python3 dx-monitor.py digest
```

**输出：**
```
# 📡 DX Digest - 2026-01-27

## Band Activity (last 100 spots)

   20m   ████████████ 24
   40m   ████████ 16
   15m   ██████ 12
   10m   ████ 8

## Rare DX Spotted

   🌍 VP8/G3XYZ    40m      7.015 - Falklands Expedition
   🌍 ZL2ABC       15m     21.074 - New Zealand
```

## DX 集群节点

可用集群：
- **ea7jxh** - dx.ea7jxh.eu:7373 (欧洲)
- **om0rx** - cluster.om0rx.com:7300 (欧洲)
- **oh2aq** - oh2aq.kolumbus.fi:7373 (芬兰)
- **ab5k** - ab5k.net:7373 (美国)
- **w6rk** - telnet.w6rk.com:7373 (美国西海岸)

## 自动监控

### 实时警报（每 5 分钟检查一次）

```bash
# Add to crontab
*/5 * * * * cd ~/clawd && python3 skills/ham-radio-dx/dx-monitor.py watch --new-only --callsign YOUR_CALL >> /tmp/dx-alerts.log
```

这会每 5 分钟检查一次新的 DX 点并记录它们。

### 每日摘要（每天上午 9 点）

```bash
# Add to crontab
0 9 * * * cd ~/clawd && python3 skills/ham-radio-dx/dx-monitor.py digest >> ~/dx-digest-$(date +\%Y-\%m-\%d).txt
```

### Telegram 通知

与 Clawdbot 消息工具集成：

```bash
# When rare DX appears, send Telegram alert
python3 dx-monitor.py watch --new-only | grep -E "(VP8|ZL|VK|ZS|P5)" && \
  echo "🚨 Rare DX spotted!" | # Send via Clawdbot message tool
```

## Clawdbot 示例提示

- *"Check the DX cluster for new spots"*
- *"What's active on 20 meters?"*
- *"Show me today's DX digest"*
- *"Any rare DX on the air?"*
- *"Monitor for VP8 or ZL prefixes"*

## 需要关注的稀有 DX 前缀

**最受追捧：**
- **VP8** - 福克兰群岛
- **VK0** - 赫德岛
- **3Y0** - 布维岛
- **FT5** - 阿姆斯特丹岛和圣保罗岛
- **P5** - 朝鲜
- **BS7** - 黄岩岛

**其他稀有：**
- **ZL** - 新西兰
- **VK** - 澳大利亚
- **ZS** - 南非
- **9G** - 加纳
- **S9** - 圣多美和普林西比

## DX 探险资源

跟踪活跃的探险活动：
- **NG3K Calendar:** https://www.ng3k.com/misc/adxo.html
- **DX News:** https://www.dx-world.net/
- **425 DX News:** http://www.425dxn.org/

## 频段规划

常见 DX 频率：
- **160m:** 1.830-1.840 (CW), 1.840-1.850 (Digital)
- **80m:** 3.500-3.600 (CW), 3.790-3.800 (Digital)
- **40m:** 7.000-7.040 (CW), 7.070-7.080 (Digital)
- **30m:** 10.100-10.140 (CW/Digital only)
- **20m:** 14.000-14.070 (CW), 14.070-14.100 (Digital)
- **17m:** 18.068-18.100 (CW), 18.100-18.110 (Digital)
- **15m:** 21.000-21.070 (CW), 21.070-21.120 (Digital)
- **12m:** 24.890-24.920 (CW), 24.920-24.930 (Digital)
- **10m:** 28.000-28.070 (CW), 28.070-28.120 (Digital)

## 提示

1. **使用你的呼号** - 某些集群需要有效的呼号
2. **检查多个集群** - 覆盖范围因地区而异
3. **按频段过滤** - 专注于你能操作的频段
4. **跟踪稀有前缀** - 为最受追捧的电台设置警报
5. **早晨检查** - 最佳 DX 通常在清晨

## 技术细节

- **协议：** Telnet 连接到 DX 集群节点
- **格式：** 标准 PacketCluster/AR-Cluster 格式
- **状态跟踪：** `/tmp/dx-monitor-state.json`
- **依赖：** Python 3.6+（仅标准库）

## 未来设想

- 特定频段过滤
- DXCC 实体跟踪
- 传播预测集成
- 日志集成（检查你是否需要某个特定电台）
- 竞赛模式（过滤竞赛电台）
- 通过 PSKReporter 集成 FT8/FT4

73 and good DX! 📻🌍
