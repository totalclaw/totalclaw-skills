---
name: prayer-times
description: |
  使用官方计算方法获取全球任何地点准确的伊斯兰祈祷时间（Fajr、Dhuhr、Asr、Maghrib、Isha）。当用户询问祈祷时间、礼拜时间表、下次祈祷或需要设置自动祈祷提醒时使用。包括自动后台提醒系统，可在祈祷时间前 10 分钟和祈祷时间后 5 分钟（甚至在对话期间）提醒用户。支持 20 多个国家/地区特定的计算方法，包括摩洛哥、沙特阿拉伯、埃及、土耳其、阿联酋等。
description_en: "Get accurate Islamic prayer times (Fajr, Dhuhr, Asr, Maghrib, Isha) for any location worldwide using official calculation methods. Use when the user asks about prayer times, prayer schedules, the next prayer, or needs to set up automatic prayer reminders. Includes an automatic background reminder system that alerts the user 10 minutes before and 5 minutes after prayer time (even during conversations). Supports 20+ country-specific calculation methods, including Morocco, Saudi Arabia, Egypt, Turkey, UAE, and more."
description_ar: "احصل على أوقات الصلاة الإسلامية الدقيقة لأي مكان في العالم (الفجر، الظهر، العصر، المغرب، العشاء) باستخدام طرق الحساب الرسمية. استخدمه عندما يسأل المستخدم عن أوقات الصلاة أو جدول الصلاة أو الصلاة التالية أو يحتاج إلى إعداد تذكيرات صلاة تلقائية. يتضمن نظام تذكير تلقائي في الخلفية ينبه المستخدم قبل 10 دقائق من وقت الصلاة وبعد 5 دقائق منه (حتى أثناء المحادثة). يدعم أكثر من 20 طريقة حساب خاصة بالدول، بما في ذلك المغرب والسعودية ومصر وتركيا والإمارات وغيرها."
description_ms: "Gunakan kaedah pengiraan rasmi untuk mendapatkan waktu solat Islam yang tepat (Fajr, Dhuhr, Asr, Maghrib, Isha) di mana-mana lokasi di dunia. Digunakan apabila pengguna bertanya tentang waktu solat, jadual waktu solat, solat seterusnya atau memerlukan peringatan solat automatik Tetapan. Termasuk sistem peringatan latar belakang automatik yang boleh mengingatkan pengguna 10 minit sebelum waktu solat dan 5 minit selepas waktu solat (walaupun semasa Sembang). Menyokong lebih 20 kaedah pengiraan khusus negara, termasuk Maghribi, Arab Saudi, Mesir, Turki, UAE dan lain-lain."
description_vi: "Sử dụng phương pháp tính toán chính thức để lấy thời gian cầu nguyện Hồi giáo chính xác cho bất kỳ địa điểm nào trên thế giới (Fajr, Dhuhr, Asr, Maghrib, Isha). Dùng khi người dùng hỏi về thời gian cầu nguyện, lịch cầu nguyện, lần cầu nguyện tiếp theo hoặc cần nhắc nhở cầu nguyện tự động Cài đặt. Bao gồm hệ thống nhắc nhở tự động chạy nền, nhắc người dùng 10 phút trước giờ cầu nguyện và 5 phút sau giờ cầu nguyện (kể cả trong Trò chuyện). Hỗ trợ hơn 20 phương pháp tính toán riêng theo quốc gia, bao gồm Maroc, Ả Rập Xê Út, Ai Cập, Thổ Nhĩ Kỳ, UAE, v.v."

---

# Prayer Times Skill

Get accurate Islamic prayer times for any location using the AlAdhan API with region-specific calculation methods, plus automated reminders that work in the background.

## Two Ways to Use This Skill

### 1. Query Prayer Times (Instant)
Ask about prayer times for any location, get next prayer info, or check specific dates.

### 2. Automated Reminders (Background)
Set up cron jobs that fetch daily prayer times and check periodically for reminders. Alerts you:
- **10 minutes before** prayer time
- **At prayer time** ("Salat First")
- **5 minutes after** (if you're still chatting)

**To set up reminders:** See [references/setup-reminders.md](references/setup-reminders.md) for complete guide.

## Quick Start

### Get today's prayer times

**By city and country:**
```bash
cd scripts/
python3 get_prayer_times.py --city Mecca --country "Saudi Arabia"
python3 get_prayer_times.py --city Istanbul --country Turkey
python3 get_prayer_times.py --city Cairo --country Egypt
```

**By coordinates:**
```bash
python3 get_prayer_times.py --lat 21.4225 --lon 39.8262  # Mecca
```

**With next prayer info:**
```bash
python3 get_prayer_times.py --city Istanbul --country Turkey --next --timezone 3
```

### Output
```
📍 Mecca, Saudi Arabia
📆 10 Feb 2026
🌙 22-08-1447
🔢 Method: 4

🕌 Fajr     05:37
🌅 Sunrise  06:54
🕌 Dhuhr    12:35
🕌 Asr      15:50
🕌 Maghrib  18:16
🕌 Isha     19:46

⏳ Next: Maghrib at 18:16 (in 15 minutes)
```

## Calculation Methods

The script **automatically selects** the correct calculation method based on country:

- **Morocco** → Method 21 (official)
- **Saudi Arabia** → Method 4 (Umm Al-Qura)
- **Egypt** → Method 5 (Egyptian Authority)
- **Turkey** → Method 13 (Diyanet)
- **UAE** → Method 16 (Dubai)
- And 15+ more countries...

**When to override:** Only specify `--method` if you need a different calculation than the country default.

For full method list and details, see [references/methods.md](references/methods.md).

## Script Reference

### `get_prayer_times.py`

**Location:** `scripts/get_prayer_times.py`

**Purpose:** Fetch prayer times for any location.

**Arguments:**
- `--city <name>` - City name (e.g., "Rabat")
- `--country <name>` - Country name (e.g., "Morocco")
- `--lat <float>` - Latitude coordinate
- `--lon <float>` - Longitude coordinate
- `--method <id>` - Calculation method ID (1-24, optional)
- `--date <DD-MM-YYYY>` - Specific date (optional, defaults to today)
- `--timezone <hours>` - Timezone offset from UTC for "next prayer" calculation
- `--next` - Show next prayer and time remaining
- `--json` - Output as JSON

**Returns:**
- Exit code 0 on success
- Exit code 1 on failure
- JSON or formatted text output

### `check_prayer_reminder.py`

**Location:** `scripts/check_prayer_reminder.py`

**Purpose:** Check if it's time to send a prayer reminder. Designed for periodic cron execution.

**Arguments:**
- `--prayer-times <path>` - Path to prayer_times.json file (required)
- `--timezone <hours>` - Timezone offset from UTC (required)
- `--json` - Output as JSON

**Returns:**
- Exit code 0 - No reminder needed
- Exit code 1 - Reminder needed (message printed to stdout)
- Exit code 2 - Error loading prayer times

**Reminder Windows:**
- **Before:** 9-11 minutes before prayer time
- **Now:** -1 to +2 minutes from prayer time
- **After:** 4-6 minutes after prayer time

## Common Usage Patterns

### 1. Get prayer times for user's city
```bash
python3 get_prayer_times.py --city "User's City" --country "User's Country" --next --timezone <offset>
```

### 2. Set up automated daily fetch
```python
from get_prayer_times import get_prayer_times
import json

# Fetch and save
times = get_prayer_times(city="Rabat", country="Morocco")
with open('prayer_times.json', 'w') as f:
    json.dump(times, f)
```

### 3. Check next prayer
```python
from get_prayer_times import get_prayer_times, get_next_prayer

times = get_prayer_times(city="Rabat", country="Morocco")
next_prayer = get_next_prayer(times, timezone_offset=1)  # GMT+1 for Morocco

print(f"Next: {next_prayer['name']} in {next_prayer['hours_until']}h {next_prayer['minutes_until']}m")
```

### 4. Set up automated reminders (recommended)

**Complete setup guide:** [references/setup-reminders.md](references/setup-reminders.md)

**Quick setup:**
1. Create daily fetch job (runs at midnight):
   - Fetches today's prayer times
   - Saves to `prayer_times.json`

2. Create reminder check job (runs every 5 min):
   - Checks if it's time to remind
   - Sends alert to active session
   - Three-stage reminders: before, during, after

**Example prompts to set up:**
```
Set up prayer time reminders for Mecca, Saudi Arabia (GMT+3). 
Fetch daily at midnight and check every 5 minutes.
```

```
Set up prayer time reminders for Istanbul, Turkey (GMT+3). 
Fetch daily at midnight and check every 5 minutes.
```

```
Set up prayer time reminders for Cairo, Egypt (GMT+2). 
Fetch daily at midnight and check every 5 minutes.
```

This enables background reminders even while chatting - you'll never miss Salat!

## Important Notes

### Network Requirements
The AlAdhan API (api.aladhan.com) may be unreachable from some datacenter IPs (e.g., DigitalOcean → Hetzner routing issues).

**Solution:** Use Cloudflare WARP or similar VPN to route traffic through Cloudflare's network.

**Quick fix:**
```bash
# Install Cloudflare WARP
curl -fsSL https://pkg.cloudflareclient.com/pubkey.gpg | sudo gpg --yes --dearmor --output /usr/share/keyrings/cloudflare-warp-archive-keyring.gpg
echo "deb [signed-by=/usr/share/keyrings/cloudflare-warp-archive-keyring.gpg] https://pkg.cloudflareclient.com/ $(lsb_release -cs) main" | sudo tee /etc/apt/sources.list.d/cloudflare-client.list
sudo apt update && sudo apt install cloudflare-warp
warp-cli register
warp-cli connect
```

### Accuracy
- Always use country-specific methods when available (e.g., method 21 for Morocco)
- Coordinates provide more accurate results than city names
- Times are in 24-hour format (HH:MM)

### Timezones
The API returns times in **local time** for the queried location. When calculating "time until next prayer", use the appropriate timezone offset.

## API Source
- **Provider:** AlAdhan (Islamic Network)
- **Endpoint:** https://api.aladhan.com
- **Documentation:** https://aladhan.com/prayer-times-api
- **Free tier:** No API key required, rate limited
- **Reliability:** High (99%+ uptime)

## Examples

### Example 1: User asks "What are the prayer times in Mecca?"
```bash
python3 get_prayer_times.py --city Mecca --country "Saudi Arabia"
```

### Example 2: User asks "When is the next prayer?"
```bash
python3 get_prayer_times.py --city Istanbul --country Turkey --next --timezone 3
```

### Example 3: User provides coordinates
```bash
python3 get_prayer_times.py --lat 40.7128 --lon -74.0060 --next --timezone -5
# New York coordinates
```

### Example 4: User wants specific date
```bash
python3 get_prayer_times.py --city Cairo --country Egypt --date 15-03-2026
```

## Testing the Skill

Test the script locally:
```bash
cd scripts/
python3 get_prayer_times.py --city Rabat --country Morocco --next --timezone 1
```

Expected output should show 5 prayer times (Fajr, Dhuhr, Asr, Maghrib, Isha) plus Sunrise, and indicate the next upcoming prayer if `--next` is used.

---

## 中文说明

# 祈祷时间技能

使用 AlAdhan API 配合特定地区的计算方法，获取任何地点准确的伊斯兰祈祷时间，并提供可在后台运行的自动提醒。

## 使用此技能的两种方式

### 1. 查询祈祷时间（即时）
查询任意地点的祈祷时间、获取下次祈祷信息或查看特定日期。

### 2. 自动提醒（后台）
设置定时任务（cron），每天获取祈祷时间并定期检查是否需要提醒。它会在以下时刻提醒你：
- 祈祷时间**前 10 分钟**
- **祈祷时间到时**（“Salat First”）
- **祈祷后 5 分钟**（如果你仍在聊天）

**设置提醒：** 完整指南请参阅 [references/setup-reminders.md](references/setup-reminders.md)。

## 快速开始

### 获取今天的祈祷时间

**按城市和国家：**
```bash
cd scripts/
python3 get_prayer_times.py --city Mecca --country "Saudi Arabia"
python3 get_prayer_times.py --city Istanbul --country Turkey
python3 get_prayer_times.py --city Cairo --country Egypt
```

**按坐标：**
```bash
python3 get_prayer_times.py --lat 21.4225 --lon 39.8262  # Mecca
```

**附带下次祈祷信息：**
```bash
python3 get_prayer_times.py --city Istanbul --country Turkey --next --timezone 3
```

### 输出
```
📍 Mecca, Saudi Arabia
📆 10 Feb 2026
🌙 22-08-1447
🔢 Method: 4

🕌 Fajr     05:37
🌅 Sunrise  06:54
🕌 Dhuhr    12:35
🕌 Asr      15:50
🕌 Maghrib  18:16
🕌 Isha     19:46

⏳ Next: Maghrib at 18:16 (in 15 minutes)
```

## 计算方法

脚本会根据国家**自动选择**正确的计算方法：

- **摩洛哥** → 方法 21（官方）
- **沙特阿拉伯** → 方法 4（Umm Al-Qura）
- **埃及** → 方法 5（Egyptian Authority）
- **土耳其** → 方法 13（Diyanet）
- **阿联酋** → 方法 16（Dubai）
- 以及另外 15 多个国家……

**何时覆盖：** 仅当你需要与国家默认值不同的计算方法时才指定 `--method`。

完整方法列表和详情请参阅 [references/methods.md](references/methods.md)。

## 脚本参考

### `get_prayer_times.py`

**位置：** `scripts/get_prayer_times.py`

**用途：** 获取任意地点的祈祷时间。

**参数：**
- `--city <name>` - 城市名称（例如 "Rabat"）
- `--country <name>` - 国家名称（例如 "Morocco"）
- `--lat <float>` - 纬度坐标
- `--lon <float>` - 经度坐标
- `--method <id>` - 计算方法 ID（1-24，可选）
- `--date <DD-MM-YYYY>` - 特定日期（可选，默认为今天）
- `--timezone <hours>` - 相对 UTC 的时区偏移，用于“下次祈祷”计算
- `--next` - 显示下次祈祷及剩余时间
- `--json` - 以 JSON 输出

**返回：**
- 成功时退出码 0
- 失败时退出码 1
- JSON 或格式化文本输出

### `check_prayer_reminder.py`

**位置：** `scripts/check_prayer_reminder.py`

**用途：** 检查是否到了发送祈祷提醒的时间。专为定期 cron 执行设计。

**参数：**
- `--prayer-times <path>` - prayer_times.json 文件路径（必填）
- `--timezone <hours>` - 相对 UTC 的时区偏移（必填）
- `--json` - 以 JSON 输出

**返回：**
- 退出码 0 - 无需提醒
- 退出码 1 - 需要提醒（消息打印到 stdout）
- 退出码 2 - 加载祈祷时间出错

**提醒时间窗口：**
- **之前：** 祈祷时间前 9-11 分钟
- **当下：** 祈祷时间的 -1 到 +2 分钟
- **之后：** 祈祷时间后 4-6 分钟

## 常见用法模式

### 1. 获取用户所在城市的祈祷时间
```bash
python3 get_prayer_times.py --city "User's City" --country "User's Country" --next --timezone <offset>
```

### 2. 设置每日自动获取
```python
from get_prayer_times import get_prayer_times
import json

# Fetch and save
times = get_prayer_times(city="Rabat", country="Morocco")
with open('prayer_times.json', 'w') as f:
    json.dump(times, f)
```

### 3. 检查下次祈祷
```python
from get_prayer_times import get_prayer_times, get_next_prayer

times = get_prayer_times(city="Rabat", country="Morocco")
next_prayer = get_next_prayer(times, timezone_offset=1)  # GMT+1 for Morocco

print(f"Next: {next_prayer['name']} in {next_prayer['hours_until']}h {next_prayer['minutes_until']}m")
```

### 4. 设置自动提醒（推荐）

**完整设置指南：** [references/setup-reminders.md](references/setup-reminders.md)

**快速设置：**
1. 创建每日获取任务（在午夜运行）：
   - 获取今天的祈祷时间
   - 保存到 `prayer_times.json`

2. 创建提醒检查任务（每 5 分钟运行一次）：
   - 检查是否到了提醒时间
   - 向活跃会话发送提醒
   - 三阶段提醒：之前、期间、之后

**用于设置的示例提示：**
```
Set up prayer time reminders for Mecca, Saudi Arabia (GMT+3). 
Fetch daily at midnight and check every 5 minutes.
```

```
Set up prayer time reminders for Istanbul, Turkey (GMT+3). 
Fetch daily at midnight and check every 5 minutes.
```

```
Set up prayer time reminders for Cairo, Egypt (GMT+2). 
Fetch daily at midnight and check every 5 minutes.
```

这样即使在聊天时也能启用后台提醒——你将不会错过 Salat！

## 重要注意事项

### 网络要求
AlAdhan API（api.aladhan.com）可能无法从某些数据中心 IP 访问（例如 DigitalOcean → Hetzner 的路由问题）。

**解决方案：** 使用 Cloudflare WARP 或类似 VPN，将流量通过 Cloudflare 的网络路由。

**快速修复：**
```bash
# Install Cloudflare WARP
curl -fsSL https://pkg.cloudflareclient.com/pubkey.gpg | sudo gpg --yes --dearmor --output /usr/share/keyrings/cloudflare-warp-archive-keyring.gpg
echo "deb [signed-by=/usr/share/keyrings/cloudflare-warp-archive-keyring.gpg] https://pkg.cloudflareclient.com/ $(lsb_release -cs) main" | sudo tee /etc/apt/sources.list.d/cloudflare-client.list
sudo apt update && sudo apt install cloudflare-warp
warp-cli register
warp-cli connect
```

### 准确性
- 在可用时始终使用特定国家的方法（例如摩洛哥使用方法 21）
- 坐标比城市名称提供更准确的结果
- 时间采用 24 小时制（HH:MM）

### 时区
API 返回所查询地点的**当地时间**。在计算“距下次祈祷的时间”时，请使用相应的时区偏移。

## API 来源
- **提供方：** AlAdhan（Islamic Network）
- **端点：** https://api.aladhan.com
- **文档：** https://aladhan.com/prayer-times-api
- **免费层：** 无需 API 密钥，有速率限制
- **可靠性：** 高（99%+ 正常运行时间）

## 示例

### 示例 1：用户询问 “What are the prayer times in Mecca?”
```bash
python3 get_prayer_times.py --city Mecca --country "Saudi Arabia"
```

### 示例 2：用户询问 “When is the next prayer?”
```bash
python3 get_prayer_times.py --city Istanbul --country Turkey --next --timezone 3
```

### 示例 3：用户提供坐标
```bash
python3 get_prayer_times.py --lat 40.7128 --lon -74.0060 --next --timezone -5
# New York coordinates
```

### 示例 4：用户需要特定日期
```bash
python3 get_prayer_times.py --city Cairo --country Egypt --date 15-03-2026
```

## 测试技能

在本地测试脚本：
```bash
cd scripts/
python3 get_prayer_times.py --city Rabat --country Morocco --next --timezone 1
```

预期输出应显示 5 个祈祷时间（Fajr、Dhuhr、Asr、Maghrib、Isha）以及 Sunrise，并在使用 `--next` 时指出下一个即将到来的祈祷。
