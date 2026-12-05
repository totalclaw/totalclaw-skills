---
name: Cat Fact
description: 来自 catfact.ninja 的随机猫事实和品种信息（免费，无 API 密钥）
description_en: "Random cat facts and breed information from catfact.ninja (free, no API key)"
description_ar: "حقائق عشوائية عن القطط ومعلومات عن السلالات من catfact.ninja (مجانًا، بدون مفتاح API)"
description_ms: "Fakta kucing rawak dan maklumat baka daripada catfact.ninja (percuma, tanpa kunci API)"
description_vi: "Sự thật ngẫu nhiên về mèo và thông tin giống mèo từ catfact.ninja (miễn phí, không cần khóa API)"
read_when:
  - Wanting random cat facts
  - Looking up cat breeds
  - Building fun bot responses
metadata: {"clawdbot":{"emoji":"🐱","requires":{"bins":["curl"]}}}
---

# Cat Fact

Random cat facts from catfact.ninja (no API key required).

## Usage

```bash
# Get a random cat fact
curl -s "https://catfact.ninja/fact"

# Get a random fact (short)
curl -s "https://catfact.ninja/fact?max_length=100"

# Get cat breeds
curl -s "https://catfact.ninja/breeds?limit=5"
```

## Programmatic (JSON)

```bash
curl -s "https://catfact.ninja/fact" | jq '.fact'
```

## One-liner examples

```bash
# Random fact
curl -s "https://catfact.ninja/fact" --header "Accept: application/json" | jq -r '.fact'

# Multiple facts
for i in {1..3}; do curl -s "https://catfact.ninja/fact" --header "Accept: application/json" | jq -r '.fact'; done
```

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /fact` | Random cat fact |
| `GET /breeds` | List of cat breeds |

Docs: https://catfact.ninja
