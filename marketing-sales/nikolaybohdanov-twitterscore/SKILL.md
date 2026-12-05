---
name: twitterscore
description: 使用 TwitterScore.io API 研究、分析和跟踪 Twitter 影响力。获取分数、分析关注者、跟踪增长并比较帐户。
description_en: "Research, analyze and track Twitter influence with TwitterScore.io API. Get scores, analyze followers, track growth and compare accounts."
description_ar: "يمكنك البحث عن تأثير تويتر وتحليله وتتبعه باستخدام TwitterScore.io API. احصل على النتائج، وقم بتحليل المتابعين، وتتبع النمو، وقارن بين الحسابات."
description_ms: "Gunakan TwitterScore.io API untuk meneliti, menganalisis dan menjejak pengaruh Twitter. Dapatkan skor, analisis pengikut, jejak pertumbuhan dan bandingkan akaun."
description_vi: "Sử dụng TwitterScore.io API để nghiên cứu, phân tích và theo dõi ảnh hưởng trên Twitter. Nhận điểm số, phân tích người theo dõi, theo dõi tăng trưởng và so sánh các tài khoản."

---

# TwitterScore Skill

Use `twitterscore` to research Twitter accounts, analyze influence scores, track follower growth, and compare accounts using the TwitterScore.io API.

## Setup

Requires a TwitterScore API key. Get one at [twitterscore.io/api/prices](https://twitterscore.io/api/prices?i=9720).

```bash
# Set API key
export TWITTERSCORE_API_KEY="your_api_key"

# Or configure via OpenClaw
openclaw config set twitterscore.api_key your_api_key
```

## Commands

### score
Get TwitterScore for an account.

```bash
# By username (default)
twitterscore score elonmusk

# By Twitter ID
twitterscore score --id 44196397

# Output as JSON
twitterscore score elonmusk --json
```

**Output:**
```
@elonmusk (Elon Musk)
Twitter ID: 44196397
Twitter Score: 1000.0/1000
```

### info
Get detailed account information.

```bash
twitterscore info elonmusk
```

**Output:**
```
@elonmusk
Name: Elon Musk
Description: ...
Followers: 199,987,720
Profile: [image URL]
```

### bulk
Check up to 50 accounts at once.

```bash
twitterscore bulk coinbase binance paradigm a16zcrypto

# From file
twitterscore bulk --file accounts.txt
```

### followers
Get and analyze followers.

```bash
# Top followers by score
twitterscore followers elonmusk --top 10

# Paginated list
twitterscore followers elonmusk --page 1 --size 25

# Filter by category (1=Venture Capitals)
twitterscore followers elonmusk --category 1

# Filter by tag (22=Ethereum)
twitterscore followers elonmusk --tag 22

# Filter by tag category (3=Ecosystems)
twitterscore followers elonmusk --tag-category 3
```

### diff
Track score changes.

```bash
twitterscore diff elonmusk
```

**Output:**
```
Score Changes for @elonmusk:
Week: +8 (2024-09-26 → 2024-10-03)
Month: +9 (2024-09-03 → 2024-10-03)
```

### history
Get follower count history.

```bash
# Last 30 days (default)
twitterscore history elonmusk

# Custom periods
twitterscore history elonmusk --period 7d    # 7 days
twitterscore history elonmusk --period 180d  # 6 months
twitterscore history elonmusk --period 1y    # 1 year
twitterscore history elonmusk --period all   # All time

# Export to CSV
twitterscore history elonmusk --export growth.csv
```

### categories
List all follower categories.

```bash
twitterscore categories
```

**Output:**
```
ID  Name
1   Venture Capitals
2   Founders
3   Projects
4   Exchanges
5   Auditors
7   Media
8   Influencers
9   Angels
10  Trading
```

### tags
List all available tags.

```bash
# All tags
twitterscore tags

# Paginated
twitterscore tags --page 1 --size 25
```

### analyze
Analyze followers by categories and tags.

```bash
# Followers by category
twitterscore analyze elonmusk --by-category

# Followers by tag
twitterscore analyze elonmusk --by-tag
```

### limits
Check your API usage and limits.

```bash
twitterscore limits
```

**Output:**
```
Plan: Pro
Monthly: 10,700 / 200,000 (189,300 remaining)
Resets: 2025-05-12
Per minute: 60 requests
```

## Options

### Global Flags

| Flag | Description |
|------|-------------|
| `--api-key KEY` | Override API key |
| `--json` | Output as JSON |
| `--csv` | Output as CSV |
| `--quiet` | Minimal output |

### Common Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| `--page N` | Page number | 1 |
| `--size N` | Items per page (max 50) | 10 |
| `--category ID` | Filter by category ID | - |
| `--tag ID` | Filter by tag ID | - |
| `--tag-category ID` | Filter by tag category | - |

## Environment Variables

| Variable | Description |
|----------|-------------|
| `TWITTERSCORE_API_KEY` | Your TwitterScore API key |
| `TWITTERSCORE_BASE_URL` | API base URL (optional) |

## Tips

### Rate Limiting
- Max 60 requests/minute
- Use bulk operations when checking multiple accounts
- Cache results for frequently checked accounts

### Efficient Queries
```bash
# ❌ Slow: Individual requests
for user in coinbase binance paradigm; do
  twitterscore score $user
done

# ✅ Fast: Bulk request
twitterscore bulk coinbase binance paradigm
```

### Exporting Data
```bash
# Export follower analysis to CSV
twitterscore followers elonmusk --top 100 --csv > top_followers.csv

# Export growth history
twitterscore history elonmusk --period 1y --export yearly_growth.csv
```

## API Reference

Base URL: `https://twitterscore.io/api/v1`

See [TwitterScore API Documentation](https://twitterscore.gitbook.io/twitterscore/developers/api-documentation) for full API details.

## Troubleshooting

### "API key not configured"
Set your API key:
```bash
export TWITTERSCORE_API_KEY="your_key"
```

### "Rate limit exceeded"
Wait a minute or check your plan limits:
```bash
twitterscore limits
```

### "Account not found"
The account may be deleted, private, or suspended. Try using Twitter ID instead of username.

## Examples

### Research Competitors
```bash
# Get scores for top VCs
twitterscore bulk a16zcrypto paradigm coinbasecms dragonfly_xyz

# Analyze their followers
for vc in a16zcrypto paradigm; do
  echo "=== $VC ==="
  twitterscore analyze $vc --by-category
done
```

### Track Growth
```bash
# Save current state
twitterscore history myaccount --period all --export before_campaign.csv

# ... run marketing campaign ...

# Compare after
twitterscore history myaccount --period 30d --export after_campaign.csv
```

### Find Influencers
```bash
# Get top followers of major accounts
twitterscore followers elonmusk --top 100 --category 8 > influencers.txt
```

---

## 中文说明

# TwitterScore 技能

使用 `twitterscore` 通过 TwitterScore.io API 研究 Twitter 账号、分析影响力分数、跟踪粉丝增长并比较账号。

## 设置

需要 TwitterScore API 密钥。可在 [twitterscore.io/api/prices](https://twitterscore.io/api/prices?i=9720) 获取。

```bash
# Set API key
export TWITTERSCORE_API_KEY="your_api_key"

# Or configure via OpenClaw
openclaw config set twitterscore.api_key your_api_key
```

## 命令

### score
获取某个账号的 TwitterScore。

```bash
# By username (default)
twitterscore score elonmusk

# By Twitter ID
twitterscore score --id 44196397

# Output as JSON
twitterscore score elonmusk --json
```

**输出：**
```
@elonmusk (Elon Musk)
Twitter ID: 44196397
Twitter Score: 1000.0/1000
```

### info
获取详细的账号信息。

```bash
twitterscore info elonmusk
```

**输出：**
```
@elonmusk
Name: Elon Musk
Description: ...
Followers: 199,987,720
Profile: [image URL]
```

### bulk
一次最多查询 50 个账号。

```bash
twitterscore bulk coinbase binance paradigm a16zcrypto

# From file
twitterscore bulk --file accounts.txt
```

### followers
获取并分析粉丝。

```bash
# Top followers by score
twitterscore followers elonmusk --top 10

# Paginated list
twitterscore followers elonmusk --page 1 --size 25

# Filter by category (1=Venture Capitals)
twitterscore followers elonmusk --category 1

# Filter by tag (22=Ethereum)
twitterscore followers elonmusk --tag 22

# Filter by tag category (3=Ecosystems)
twitterscore followers elonmusk --tag-category 3
```

### diff
跟踪分数变化。

```bash
twitterscore diff elonmusk
```

**输出：**
```
Score Changes for @elonmusk:
Week: +8 (2024-09-26 → 2024-10-03)
Month: +9 (2024-09-03 → 2024-10-03)
```

### history
获取粉丝数量历史。

```bash
# Last 30 days (default)
twitterscore history elonmusk

# Custom periods
twitterscore history elonmusk --period 7d    # 7 days
twitterscore history elonmusk --period 180d  # 6 months
twitterscore history elonmusk --period 1y    # 1 year
twitterscore history elonmusk --period all   # All time

# Export to CSV
twitterscore history elonmusk --export growth.csv
```

### categories
列出所有粉丝类别。

```bash
twitterscore categories
```

**输出：**
```
ID  Name
1   Venture Capitals
2   Founders
3   Projects
4   Exchanges
5   Auditors
7   Media
8   Influencers
9   Angels
10  Trading
```

### tags
列出所有可用标签。

```bash
# All tags
twitterscore tags

# Paginated
twitterscore tags --page 1 --size 25
```

### analyze
按类别和标签分析粉丝。

```bash
# Followers by category
twitterscore analyze elonmusk --by-category

# Followers by tag
twitterscore analyze elonmusk --by-tag
```

### limits
检查你的 API 使用量和限额。

```bash
twitterscore limits
```

**输出：**
```
Plan: Pro
Monthly: 10,700 / 200,000 (189,300 remaining)
Resets: 2025-05-12
Per minute: 60 requests
```

## 选项

### 全局标志

| 标志 | 说明 |
|------|-------------|
| `--api-key KEY` | 覆盖 API 密钥 |
| `--json` | 以 JSON 格式输出 |
| `--csv` | 以 CSV 格式输出 |
| `--quiet` | 最小化输出 |

### 常用参数

| 参数 | 说明 | 默认值 |
|-----------|-------------|---------|
| `--page N` | 页码 | 1 |
| `--size N` | 每页条目数（最多 50） | 10 |
| `--category ID` | 按类别 ID 筛选 | - |
| `--tag ID` | 按标签 ID 筛选 | - |
| `--tag-category ID` | 按标签类别筛选 | - |

## 环境变量

| 变量 | 说明 |
|----------|-------------|
| `TWITTERSCORE_API_KEY` | 你的 TwitterScore API 密钥 |
| `TWITTERSCORE_BASE_URL` | API 基础 URL（可选） |

## 提示

### 速率限制
- 每分钟最多 60 个请求
- 检查多个账号时使用批量操作
- 缓存频繁查询账号的结果

### 高效查询
```bash
# ❌ Slow: Individual requests
for user in coinbase binance paradigm; do
  twitterscore score $user
done

# ✅ Fast: Bulk request
twitterscore bulk coinbase binance paradigm
```

### 导出数据
```bash
# Export follower analysis to CSV
twitterscore followers elonmusk --top 100 --csv > top_followers.csv

# Export growth history
twitterscore history elonmusk --period 1y --export yearly_growth.csv
```

## API 参考

基础 URL：`https://twitterscore.io/api/v1`

完整 API 详情请参阅 [TwitterScore API Documentation](https://twitterscore.gitbook.io/twitterscore/developers/api-documentation)。

## 故障排查

### "API key not configured"
设置你的 API 密钥：
```bash
export TWITTERSCORE_API_KEY="your_key"
```

### "Rate limit exceeded"
等待一分钟或检查你的套餐限额：
```bash
twitterscore limits
```

### "Account not found"
该账号可能已被删除、设为私密或被封禁。尝试使用 Twitter ID 而非用户名。

## 示例

### 研究竞争对手
```bash
# Get scores for top VCs
twitterscore bulk a16zcrypto paradigm coinbasecms dragonfly_xyz

# Analyze their followers
for vc in a16zcrypto paradigm; do
  echo "=== $VC ==="
  twitterscore analyze $vc --by-category
done
```

### 跟踪增长
```bash
# Save current state
twitterscore history myaccount --period all --export before_campaign.csv

# ... run marketing campaign ...

# Compare after
twitterscore history myaccount --period 30d --export after_campaign.csv
```

### 寻找影响者
```bash
# Get top followers of major accounts
twitterscore followers elonmusk --top 100 --category 8 > influencers.txt
```
