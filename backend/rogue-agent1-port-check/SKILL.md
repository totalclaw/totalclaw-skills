---
name: port-check
version: 1.0.0
description: 检查服务是否在给定的主机：端口对上响应。支持具有可配置超时的 TCP 和 HTTP 检查。用于服务监控、健康检查和网络调试。
description_en: "Checks whether the service is responding on the given host:port pair. Supports TCP and HTTP checks with configurable timeouts. Used for service monitoring, health checking and network debugging."
description_ar: "التحقق مما إذا كانت الخدمة تستجيب على المضيف المحدد: زوج المنفذ. يدعم عمليات التحقق TCP وHTTP مع مهلات قابلة للتكوين. يستخدم لمراقبة الخدمة والتحقق من الصحة وتصحيح أخطاء الشبكة."
description_ms: "Semak sama ada perkhidmatan bertindak balas pada pasangan hos:port yang diberikan. Menyokong semakan TCP dan HTTP dengan tamat masa boleh dikonfigurasi. Untuk pemantauan perkhidmatan, semakan kesihatan dan penyahpepijatan rangkaian."
description_vi: "Kiểm tra xem dịch vụ có phản hồi trên cặp máy chủ:cổng đã cho. Hỗ trợ kiểm tra TCP và HTTP với thời gian chờ có thể cấu hình. Dùng cho giám sát dịch vụ, kiểm tra sức khỏe và gỡ lỗi mạng."
metadata: {"clawdbot":{"emoji":"🔌","requires":{"bins":["nc","curl"]}}}
---

# Port Check Skill

Quickly verify if services are up and responding on specific ports.

## Usage

```bash
# Basic TCP check
bash scripts/port-check.sh localhost:8080 localhost:5432

# Multiple targets with HTTP status check
bash scripts/port-check.sh localhost:80 api.example.com:443 --http

# Custom timeout (default 3s)
bash scripts/port-check.sh 192.168.1.1:22 --timeout 5
```

## Output
- ✅ `host:port — open` (TCP connected)
- ✅ `host:port — open (HTTP 200)` (with --http flag)
- ⚠️ `host:port — open but HTTP 500` (port open, bad HTTP status)
- ❌ `host:port — closed/timeout` (no response)

## Exit Codes
- `0` — all targets up
- `1` — one or more targets down

## Common Checks
```bash
# OpenClaw gateway
bash scripts/port-check.sh localhost:18789 --http

# Database + web stack
bash scripts/port-check.sh localhost:5432 localhost:6379 localhost:3000

# Home network devices
bash scripts/port-check.sh 192.168.1.1:80 192.168.1.50:22 --timeout 2
```
