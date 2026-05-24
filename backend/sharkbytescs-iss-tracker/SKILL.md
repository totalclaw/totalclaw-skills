---
name: iss-tracker
description: 获取国际空间站的实时位置（纬度/经度）。
bins: ["curl", "jq"]
---

# ISS Tracker

This skill provides the current geographic coordinates of the International Space Station using the Open Notify API.

### Current Location
To get the current position of the ISS, run this command:
```bash
curl -s "http://api.open-notify.org/iss-now.json" | jq -r '"Lat: \(.iss_position.latitude), Lon: \(.iss_position.longitude)"'
