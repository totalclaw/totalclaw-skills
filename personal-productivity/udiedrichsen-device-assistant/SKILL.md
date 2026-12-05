---
name: device-assistant
version: 1.0.0
description: |
  个人设备和设备管理器，具有错误代码查找和故障排除功能。跟踪您的所有设备（电器、电子产品、软件）的型号、手册和保修信息。当出现问题时，告诉它错误代码并立即获得解决方案。使用时：设备显示错误、需要手册、保修检查、添加新设备、维护提醒。触发器：/device、/geräte、“mein Geschirrspüler”、“Fehler E24”、“Fehlermeldung”、设备问题、设备问题。
description_en: >-
  Personal device and appliance manager with error code lookup and troubleshooting. Track model, manual, and warranty information for all your devices (appliances, electronics, software). When something goes wrong, tell it the error code and get a solution instantly. Use when: a device shows an error, you need a manual, warranty check, adding a new device, maintenance reminders. Triggers: /device, /geräte, "mein Geschirrspüler", "Fehler E24", "Fehlermeldung", device issue, device problem.
description_ar: "مدير الأجهزة والأجهزة الشخصية مع البحث عن رموز الأخطاء واستكشاف الأخطاء وإصلاحها. تتبّع الطرازات والأدلة ومعلومات الضمان لجميع أجهزتك (الأجهزة المنزلية والإلكترونيات والبرمجيات). عند حدوث مشكلة، أخبره برمز الخطأ واحصل على حل فوري. الاستخدام: ظهور خطأ على الجهاز، الحاجة إلى دليل، فحص الضمان، إضافة جهاز جديد، تذكيرات الصيانة. محفزات: /device، /geräte، «mein Geschirrspüler»، «Fehler E24»، «Fehlermeldung»، مشكلة جهاز، مشاكل الأجهزة."
description_ms: >-
  Peranti peribadi dan pengurus peranti, dengan carian kod ralat dan fungsi penyelesaian masalah. Jejak model, manual dan maklumat waranti semua peranti anda (peralatan, elektronik, perisian). Apabila masalah berlaku, beritahu kod ralat dan dapatkan penyelesaian segera Penyelesaian. Semasa digunakan: peranti memaparkan ralat, perlukan manual, semakan waranti, tambah peranti baharu, peringatan penyelenggaraan. Pencetus: /device, /geräte, "mein Geschirrspüler", "Fehler E24", "Fehlermeldung", masalah peranti, isu peranti.
description_vi: >-
  Thiết bị cá nhân và trình quản lý thiết bị, có tra cứu mã lỗi và khắc phục sự cố. Theo dõi model, hướng dẫn và thông tin bảo hành của tất cả thiết bị (đồ gia dụng, điện tử, phần mềm). Khi có sự cố, cho biết mã lỗi và nhận ngay cách khắc phục. Khi dùng: thiết bị báo lỗi, cần hướng dẫn, kiểm tra bảo hành, thêm thiết bị mới, nhắc bảo trì. Kích hoạt: /device, /geräte, "mein Geschirrspüler", "Fehler E24", "Fehlermeldung", sự cố thiết bị, vấn đề thiết bị.
author: clawdbot
license: MIT
metadata:
  clawdbot:
    emoji: "🔧"
    triggers: ["/device", "/geräte"]
    requires:
      bins: ["jq", "curl"]
  tags: ["devices", "appliances", "troubleshooting", "maintenance", "home", "warranty"]
---

# Device Assistant 🔧

Personal device manager with error code lookup, troubleshooting, and maintenance tracking.

## Features

- **Device Registry**: Track all devices with model, serial, purchase info
- **Error Lookup**: Instant error code explanations
- **Troubleshooting**: Step-by-step solutions
- **Manual Links**: Quick access to documentation
- **Warranty Tracking**: Know when warranties expire
- **Maintenance Reminders**: Filter changes, updates, etc.

## Commands

| Command | Action |
|---------|--------|
| `/device` | List all devices or show status |
| `/device add` | Add a new device (interactive) |
| `/device list [category]` | List devices by category |
| `/device info <name>` | Show device details |
| `/device error <name> <code>` | Lookup error code |
| `/device help <name> <problem>` | Troubleshoot a problem |
| `/device manual <name>` | Get manual/documentation |
| `/device warranty` | Show warranty status |
| `/device maintenance` | Show maintenance schedule |
| `/device remove <name>` | Remove a device |

## Natural Language

The skill understands natural queries:

- *"Mein Geschirrspüler zeigt E24"*
- *"Waschmaschine macht komische Geräusche"*
- *"Wo ist die Anleitung für den Thermomix?"*
- *"Wann läuft die Garantie vom TV aus?"*

## Device Categories

| Category | Examples |
|----------|----------|
| `kitchen` | Geschirrspüler, Kühlschrank, Backofen, Thermomix |
| `laundry` | Waschmaschine, Trockner |
| `electronics` | TV, Router, NAS, Computer |
| `climate` | Heizung, Klimaanlage, Luftreiniger |
| `smart-home` | Hue, Homematic, Sensoren |
| `software` | Apps, Betriebssysteme, Lizenzen |
| `other` | Alles andere |

## Handler Commands

```bash
handler.sh status $WORKSPACE                     # Overview
handler.sh list [category] $WORKSPACE            # List devices
handler.sh add <json> $WORKSPACE                 # Add device
handler.sh info <device-id> $WORKSPACE           # Device details
handler.sh error <device-id> <code> $WORKSPACE   # Error lookup
handler.sh troubleshoot <device-id> <problem> $WS # Get help
handler.sh manual <device-id> $WORKSPACE         # Manual link
handler.sh warranty $WORKSPACE                   # Warranty overview
handler.sh maintenance $WORKSPACE                # Maintenance due
handler.sh update <device-id> <json> $WORKSPACE  # Update device
handler.sh remove <device-id> $WORKSPACE         # Remove device
handler.sh search <query> $WORKSPACE             # Search devices
handler.sh log <device-id> <note> $WORKSPACE     # Add maintenance log
```

## Data Structure

### Device Entry

```json
{
  "id": "dishwasher-1",
  "name": "Geschirrspüler",
  "nickname": "Spüli",
  "category": "kitchen",
  "manufacturer": "Siemens",
  "model": "SN658X06TE",
  "serialNumber": "ABC123456",
  "purchaseDate": "2022-03-15",
  "purchasePrice": 899,
  "warranty": {
    "expires": "2025-03-15",
    "type": "manufacturer",
    "notes": "3 Jahre Siemens"
  },
  "manualUrl": "https://...",
  "supportUrl": "https://...",
  "location": "Küche",
  "notes": "Salz alle 2 Monate nachfüllen",
  "maintenance": [
    {"task": "Filter reinigen", "interval": "monthly", "lastDone": "2026-01-01"}
  ],
  "errorHistory": [],
  "addedAt": "2024-01-01"
}
```

## Error Code Lookup

The skill searches for error codes using:

1. **Built-in database** for common manufacturers
2. **Web search** for specific model + error code
3. **Manual extraction** if manual URL is stored

### Common Error Code Patterns

| Manufacturer | Pattern | Example |
|--------------|---------|---------|
| Siemens/Bosch | E + number | E24, E15 |
| Miele | F + number | F11, F53 |
| AEG | E + number | E10, E20 |
| Samsung | Letters + numbers | UE, OE, LE |
| LG | Letters | OE, IE, PE |

## Example Session

```
User: Ich habe einen neuen Geschirrspüler

Bot: 🔧 Neues Gerät hinzufügen:
     
     Welche Infos hast du?
     • Hersteller?
     • Modell?
     • Seriennummer? (optional)
     • Kaufdatum?

User: Siemens SN658X06TE, gekauft am 15.3.2022

Bot: ✅ Gespeichert!
     
     📦 Geschirrspüler (Siemens SN658X06TE)
     📅 Gekauft: 15.03.2022
     🛡️ Garantie: bis 15.03.2025 (ABGELAUFEN)
     📄 Anleitung: [Link gefunden]
     
     Spitzname vergeben? (z.B. "Spüli")
```

```
User: Mein Geschirrspüler zeigt E24

Bot: 🔧 Siemens SN658X06TE — Fehler E24
     
     ⚠️ Bedeutung: Abpumpproblem
     Das Wasser wird nicht richtig abgepumpt.
     
     🔨 Lösung:
     1. Gerät ausschalten
     2. Sieb am Boden prüfen und reinigen
     3. Abflussschlauch auf Knicke prüfen
     4. Siphon-Anschluss kontrollieren
     5. Gerät neu starten
     
     📄 Details: Anleitung S. 45
     
     [Problem gelöst] [Weitere Hilfe]
```

## Data Files

Stored in `$WORKSPACE/memory/device-assistant/`:

| File | Purpose |
|------|---------|
| `devices.json` | All registered devices |
| `error-history.json` | Past errors and solutions |
| `maintenance-log.json` | Maintenance history |
| `error-codes/` | Cached error code info |

## Warranty Alerts

The skill can remind you before warranties expire:

```
⚠️ Garantie-Warnung:

Diese Geräte laufen bald ab:
• TV Samsung (noch 30 Tage)
• Waschmaschine (noch 45 Tage)

Tipp: Jetzt prüfen ob alles funktioniert!
```

## Requirements

- `jq` (JSON processing)
- `curl` (web lookups)
- Internet for error code search

---

## 中文说明

# 设备助手 🔧

个人设备管理器，具备错误代码查找、故障排除和维护跟踪功能。

## 功能特性

- **设备登记表**：跟踪所有设备的型号、序列号、购买信息
- **错误查找**：即时给出错误代码的解释
- **故障排除**：分步骤的解决方案
- **手册链接**：快速访问相关文档
- **保修跟踪**：知道保修何时到期
- **维护提醒**：滤芯更换、更新等

## 命令

| 命令 | 操作 |
|---------|--------|
| `/device` | 列出所有设备或显示状态 |
| `/device add` | 添加新设备（交互式） |
| `/device list [category]` | 按类别列出设备 |
| `/device info <name>` | 显示设备详情 |
| `/device error <name> <code>` | 查找错误代码 |
| `/device help <name> <problem>` | 排查某个问题 |
| `/device manual <name>` | 获取手册/文档 |
| `/device warranty` | 显示保修状态 |
| `/device maintenance` | 显示维护计划 |
| `/device remove <name>` | 移除一个设备 |

## 自然语言

本技能能理解自然语言查询：

- *"Mein Geschirrspüler zeigt E24"*
- *"Waschmaschine macht komische Geräusche"*
- *"Wo ist die Anleitung für den Thermomix?"*
- *"Wann läuft die Garantie vom TV aus?"*

## 设备类别

| 类别 | 示例 |
|----------|----------|
| `kitchen` | Geschirrspüler, Kühlschrank, Backofen, Thermomix |
| `laundry` | Waschmaschine, Trockner |
| `electronics` | TV, Router, NAS, Computer |
| `climate` | Heizung, Klimaanlage, Luftreiniger |
| `smart-home` | Hue, Homematic, Sensoren |
| `software` | Apps, Betriebssysteme, Lizenzen |
| `other` | Alles andere |

## 处理器命令

```bash
handler.sh status $WORKSPACE                     # Overview
handler.sh list [category] $WORKSPACE            # List devices
handler.sh add <json> $WORKSPACE                 # Add device
handler.sh info <device-id> $WORKSPACE           # Device details
handler.sh error <device-id> <code> $WORKSPACE   # Error lookup
handler.sh troubleshoot <device-id> <problem> $WS # Get help
handler.sh manual <device-id> $WORKSPACE         # Manual link
handler.sh warranty $WORKSPACE                   # Warranty overview
handler.sh maintenance $WORKSPACE                # Maintenance due
handler.sh update <device-id> <json> $WORKSPACE  # Update device
handler.sh remove <device-id> $WORKSPACE         # Remove device
handler.sh search <query> $WORKSPACE             # Search devices
handler.sh log <device-id> <note> $WORKSPACE     # Add maintenance log
```

## 数据结构

### 设备条目

```json
{
  "id": "dishwasher-1",
  "name": "Geschirrspüler",
  "nickname": "Spüli",
  "category": "kitchen",
  "manufacturer": "Siemens",
  "model": "SN658X06TE",
  "serialNumber": "ABC123456",
  "purchaseDate": "2022-03-15",
  "purchasePrice": 899,
  "warranty": {
    "expires": "2025-03-15",
    "type": "manufacturer",
    "notes": "3 Jahre Siemens"
  },
  "manualUrl": "https://...",
  "supportUrl": "https://...",
  "location": "Küche",
  "notes": "Salz alle 2 Monate nachfüllen",
  "maintenance": [
    {"task": "Filter reinigen", "interval": "monthly", "lastDone": "2026-01-01"}
  ],
  "errorHistory": [],
  "addedAt": "2024-01-01"
}
```

## 错误代码查找

本技能通过以下方式查找错误代码：

1. **内置数据库**——覆盖常见制造商
2. **网络搜索**——针对特定型号 + 错误代码
3. **手册提取**——如果存储了手册 URL

### 常见错误代码模式

| 制造商 | 模式 | 示例 |
|--------------|---------|---------|
| Siemens/Bosch | E + 数字 | E24, E15 |
| Miele | F + 数字 | F11, F53 |
| AEG | E + 数字 | E10, E20 |
| Samsung | 字母 + 数字 | UE, OE, LE |
| LG | 字母 | OE, IE, PE |

## 示例会话

```
User: Ich habe einen neuen Geschirrspüler

Bot: 🔧 Neues Gerät hinzufügen:
     
     Welche Infos hast du?
     • Hersteller?
     • Modell?
     • Seriennummer? (optional)
     • Kaufdatum?

User: Siemens SN658X06TE, gekauft am 15.3.2022

Bot: ✅ Gespeichert!
     
     📦 Geschirrspüler (Siemens SN658X06TE)
     📅 Gekauft: 15.03.2022
     🛡️ Garantie: bis 15.03.2025 (ABGELAUFEN)
     📄 Anleitung: [Link gefunden]
     
     Spitzname vergeben? (z.B. "Spüli")
```

```
User: Mein Geschirrspüler zeigt E24

Bot: 🔧 Siemens SN658X06TE — Fehler E24
     
     ⚠️ Bedeutung: Abpumpproblem
     Das Wasser wird nicht richtig abgepumpt.
     
     🔨 Lösung:
     1. Gerät ausschalten
     2. Sieb am Boden prüfen und reinigen
     3. Abflussschlauch auf Knicke prüfen
     4. Siphon-Anschluss kontrollieren
     5. Gerät neu starten
     
     📄 Details: Anleitung S. 45
     
     [Problem gelöst] [Weitere Hilfe]
```

## 数据文件

存储于 `$WORKSPACE/memory/device-assistant/`：

| 文件 | 用途 |
|------|---------|
| `devices.json` | 所有已登记的设备 |
| `error-history.json` | 过往的错误及解决方案 |
| `maintenance-log.json` | 维护历史 |
| `error-codes/` | 缓存的错误代码信息 |

## 保修提醒

本技能可在保修到期前提醒你：

```
⚠️ Garantie-Warnung:

Diese Geräte laufen bald ab:
• TV Samsung (noch 30 Tage)
• Waschmaschine (noch 45 Tage)

Tipp: Jetzt prüfen ob alles funktioniert!
```

## 依赖要求

- `jq`（JSON 处理）
- `curl`（网络查询）
- 用于错误代码搜索的互联网连接
