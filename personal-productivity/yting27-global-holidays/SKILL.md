---
name: global-holidays
description: |
  每当任务涉及检查、生成或使用公共假期时，请使用此技能 - 对于任何国家或地区（州、省、地区）。触发器包括：“[日期]是假期吗？”、“列出[国家/年份]中的所有假期”、“查找[日期范围]中的假期”、“工作日”、“工作日”、“跳过假期”、“假期日历”或任何需要知道某个日期是否是政府指定公共假期的任务。也可在将公共假期与自定义或个人假期日期结合使用时使用。除非明确涉及假期，否则请勿用于一般日期算术、时区转换或日历呈现。
description_en: >-
  Use this skill whenever a task involves checking, generating, or using public holidays - for any country or region (state, province, territory). Triggers include: "Is [date] a holiday?", "List all holidays in [country/year]", "Find holidays in [date range]", "business day", "working day", "skip holidays", "holiday calendar", or any task that requires knowing whether a date is a government-designated public holiday. Also use when combining public holidays with custom or personal holiday dates. Do not use for general date arithmetic, time zone conversion, or calendar rendering unless holidays are explicitly involved.
description_ar: "استخدم هذه المهارة كلما تضمنت المهمة فحص أو توليد أو استخدام العطلات الرسمية — لأي بلد أو منطقة (ولاية أو مقاطعة أو إقليم). تشمل المحفزات: «هل [التاريخ] عطلة؟»، «اسرد كل العطلات في [البلد/السنة]»، «ابحث عن العطلات في [نطاق التاريخ]»، «يوم عمل»، «أيام العمل»، «تخطَّ العطلات»، «تقويم العطلات»، أو أي مهمة تحتاج إلى معرفة ما إذا كان تاريخ ما عطلة رسمية حكومية. تُستخدم أيضًا عند الجمع بين العطلات الرسمية وتواريخ عطلات مخصصة أو شخصية. لا تستخدمها في الحساب العام للتواريخ أو تحويل المناطق الزمنية أو عرض التقويم ما لم تكن العطلات معنية صراحة."
description_ms: >-
  Setiap kali tugasan melibatkan semakan, penjanaan atau penggunaan cuti umum, gunakan Kemahiran ini - untuk mana-mana negara atau wilayah (negeri, wilayah, daerah). Pencetus termasuk: "Adakah [tarikh] cuti?", "Senaraikan semua cuti di [negara/tahun]", "Cari cuti dalam [julat tarikh]", "hari bekerja", "hari bekerja", "langkau cuti", "kalendar cuti" atau apa-apa tugasan yang memerlukan pengetahuan sama ada sesuatu tarikh ialah cuti umum yang ditetapkan kerajaan. Boleh juga digunakan apabila menggabungkan cuti umum dengan tarikh cuti tersuai atau peribadi. Jangan gunakan untuk aritmetik tarikh am, penukaran zon waktu atau persembahan kalendar melainkan melibatkan cuti secara jelas.
description_vi: "Bất cứ khi nào tác vụ liên quan đến kiểm tra, tạo hoặc sử dụng ngày lễ công cộng, hãy dùng Kỹ năng này - cho bất kỳ quốc gia hoặc khu vực nào (bang, tỉnh, vùng). Từ kích hoạt gồm: “[ngày] có phải ngày lễ không?”, “liệt kê tất cả ngày lễ của [quốc gia/năm]”, “tìm ngày lễ trong [khoảng ngày]”, “ngày làm việc”, “ngày làm việc”, “bỏ qua ngày lễ”, “lịch ngày lễ” hoặc bất kỳ tác vụ nào cần biết một ngày có phải ngày lễ công cộng do chính phủ quy định hay không. Cũng dùng khi kết hợp ngày lễ công cộng với ngày lễ tùy chỉnh hoặc cá nhân. Không dùng cho số học ngày thông thường, chuyển đổi múi giờ hoặc hiển thị lịch trừ khi liên quan rõ ràng đến ngày lễ."
metadata: {"clawdbot":{"emoji":"🗓️","requires":{"bins":["python","pip"]}, "install":[{"id":"pip","kind":"pip","package":"holidays","label":"Install holidays package"}]}}
---

# holidays — Python Holiday Library

## Overview

`holidays` is a Python library that generates country- and subdivision-specific sets of government-designated holidays on the fly. It covers 249 countries (ISO 3166-1) and supports subdivisions (states, provinces, regions) via ISO 3166-2 codes.

The central object is `HolidayBase`, which behaves like a Python `dict` mapping `date → holiday name`. All examples below can be run directly in the shell:

```bash
python <<'EOF'
# your code here
EOF
# OR (if the package is installed via uv)
uv run - <<EOF
# your code here
EOF
```

---

## Installation

**IMPORTANT: Always use a virtual environment or `--break-system-packages` flag.**

```bash
pip install holidays --break-system-packages
```

**For production use, pin to a specific version:**

```bash
pip install holidays==0.58 --break-system-packages
```

---

## Quick Reference

| Task | Method |
|------|--------|
| All holidays for a country/year | `country_holidays('US', years=2024)` |
| Holidays for a subdivision | `country_holidays('US', subdiv='CA', years=2024)` |
| Holidays in a date range | `holidays_obj['2024-01-01':'2024-01-31']` |
| Check if a date is a holiday | `holidays_obj.get('2024-12-25')` → name or `None` |
| Add custom holidays | `holidays_obj.update({'2024-07-10': 'My Birthday!'})` |
| List all supported countries | `list_supported_countries()` |
| List countries with localization | `list_localized_countries()` |

---

## Core API

### `country_holidays()` — Main Function

```python
country_holidays(
    country,          # ISO 3166-1 alpha-2 code, e.g. 'US', 'GB', 'DE'
    subdiv=None,      # ISO 3166-2 subdivision code, e.g. 'CA', 'TX', 'BY'
    years=None,       # int or list of ints, e.g. 2024 or [2023, 2024]
    expand=True,      # auto-expand years when checking dates outside current range
    observed=True,    # include observed holidays (e.g. holiday on weekend → Monday)
    language=None,    # ISO 639-1 language code for holiday names, e.g. 'en', 'de'
    categories=None,  # filter to specific holiday categories (country-dependent)
)
```

Returns a `HolidayBase` object (dict-like: `{date: name}`).

---

## Common Tasks

### 1. Get All Holidays for a Country in a Year

```python
from holidays import country_holidays

us_holidays = country_holidays('US', years=2024)
for date, name in sorted(us_holidays.items()):
    print(date, name)
```

### 2. Get Holidays for a Subdivision (State / Province)

Use the ISO 3166-2 subdivision code (e.g. `'CA'` for California, `'BY'` for Bavaria).

```python
from holidays import country_holidays

ca_holidays = country_holidays('US', subdiv='CA', years=2024)
for date, name in sorted(ca_holidays.items()):
    print(date, name)
```

### 3. Get Holidays Within a Date Range

Slice the `HolidayBase` object with date strings (`'YYYY-MM-DD'`):

```python
from holidays import country_holidays

ca_holidays = country_holidays('US', subdiv='CA', years=2024)
for day in ca_holidays['2024-01-01':'2024-01-31']:
    print(f"{day}: {ca_holidays.get(day)}")
```

### 4. Check if a Specific Date is a Holiday

`.get()` returns the holiday name if the date is a holiday, or `None` if it is not.

```python
from holidays import country_holidays

ca_holidays = country_holidays('US', subdiv='CA')

# Is December 25 a holiday?
name = ca_holidays.get('2024-12-25')
print(name)   # → 'Christmas Day'

# Is December 26 a holiday?
name = ca_holidays.get('2024-12-26')
print(name)   # → None
```

**Tip:** Use `if date in holidays_obj:` for a boolean check (faster than `.get()`).

### 5. Working with Custom Holidays

**SECURITY NOTE:** Only use custom holidays if the user explicitly provides or requests them. Never assume a file location exists.

**ALWAYS ask the user for the file path** rather than using a default location. If they don't have a custom holidays file, skip this feature.

Example workflow:
1. Ask user: "Do you have a custom holidays JSON file you'd like to include?"
2. If yes, ask: "What's the full path to your custom holidays file?"
3. Only then load and merge:

```python
import json
from pathlib import Path
from holidays import country_holidays

# ONLY use this if user explicitly provided the path
custom_file = Path("/path/user/provided/custom-holidays.json")

# Verify file exists before reading
if custom_file.exists():
    with open(custom_file) as f:
        custom_data = json.load(f)

    holidays_2024 = country_holidays('US', years=2024)
    holidays_2024.update(custom_data)

    print(holidays_2024.get('2024-07-10'))  # → 'My Birthday!' (if defined)
else:
    print(f"File not found: {custom_file}")
```

**Custom holidays file format:**
```json
{
  "2024-07-10": "My Birthday!",
  "2024-10-01": "Family Celebration"
}
```

### 6. List All Supported Countries and Subdivisions

```python
from holidays import list_supported_countries

# include_aliases=True also returns common aliases (e.g. 'UK' for 'GB')
supported = list_supported_countries(include_aliases=True)
print(supported['US'])   # → list of supported US subdivision codes
```

### 7. Use Localized (Translated) Holiday Names

**Language codes:**
- Use ISO 639-1 codes (e.g., `en`, `de`, `fr`)
- Some countries use locale-specific codes (e.g., `en_US`, `zh_CN`)
- If an unsupported language is requested, the library falls back to the default language

**Step 1: Find countries with localization support**

```python
from holidays import list_localized_countries

# Get all countries that support multiple languages
localized = list_localized_countries(include_aliases=True)

# Check if a specific country supports localization
if 'MY' in localized:
    print(f"Malaysia supports: {localized['MY']}")
    # Output: Malaysia supports: ['en_MY', 'ms_MY', 'zh_CN', ...]
```

**Step 2: Generate holidays in a specific language**

```python
from holidays import country_holidays

# Malaysia holidays in Malay language
my_holidays_ms = country_holidays('MY', years=2025, language='ms_MY')
for date, name in sorted(my_holidays_ms.items())[:3]:
    print(f"{date}: {name}")

# Same holidays in English
my_holidays_en = country_holidays('MY', years=2025, language='en_MY')
for date, name in sorted(my_holidays_en.items())[:3]:
    print(f"{date}: {name}")
```

---

## Key Behaviours to Know

- **`observed=True` (default):** When a holiday falls on a weekend, the observed date (typically Monday) is included. Set `observed=False` to get only the statutory date.
- **`expand=True` (default):** If you check a date outside the `years` range, the library automatically adds that year. Set `expand=False` to prevent this.
- **Multiple years:** Pass a list to `years` to load several years at once: `years=[2023, 2024, 2025]`.
- **Date keys:** The `HolidayBase` dict accepts `datetime.date`, `datetime.datetime`, or `'YYYY-MM-DD'` strings interchangeably as keys.
- **Country codes:** Use ISO 3166-1 alpha-2 (e.g. `'US'`, `'GB'`, `'DE'`). Aliases like `'UK'` are supported when `include_aliases=True`.

---

## Dependencies

- **Python:** 3.10+
- **Package:** `holidays` (PyPI). Install with: `pip install holidays --break-system-packages`
- **No external system dependencies required**

## Security Considerations

1. **Package installation:** Use `--break-system-packages` flag (required in this environment) and consider pinning to a specific version
2. **Custom holidays files:** Only load custom holidays when explicitly requested by the user with a user-provided path
3. **File access:** Verify file existence before reading to avoid exposing directory structure

---

## 中文说明

# holidays — Python 节假日库

## 概述

`holidays` 是一个 Python 库，可即时生成特定国家和细分行政区（州、省、地区）的政府指定节假日集合。它覆盖 249 个国家（ISO 3166-1），并通过 ISO 3166-2 代码支持细分行政区（州、省、地区）。

核心对象是 `HolidayBase`，其行为类似一个将 `date → holiday name` 映射的 Python `dict`。下面所有示例都可以直接在 shell 中运行：

```bash
python <<'EOF'
# your code here
EOF
# OR (if the package is installed via uv)
uv run - <<EOF
# your code here
EOF
```

---

## 安装

**重要：请务必使用虚拟环境或 `--break-system-packages` 标志。**

```bash
pip install holidays --break-system-packages
```

**对于生产环境，请固定到特定版本：**

```bash
pip install holidays==0.58 --break-system-packages
```

---

## 快速参考

| 任务 | 方法 |
|------|--------|
| 某国家/年份的所有节假日 | `country_holidays('US', years=2024)` |
| 某细分行政区的节假日 | `country_holidays('US', subdiv='CA', years=2024)` |
| 某日期范围内的节假日 | `holidays_obj['2024-01-01':'2024-01-31']` |
| 检查某日期是否为节假日 | `holidays_obj.get('2024-12-25')` → 名称或 `None` |
| 添加自定义节假日 | `holidays_obj.update({'2024-07-10': 'My Birthday!'})` |
| 列出所有支持的国家 | `list_supported_countries()` |
| 列出支持本地化的国家 | `list_localized_countries()` |

---

## 核心 API

### `country_holidays()` — 主函数

```python
country_holidays(
    country,          # ISO 3166-1 alpha-2 code, e.g. 'US', 'GB', 'DE'
    subdiv=None,      # ISO 3166-2 subdivision code, e.g. 'CA', 'TX', 'BY'
    years=None,       # int or list of ints, e.g. 2024 or [2023, 2024]
    expand=True,      # auto-expand years when checking dates outside current range
    observed=True,    # include observed holidays (e.g. holiday on weekend → Monday)
    language=None,    # ISO 639-1 language code for holiday names, e.g. 'en', 'de'
    categories=None,  # filter to specific holiday categories (country-dependent)
)
```

返回一个 `HolidayBase` 对象（类似 dict：`{date: name}`）。

---

## 常见任务

### 1. 获取某国家某年份的所有节假日

```python
from holidays import country_holidays

us_holidays = country_holidays('US', years=2024)
for date, name in sorted(us_holidays.items()):
    print(date, name)
```

### 2. 获取某细分行政区（州/省）的节假日

使用 ISO 3166-2 细分行政区代码（例如 `'CA'` 表示加利福尼亚州，`'BY'` 表示巴伐利亚州）。

```python
from holidays import country_holidays

ca_holidays = country_holidays('US', subdiv='CA', years=2024)
for date, name in sorted(ca_holidays.items()):
    print(date, name)
```

### 3. 获取某日期范围内的节假日

用日期字符串（`'YYYY-MM-DD'`）对 `HolidayBase` 对象进行切片：

```python
from holidays import country_holidays

ca_holidays = country_holidays('US', subdiv='CA', years=2024)
for day in ca_holidays['2024-01-01':'2024-01-31']:
    print(f"{day}: {ca_holidays.get(day)}")
```

### 4. 检查某个特定日期是否为节假日

如果该日期是节假日，`.get()` 返回节假日名称；否则返回 `None`。

```python
from holidays import country_holidays

ca_holidays = country_holidays('US', subdiv='CA')

# Is December 25 a holiday?
name = ca_holidays.get('2024-12-25')
print(name)   # → 'Christmas Day'

# Is December 26 a holiday?
name = ca_holidays.get('2024-12-26')
print(name)   # → None
```

**提示：** 使用 `if date in holidays_obj:` 进行布尔检查（比 `.get()` 更快）。

### 5. 使用自定义节假日

**安全说明：** 仅在用户明确提供或请求时才使用自定义节假日。切勿假设某个文件位置存在。

**请务必向用户询问文件路径**，而不是使用默认位置。如果用户没有自定义节假日文件，请跳过此功能。

示例工作流：
1. 询问用户："您是否有想要包含的自定义节假日 JSON 文件？"
2. 如果有，询问："您的自定义节假日文件的完整路径是什么？"
3. 仅在此之后才加载并合并：

```python
import json
from pathlib import Path
from holidays import country_holidays

# ONLY use this if user explicitly provided the path
custom_file = Path("/path/user/provided/custom-holidays.json")

# Verify file exists before reading
if custom_file.exists():
    with open(custom_file) as f:
        custom_data = json.load(f)

    holidays_2024 = country_holidays('US', years=2024)
    holidays_2024.update(custom_data)

    print(holidays_2024.get('2024-07-10'))  # → 'My Birthday!' (if defined)
else:
    print(f"File not found: {custom_file}")
```

**自定义节假日文件格式：**
```json
{
  "2024-07-10": "My Birthday!",
  "2024-10-01": "Family Celebration"
}
```

### 6. 列出所有支持的国家和细分行政区

```python
from holidays import list_supported_countries

# include_aliases=True also returns common aliases (e.g. 'UK' for 'GB')
supported = list_supported_countries(include_aliases=True)
print(supported['US'])   # → list of supported US subdivision codes
```

### 7. 使用本地化（翻译后的）节假日名称

**语言代码：**
- 使用 ISO 639-1 代码（例如 `en`、`de`、`fr`）
- 某些国家使用特定区域的代码（例如 `en_US`、`zh_CN`）
- 如果请求的语言不受支持，该库会回退到默认语言

**第 1 步：查找支持本地化的国家**

```python
from holidays import list_localized_countries

# Get all countries that support multiple languages
localized = list_localized_countries(include_aliases=True)

# Check if a specific country supports localization
if 'MY' in localized:
    print(f"Malaysia supports: {localized['MY']}")
    # Output: Malaysia supports: ['en_MY', 'ms_MY', 'zh_CN', ...]
```

**第 2 步：以特定语言生成节假日**

```python
from holidays import country_holidays

# Malaysia holidays in Malay language
my_holidays_ms = country_holidays('MY', years=2025, language='ms_MY')
for date, name in sorted(my_holidays_ms.items())[:3]:
    print(f"{date}: {name}")

# Same holidays in English
my_holidays_en = country_holidays('MY', years=2025, language='en_MY')
for date, name in sorted(my_holidays_en.items())[:3]:
    print(f"{date}: {name}")
```

---

## 需要了解的关键行为

- **`observed=True`（默认）：** 当某个节假日恰逢周末时，会包含其观察日（通常为周一）。设为 `observed=False` 则只获取法定日期。
- **`expand=True`（默认）：** 如果你检查 `years` 范围之外的日期，该库会自动添加那一年。设为 `expand=False` 可阻止此行为。
- **多个年份：** 向 `years` 传入一个列表可一次加载多个年份：`years=[2023, 2024, 2025]`。
- **日期键：** `HolidayBase` 字典可互换地接受 `datetime.date`、`datetime.datetime` 或 `'YYYY-MM-DD'` 字符串作为键。
- **国家代码：** 使用 ISO 3166-1 alpha-2（例如 `'US'`、`'GB'`、`'DE'`）。当 `include_aliases=True` 时支持像 `'UK'` 这样的别名。

---

## 依赖项

- **Python：** 3.10+
- **软件包：** `holidays`（PyPI）。安装命令：`pip install holidays --break-system-packages`
- **无需任何外部系统依赖**

## 安全注意事项

1. **软件包安装：** 使用 `--break-system-packages` 标志（本环境中必需），并考虑固定到特定版本
2. **自定义节假日文件：** 仅在用户明确请求并提供路径时才加载自定义节假日
3. **文件访问：** 在读取前验证文件是否存在，以避免暴露目录结构
