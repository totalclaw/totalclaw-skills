# Deck JSON 规格

```json
{
  "kind": "deck",
  "version": 1,
  "title": "文件标题（写进 pptx 属性）",
  "size": [960, 540],
  "theme": "business",
  "background": {"color": "background"},
  "page_numbers": true,
  "direction": "auto",
  "slides": [ ... ]
}
```

- 坐标单位是 pt，原点在左上角。16:9 画布 960×540，4:3 为 720×540。`size` 也可直接写 `"16:9"`、`"4:3"`、`"16:10"`。长度也可写 `"2cm"`、`"1in"`。
- `direction`：`auto`（默认）| `ltr` | `rtl`。`auto` 时阿拉伯文 / 希伯来文字母多于其他字母就按从右往左排：整页左右镜像（标题色条、卡片、时间轴从右开始，页码在左下），对齐左右互换，表格第一列在右，箭头朝左；每段文字按自己的首个字母定方向，所以阿语稿里的英文行仍是从左往右。中文、英文、越南文、马来文等都是 `ltr`，不受影响。
- 颜色写 `#RRGGBB`，或主题色名：`primary` `secondary` `accent` `ink`（正文）`muted`（次要文字）`surface`（浅底）`background` `on_primary`（深色底上的文字）`line`。
- `theme` 可以是名字，也可以是覆盖对象：`{"base": "academic", "colors": {"primary": "#8B0012"}, "fonts": {"heading": "SimHei"}, "scale": {"body": 20}}`。
- 每页可以只用版式（`layout` + 字段），也可以只用 `elements`，或两者都写（elements 叠在版式上面）。
- 每页可写 `background`（`{"color": ...}` 或 `{"image": "bg.png"}`）、`notes`（讲稿备注）。
- 版式只认下表列出的字段，写错字段名（如 cards 写成 `cards` 而不是 `items`）或漏掉必需内容会直接报错并给出可用字段，不会生成空白页。

## 版式（slide.layout）

| layout | 字段 |
|---|---|
| `cover` | title, subtitle, author, date, org, size（标题字号） |
| `section` | number, title, subtitle |
| `agenda` | title（默认“目录”）, items[{title, desc}] |
| `bullets` | title, items[文字 或 {text, level}], ordered |
| `two_column` | title, left{heading, items}, right{heading, items}, divider |
| `image_text` | title, image, items 或 text, image_side(left/right), image_ratio, fit |
| `cards` | title, items[{title, body, color, icon}], cols, style(bar/filled/outline), banner |
| `stats` | title, items[{value, label, color}], text, banner |
| `timeline` | title, items[{label, title, body}], direction(horizontal/vertical), banner |
| `table` | title, rows[[...]], header, text, banner |
| `chart` | title, chart{chart, categories, series, ...}, text, banner |
| `quote` | text, by, title |
| `closing` | title（默认“谢谢”）, subtitle |
| `blank` | title（可省），内容全部放 elements |

所有内容版式都有统一标题区（左侧色条 + 标题），正文区从画布高度 20% 处开始。`banner` 会在底部加一条总结色带，正文区自动让位。

## 组件（elements 里的 type）

组件按 `box: [x, y, w, h]` 自动排版，字号超出时自动缩小（不低于主题 `scale.min`）。

| type | 字段 |
|---|---|
| `title` | text, subtitle, align, accent(是否画左侧色条), size, color |
| `bullets` | box, items, ordered, size, line_spacing |
| `cards` | box, items[{title, body, color, icon}], cols, gap, style |
| `stats` | box, items[{value, label, color}], cols, style(plain/tile), size |
| `steps` | box, items[{label, title, body, color}], direction |
| `agenda` | box, items[{num, title, desc}], cols |
| `banner` | text, box(省略=页底), fill, color, align |
| `pill` | box, text, fill, color |
| `quote` | box, text, by |

## 基本元素

| type | 字段 |
|---|---|
| `text` | box, text 或 runs[{text, color, bold, italic, size, font}], size, color, bold, italic, underline, align(left/center/right/justify), valign(top/middle/bottom), font(heading/body/number/字体名), line_spacing, fill, autofit |
| `shape` | box, shape(rect/round/ellipse/line/arrow/chevron/triangle/pentagon), fill, line, line_width, radius(圆角 0–0.5), text 及 text 的字段 |
| `image` | box, path（相对项目文件）, fit(contain/cover/stretch) |
| `table` | box, rows[[...]], header, header_fill, zebra, size, col_widths[比例], align[每列], row_height |
| `chart` | box, chart(column/bar/stacked/line/area/pie/doughnut), categories, series[{name, values}], title, legend, labels, percent, number_format, colors, size |

`line` 形状的 box 是 [x1, y1, dx, dy]（终点 = 起点 + dx/dy）。`runs` 里的 `\n` 会另起一段。

## 例

```json
{"layout": "blank", "title": "三条路线对比", "elements": [
  {"type": "cards", "box": [48, 110, 864, 300], "cols": 3, "style": "outline", "items": [
    {"title": "方案 A", "body": "投入最低，周期 3 个月"},
    {"title": "方案 B", "body": "平衡投入与效果"},
    {"title": "方案 C", "body": "一步到位，周期 9 个月"}
  ]},
  {"type": "pill", "box": [380, 96, 120, 26], "text": "推荐"},
  {"type": "banner", "text": "建议选择方案 B，明年一季度启动"}
]}
```
