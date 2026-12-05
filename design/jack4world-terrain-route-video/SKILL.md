---
name: terrain-route-video
description: |
  从停靠点（城市/POI）列表生成极简地形风格的动画驾驶路线视频（MP4），无需 Remotion。使用 OSRM 进行道路跟踪几何图形，使用 OpenTopoMap 地形图块进行底图，使用 Matplotlib 进行帧渲染，使用 FFmpeg 进行编码。当用户要求创建/导出动态自动驾驶路线图视频（飞行跟随相机、路线绘制动画、标签）并希望其沿着道路/高速公路行驶时使用。
description_en: "Generate minimalist topographic-style animated driving route videos (MP4) from a list of stops (cities/POIs) without Remotion. Uses OSRM for road-tracking geometry, OpenTopoMap terrain tiles for the basemap, Matplotlib for frame rendering, and FFmpeg for encoding. Use when the user asks to create/export an animated driving route map video (fly-follow camera, route drawing animation, labels) and wants it to follow roads/highways."
description_ar: "إنشاء فيديو مسار قيادة متحرك بأسلوب تضاريسي بسيط (MP4) من قائمة نقاط توقف (مدن/POI)، دون Remotion. استخدم OSRM لهندسة تتبع الطرق، وبلاطات خرائط OpenTopoMap التضاريسية كخريطة أساس، وMatplotlib لعرض الإطارات، وFFmpeg للترميز. يُستخدم عندما يطلب المستخدم إنشاء/تصدير فيديو خريطة مسار قيادة ذاتي متحرك (كاميرا متابعة طائرة، رسم متحرك للمسار، تسميات) ويريد أن يسير على الطرق/الطرق السريعة."
description_ms: "Hasilkan video laluan memandu beranimasi bergaya topografi minimalis (MP4) daripada senarai persinggahan (bandar/POI), tanpa Remotion. Gunakan OSRM untuk geometri penjejakan jalan, jubin peta topografi OpenTopoMap untuk peta asas, Matplotlib untuk pemaparan bingkai, FFmpeg untuk pengekodan. Digunakan apabila pengguna meminta untuk mencipta/eksport video peta laluan memandu autonomi dinamik (kamera mengikut penerbangan, animasi lukisan laluan, label) dan mahu ia bergerak di sepanjang jalan/lebuh raya."
description_vi: "Tạo video tuyến đường lái xe động phong cách địa hình tối giản (MP4) từ danh sách điểm dừng (thành phố/POI), không cần Remotion. Dùng OSRM cho hình học theo dõi đường, dùng ô bản đồ địa hình OpenTopoMap cho bản đồ nền, dùng Matplotlib để kết xuất khung hình, dùng FFmpeg để mã hóa. Dùng khi người dùng yêu cầu tạo/xuất video bản đồ tuyến đường tự lái động (camera bay theo, hoạt ảnh vẽ tuyến đường, nhãn) và muốn nó chạy dọc theo đường/cao tốc."

---

# Terrain Route Video (no Remotion)

## Output defaults (recommended)

- Size: `1600x900`
- FPS: `30`
- Duration: `12s`
- Style: dark terrain basemap + red route line + cyan head dot

## Inputs

### Option A) Road-follow (OSRM) via `stops.json`

Create a `stops.json` file:

```json
{
  "stops": [
    {"id": "01", "name": "襄阳", "lon": 112.1163785, "lat": 32.0109980},
    {"id": "02", "name": "老河口", "lon": 111.7575073, "lat": 32.4370526}
  ]
}
```

Schema reference: `references/stops.schema.json`.

### Option B) Track-follow via `.gpx` / `.kml`

If you already have a route track (GPX/KML), you can generate the video **directly from the track geometry** (no OSRM calls):

- GPX: uses `<trkpt>` (track points) or falls back to `<rtept>`
- KML: supports both:
  - standard `<LineString><coordinates>`
  - 2bulu/Google-style `<gx:Track><gx:coord>` (common in hiking app exports)

## Runbook

1) Create a fresh working folder (keeps caches + frames local).

2) Create a Python venv and install deps:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install numpy matplotlib pillow requests
```

3) Render video (choose one):

**OSRM road-follow mode (`stops.json`)**
```bash
python /path/to/skills/terrain-route-video/scripts/terrain_route_video.py \
  --stops stops.json \
  --out out.mp4 \
  --size 1600x900 \
  --fps 30 --duration 12 \
  --title "江汉平原到洞庭湖 · 足迹" \
  --subtitle "襄阳 → 老河口 → 荆州 → 监利 → 洪湖·峰口镇 → 岳阳"
```

**GPX/KML track mode**
```bash
python /path/to/skills/terrain-route-video/scripts/terrain_route_video.py \
  --route my-track.gpx \
  --out out.mp4 \
  --size 1600x900 \
  --fps 30 --duration 12 \
  --title "My Trip" \
  --subtitle "GPX/KML track"
```

Notes:
- The script creates `frames/` and `.tile-cache/` in the current folder.
- If the user complains the line is not “hugging highways”, keep **full OSRM geometry** (default) and avoid any simplification.
- If text shows missing glyphs, pass `--font /System/Library/Fonts/Hiragino Sans GB.ttc` (default) or another CJK font path.
- OpenTopoMap tile availability can vary by zoom/region/network. The script will auto-fallback to a lower zoom if tile requests fail.

## Useful tuning flags

### Camera / route

- `--zoom 18` (terrain tile zoom; default is 18; may auto-fallback if tiles fail)
- `--lookahead 0.02` (camera looks ahead on the route; smaller = steadier)
- `--dwell 0` (pause frames at each stop; default 0)
- `--no-follow` (static full-route view, no fly-follow)

### Basemap readability (new)

These are useful when map labels feel too dark/washed out.

- `--basemap-alpha 0.85` (make basemap more visible)
- `--overlay-alpha 0.25` (reduce the dark overlay; clearer labels)
- `--basemap-contrast 1.20` (increase contrast)
- `--basemap-sharpness 1.45` (sharpen text/lines)
- `--basemap-color 0.80` (saturation multiplier)
