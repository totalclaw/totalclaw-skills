---
name: variflight
description: |
  使用飞常准HTTP API查询航班信息、火车票、出行数据。当用户需要 (1) 按航线或航班号搜索航班、(2) 检查航班状态和准点性、(3) 查找火车票、(4) 获取机场天气预报、(5) 查看航班价格、(6) 计划多式联运旅行（航班+火车）或 (7) 获取航班舒适度指标（幸福指数）时使用。
description_en: "Query flight information, train tickets, and travel data using the VariFlight HTTP API. Use when users need to (1) search flights by route or flight number, (2) check flight status and punctuality, (3) find train tickets, (4) get airport weather forecasts, (5) view flight prices, (6) plan multimodal travel (flight + train), or (7) get flight comfort metrics (happiness index)."
description_ar: "استخدم واجهة برمجة تطبيقات HTTP API من Umetrip للاستعلام عن معلومات الرحلات الجوية وتذاكر القطارات وبيانات السفر. استخدمها عندما يحتاج المستخدم إلى (1) البحث عن رحلات جوية حسب المسار أو رقم الرحلة، (2) التحقق من حالة الرحلة والالتزام بالمواعيد، (3) البحث عن تذاكر قطارات، (4) الحصول على توقعات الطقس في المطار، (5) عرض أسعار الرحلات، (6) تخطيط رحلات متعددة الوسائط (طيران + قطار)، أو (7) الحصول على مؤشرات راحة الرحلة (مؤشر السعادة)."
description_ms: "Gunakan Feichangzhun HTTP API untuk menyemak maklumat penerbangan, tiket kereta api dan data perjalanan. Gunakan apabila pengguna perlu (1) mencari penerbangan mengikut laluan atau nombor penerbangan, (2) menyemak status dan ketepatan masa penerbangan, (3) mencari tiket kereta api, (4) mendapatkan ramalan cuaca lapangan terbang, (5) melihat harga penerbangan, (6) merancang perjalanan berbilang mod (penerbangan + kereta api) atau (7) mendapatkan metrik keselesaan penerbangan (indeks kebahagiaan)."
description_vi: "Sử dụng Umetrip HTTP API để tra cứu thông tin chuyến bay, vé tàu, dữ liệu di chuyển. Dùng khi người dùng cần (1) tìm chuyến bay theo tuyến hoặc số hiệu chuyến bay, (2) kiểm tra trạng thái và độ đúng giờ của chuyến bay, (3) tìm vé tàu, (4) lấy dự báo thời tiết sân bay, (5) xem giá vé máy bay, (6) lập kế hoạch hành trình đa phương thức (máy bay + tàu) hoặc (7) lấy chỉ số thoải mái chuyến bay (chỉ số hạnh phúc)."

---

# Variflight HTTP API Tool

Official Variflight Agent Skills enabling AI assistants to retrieve flight and railway data via zero-dependency tools.

## API Endpoint

- **Base URL:** `https://ai.variflight.com/api/v1/mcp/data`
- **Method:** POST
- **Header:** `X-VARIFLIGHT-KEY: your_api_key`
- **Content-Type:** `application/json`

## Configuration

支持多种配置方式（按优先级排序）：

### 1. 环境变量（推荐用于 CI/CD）

```bash
export VARIFLIGHT_API_KEY="sk-xxxxxxxxxxxxxxxx"
```

### 2. 配置文件

按以下顺序查找（找到即停止）：
- `./.variflight.json`（项目级配置）
- `~/.variflight.json`（用户级配置）
- `~/.config/variflight/config.json`（XDG 标准）

配置格式：
```json
{
  "api_key": "sk-xxxxxxxxxxxxxxxx"
}
```

### 3. 命令行参数

```bash
./flights.sh --api-key sk-xxxx PEK SHA 2025-02-15
```

## Quick Start

### Installation

```bash
# Clone or copy the skill
git clone https://github.com/variflight-ai/variflight-skill.git

# Or copy to your project
cp -r variflight-skill/scripts ./scripts
```

### Get API Key

Visit https://ai.variflight.com 

### Setup

方式一：环境变量
```bash
export VARIFLIGHT_API_KEY="sk-xxxxxxxxxxxxxxxx"
```

方式二：配置文件
```bash
echo '{"api_key": "sk-xxxxxxxxxxxxxxxx"}' > ~/.variflight.json
```

### Usage

```bash
# Search flights
./scripts/flights.sh PEK SHA 2025-02-15

# Search by flight number
./scripts/flight.sh MU2157 2025-02-15

# Search train tickets
./scripts/train.sh "上海" "合肥" 2025-02-15

# Airport weather
./scripts/weather.sh PEK

# With explicit API key
./scripts/flights.sh --api-key sk-xxxx PEK SHA 2025-02-15
```

## Available Endpoints

| Endpoint | Description | Parameters |
|----------|-------------|------------|
| `flights` | Search by departure/arrival | dep, arr, date, depcity, arrcity |
| `flight` | Search by flight number | fnum, date, dep, arr |
| `transfer` | Flight transfer info | depcity, arrcity, depdate |
| `happiness` | Flight comfort index | fnum, date, dep, arr |
| `realtimeLocation` | Aircraft location | anum |
| `futureAirportWeather` | Airport weather | code, type="1" |
| `searchFlightItineraries` | Flight itineraries | depCityCode, arrCityCode, depDate |
| `trainStanTicket` | Train tickets | cdep, carr, date |
| `searchTrainStations` | Train stations | query |
| `getFlightPriceByCities` | Flight prices | dep_city, arr_city, dep_date |

## Common Airport Codes

| City | Airport | Code |
|------|---------|------|
| 北京 | 首都机场 | PEK |
| 北京 | 大兴机场 | PKX |
| 上海 | 虹桥机场 | SHA |
| 上海 | 浦东机场 | PVG |
| 广州 | 白云机场 | CAN |
| 深圳 | 宝安机场 | SZX |
| 成都 | 双流机场 | CTU |
| 杭州 | 萧山机场 | HGH |
| 合肥 | 新桥机场 | HFE |
| 西安 | 咸阳机场 | XIY |

## Response Format

```json
{
  "code": 200,
  "message": "Success",
  "data": { ... }
}
```

## Error Handling

- `401` - Invalid API key
- `400` - Bad request
- `500` - Server error

## Integration Examples

### OpenClaw (特别支持)

OpenClaw 会自动识别并加载本 skill。

**安装：**
```bash
# 通过 ClawHub 安装
openclaw skill install variflight

# 或手动安装
cp -r variflight-skill ~/.openclaw/workspace/skills/variflight
```

**配置：**
```bash
# OpenClaw 专用环境文件
echo 'VARIFLIGHT_API_KEY=sk-xxxx' > ~/.openclaw/workspace/.env.variflight

# 或使用通用配置
echo '{"api_key": "sk-xxxx"}' > ~/.variflight.json
```

**使用：**
```bash
./skills/variflight/scripts/flights.sh PEK SHA 2025-02-15
./skills/variflight/scripts/train.sh "上海" "合肥" 2025-02-15
```

### Claude Code / Cursor

Add to your settings:
```json
{
  "variflight_api_key": "sk-xxxxxxxxxxxxxxxx"
}
```

Or set environment variable in your shell config:
```bash
export VARIFLIGHT_API_KEY="sk-xxxxxxxxxxxxxxxx"
```

### GitHub Actions

```yaml
- name: Setup Variflight
  env:
    VARIFLIGHT_API_KEY: ${{ secrets.VARIFLIGHT_API_KEY }}
  run: |
    ./scripts/flights.sh PEK SHA 2025-02-15
```

### Docker

```dockerfile
ENV VARIFLIGHT_API_KEY=sk-xxxxxxxxxxxxxxxx
COPY scripts/ /app/scripts/
```

## Links

- Variflight AI: https://ai.variflight.com
- ClawHub: https://clawhub.com

