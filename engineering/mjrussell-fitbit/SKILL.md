---
name: fitbit
description: 查询 Fitbit 健康数据，包括睡眠、心率、活动、SpO2 和呼吸频率。当用户询问他们的健康状况、睡眠质量、步数或健康指标时使用。
description_en: "Query Fitbit health data, including sleep, heart rate, activity, SpO2, and respiratory rate. Used when users ask about their health, sleep quality, step count, or health metrics."
description_ar: "الاستعلام عن البيانات الصحية لـ Fitbit، بما في ذلك النوم ومعدل ضربات القلب والنشاط وSPO2 ومعدل التنفس. يتم استخدامه عندما يسأل المستخدمون عن صحتهم أو جودة نومهم أو عدد خطواتهم أو مقاييسهم الصحية."
description_ms: "Kueri data kesihatan Fitbit, termasuk tidur, kadar denyutan jantung, aktiviti, SpO2 dan kadar pernafasan. Gunakan apabila pengguna bertanya tentang kesihatan, kualiti tidur, langkah atau metrik kesihatan mereka."
description_vi: "Truy vấn dữ liệu sức khỏe Fitbit, gồm giấc ngủ, nhịp tim, hoạt động, SpO2 và nhịp thở. Dùng khi người dùng hỏi về tình trạng sức khỏe, chất lượng giấc ngủ, số bước hoặc chỉ số sức khỏe."
homepage: https://www.fitbit.com
metadata:
  clawdbot:
    emoji: "💪"
    requires:
      bins: ["fitbit-cli"]
---

# Fitbit CLI

Query health and fitness data from Fitbit wearables.

## Commands

### Health Data

```bash
# Sleep logs (deep, light, REM, awake times)
fitbit-cli -s                    # today
fitbit-cli -s yesterday          # yesterday
fitbit-cli -s last-week          # last 7 days
fitbit-cli -s 2026-01-01         # specific date

# Heart rate time series
fitbit-cli -e                    # today
fitbit-cli -e last-week          # last 7 days

# Blood oxygen (SpO2)
fitbit-cli -o                    # today
fitbit-cli -o last-3-days        # last 3 days

# Active Zone Minutes
fitbit-cli -a                    # today
fitbit-cli -a last-month         # last month

# Breathing rate
fitbit-cli -b                    # today

# Daily activity (steps, calories, distance, floors)
fitbit-cli -t                    # today
fitbit-cli -t yesterday          # yesterday
```

### Account & Devices

```bash
# User profile
fitbit-cli -u

# Connected devices (battery, sync status)
fitbit-cli -d
```

### Date Formats

- No parameter: today
- Specific date: `2026-01-05`
- Date range: `2026-01-01,2026-01-05`
- Relative: `yesterday`, `last-week`, `last-month`
- Custom relative: `last-2-days`, `last-3-weeks`, `last-2-months`

## Usage Examples

**User asks "How did I sleep last night?"**
```bash
fitbit-cli -s yesterday
```

**User asks "What's my heart rate been like this week?"**
```bash
fitbit-cli -e last-week
```

**User asks "How many steps today?"**
```bash
fitbit-cli -t
```

**User asks "Show my SpO2 levels"**
```bash
fitbit-cli -o
```

**User asks "Is my Fitbit synced?"**
```bash
fitbit-cli -d
```

**User asks "How active was I last month?"**
```bash
fitbit-cli -a last-month
```

## Notes

- Read-only access to Fitbit data
- Tokens auto-refresh (expire after 8 hours)
- Data may be delayed from device sync
- First-time setup: `fitbit-cli --init-auth`
