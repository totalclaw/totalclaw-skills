---
name: maps
description: 使用免费 API (OSRM + Nominatim/OSM) 进行距离、路线和地理编码。当用户询问地点之间的距离、旅行时间、方向、某物有多远或需要将地名转换为坐标时使用。无需 API 密钥。需要 python3 (3.6+)。
description_en: "Use free API (OSRM + Nominatim/OSM) for distance, routing and geocoding. Used when users ask about distances between places, travel time, directions, how far something is, or need to convert place names into coordinates. No API key is required. Requires python3 (3.6+)."
description_ar: "استخدم API (OSRM + Nominatim/OSM) مجانًا للمسافة والتوجيه والترميز الجغرافي. يتم استخدامه عندما يسأل المستخدمون عن المسافات بين الأماكن، أو وقت السفر، أو الاتجاهات، أو مدى بعد شيء ما، أو عندما يحتاجون إلى تحويل أسماء الأماكن إلى إحداثيات. لا يلزم وجود مفتاح API. يتطلب بيثون3 (3.6+)."
description_ms: "Gunakan API percuma (OSRM + Nominatim/OSM) untuk jarak, laluan dan geokod. Gunakan apabila pengguna bertanya tentang jarak antara tempat, masa perjalanan, arah, sejauh mana sesuatu atau perlu menukar nama tempat kepada koordinat. Tiada kunci API diperlukan. Memerlukan python3 (3.6+)."
description_vi: "Sử dụng API miễn phí (OSRM + Nominatim/OSM) để tính khoảng cách, tuyến đường và mã hóa địa lý. Dùng khi người dùng hỏi về khoảng cách giữa các địa điểm, thời gian di chuyển, chỉ đường, khoảng cách đến một nơi nào đó hoặc cần chuyển tên địa điểm thành tọa độ. Không cần khóa API. Yêu cầu python3 (3.6+)."
metadata:
  openclaw:
    requires:
      bins: [python3]
---

# Maps

Free distance/routing (OSRM) and geocoding (Nominatim/OSM). No API keys needed.

## Geocoding (place name → coordinates)

```bash
bash scripts/geocode.sh "Times Square, New York"
```

Returns lat,lon and display name. Use this first when you have place names instead of coordinates.

## Distance & Route

```bash
bash scripts/distance.sh <origin_lat>,<origin_lon> <dest_lat>,<dest_lon> [mode]
```

Modes: `driving` (default), `foot`, `bicycle`

Examples:
```bash
# Manhattan to JFK Airport
bash scripts/distance.sh 40.7580,-73.9855 40.6413,-73.7781 driving

# Golden Gate Park to Fisherman's Wharf (walking)
bash scripts/distance.sh 37.7694,-122.4862 37.8080,-122.4177 foot
```

## Workflow

1. If user gives place names → geocode both with `geocode.sh`
2. Use returned lat,lon pairs with `distance.sh`
3. Report distance in km and duration in minutes

## Limits

- OSRM: free public demo server, no hard rate limit but be reasonable
- Nominatim: max 1 request/second (OSM policy), include User-Agent
- No live traffic data — durations are estimates based on road type/speed
- Routing is road-network only (no public transit)
