---
name: rpe-grafana
description: |
  在不知道底层查询的情况下从 Grafana 仪表板读取当前值。使用时间：询问 Grafana 仪表板中可见的值（传感器读数、指标、统计数据）。按仪表板和面板名称导航 - 无需 PromQL/SQL。不适用于：写入 Grafana、管理操作或原始查询执行。
description_en: "Read current values from Grafana dashboards without knowing the underlying query. Use when: asked for values visible in a Grafana dashboard (sensor readings, metrics, statistics). Navigate by dashboard and panel name — no PromQL/SQL needed. Not for: writing to Grafana, admin operations, or raw query execution."
description_ar: "اقرأ القيم الحالية من لوحة تحكم Grafana دون معرفة الاستعلام الأساسي. وقت الاستخدام: عند السؤال عن القيم الظاهرة في لوحة تحكم Grafana (قراءات المستشعرات، المقاييس، الإحصاءات). تنقّل حسب اسم اللوحة واللوحة الفرعية — دون PromQL/SQL. لا يصلح لـ: الكتابة إلى Grafana، أو عمليات الإدارة، أو تنفيذ استعلامات خام."
description_ms: "Baca nilai semasa daripada papan pemuka Grafana tanpa mengetahui pertanyaan asas. Masa penggunaan: tanya nilai yang kelihatan dalam papan pemuka Grafana (bacaan sensor, metrik, statistik). Navigasi mengikut nama papan pemuka dan panel - tiada PromQL/SQL. Tidak sesuai untuk: menulis ke Grafana, operasi pengurusan atau pelaksanaan pertanyaan mentah."
description_vi: "Đọc giá trị hiện tại từ bảng điều khiển Grafana mà không cần biết truy vấn bên dưới. Cách dùng: hỏi về các giá trị hiển thị trong bảng điều khiển Grafana (số đọc cảm biến, chỉ số, số liệu thống kê). Điều hướng theo tên bảng điều khiển và panel - không cần PromQL/SQL. Không áp dụng cho: ghi vào Grafana, thao tác quản lý hoặc thực thi truy vấn thô."
metadata:
  {
    "openclaw":
      {
        "emoji": "📊",
        "requires": { "env": ["GRAFANA_URL", "GRAFANA_USER", "GRAFANA_PASSWORD"] },
        "install":
          [
            {
              "id": "config",
              "kind": "config",
              "label": "Configure Grafana credentials in openclaw.json",
            },
          ],
      },
  }
---

# Grafana Skill

Read current values from any Grafana dashboard without writing queries. The plugin navigates by dashboard and panel name, extracts the panel's existing query configuration, and returns a compact summary — no PromQL, SQL, or datasource knowledge required.

Works with any Grafana datasource (Prometheus, InfluxDB, MySQL, …).

## When to Use

✅ **USE this skill when:**

- Asked about a value that's visible in a Grafana dashboard
- Listing what dashboards or panels are available
- Retrieving the current or recent value of a metric by panel name

## When NOT to Use

❌ **DON'T use this skill when:**

- Writing, modifying, or creating dashboards → use Grafana UI
- Admin operations (users, datasource config, alerts) → use Grafana API directly
- You need to run an arbitrary query not backed by an existing panel

## Setup

Add to your `openclaw.json`:

```json
{
  "plugins": {
    "entries": {
      "rpe-grafana": {
        "enabled": true,
        "config": {
          "url": "http://your-grafana:3000",
          "user": "your-username",
          "password": "your-password"
        }
      }
    }
  }
}
```

Or set environment variables:

- `GRAFANA_URL` - Grafana base URL
- `GRAFANA_USER` - Username
- `GRAFANA_PASSWORD` - Password or API key

## Tools

### grafana_list_dashboards

List all available dashboards.

**Parameters:** none

**Returns:** `[{ uid, title }]`

### grafana_list_panels

List all panels in a dashboard.

**Parameters:**
- `dashboard_uid` (required) - Dashboard UID from `grafana_list_dashboards`

**Returns:** `[{ id, title }]`

### grafana_query_panel

Read the current data for a specific panel. Fetches the panel's query configuration from the dashboard and executes it via Grafana's datasource API — no query language knowledge needed.

**Parameters:**
- `dashboard_uid` (required) - Dashboard UID
- `panel_id` (required) - Panel ID from `grafana_list_panels`
- `from` (optional) - Start of time range (default: `now-1h`)
- `to` (optional) - End of time range (default: `now`)

**Returns:** `[{ refId, name, lastValue, unit }]`

## Typical Workflow

1. `grafana_list_dashboards` → find the dashboard UID
2. `grafana_list_panels` → find the panel ID by title
3. `grafana_query_panel` → get the current value

## Notes

- Requires a Grafana user with read access (Viewer role is sufficient)
- Dashboard UIDs are stable identifiers; panel IDs are unique within a dashboard
- Row panels are flattened automatically
