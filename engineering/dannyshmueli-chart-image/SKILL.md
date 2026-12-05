---
name: chart-image
description: |
  从数据生成出版质量的图表图像。支持折线图、条形图、面积图、点图、烛台图、饼图/圆环图、热图、多系列图和堆积图。在可视化数据、创建图表、绘制时间序列或生成报告/警报的图表图像时使用。专为 Fly.io/VPS 部署而设计 - 无需本机编译，无需 Puppeteer，无需浏览器。带有预构建二进制文件的纯 Node.js。
description_en: "Generate publication-quality chart images from data. Supports line, bar, area, dot, candlestick, pie/donut, heatmap, multi-series, and stacked charts. Use when visualizing data, creating charts, plotting time series, or generating chart images for reports/alerts. Designed for Fly.io/VPS deployment - no native compilation, no Puppeteer, no browser. Pure Node.js with prebuilt binaries."
description_ar: "إنشاء صور مخططات بجودة النشر من البيانات. يدعم المخططات الخطية والشريطية والمساحية والنقطية والشموع والكعكية/الدائرية المجوفة والحرارية ومتعددة السلاسل والمكدسة. يُستخدم عند تصور البيانات، إنشاء مخططات، رسم السلاسل الزمنية أو إنشاء صور مخططات للتقارير/التنبيهات. مصمم لنشر Fly.io/VPS - بدون تجميع أصلي، بدون Puppeteer، بدون متصفح. Node.js خالص مع ملفات ثنائية مبنية مسبقًا."
description_ms: "Jana imej carta berkualiti penerbitan daripada data. Menyokong carta garis, bar, kawasan, titik, candlestick, pai/donat, haba, berbilang siri dan bertindan. Digunakan semasa memvisualisasikan data, mencipta carta, memplot siri masa atau menjana imej carta untuk laporan/amaran. Direka untuk deployment Fly.io/VPS - tiada penyusunan asli, tiada Puppeteer, tiada pelayar. Node.js tulen dengan binari prabina."
description_vi: "Tạo hình ảnh biểu đồ chất lượng xuất bản từ dữ liệu. Hỗ trợ biểu đồ đường, cột, vùng, điểm, nến, tròn/vành khuyên, bản đồ nhiệt, đa chuỗi và xếp chồng. Dùng khi trực quan hóa dữ liệu, tạo biểu đồ, vẽ chuỗi thời gian hoặc tạo hình ảnh biểu đồ cho báo cáo/cảnh báo. Thiết kế cho triển khai Fly.io/VPS - không cần biên dịch gốc, không cần Puppeteer, không cần trình duyệt. Node.js thuần với tệp nhị phân dựng sẵn."

---

# Chart Image Generator

Generate PNG chart images from data using Vega-Lite. Perfect for headless server environments.

## Why This Skill?

**Built for Fly.io / VPS / Docker deployments:**
- ✅ **No native compilation** - Uses Sharp with prebuilt binaries (unlike `canvas` which requires build tools)
- ✅ **No Puppeteer/browser** - Pure Node.js, no Chrome download, no headless browser overhead
- ✅ **Lightweight** - ~15MB total dependencies vs 400MB+ for Puppeteer-based solutions
- ✅ **Fast cold starts** - No browser spinup delay, generates charts in <500ms
- ✅ **Works offline** - No external API calls (unlike QuickChart.io)

## Setup (one-time)

```bash
cd /data/clawd/skills/chart-image/scripts && npm install
```

## Quick Usage

```bash
node /data/clawd/skills/chart-image/scripts/chart.mjs \
  --type line \
  --data '[{"x":"10:00","y":25},{"x":"10:30","y":27},{"x":"11:00","y":31}]' \
  --title "Price Over Time" \
  --output chart.png
```

## Chart Types

### Line Chart (default)
```bash
node chart.mjs --type line --data '[{"x":"A","y":10},{"x":"B","y":15}]' --output line.png
```

### Bar Chart
```bash
node chart.mjs --type bar --data '[{"x":"A","y":10},{"x":"B","y":15}]' --output bar.png
```

### Area Chart
```bash
node chart.mjs --type area --data '[{"x":"A","y":10},{"x":"B","y":15}]' --output area.png
```

### Pie / Donut Chart
```bash
# Pie
node chart.mjs --type pie --data '[{"category":"A","value":30},{"category":"B","value":70}]' \
  --category-field category --y-field value --output pie.png

# Donut (with hole)
node chart.mjs --type donut --data '[{"category":"A","value":30},{"category":"B","value":70}]' \
  --category-field category --y-field value --output donut.png
```

### Candlestick Chart (OHLC)
```bash
node chart.mjs --type candlestick \
  --data '[{"x":"Mon","open":100,"high":110,"low":95,"close":105}]' \
  --open-field open --high-field high --low-field low --close-field close \
  --title "Stock Price" --output candle.png
```

### Heatmap
```bash
node chart.mjs --type heatmap \
  --data '[{"x":"Mon","y":"Week1","value":5},{"x":"Tue","y":"Week1","value":8}]' \
  --color-value-field value --color-scheme viridis \
  --title "Activity Heatmap" --output heatmap.png
```

### Multi-Series Line Chart
Compare multiple trends on one chart:
```bash
node chart.mjs --type line --series-field "market" \
  --data '[{"x":"Jan","y":10,"market":"A"},{"x":"Jan","y":15,"market":"B"}]' \
  --title "Comparison" --output multi.png
```

### Stacked Bar Chart
```bash
node chart.mjs --type bar --stacked --color-field "category" \
  --data '[{"x":"Mon","y":10,"category":"Work"},{"x":"Mon","y":5,"category":"Personal"}]' \
  --title "Hours by Category" --output stacked.png
```

### Volume Overlay (Dual Y-axis)
Price line with volume bars:
```bash
node chart.mjs --type line --volume-field volume \
  --data '[{"x":"10:00","y":100,"volume":5000},{"x":"11:00","y":105,"volume":3000}]' \
  --title "Price + Volume" --output volume.png
```

### Sparkline (mini inline chart)
```bash
node chart.mjs --sparkline --data '[{"x":"1","y":10},{"x":"2","y":15}]' --output spark.png
```
Sparklines are 80x20 by default, transparent, no axes.

## Options Reference

### Basic Options
| Option | Description | Default |
|--------|-------------|---------|
| `--type` | Chart type: line, bar, area, point, pie, donut, candlestick, heatmap | line |
| `--data` | JSON array of data points | - |
| `--output` | Output file path | chart.png |
| `--title` | Chart title | - |
| `--width` | Width in pixels | 600 |
| `--height` | Height in pixels | 300 |

### Axis Options
| Option | Description | Default |
|--------|-------------|---------|
| `--x-field` | Field name for X axis | x |
| `--y-field` | Field name for Y axis | y |
| `--x-title` | X axis label | field name |
| `--y-title` | Y axis label | field name |
| `--x-type` | X axis type: ordinal, temporal, quantitative | ordinal |
| `--x-format` | Temporal X axis label format (d3-time-format, e.g. `%b %d`, `%H:%M`) | auto |
| `--x-sort` | X axis order: ascending, descending, or none (preserve input order) | auto |
| `--x-label-limit PX` | Max pixel width for X axis labels before Vega truncates them | auto |
| `--y-label-limit PX` | Max pixel width for Y axis labels before Vega truncates them | auto |
| `--y-domain` | Y scale as "min,max" | auto |
| `--y-pad` | Add vertical padding as a fraction of range (e.g. `0.1` = 10%) | 0 |

### Visual Options
| Option | Description | Default |
|--------|-------------|---------|
| `--color` | Line/bar color | #e63946 |
| `--dark` | Dark mode theme | false |
| `--svg` | Output SVG instead of PNG | false |
| `--no-points` | Hide point markers on line charts | false |
| `--line-width N` | Set line thickness in pixels for line charts | 2 |
| `--point-size N` | Set point marker size for line/point charts | 60 |
| `--bar-radius N` | Round bar corners in pixels for bar-based charts | 0 |
| `--color-scheme` | Vega color scheme (category10, viridis, etc.) | - |

### Alert/Monitor Options
| Option | Description | Default |
|--------|-------------|---------|
| `--show-change` | Show +/-% change annotation at last point | false |
| `--focus-change` | Zoom Y-axis to 2x data range | false |
| `--focus-recent N` | Show only last N data points | all |
| `--show-values` | Label min/max peak points | false |
| `--last-value` | Label the final data point value | false |

### Multi-Series/Stacked Options
| Option | Description | Default |
|--------|-------------|---------|
| `--series-field` | Field for multi-series line charts | - |
| `--stacked` | Enable stacked bar mode | false |
| `--color-field` | Field for stack/color categories | - |

### Candlestick Options
| Option | Description | Default |
|--------|-------------|---------|
| `--open-field` | OHLC open field | open |
| `--high-field` | OHLC high field | high |
| `--low-field` | OHLC low field | low |
| `--close-field` | OHLC close field | close |

### Pie/Donut Options
| Option | Description | Default |
|--------|-------------|---------|
| `--category-field` | Field for pie slice categories | x |
| `--donut` | Render as donut (with center hole) | false |

### Heatmap Options
| Option | Description | Default |
|--------|-------------|---------|
| `--color-value-field` | Field for heatmap intensity | value |
| `--y-category-field` | Y axis category field | y |

### Dual-Axis Options (General)
| Option | Description | Default |
|--------|-------------|---------|
| `--y2-field` | Second Y axis field (independent right axis) | - |
| `--y2-title` | Title for second Y axis | field name |
| `--y2-color` | Color for second series | #60a5fa (dark) / #2563eb (light) |
| `--y2-type` | Chart type for second axis: line, bar, area | line |
| `--y2-format` | Right-axis format: percent, dollar, compact, integer, decimal4, or d3-format string | auto |

**Example:** Revenue bars (left) + Churn area (right):
```bash
node chart.mjs \
  --data '[{"month":"Jan","revenue":12000,"churn":4.2},...]' \
  --x-field month --y-field revenue --type bar \
  --y2-field churn --y2-type area --y2-color "#60a5fa" --y2-format ".1f" \
  --y-title "Revenue ($)" --y2-title "Churn (%)" \
  --x-sort none --dark --title "Revenue vs Churn"
```

### Volume Overlay Options (Candlestick)
| Option | Description | Default |
|--------|-------------|---------|
| `--volume-field` | Field for volume bars (enables dual-axis) | - |
| `--volume-color` | Color for volume bars | #4a5568 |

### Formatting Options
| Option | Description | Default |
|--------|-------------|---------|
| `--y-format` | Y axis format: percent, dollar, compact, decimal4, integer, scientific, or d3-format string | auto |
| `--subtitle` | Subtitle text below chart title | - |
| `--hline` | Horizontal reference line: "value" or "value,color" or "value,color,label" (repeatable) | - |

### Annotation Options
| Option | Description | Default |
|--------|-------------|---------|
| `--annotation` | Static text annotation | - |
| `--annotations` | JSON array of event markers | - |

## Alert-Style Chart (recommended for monitors)

```bash
node chart.mjs --type line --data '[...]' \
  --title "Iran Strike Odds (48h)" \
  --show-change --focus-change --show-values --dark \
  --output alert.png
```

For recent action only:
```bash
node chart.mjs --type line --data '[hourly data...]' \
  --focus-recent 4 --show-change --focus-change --dark \
  --output recent.png
```

## Timeline Annotations

Mark events on the chart:
```bash
node chart.mjs --type line --data '[...]' \
  --annotations '[{"x":"14:00","label":"News broke"},{"x":"16:30","label":"Press conf"}]' \
  --output annotated.png
```

## Temporal X-Axis

For proper time series with date gaps:
```bash
node chart.mjs --type line --x-type temporal \
  --data '[{"x":"2026-01-01","y":10},{"x":"2026-01-15","y":20}]' \
  --output temporal.png
```

Use `--x-type temporal` when X values are ISO dates and you want spacing to reflect actual time gaps (not evenly spaced).

## Y-Axis Formatting

Format axis values for readability:
```bash
# Dollar amounts
node chart.mjs --data '[...]' --y-format dollar --output revenue.png
# → $1,234.56

# Percentages (values as decimals 0-1)
node chart.mjs --data '[...]' --y-format percent --output rates.png
# → 45.2%

# Compact large numbers
node chart.mjs --data '[...]' --y-format compact --output users.png
# → 1.2K, 3.4M

# Crypto prices (4 decimal places)
node chart.mjs --data '[...]' --y-format decimal4 --output molt.png
# → 0.0004

# Custom d3-format string
node chart.mjs --data '[...]' --y-format ',.3f' --output custom.png
```

Available shortcuts: `percent`, `dollar`/`usd`, `compact`, `integer`, `decimal2`, `decimal4`, `scientific`

## Chart Subtitle

Add context below the title:
```bash
node chart.mjs --title "MOLT Price" --subtitle "20,668 MOLT held" --data '[...]' --output molt.png
```

## Theme Selection

Use `--dark` for dark mode. Auto-select based on time:
- **Night (20:00-07:00 local)**: `--dark`
- **Day (07:00-20:00 local)**: light mode (default)

## Social Size Presets

Use `--output-size` when the chart is meant for a specific surface:

```bash
# Bluesky / OG-style landscape post
node chart.mjs --type line --data '[...]' --output-size bluesky --output bluesky-chart.png

# Instagram / Threads portrait post
node chart.mjs --type line --data '[...]' --output-size portrait --output portrait-chart.png
```

Available presets include `twitter`, `discord`, `slack`, `linkedin`, `bluesky` (`bsky` alias), `youtube`, `instagram`, `portrait`, `story`, `thumbnail`, `wide`, and `square`.

## Piping Data

```bash
echo '[{"x":"A","y":1},{"x":"B","y":2}]' | node chart.mjs --output out.png
```

## Custom Vega-Lite Spec

For advanced charts:
```bash
node chart.mjs --spec my-spec.json --output custom.png
```

## ⚠️ IMPORTANT: Always Send the Image!

After generating a chart, **always send it back to the user's channel**.
Don't just save to a file and describe it — the whole point is the visual.

```bash
# 1. Generate the chart
node chart.mjs --type line --data '...' --output /data/clawd/tmp/my-chart.png

# 2. Send it! Use message tool with filePath:
#    action=send, target=<channel_id>, filePath=/data/clawd/tmp/my-chart.png
```

**Tips:**
- Save to `/data/clawd/tmp/` (persistent) not `/tmp/` (may get cleaned)
- Use `action=send` with `filePath` — `thread-reply` does NOT support file attachments
- Include a brief caption in the message text
- Auto-use `--dark` between 20:00-07:00 Israel time

---
*Updated: 2026-03-20 - Added `--y2-format` so dual-axis and volume-overlay charts can format the right axis independently (percent, dollar, compact, custom d3-format); version bumped to 2.6.17*

---

## 中文说明

# 图表图像生成器

使用 Vega-Lite 从数据生成 PNG 图表图像。非常适合无界面（headless）服务器环境。

## 为什么用这个技能？

**专为 Fly.io / VPS / Docker 部署打造：**
- ✅ **无需本机编译** - 使用带预构建二进制文件的 Sharp（不像 `canvas` 需要构建工具）
- ✅ **无需 Puppeteer/浏览器** - 纯 Node.js，无需下载 Chrome，没有无头浏览器开销
- ✅ **轻量** - 依赖总计约 15MB，而基于 Puppeteer 的方案需 400MB+
- ✅ **冷启动快** - 没有浏览器启动延迟，生成图表用时 <500ms
- ✅ **离线可用** - 无外部 API 调用（不像 QuickChart.io）

## 安装设置（一次性）

```bash
cd /data/clawd/skills/chart-image/scripts && npm install
```

## 快速用法

```bash
node /data/clawd/skills/chart-image/scripts/chart.mjs \
  --type line \
  --data '[{"x":"10:00","y":25},{"x":"10:30","y":27},{"x":"11:00","y":31}]' \
  --title "Price Over Time" \
  --output chart.png
```

## 图表类型

### 折线图（默认）
```bash
node chart.mjs --type line --data '[{"x":"A","y":10},{"x":"B","y":15}]' --output line.png
```

### 条形图
```bash
node chart.mjs --type bar --data '[{"x":"A","y":10},{"x":"B","y":15}]' --output bar.png
```

### 面积图
```bash
node chart.mjs --type area --data '[{"x":"A","y":10},{"x":"B","y":15}]' --output area.png
```

### 饼图 / 圆环图
```bash
# Pie
node chart.mjs --type pie --data '[{"category":"A","value":30},{"category":"B","value":70}]' \
  --category-field category --y-field value --output pie.png

# Donut (with hole)
node chart.mjs --type donut --data '[{"category":"A","value":30},{"category":"B","value":70}]' \
  --category-field category --y-field value --output donut.png
```

### 烛台图（OHLC）
```bash
node chart.mjs --type candlestick \
  --data '[{"x":"Mon","open":100,"high":110,"low":95,"close":105}]' \
  --open-field open --high-field high --low-field low --close-field close \
  --title "Stock Price" --output candle.png
```

### 热图
```bash
node chart.mjs --type heatmap \
  --data '[{"x":"Mon","y":"Week1","value":5},{"x":"Tue","y":"Week1","value":8}]' \
  --color-value-field value --color-scheme viridis \
  --title "Activity Heatmap" --output heatmap.png
```

### 多系列折线图
在同一张图上比较多个趋势：
```bash
node chart.mjs --type line --series-field "market" \
  --data '[{"x":"Jan","y":10,"market":"A"},{"x":"Jan","y":15,"market":"B"}]' \
  --title "Comparison" --output multi.png
```

### 堆积条形图
```bash
node chart.mjs --type bar --stacked --color-field "category" \
  --data '[{"x":"Mon","y":10,"category":"Work"},{"x":"Mon","y":5,"category":"Personal"}]' \
  --title "Hours by Category" --output stacked.png
```

### 成交量叠加（双 Y 轴）
价格折线配成交量条形：
```bash
node chart.mjs --type line --volume-field volume \
  --data '[{"x":"10:00","y":100,"volume":5000},{"x":"11:00","y":105,"volume":3000}]' \
  --title "Price + Volume" --output volume.png
```

### 迷你折线图（Sparkline，内联小图）
```bash
node chart.mjs --sparkline --data '[{"x":"1","y":10},{"x":"2","y":15}]' --output spark.png
```
Sparkline 默认为 80x20、透明、无坐标轴。

## 选项参考

### 基础选项
| 选项 | 说明 | 默认值 |
|--------|-------------|---------|
| `--type` | 图表类型：line、bar、area、point、pie、donut、candlestick、heatmap | line |
| `--data` | 数据点的 JSON 数组 | - |
| `--output` | 输出文件路径 | chart.png |
| `--title` | 图表标题 | - |
| `--width` | 宽度（像素） | 600 |
| `--height` | 高度（像素） | 300 |

### 坐标轴选项
| 选项 | 说明 | 默认值 |
|--------|-------------|---------|
| `--x-field` | X 轴字段名 | x |
| `--y-field` | Y 轴字段名 | y |
| `--x-title` | X 轴标签 | 字段名 |
| `--y-title` | Y 轴标签 | 字段名 |
| `--x-type` | X 轴类型：ordinal、temporal、quantitative | ordinal |
| `--x-format` | 时间型 X 轴标签格式（d3-time-format，例如 `%b %d`、`%H:%M`） | auto |
| `--x-sort` | X 轴顺序：ascending、descending 或 none（保留输入顺序） | auto |
| `--x-label-limit PX` | Vega 截断 X 轴标签前的最大像素宽度 | auto |
| `--y-label-limit PX` | Vega 截断 Y 轴标签前的最大像素宽度 | auto |
| `--y-domain` | Y 轴刻度，格式为 "min,max" | auto |
| `--y-pad` | 按范围比例添加垂直留白（例如 `0.1` = 10%） | 0 |

### 视觉选项
| 选项 | 说明 | 默认值 |
|--------|-------------|---------|
| `--color` | 折线/条形颜色 | #e63946 |
| `--dark` | 暗色模式主题 | false |
| `--svg` | 输出 SVG 而非 PNG | false |
| `--no-points` | 隐藏折线图上的点标记 | false |
| `--line-width N` | 设置折线图的线条粗细（像素） | 2 |
| `--point-size N` | 设置折线/点图的点标记大小 | 60 |
| `--bar-radius N` | 为条形类图表设置圆角（像素） | 0 |
| `--color-scheme` | Vega 配色方案（category10、viridis 等） | - |

### 警报/监控选项
| 选项 | 说明 | 默认值 |
|--------|-------------|---------|
| `--show-change` | 在最后一个点显示 +/-% 变化注释 | false |
| `--focus-change` | 将 Y 轴缩放到数据范围的 2 倍 | false |
| `--focus-recent N` | 仅显示最后 N 个数据点 | all |
| `--show-values` | 标注最小/最大峰值点 | false |
| `--last-value` | 标注最后一个数据点的值 | false |

### 多系列/堆积选项
| 选项 | 说明 | 默认值 |
|--------|-------------|---------|
| `--series-field` | 多系列折线图的字段 | - |
| `--stacked` | 启用堆积条形模式 | false |
| `--color-field` | 堆叠/颜色分类的字段 | - |

### 烛台图选项
| 选项 | 说明 | 默认值 |
|--------|-------------|---------|
| `--open-field` | OHLC 开盘字段 | open |
| `--high-field` | OHLC 最高字段 | high |
| `--low-field` | OHLC 最低字段 | low |
| `--close-field` | OHLC 收盘字段 | close |

### 饼图/圆环图选项
| 选项 | 说明 | 默认值 |
|--------|-------------|---------|
| `--category-field` | 饼图扇区分类的字段 | x |
| `--donut` | 渲染为圆环图（带中心孔） | false |

### 热图选项
| 选项 | 说明 | 默认值 |
|--------|-------------|---------|
| `--color-value-field` | 热图强度的字段 | value |
| `--y-category-field` | Y 轴分类字段 | y |

### 双轴选项（通用）
| 选项 | 说明 | 默认值 |
|--------|-------------|---------|
| `--y2-field` | 第二 Y 轴字段（独立的右轴） | - |
| `--y2-title` | 第二 Y 轴的标题 | 字段名 |
| `--y2-color` | 第二系列的颜色 | #60a5fa (dark) / #2563eb (light) |
| `--y2-type` | 第二轴的图表类型：line、bar、area | line |
| `--y2-format` | 右轴格式：percent、dollar、compact、integer、decimal4 或 d3-format 字符串 | auto |

**示例：** 营收条形（左）+ 流失面积（右）：
```bash
node chart.mjs \
  --data '[{"month":"Jan","revenue":12000,"churn":4.2},...]' \
  --x-field month --y-field revenue --type bar \
  --y2-field churn --y2-type area --y2-color "#60a5fa" --y2-format ".1f" \
  --y-title "Revenue ($)" --y2-title "Churn (%)" \
  --x-sort none --dark --title "Revenue vs Churn"
```

### 成交量叠加选项（烛台图）
| 选项 | 说明 | 默认值 |
|--------|-------------|---------|
| `--volume-field` | 成交量条形的字段（启用双轴） | - |
| `--volume-color` | 成交量条形的颜色 | #4a5568 |

### 格式化选项
| 选项 | 说明 | 默认值 |
|--------|-------------|---------|
| `--y-format` | Y 轴格式：percent、dollar、compact、decimal4、integer、scientific 或 d3-format 字符串 | auto |
| `--subtitle` | 图表标题下方的副标题文本 | - |
| `--hline` | 水平参考线："value" 或 "value,color" 或 "value,color,label"（可重复） | - |

### 注释选项
| 选项 | 说明 | 默认值 |
|--------|-------------|---------|
| `--annotation` | 静态文本注释 | - |
| `--annotations` | 事件标记的 JSON 数组 | - |

## 警报式图表（推荐用于监控）

```bash
node chart.mjs --type line --data '[...]' \
  --title "Iran Strike Odds (48h)" \
  --show-change --focus-change --show-values --dark \
  --output alert.png
```

仅关注近期动态：
```bash
node chart.mjs --type line --data '[hourly data...]' \
  --focus-recent 4 --show-change --focus-change --dark \
  --output recent.png
```

## 时间轴注释

在图表上标记事件：
```bash
node chart.mjs --type line --data '[...]' \
  --annotations '[{"x":"14:00","label":"News broke"},{"x":"16:30","label":"Press conf"}]' \
  --output annotated.png
```

## 时间型 X 轴

适用于带有日期间隔的时间序列：
```bash
node chart.mjs --type line --x-type temporal \
  --data '[{"x":"2026-01-01","y":10},{"x":"2026-01-15","y":20}]' \
  --output temporal.png
```

当 X 值为 ISO 日期且希望间距反映实际时间间隔（而非均匀分布）时，使用 `--x-type temporal`。

## Y 轴格式化

格式化坐标轴值以便阅读：
```bash
# Dollar amounts
node chart.mjs --data '[...]' --y-format dollar --output revenue.png
# → $1,234.56

# Percentages (values as decimals 0-1)
node chart.mjs --data '[...]' --y-format percent --output rates.png
# → 45.2%

# Compact large numbers
node chart.mjs --data '[...]' --y-format compact --output users.png
# → 1.2K, 3.4M

# Crypto prices (4 decimal places)
node chart.mjs --data '[...]' --y-format decimal4 --output molt.png
# → 0.0004

# Custom d3-format string
node chart.mjs --data '[...]' --y-format ',.3f' --output custom.png
```

可用的快捷方式：`percent`、`dollar`/`usd`、`compact`、`integer`、`decimal2`、`decimal4`、`scientific`

## 图表副标题

在标题下方添加上下文：
```bash
node chart.mjs --title "MOLT Price" --subtitle "20,668 MOLT held" --data '[...]' --output molt.png
```

## 主题选择

使用 `--dark` 切换暗色模式。按时间自动选择：
- **夜间（本地时间 20:00-07:00）**：`--dark`
- **白天（本地时间 07:00-20:00）**：亮色模式（默认）

## 社交尺寸预设

当图表用于特定平台时，使用 `--output-size`：

```bash
# Bluesky / OG-style landscape post
node chart.mjs --type line --data '[...]' --output-size bluesky --output bluesky-chart.png

# Instagram / Threads portrait post
node chart.mjs --type line --data '[...]' --output-size portrait --output portrait-chart.png
```

可用预设包括 `twitter`、`discord`、`slack`、`linkedin`、`bluesky`（别名 `bsky`）、`youtube`、`instagram`、`portrait`、`story`、`thumbnail`、`wide` 和 `square`。

## 通过管道传入数据

```bash
echo '[{"x":"A","y":1},{"x":"B","y":2}]' | node chart.mjs --output out.png
```

## 自定义 Vega-Lite 规范

用于高级图表：
```bash
node chart.mjs --spec my-spec.json --output custom.png
```

## ⚠️ 重要：务必发送图像！

生成图表后，**务必将其发回用户所在的频道**。
不要只是保存到文件并描述它 — 视觉呈现才是关键所在。

```bash
# 1. Generate the chart
node chart.mjs --type line --data '...' --output /data/clawd/tmp/my-chart.png

# 2. Send it! Use message tool with filePath:
#    action=send, target=<channel_id>, filePath=/data/clawd/tmp/my-chart.png
```

**提示：**
- 保存到 `/data/clawd/tmp/`（持久化），而非 `/tmp/`（可能被清理）
- 使用带 `filePath` 的 `action=send` — `thread-reply` 不支持文件附件
- 在消息文本中附上简短的说明文字
- 在以色列时间 20:00-07:00 之间自动使用 `--dark`

---
*Updated: 2026-03-20 - Added `--y2-format` so dual-axis and volume-overlay charts can format the right axis independently (percent, dollar, compact, custom d3-format); version bumped to 2.6.17*
