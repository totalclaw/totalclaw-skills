---
name: excalidraw-creator
description: 创建手绘风格的 Excalidraw 图表、流程图和建筑视觉效果为 PNG 图像
description_en: "Create hand-drawn style Excalidraw diagrams, flowcharts and architectural visuals as PNG images"
description_ar: "قم بإنشاء مخططات Excalidraw ذات نمط مرسوم يدويًا ومخططات انسيابية ومرئيات معمارية كصور PNG"
description_ms: "Cipta rajah Excalidraw gaya lukisan tangan, carta alir dan visual seni bina sebagai imej PNG"
description_vi: "Tạo sơ đồ Excalidraw phong cách vẽ tay, lưu đồ và hình ảnh kiến trúc dưới dạng ảnh PNG"

---

# Excalidraw Creator

Generate beautiful hand-drawn style diagrams rendered as PNG images.

## Workflow

1. **Generate JSON** — Write Excalidraw element array based on what the user wants
2. **Save to file** — Write JSON to `/tmp/<name>.excalidraw`
3. **Render** — `node <skill_dir>/scripts/render.js /tmp/<name>.excalidraw /tmp/<name>.png`
4. **Send** — Send the PNG via message tool with `filePath`

## Quick Reference

```bash
node <skill_dir>/scripts/render.js input.excalidraw output.png
```

## Element Types

| Type | Shape | Key Props |
|------|-------|-----------|
| `rectangle` | Box | x, y, width, height |
| `ellipse` | Oval | x, y, width, height |
| `diamond` | Decision | x, y, width, height |
| `arrow` | Arrow | connects shapes (see Arrow Binding below) |
| `line` | Line | x, y, points: [[0,0],[dx,dy]] |
| `text` | Label | x, y, text, fontSize, fontFamily (1=hand, 2=sans, 3=code) |

### Styling (all shapes)

```json
{
  "strokeColor": "#1e1e1e",
  "backgroundColor": "#a5d8ff",
  "fillStyle": "hachure",
  "strokeWidth": 2,
  "roughness": 1,
  "strokeStyle": "solid"
}
```

**fillStyle**: `hachure` (diagonal lines), `cross-hatch`, `solid`
**roughness**: 0=clean, 1=hand-drawn (default), 2=very sketchy

## Arrow Binding (IMPORTANT)

**Always use `from`/`to` bindings for arrows.** The renderer auto-calculates edge intersection points — no manual coordinate math needed.

### Simple arrow (straight, between two shapes)
```json
{"type":"arrow","id":"a1","from":"box1","to":"box2","strokeColor":"#1e1e1e","strokeWidth":2,"roughness":1}
```
That's it. No x, y, or points needed. The renderer computes start/end at shape edges.

### Multi-segment arrow (routed path with waypoints)
For arrows that need to go around obstacles, use `absolutePoints` with intermediate waypoints:
```json
{
  "type":"arrow","id":"a2","from":"box3","to":"box1",
  "absolutePoints": true,
  "points": [[375,500],[30,500],[30,127],[60,127]],
  "strokeColor":"#1e1e1e","strokeWidth":2,"roughness":1
}
```
- First point = near source shape edge (will snap to actual edge)
- Last point = near target shape edge (will snap to actual edge)
- Middle points = absolute waypoint coordinates for routing

### Arrow labels
Place a separate text element near the arrow midpoint:
```json
{"type":"text","id":"label","x":215,"y":98,"width":85,"height":16,"text":"sends data","fontSize":10,"fontFamily":1,"strokeColor":"#868e96"}
```

### Arrow styles
- `"strokeStyle":"dashed"` — dashed line
- `"startArrowhead": true` — bidirectional arrow

## Template: Flowchart with Bindings

```json
{
  "type": "excalidraw",
  "version": 2,
  "elements": [
    {"type":"rectangle","id":"start","x":150,"y":50,"width":180,"height":60,"strokeColor":"#1e1e1e","backgroundColor":"#b2f2bb","fillStyle":"hachure","strokeWidth":2,"roughness":1},
    {"type":"text","id":"t1","x":200,"y":65,"width":80,"height":30,"text":"Start","fontSize":20,"fontFamily":1,"strokeColor":"#1e1e1e"},

    {"type":"arrow","id":"a1","from":"start","to":"decision","strokeColor":"#1e1e1e","strokeWidth":2,"roughness":1},

    {"type":"diamond","id":"decision","x":140,"y":170,"width":200,"height":120,"strokeColor":"#1e1e1e","backgroundColor":"#ffec99","fillStyle":"hachure","strokeWidth":2,"roughness":1},
    {"type":"text","id":"t2","x":185,"y":215,"width":110,"height":30,"text":"Condition?","fontSize":18,"fontFamily":1,"strokeColor":"#1e1e1e","textAlign":"center"},

    {"type":"arrow","id":"a2","from":"decision","to":"process","strokeColor":"#1e1e1e","strokeWidth":2,"roughness":1},

    {"type":"rectangle","id":"process","x":150,"y":350,"width":180,"height":60,"strokeColor":"#1e1e1e","backgroundColor":"#a5d8ff","fillStyle":"hachure","strokeWidth":2,"roughness":1},
    {"type":"text","id":"t3","x":190,"y":365,"width":100,"height":30,"text":"Process","fontSize":20,"fontFamily":1,"strokeColor":"#1e1e1e"}
  ]
}
```

## Layout Guidelines

- **Node size**: 140-200 × 50-70 px
- **Diamond**: 180-200 × 100-120 px (taller for text)
- **Vertical spacing**: 60-100 px between nodes
- **Horizontal spacing**: 80-120 px between nodes
- **Text**: Position inside shape manually (offset ~15-30px from top-left of shape)
- **Arrow labels**: Place as separate text elements near midpoint of arrow path

## Color Palette

**Fills**: `#a5d8ff` (blue), `#b2f2bb` (green), `#ffec99` (yellow), `#ffc9c9` (red), `#d0bfff` (purple), `#f3d9fa` (pink), `#fff4e6` (cream)
**Strokes**: `#1e1e1e` (dark), `#1971c2` (blue), `#2f9e44` (green), `#e8590c` (orange), `#862e9c` (purple)
**Labels**: `#868e96` (gray, for annotations)

## Tips

- Every element needs a unique `id` (required for binding!)
- Use `from`/`to` on arrows — don't calculate coordinates manually
- `roughness:0` for clean diagrams, `1` for sketchy feel
- Text `fontFamily:1` for hand-drawn, `3` for code
- Group related elements spatially, color-code by type
- For nested layouts, use a large background rectangle as a container

---

## 中文说明

# Excalidraw Creator

生成渲染为 PNG 图像的精美手绘风格图表。

## 工作流程

1. **生成 JSON** — 根据用户需求编写 Excalidraw 元素数组
2. **保存到文件** — 将 JSON 写入 `/tmp/<name>.excalidraw`
3. **渲染** — `node <skill_dir>/scripts/render.js /tmp/<name>.excalidraw /tmp/<name>.png`
4. **发送** — 通过消息工具使用 `filePath` 发送 PNG

## 快速参考

```bash
node <skill_dir>/scripts/render.js input.excalidraw output.png
```

## 元素类型

| 类型 | 形状 | 关键属性 |
|------|-------|-----------|
| `rectangle` | 方框 | x, y, width, height |
| `ellipse` | 椭圆 | x, y, width, height |
| `diamond` | 决策 | x, y, width, height |
| `arrow` | 箭头 | 连接形状（见下方箭头绑定） |
| `line` | 线条 | x, y, points: [[0,0],[dx,dy]] |
| `text` | 标签 | x, y, text, fontSize, fontFamily（1=手写, 2=无衬线, 3=代码） |

### 样式（所有形状）

```json
{
  "strokeColor": "#1e1e1e",
  "backgroundColor": "#a5d8ff",
  "fillStyle": "hachure",
  "strokeWidth": 2,
  "roughness": 1,
  "strokeStyle": "solid"
}
```

**fillStyle**：`hachure`（对角线）、`cross-hatch`、`solid`
**roughness**：0=干净，1=手绘（默认），2=非常潦草

## 箭头绑定（重要）

**始终对箭头使用 `from`/`to` 绑定。** 渲染器会自动计算边缘交点 — 无需手动计算坐标。

### 简单箭头（直线，两个形状之间）
```json
{"type":"arrow","id":"a1","from":"box1","to":"box2","strokeColor":"#1e1e1e","strokeWidth":2,"roughness":1}
```
就这样。无需 x、y 或 points。渲染器在形状边缘计算起点/终点。

### 多段箭头（带路点的路由路径）
对于需要绕过障碍物的箭头，使用带中间路点的 `absolutePoints`：
```json
{
  "type":"arrow","id":"a2","from":"box3","to":"box1",
  "absolutePoints": true,
  "points": [[375,500],[30,500],[30,127],[60,127]],
  "strokeColor":"#1e1e1e","strokeWidth":2,"roughness":1
}
```
- 第一个点 = 靠近源形状边缘（将吸附到实际边缘）
- 最后一个点 = 靠近目标形状边缘（将吸附到实际边缘）
- 中间点 = 用于路由的绝对路点坐标

### 箭头标签
在箭头中点附近放置一个独立的文本元素：
```json
{"type":"text","id":"label","x":215,"y":98,"width":85,"height":16,"text":"sends data","fontSize":10,"fontFamily":1,"strokeColor":"#868e96"}
```

### 箭头样式
- `"strokeStyle":"dashed"` — 虚线
- `"startArrowhead": true` — 双向箭头

## 模板：带绑定的流程图

```json
{
  "type": "excalidraw",
  "version": 2,
  "elements": [
    {"type":"rectangle","id":"start","x":150,"y":50,"width":180,"height":60,"strokeColor":"#1e1e1e","backgroundColor":"#b2f2bb","fillStyle":"hachure","strokeWidth":2,"roughness":1},
    {"type":"text","id":"t1","x":200,"y":65,"width":80,"height":30,"text":"Start","fontSize":20,"fontFamily":1,"strokeColor":"#1e1e1e"},

    {"type":"arrow","id":"a1","from":"start","to":"decision","strokeColor":"#1e1e1e","strokeWidth":2,"roughness":1},

    {"type":"diamond","id":"decision","x":140,"y":170,"width":200,"height":120,"strokeColor":"#1e1e1e","backgroundColor":"#ffec99","fillStyle":"hachure","strokeWidth":2,"roughness":1},
    {"type":"text","id":"t2","x":185,"y":215,"width":110,"height":30,"text":"Condition?","fontSize":18,"fontFamily":1,"strokeColor":"#1e1e1e","textAlign":"center"},

    {"type":"arrow","id":"a2","from":"decision","to":"process","strokeColor":"#1e1e1e","strokeWidth":2,"roughness":1},

    {"type":"rectangle","id":"process","x":150,"y":350,"width":180,"height":60,"strokeColor":"#1e1e1e","backgroundColor":"#a5d8ff","fillStyle":"hachure","strokeWidth":2,"roughness":1},
    {"type":"text","id":"t3","x":190,"y":365,"width":100,"height":30,"text":"Process","fontSize":20,"fontFamily":1,"strokeColor":"#1e1e1e"}
  ]
}
```

## 布局指南

- **节点尺寸**：140-200 × 50-70 px
- **菱形**：180-200 × 100-120 px（文本越多越高）
- **垂直间距**：节点之间 60-100 px
- **水平间距**：节点之间 80-120 px
- **文本**：手动定位在形状内部（距形状左上角偏移约 15-30px）
- **箭头标签**：作为独立文本元素放置在箭头路径中点附近

## 调色板

**填充**：`#a5d8ff`（蓝）、`#b2f2bb`（绿）、`#ffec99`（黄）、`#ffc9c9`（红）、`#d0bfff`（紫）、`#f3d9fa`（粉）、`#fff4e6`（奶油色）
**描边**：`#1e1e1e`（深色）、`#1971c2`（蓝）、`#2f9e44`（绿）、`#e8590c`（橙）、`#862e9c`（紫）
**标签**：`#868e96`（灰色，用于注释）

## 提示

- 每个元素都需要唯一的 `id`（绑定所必需！）
- 在箭头上使用 `from`/`to` — 不要手动计算坐标
- `roughness:0` 用于干净图表，`1` 用于潦草感
- 文本 `fontFamily:1` 用于手绘，`3` 用于代码
- 在空间上对相关元素进行分组，按类型用颜色编码
- 对于嵌套布局，使用一个大的背景矩形作为容器
