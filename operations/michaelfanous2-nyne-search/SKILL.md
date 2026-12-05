---
name: nyne-search
description: |
  通过 Nyne Search API 使用自然语言查询来搜索人员。通过以下方式查找专业人士
  角色、公司、地点、行业或任意组合。支持自定义过滤器、AI相关性评分、
  联系人丰富（电子邮件+电话）、分页和三个搜索级别（轻、中、高级）。与轮询异步。
description_en: "Search for people with natural language queries via Nyne Search API. Find professionals by role, company, location, industry, or any combination. Supports custom filters, AI relevance scoring, contact enrichment (email + phone), pagination, and three search tiers (light, medium, advanced). Async with polling."
description_ar: "البحث عن الأشخاص باستخدام استعلامات اللغة الطبيعية عبر Nyne Search API. اعثر على المهنيين حسب الدور أو الشركة أو الموقع أو الصناعة أو أي مزيج. يدعم عوامل التصفية المخصصة، وتقييم الصلة بالذكاء الاصطناعي، وإثراء جهات الاتصال (بريد إلكتروني + هاتف)، والترقيم الصفحي، وثلاثة مستويات بحث (خفيف، متوسط، متقدم). غير متزامن مع الاستطلاع."
description_ms: "Cari orang melalui Nyne Search API menggunakan pertanyaan bahasa semula jadi. Cari profesional mengikut Peranan, syarikat, lokasi, industri atau mana-mana gabungan. Menyokong penapis tersuai, penilaian perkaitan AI, pengayaan kenalan (e-mel+telefon), penomboran halaman dan tiga tahap carian (ringan, sederhana, lanjutan). Asinkron dengan pengundian."
description_vi: "Tìm kiếm người dùng bằng truy vấn ngôn ngữ tự nhiên thông qua Nyne Search API. Tìm chuyên gia theo Vai trò, công ty, địa điểm, ngành hoặc bất kỳ kết hợp nào. Hỗ trợ bộ lọc tùy chỉnh, chấm điểm liên quan AI, làm phong phú liên hệ (email + điện thoại), phân trang và ba cấp độ tìm kiếm (nhẹ, trung bình, nâng cao). Bất đồng bộ với thăm dò."

---

# Nyne Search Skill

Search for people using natural language queries. Find professionals by role, company, location, industry, or any combination. Returns matching profiles with contact info, work history, education, and optional AI relevance scoring.

**Important:** This API is async. You POST to submit, get a `request_id`, then poll GET until `status: "completed"`. Light searches complete in 3-40 seconds; premium searches take 30-300 seconds.

## Agent Instructions

When presenting search results to the user, show **all returned data** for each person. Walk through:

1. **Result count** — total_stored, total_estimate, has_more, credits_charged
2. **Each person** — displayname, headline, bio, location, gender, estimated_age, total_experience_years, is_decision_maker
3. **Contact info** — best_business_email, best_personal_email, altemails, fullphone (if show_emails/show_phone_numbers were enabled)
4. **Social profiles** — LinkedIn URL, username, connections, followers
5. **Work history** — all organizations with title, dates, company details (industries, num_employees, funding, technologies)
6. **Education** — schools with degree, major, dates; note is_top_universities flag
7. **Interests** — work interests and certifications
8. **Patents** — title, date, reference, URL (if present)
9. **Languages** — spoken languages
10. **Score** — AI relevance score 0-1 (if profile_scoring was enabled)
11. **Insights** — AI-generated match reasoning (if insights were enabled)

If `has_more` is true, tell the user there are more results available and offer to paginate using the `next_cursor`.

If a field is missing from the response, it means no data was found — skip it silently.

## Setup

**Required environment variables:**
- `NYNE_API_KEY` — your Nyne API key
- `NYNE_API_SECRET` — your Nyne API secret

Get credentials at [https://api.nyne.ai](https://api.nyne.ai).

```bash
export NYNE_API_KEY="your-api-key"
export NYNE_API_SECRET="your-api-secret"
```

Verify they're set:
```bash
echo "Key: ${NYNE_API_KEY:0:8}... Secret: ${NYNE_API_SECRET:0:6}..."
```

## Important: JSON Handling

The API response can contain control characters in JSON string values that break `jq`. All examples use a `nyne_parse` helper that cleans and re-encodes JSON via `python3`. Define it once per session:

```bash
nyne_parse() {
  python3 -c "
import sys, json, re
raw = sys.stdin.read()
clean = re.sub(r'[\x00-\x1f]+', ' ', raw)
data = json.loads(clean)
json.dump(data, sys.stdout)
"
}
```

## Quick Start

Search for people by natural language query and poll until complete:

```bash
nyne_parse() {
  python3 -c "
import sys, json, re
raw = sys.stdin.read()
clean = re.sub(r'[\x00-\x1f]+', ' ', raw)
data = json.loads(clean)
json.dump(data, sys.stdout)
"
}

# Submit search request
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"query": "Software engineers at Google in San Francisco", "limit": 10, "type": "premium", "show_emails": true}' | nyne_parse > /tmp/nyne_search.json

STATUS=$(jq -r '.data.status' /tmp/nyne_search.json)

if [ "$STATUS" = "completed" ]; then
  echo "Search completed immediately."
  jq '.data | {total_stored, total_estimate, has_more, credits_charged}' /tmp/nyne_search.json
  jq '.data.results[] | {displayname, headline, location}' /tmp/nyne_search.json
else
  REQUEST_ID=$(jq -r '.data.request_id' /tmp/nyne_search.json)
  echo "Request submitted: $REQUEST_ID (status: $STATUS)"

  # Poll until complete (checks every 5s, times out after 10 min)
  SECONDS_WAITED=0
  while [ $SECONDS_WAITED -lt 600 ]; do
    curl -s "https://api.nyne.ai/person/search?request_id=$REQUEST_ID" \
      -H "X-API-Key: $NYNE_API_KEY" \
      -H "X-API-Secret: $NYNE_API_SECRET" | nyne_parse > /tmp/nyne_search.json
    STATUS=$(jq -r '.data.status' /tmp/nyne_search.json)
    echo "Status: $STATUS ($SECONDS_WAITED seconds elapsed)"
    if [ "$STATUS" = "completed" ]; then
      jq '.data | {total_stored, total_estimate, has_more, credits_charged}' /tmp/nyne_search.json
      jq '.data.results[] | {displayname, headline, location}' /tmp/nyne_search.json
      break
    elif [ "$STATUS" = "failed" ]; then
      echo "Search failed."
      jq . /tmp/nyne_search.json
      break
    fi
    sleep 5
    SECONDS_WAITED=$((SECONDS_WAITED + 5))
  done

  if [ $SECONDS_WAITED -ge 600 ]; then
    echo "Timed out after 10 minutes. Resume polling with request_id: $REQUEST_ID"
  fi
fi
```

## Submit Search (POST)

**Endpoint:** `POST https://api.nyne.ai/person/search`

**Headers:**
```
Content-Type: application/json
X-API-Key: $NYNE_API_KEY
X-API-Secret: $NYNE_API_SECRET
```

### Query Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `query` | string | *required* | Natural language search query (max 1000 chars). Examples: "Software engineers at Microsoft in Seattle", "Marketing directors at Fortune 500" |
| `type` | string | `"premium"` | Search quality tier: `"light"` (fast, 3-40s), `"medium"` (balanced), `"premium"` (best quality, 30-300s) |
| `limit` | integer | 10 | Results per request (max 100) |
| `offset` | integer | 0 | Starting position, 0-indexed (max 999). `offset + limit` must be ≤ 1000 |
| `show_emails` | boolean | false | Include email addresses in results (+2 credits). **Significantly increases latency** — search will take longer to complete as emails are enriched per result |
| `show_phone_numbers` | boolean | false | Include phone numbers in results (+14 credits). **Significantly increases latency** — search will take longer to complete as phone numbers are enriched per result |
| `require_emails` | boolean | false | Only return profiles that have email addresses (+1 credit) |
| `require_phone_numbers` | boolean | false | Only return profiles that have phone numbers (+1 credit) |
| `require_phones_or_emails` | boolean | false | Only return profiles with either phone or email (+1 credit) |
| `insights` | boolean | false | AI-generated insights per result explaining match relevance (+1 credit per result). Not available for `light` type |
| `profile_scoring` | boolean | false | Include AI relevance score (0-1) per result (+1 credit) |
| `high_freshness` | boolean | false | Prioritize recently updated profiles (+2 credits). Not available for `light` type |
| `force_new` | boolean | false | Force fresh search, ignore cached results |
| `custom_filters` | object | omit | Structured filters for precise targeting (see Custom Filters below) |
| `callback_url` | string | omit | Webhook URL for async results delivery |

### Custom Filters

Pass as a `custom_filters` object to narrow results beyond the natural language query.

**Array fields** (pass as arrays of strings):

| Filter | Description |
|--------|-------------|
| `locations` | Geographic locations (e.g., `["San Francisco", "New York"]`) |
| `languages` | Languages spoken (e.g., `["English", "Spanish"]`) |
| `titles` | Job titles (e.g., `["CTO", "VP Engineering"]`) |
| `industries` | Industry sectors (e.g., `["Technology", "Healthcare"]`) |
| `companies` | Company names, current or past (e.g., `["Google", "Meta"]`) |
| `universities` | Universities attended (e.g., `["Stanford", "MIT"]`) |
| `keywords` | Profile keywords (e.g., `["machine learning", "AI"]`) |
| `degrees` | Education degrees (e.g., `["bachelor", "master", "phd"]`) |
| `specialization_categories` | Academic specialization categories |

**Numeric range fields** (pass as integers):

| Filter | Description |
|--------|-------------|
| `min_linkedin_followers` / `max_linkedin_followers` | LinkedIn follower count range |
| `min_total_experience_years` / `max_total_experience_years` | Total work experience range |
| `min_current_experience_years` / `max_current_experience_years` | Current role tenure range |
| `min_estimated_age` / `max_estimated_age` | Estimated age range |

**Exact match fields**:

| Filter | Type | Description |
|--------|------|-------------|
| `first_name` | string | Exact first name match |
| `middle_name` | string | Exact middle name match |
| `last_name` | string | Exact last name match |
| `gender` | string | `"male"` or `"female"` |
| `studied_at_top_universities` | boolean | Attended a top-ranked university |

### Examples

**Basic search:**
```bash
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"query": "Software engineers at Google in San Francisco", "limit": 10}' | nyne_parse > /tmp/nyne_search.json

jq '{status: .data.status, request_id: .data.request_id}' /tmp/nyne_search.json
```

**With emails and phone numbers:**
```bash
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"query": "Marketing directors at tech startups in Austin", "limit": 25, "show_emails": true, "show_phone_numbers": true}' | nyne_parse > /tmp/nyne_search.json
```

**With custom filters:**
```bash
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{
    "query": "Engineering leaders in fintech",
    "limit": 20,
    "type": "premium",
    "show_emails": true,
    "custom_filters": {
      "locations": ["New York", "San Francisco"],
      "titles": ["CTO", "VP Engineering", "Head of Engineering"],
      "min_total_experience_years": 10,
      "industries": ["Financial Services", "Technology"]
    }
  }' | nyne_parse > /tmp/nyne_search.json
```

**Light search (fast, 1 credit):**
```bash
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"query": "Data scientists at Amazon", "type": "light", "limit": 10}' | nyne_parse > /tmp/nyne_search.json
```

**With AI scoring and insights:**
```bash
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"query": "AI researchers in healthcare", "type": "premium", "profile_scoring": true, "insights": true, "limit": 10}' | nyne_parse > /tmp/nyne_search.json
```

**With freshness priority:**
```bash
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"query": "Product managers who recently changed jobs", "type": "premium", "high_freshness": true, "show_emails": true}' | nyne_parse > /tmp/nyne_search.json
```

**Require contact info:**
```bash
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"query": "Sales directors at SaaS companies", "require_emails": true, "show_emails": true, "limit": 50}' | nyne_parse > /tmp/nyne_search.json
```

**Submit response:**
```json
{
  "success": true,
  "data": {
    "request_id": "abc12345_1737123456_1234",
    "status": "completed",
    "results": [...],
    "offset": 0,
    "limit": 10,
    "total_stored": 47,
    "total_estimate": 2500,
    "has_more": true,
    "next_cursor": "eyJvIjoxMCwiciI6ImFiYzEyMzQ1XzE3MzcxMjM0NTZfMTIzNCJ9",
    "from_cache": false,
    "credits_charged": 7
  },
  "timestamp": "2026-02-19T..."
}
```

Note: The POST may return `status: "completed"` immediately (especially for cached or light searches) or `status: "processing"` requiring polling. Always check the status.

## Poll for Results (GET)

**Endpoint:** `GET https://api.nyne.ai/person/search?request_id={id}`

**Headers:** Same `X-API-Key` and `X-API-Secret` as above.

### Check status once
```bash
curl -s "https://api.nyne.ai/person/search?request_id=$REQUEST_ID" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" | nyne_parse > /tmp/nyne_search.json

jq '{status: .data.status, total_stored: .data.total_stored}' /tmp/nyne_search.json
```

### Full polling loop

```bash
SECONDS_WAITED=0
TIMEOUT=600  # 10 minutes

while [ $SECONDS_WAITED -lt $TIMEOUT ]; do
  curl -s "https://api.nyne.ai/person/search?request_id=$REQUEST_ID" \
    -H "X-API-Key: $NYNE_API_KEY" \
    -H "X-API-Secret: $NYNE_API_SECRET" | nyne_parse > /tmp/nyne_search.json
  STATUS=$(jq -r '.data.status' /tmp/nyne_search.json)

  echo "[$(date +%H:%M:%S)] Status: $STATUS ($SECONDS_WAITED s)"

  case "$STATUS" in
    completed)
      jq '.data | {total_stored, total_estimate, has_more, credits_charged}' /tmp/nyne_search.json
      jq '.data.results[] | {displayname, headline, location}' /tmp/nyne_search.json
      break
      ;;
    failed)
      echo "Search failed:"
      jq '.data' /tmp/nyne_search.json
      break
      ;;
    *)
      sleep 5
      SECONDS_WAITED=$((SECONDS_WAITED + 5))
      ;;
  esac
done

if [ "$STATUS" != "completed" ] && [ "$STATUS" != "failed" ]; then
  echo "Timed out. Resume polling with request_id: $REQUEST_ID"
fi
```

## Pagination

After the initial search completes, paginate through results for free (cached results, no additional credits).

### Cursor-based pagination (recommended)

Use the `next_cursor` from the previous response:

```bash
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"cursor": "eyJvIjoxMCwiciI6ImFiYzEyMzQ1XzE3MzcxMjM0NTZfMTIzNCJ9"}' | nyne_parse > /tmp/nyne_search.json

jq '.data | {total_stored, offset, limit, has_more}' /tmp/nyne_search.json
jq '.data.results[] | {displayname, headline, location}' /tmp/nyne_search.json
```

### Offset-based pagination

Use `request_id` + `offset` from the original search:

```bash
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"request_id": "abc12345_1737123456_1234", "offset": 25, "limit": 25}' | nyne_parse > /tmp/nyne_search.json

jq '.data | {total_stored, offset, limit, has_more}' /tmp/nyne_search.json
jq '.data.results[] | {displayname, headline, location}' /tmp/nyne_search.json
```

**Pagination notes:**
- Paginating through cached results is free — no additional credits charged
- Maximum 1000 results per search (`offset + limit` ≤ 1000)
- `has_more` indicates whether more results are available
- `next_cursor` is only present when `has_more` is true
- Results are cached for 30 days

## Response Structure

When `status` is `completed`:

```json
{
  "success": true,
  "timestamp": "2026-02-19T...",
  "data": {
    "request_id": "abc12345_1737123456_1234",
    "status": "completed",
    "results": [
      {
        "displayname": "Jane Smith",
        "headline": "Senior Software Engineer at Google",
        "bio": "...",
        "location": "San Francisco, CA",
        "gender": "female",
        "estimated_age": 35,
        "total_experience_years": 12,
        "is_decision_maker": 1,
        "is_top_universities": true,
        "languages": ["English", "Spanish"],
        "interests": {
          "work": ["software engineering", "machine learning", "distributed systems"],
          "certification": ["AWS Solutions Architect"]
        },
        "patents": [],
        "best_business_email": "jane@google.com",
        "best_personal_email": "jane@gmail.com",
        "altemails": ["j.smith@gmail.com"],
        "fullphone": [{"fullphone": "+14155551234", "type": "mobile"}],
        "social_profiles": {
          "linkedin": {
            "url": "https://www.linkedin.com/in/janesmith",
            "username": "janesmith",
            "connections": 1243,
            "followers": 542,
            "photo_url": "..."
          }
        },
        "organizations": [
          {
            "name": "Google",
            "title": "Senior Software Engineer",
            "startDate": "3-2020",
            "location": "San Francisco",
            "company_website": "google.com",
            "industries": ["Technology"],
            "num_employees": "10001+"
          }
        ],
        "schools_attended": ["Stanford University"],
        "schools_info": [
          {
            "name": "Stanford University",
            "degree": "Master's",
            "title": "Computer Science",
            "startDate": "2012",
            "endDate": "2014"
          }
        ],
        "score": 0.92,
        "insights": {
          "match_reasoning": "Strong match based on..."
        }
      }
    ],
    "offset": 0,
    "limit": 10,
    "total_stored": 47,
    "total_estimate": 2500,
    "has_more": true,
    "next_cursor": "eyJvIjoxMCwi...",
    "from_cache": false,
    "credits_charged": 7
  }
}
```

### Result Fields

| Field | Type | Description |
|-------|------|-------------|
| `displayname` | string | Person's full name |
| `headline` | string | Current job title/headline |
| `bio` | string | Professional biography |
| `location` | string | Geographic location |
| `gender` | string | `"male"` or `"female"` |
| `estimated_age` | integer | Estimated age |
| `total_experience_years` | integer | Years of total work experience |
| `is_decision_maker` | integer | Whether person holds decision-making authority (1 = yes) |
| `is_top_universities` | boolean | Whether person attended a top-ranked university |
| `languages` | array | Languages spoken (array of strings) |
| `interests` | object | `{work: [...], certification: [...]}` — work interests and certifications |
| `patents` | array | Patents held: `{title, description, date, reference, url}` |
| `best_business_email` | string | Primary business email (requires `show_emails: true`) |
| `best_personal_email` | string | Primary personal email (requires `show_emails: true`) |
| `altemails` | array | Alternative email addresses (requires `show_emails: true`) |
| `fullphone` | array | Phone numbers with type (requires `show_phone_numbers: true`). Each: `{fullphone, type}` |
| `social_profiles` | object | Social profile data (see below) |
| `organizations` | array | Work history (see below) |
| `schools_attended` | array | University names as strings |
| `schools_info` | array | Detailed education: `{name, degree, major, startDate, endDate}` |
| `score` | number | AI relevance score 0-1 (requires `profile_scoring: true`) |
| `insights` | object | AI-generated match reasoning (requires `insights: true`) |

### Social Profiles Object

```json
{
  "linkedin": {
    "url": "https://www.linkedin.com/in/...",
    "username": "...",
    "connections": 1243,
    "followers": 542,
    "photo_url": "..."
  }
}
```

### Organization Object

```json
{
  "name": "Windfall Bio",
  "title": "Vice President of Software Engineering",
  "startDate": "2024-08-01",
  "endDate": null,
  "location": "San Mateo, California, United States",
  "company_website": "http://www.windfall.bio",
  "company_linkedin_url": "https://www.linkedin.com/company/windfallbio",
  "company_domain": "windfall.bio",
  "industries": ["Manufacturing"],
  "num_employees": 37,
  "num_employees_range": "11-50",
  "is_startup": true,
  "is_b2b": true,
  "is_b2c": false,
  "is_saas": false,
  "founded_in": 2022,
  "latest_funding_round": "Series A",
  "latest_funding_amount": 28000000,
  "funding_total_usd": 37000000,
  "annual_revenue": 345000,
  "specialties": ["methane", "climate", "agtech"],
  "technologies": ["Google Analytics", "AWS Lambda", "Webflow"],
  "companyDesc": "...",
  "logo_url": "..."
}
```

Organizations include rich company intelligence: funding data, tech stack, employee counts, and B2B/B2C/SaaS flags. Not all fields are present for every organization.

### Response Metadata Fields

| Field | Type | Description |
|-------|------|-------------|
| `total_stored` | integer | Number of results stored from this search |
| `total_estimate` | integer | Estimated total matching profiles |
| `has_more` | boolean | Whether more results are available for pagination |
| `next_cursor` | string | Opaque pagination token for next page (present when `has_more` is true) |
| `from_cache` | boolean | Whether results came from cache (30-day TTL) |
| `credits_charged` | integer | Total credits charged for this request |
| `offset` | integer | Current offset in result set |
| `limit` | integer | Results per page |

## Useful jq Filters

After polling completes, the clean response is at `/tmp/nyne_search.json`:

```bash
# Search metadata
jq '.data | {total_stored, total_estimate, has_more, credits_charged, from_cache}' /tmp/nyne_search.json

# List all people (name + headline + location)
jq '.data.results[] | {displayname, headline, location}' /tmp/nyne_search.json

# All emails
jq '.data.results[] | {displayname, best_business_email, best_personal_email, altemails}' /tmp/nyne_search.json

# Phone numbers
jq '.data.results[] | {displayname, fullphone}' /tmp/nyne_search.json

# LinkedIn profiles
jq '.data.results[] | {displayname, linkedin: .social_profiles.linkedin.url}' /tmp/nyne_search.json

# Work history per person
jq '.data.results[] | {displayname, orgs: [.organizations[] | {name, title}]}' /tmp/nyne_search.json

# Decision makers only
jq '[.data.results[] | select(.is_decision_maker == true)] | length' /tmp/nyne_search.json
jq '[.data.results[] | select(.is_decision_maker == true) | {displayname, headline}]' /tmp/nyne_search.json

# Sort by relevance score (if profile_scoring enabled)
jq '[.data.results | sort_by(-.score)[] | {displayname, headline, score}]' /tmp/nyne_search.json

# Experience range
jq '.data.results[] | {displayname, total_experience_years} | select(.total_experience_years >= 10)' /tmp/nyne_search.json

# Education
jq '.data.results[] | {displayname, schools: .schools_attended}' /tmp/nyne_search.json

# Interests and certifications
jq '.data.results[] | {displayname, work_interests: .interests.work, certifications: .interests.certification}' /tmp/nyne_search.json

# Patents
jq '.data.results[] | select(.patents | length > 0) | {displayname, patents: [.patents[] | {title, date}]}' /tmp/nyne_search.json

# Company intelligence (funding, tech stack)
jq '.data.results[] | {displayname, companies: [.organizations[] | {name, funding_total_usd, latest_funding_round, num_employees, is_startup}]}' /tmp/nyne_search.json

# Get next_cursor for pagination
jq -r '.data.next_cursor' /tmp/nyne_search.json

# Count results
jq '.data.results | length' /tmp/nyne_search.json
```

## Error Handling

| HTTP Code | Error | Description |
|-----------|-------|-------------|
| 400 | `invalid_parameters` | Invalid parameter value or missing query |
| 400 | `invalid_custom_filters` | Malformed custom_filters object |
| 401 | `invalid_credentials` | Invalid API key/secret |
| 404 | `request_not_found` | Invalid request_id for status check (GET only) |
| 429 | `rate_limit_exceeded` | Too many requests |
| 429 | `insufficient_credits` | Not enough credits for this search |
| 500 | `internal_error` | Server error |

## Search Tiers & When to Use Each

### Fast Search — `type: "light"` (1 credit per result)
Basic search with fast results in 3-40 seconds. Best for quick lookups when you need a broad list of names and don't need deep profile data. **AI features (`insights`, `high_freshness`) are NOT available for light type.** Profile scoring is available.
```json
{"query": "Software engineers at Google", "type": "light", "limit": 50}
```

### Smart Search — `type: "medium"`
Balanced tier between speed and quality. Use when you want better matching than light but don't need the full depth of premium. Supports all AI features.
```json
{"query": "Engineering managers in fintech", "type": "medium", "limit": 25}
```

### Pro Search — `type: "premium"` (5 credits per result)
Comprehensive search taking 30-300 seconds. Best quality results with deepest profile matching. Required for maximum-quality `insights` and `high_freshness` results. Use when result quality matters more than speed.
```json
{"query": "AI researchers at top universities", "type": "premium", "limit": 10, "insights": true, "profile_scoring": true}
```

## AI-Powered Analysis Features

These features add intelligence on top of search results. **Insights and High Freshness are NOT available for `light` type searches** — use `medium` or `premium`.

### Query Insights (`insights: true`, +1 credit per result)
AI-generated analysis for each result explaining **why this person matches your search query**. Returns structured reasoning about the match relevance — how their background, role, and experience align with what you're looking for. Invaluable for qualifying leads or evaluating candidates at scale. Use when you need to understand the "why" behind each match, not just the "who".
```json
{"query": "AI researchers in healthcare", "type": "premium", "insights": true, "limit": 10}
```

### Profile Scoring (`profile_scoring: true`, +1 credit)
AI relevance scoring that assigns each result a score from 0 to 1, where 1.0 is a perfect match. Use to **rank and prioritize** results by relevance. Works with all search tiers including light. Combine with insights for both a score and an explanation.
```json
{"query": "Senior engineers at fintech startups", "profile_scoring": true, "limit": 25}
```

### High Freshness (`high_freshness: true`, +2 credits)
Prioritizes profiles that have been **recently updated** — people who recently changed jobs, updated their LinkedIn, or have fresh activity. Use when recency matters: hiring recently active candidates, targeting people who just moved to a new role, or finding profiles with current contact info. **Not available for `light` type.**
```json
{"query": "Product managers who recently changed jobs", "type": "premium", "high_freshness": true, "show_emails": true}
```

### Combining AI Features
Stack insights + scoring + freshness for maximum intelligence:
```json
{
  "query": "VP of Engineering at Series B startups in San Francisco",
  "type": "premium",
  "insights": true,
  "profile_scoring": true,
  "high_freshness": true,
  "show_emails": true,
  "limit": 10
}
```

## Credit Costs

Credits are charged based on features used per request. Pagination within cached results is free.

| Feature | Credits | Description |
|---------|---------|-------------|
| Fast Search (`type: "light"`) | 1 | Basic search, fastest response (3-40 seconds) |
| Pro Search (`type: "premium"`) | 5 | Comprehensive search, best quality (30-300 seconds) |
| Smart Ranking (`profile_scoring`, boolean) | 1 | AI-powered relevance scoring of results |
| Candidate Insights (`insights`, boolean) | 1 | AI-generated insights about each result |
| Realtime Profiles (`high_freshness`, boolean) | 2 | Prioritize recently updated profiles |
| Filter Without Contact Data | 1 | Search without email/phone enrichment |
| Enrich Phones (`show_phone_numbers`, boolean) | 14 | Include phone numbers in results. **Significantly increases latency** |
| Enrich Emails (`show_emails`, boolean) | 2 | Include email addresses in results. **Significantly increases latency** |
| Require Emails (`require_emails`, boolean) | 1 | Only return profiles with email addresses |
| Require Phones (`require_phone_numbers`, boolean) | 1 | Only return profiles with phone numbers |
| Require Contact Info (`require_phones_or_emails`, boolean) | 1 | Only return profiles with phone OR email |
| Pagination (cached) | 0 | Free after initial search (30-day cache) |

## Rate Limits

- **Per minute:** 60 requests
- **Per hour:** 1,000 requests
- **Monthly:** Plan-dependent

---

## 中文说明

# Nyne Search 技能

使用自然语言查询搜索人员。按角色、公司、地点、行业或任意组合查找专业人士。返回匹配的资料，含联系信息、工作经历、教育背景，以及可选的 AI 相关性评分。

**重要:** 此 API 为异步。你 POST 提交，获得一个 `request_id`，然后轮询 GET 直到 `status: "completed"`。轻量搜索在 3-40 秒内完成；高级搜索需 30-300 秒。

## 代理指引

向用户展示搜索结果时，显示每个人的**所有返回数据**。逐项说明:

1. **结果数量** — total_stored、total_estimate、has_more、credits_charged
2. **每个人** — displayname、headline、bio、location、gender、estimated_age、total_experience_years、is_decision_maker
3. **联系信息** — best_business_email、best_personal_email、altemails、fullphone（如果启用了 show_emails/show_phone_numbers）
4. **社交资料** — LinkedIn URL、用户名、连接数、关注者数
5. **工作经历** — 所有组织，含职位、日期、公司详情（行业、num_employees、融资、技术）
6. **教育背景** — 学校，含学位、专业、日期；注意 is_top_universities 标志
7. **兴趣** — 工作兴趣和认证
8. **专利** — 标题、日期、引用、URL（如有）
9. **语言** — 所说的语言
10. **评分** — AI 相关性评分 0-1（如果启用了 profile_scoring）
11. **洞察** — AI 生成的匹配推理（如果启用了 insights）

如果 `has_more` 为 true，告知用户还有更多可用结果，并提供使用 `next_cursor` 进行分页。

如果响应中缺少某字段，说明未找到数据——静默跳过它。

## 设置

**必需的环境变量:**
- `NYNE_API_KEY` — 你的 Nyne API key
- `NYNE_API_SECRET` — 你的 Nyne API secret

在 [https://api.nyne.ai](https://api.nyne.ai) 获取凭据。

```bash
export NYNE_API_KEY="your-api-key"
export NYNE_API_SECRET="your-api-secret"
```

验证它们已设置:
```bash
echo "Key: ${NYNE_API_KEY:0:8}... Secret: ${NYNE_API_SECRET:0:6}..."
```

## 重要: JSON 处理

API 响应可能在 JSON 字符串值中包含会破坏 `jq` 的控制字符。所有示例都使用一个通过 `python3` 清理并重新编码 JSON 的 `nyne_parse` 辅助函数。每个会话定义一次:

```bash
nyne_parse() {
  python3 -c "
import sys, json, re
raw = sys.stdin.read()
clean = re.sub(r'[\x00-\x1f]+', ' ', raw)
data = json.loads(clean)
json.dump(data, sys.stdout)
"
}
```

## 快速开始

按自然语言查询搜索人员并轮询直至完成:

```bash
nyne_parse() {
  python3 -c "
import sys, json, re
raw = sys.stdin.read()
clean = re.sub(r'[\x00-\x1f]+', ' ', raw)
data = json.loads(clean)
json.dump(data, sys.stdout)
"
}

# Submit search request
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"query": "Software engineers at Google in San Francisco", "limit": 10, "type": "premium", "show_emails": true}' | nyne_parse > /tmp/nyne_search.json

STATUS=$(jq -r '.data.status' /tmp/nyne_search.json)

if [ "$STATUS" = "completed" ]; then
  echo "Search completed immediately."
  jq '.data | {total_stored, total_estimate, has_more, credits_charged}' /tmp/nyne_search.json
  jq '.data.results[] | {displayname, headline, location}' /tmp/nyne_search.json
else
  REQUEST_ID=$(jq -r '.data.request_id' /tmp/nyne_search.json)
  echo "Request submitted: $REQUEST_ID (status: $STATUS)"

  # Poll until complete (checks every 5s, times out after 10 min)
  SECONDS_WAITED=0
  while [ $SECONDS_WAITED -lt 600 ]; do
    curl -s "https://api.nyne.ai/person/search?request_id=$REQUEST_ID" \
      -H "X-API-Key: $NYNE_API_KEY" \
      -H "X-API-Secret: $NYNE_API_SECRET" | nyne_parse > /tmp/nyne_search.json
    STATUS=$(jq -r '.data.status' /tmp/nyne_search.json)
    echo "Status: $STATUS ($SECONDS_WAITED seconds elapsed)"
    if [ "$STATUS" = "completed" ]; then
      jq '.data | {total_stored, total_estimate, has_more, credits_charged}' /tmp/nyne_search.json
      jq '.data.results[] | {displayname, headline, location}' /tmp/nyne_search.json
      break
    elif [ "$STATUS" = "failed" ]; then
      echo "Search failed."
      jq . /tmp/nyne_search.json
      break
    fi
    sleep 5
    SECONDS_WAITED=$((SECONDS_WAITED + 5))
  done

  if [ $SECONDS_WAITED -ge 600 ]; then
    echo "Timed out after 10 minutes. Resume polling with request_id: $REQUEST_ID"
  fi
fi
```

## 提交搜索（POST）

**端点:** `POST https://api.nyne.ai/person/search`

**Headers:**
```
Content-Type: application/json
X-API-Key: $NYNE_API_KEY
X-API-Secret: $NYNE_API_SECRET
```

### 查询参数

| 参数 | 类型 | 默认 | 说明 |
|-----------|------|---------|-------------|
| `query` | string | *required* | 自然语言搜索查询（最多 1000 字符）。示例: "Software engineers at Microsoft in Seattle"、"Marketing directors at Fortune 500" |
| `type` | string | `"premium"` | 搜索质量层级: `"light"`（快速，3-40 秒）、`"medium"`（平衡）、`"premium"`（最佳质量，30-300 秒） |
| `limit` | integer | 10 | 每次请求的结果数（最多 100） |
| `offset` | integer | 0 | 起始位置，从 0 开始索引（最多 999）。`offset + limit` 必须 ≤ 1000 |
| `show_emails` | boolean | false | 在结果中包含电子邮件地址（+2 积分）。**显著增加延迟**——由于按结果逐项丰富邮件，搜索完成会更慢 |
| `show_phone_numbers` | boolean | false | 在结果中包含电话号码（+14 积分）。**显著增加延迟**——由于按结果逐项丰富电话，搜索完成会更慢 |
| `require_emails` | boolean | false | 仅返回有电子邮件地址的资料（+1 积分） |
| `require_phone_numbers` | boolean | false | 仅返回有电话号码的资料（+1 积分） |
| `require_phones_or_emails` | boolean | false | 仅返回有电话或电子邮件的资料（+1 积分） |
| `insights` | boolean | false | 按结果生成 AI 洞察，解释匹配相关性（每结果 +1 积分）。`light` 类型不可用 |
| `profile_scoring` | boolean | false | 按结果包含 AI 相关性评分（0-1）（+1 积分） |
| `high_freshness` | boolean | false | 优先考虑近期更新的资料（+2 积分）。`light` 类型不可用 |
| `force_new` | boolean | false | 强制全新搜索，忽略缓存结果 |
| `custom_filters` | object | omit | 用于精确定位的结构化筛选器（见下方 Custom Filters） |
| `callback_url` | string | omit | 用于异步结果交付的 webhook URL |

### 自定义筛选器（Custom Filters）

作为 `custom_filters` 对象传入，以在自然语言查询之外缩小结果范围。

**数组字段**（作为字符串数组传入）:

| 筛选器 | 说明 |
|--------|-------------|
| `locations` | 地理位置（例如 `["San Francisco", "New York"]`） |
| `languages` | 所说语言（例如 `["English", "Spanish"]`） |
| `titles` | 职位头衔（例如 `["CTO", "VP Engineering"]`） |
| `industries` | 行业领域（例如 `["Technology", "Healthcare"]`） |
| `companies` | 公司名称，现任或曾任（例如 `["Google", "Meta"]`） |
| `universities` | 就读的大学（例如 `["Stanford", "MIT"]`） |
| `keywords` | 资料关键词（例如 `["machine learning", "AI"]`） |
| `degrees` | 教育学位（例如 `["bachelor", "master", "phd"]`） |
| `specialization_categories` | 学术专业类别 |

**数值范围字段**（作为整数传入）:

| 筛选器 | 说明 |
|--------|-------------|
| `min_linkedin_followers` / `max_linkedin_followers` | LinkedIn 关注者数量范围 |
| `min_total_experience_years` / `max_total_experience_years` | 总工作经验范围 |
| `min_current_experience_years` / `max_current_experience_years` | 当前职位任期范围 |
| `min_estimated_age` / `max_estimated_age` | 估计年龄范围 |

**精确匹配字段**:

| 筛选器 | 类型 | 说明 |
|--------|------|-------------|
| `first_name` | string | 精确名字匹配 |
| `middle_name` | string | 精确中间名匹配 |
| `last_name` | string | 精确姓氏匹配 |
| `gender` | string | `"male"` 或 `"female"` |
| `studied_at_top_universities` | boolean | 就读于顶尖排名大学 |

### 示例

**基本搜索:**
```bash
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"query": "Software engineers at Google in San Francisco", "limit": 10}' | nyne_parse > /tmp/nyne_search.json

jq '{status: .data.status, request_id: .data.request_id}' /tmp/nyne_search.json
```

**含电子邮件和电话号码:**
```bash
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"query": "Marketing directors at tech startups in Austin", "limit": 25, "show_emails": true, "show_phone_numbers": true}' | nyne_parse > /tmp/nyne_search.json
```

**含自定义筛选器:**
```bash
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{
    "query": "Engineering leaders in fintech",
    "limit": 20,
    "type": "premium",
    "show_emails": true,
    "custom_filters": {
      "locations": ["New York", "San Francisco"],
      "titles": ["CTO", "VP Engineering", "Head of Engineering"],
      "min_total_experience_years": 10,
      "industries": ["Financial Services", "Technology"]
    }
  }' | nyne_parse > /tmp/nyne_search.json
```

**轻量搜索（快速，1 积分）:**
```bash
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"query": "Data scientists at Amazon", "type": "light", "limit": 10}' | nyne_parse > /tmp/nyne_search.json
```

**含 AI 评分和洞察:**
```bash
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"query": "AI researchers in healthcare", "type": "premium", "profile_scoring": true, "insights": true, "limit": 10}' | nyne_parse > /tmp/nyne_search.json
```

**含新鲜度优先:**
```bash
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"query": "Product managers who recently changed jobs", "type": "premium", "high_freshness": true, "show_emails": true}' | nyne_parse > /tmp/nyne_search.json
```

**要求联系信息:**
```bash
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"query": "Sales directors at SaaS companies", "require_emails": true, "show_emails": true, "limit": 50}' | nyne_parse > /tmp/nyne_search.json
```

**提交响应:**
```json
{
  "success": true,
  "data": {
    "request_id": "abc12345_1737123456_1234",
    "status": "completed",
    "results": [...],
    "offset": 0,
    "limit": 10,
    "total_stored": 47,
    "total_estimate": 2500,
    "has_more": true,
    "next_cursor": "eyJvIjoxMCwiciI6ImFiYzEyMzQ1XzE3MzcxMjM0NTZfMTIzNCJ9",
    "from_cache": false,
    "credits_charged": 7
  },
  "timestamp": "2026-02-19T..."
}
```

注意: POST 可能立即返回 `status: "completed"`（尤其是缓存或轻量搜索），或返回需要轮询的 `status: "processing"`。务必检查状态。

## 轮询结果（GET）

**端点:** `GET https://api.nyne.ai/person/search?request_id={id}`

**Headers:** 与上文相同的 `X-API-Key` 和 `X-API-Secret`。

### 检查一次状态
```bash
curl -s "https://api.nyne.ai/person/search?request_id=$REQUEST_ID" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" | nyne_parse > /tmp/nyne_search.json

jq '{status: .data.status, total_stored: .data.total_stored}' /tmp/nyne_search.json
```

### 完整轮询循环

```bash
SECONDS_WAITED=0
TIMEOUT=600  # 10 minutes

while [ $SECONDS_WAITED -lt $TIMEOUT ]; do
  curl -s "https://api.nyne.ai/person/search?request_id=$REQUEST_ID" \
    -H "X-API-Key: $NYNE_API_KEY" \
    -H "X-API-Secret: $NYNE_API_SECRET" | nyne_parse > /tmp/nyne_search.json
  STATUS=$(jq -r '.data.status' /tmp/nyne_search.json)

  echo "[$(date +%H:%M:%S)] Status: $STATUS ($SECONDS_WAITED s)"

  case "$STATUS" in
    completed)
      jq '.data | {total_stored, total_estimate, has_more, credits_charged}' /tmp/nyne_search.json
      jq '.data.results[] | {displayname, headline, location}' /tmp/nyne_search.json
      break
      ;;
    failed)
      echo "Search failed:"
      jq '.data' /tmp/nyne_search.json
      break
      ;;
    *)
      sleep 5
      SECONDS_WAITED=$((SECONDS_WAITED + 5))
      ;;
  esac
done

if [ "$STATUS" != "completed" ] && [ "$STATUS" != "failed" ]; then
  echo "Timed out. Resume polling with request_id: $REQUEST_ID"
fi
```

## 分页

初始搜索完成后，可免费翻页浏览结果（缓存结果，无额外积分）。

### 基于游标的分页（推荐）

使用上一次响应中的 `next_cursor`:

```bash
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"cursor": "eyJvIjoxMCwiciI6ImFiYzEyMzQ1XzE3MzcxMjM0NTZfMTIzNCJ9"}' | nyne_parse > /tmp/nyne_search.json

jq '.data | {total_stored, offset, limit, has_more}' /tmp/nyne_search.json
jq '.data.results[] | {displayname, headline, location}' /tmp/nyne_search.json
```

### 基于偏移量的分页

使用原始搜索中的 `request_id` + `offset`:

```bash
curl -s -X POST "https://api.nyne.ai/person/search" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"request_id": "abc12345_1737123456_1234", "offset": 25, "limit": 25}' | nyne_parse > /tmp/nyne_search.json

jq '.data | {total_stored, offset, limit, has_more}' /tmp/nyne_search.json
jq '.data.results[] | {displayname, headline, location}' /tmp/nyne_search.json
```

**分页注意事项:**
- 翻页浏览缓存结果免费——不收取额外积分
- 每次搜索最多 1000 个结果（`offset + limit` ≤ 1000）
- `has_more` 指示是否有更多结果可用
- `next_cursor` 仅在 `has_more` 为 true 时出现
- 结果缓存 30 天

## 响应结构

当 `status` 为 `completed` 时:

```json
{
  "success": true,
  "timestamp": "2026-02-19T...",
  "data": {
    "request_id": "abc12345_1737123456_1234",
    "status": "completed",
    "results": [
      {
        "displayname": "Jane Smith",
        "headline": "Senior Software Engineer at Google",
        "bio": "...",
        "location": "San Francisco, CA",
        "gender": "female",
        "estimated_age": 35,
        "total_experience_years": 12,
        "is_decision_maker": 1,
        "is_top_universities": true,
        "languages": ["English", "Spanish"],
        "interests": {
          "work": ["software engineering", "machine learning", "distributed systems"],
          "certification": ["AWS Solutions Architect"]
        },
        "patents": [],
        "best_business_email": "jane@google.com",
        "best_personal_email": "jane@gmail.com",
        "altemails": ["j.smith@gmail.com"],
        "fullphone": [{"fullphone": "+14155551234", "type": "mobile"}],
        "social_profiles": {
          "linkedin": {
            "url": "https://www.linkedin.com/in/janesmith",
            "username": "janesmith",
            "connections": 1243,
            "followers": 542,
            "photo_url": "..."
          }
        },
        "organizations": [
          {
            "name": "Google",
            "title": "Senior Software Engineer",
            "startDate": "3-2020",
            "location": "San Francisco",
            "company_website": "google.com",
            "industries": ["Technology"],
            "num_employees": "10001+"
          }
        ],
        "schools_attended": ["Stanford University"],
        "schools_info": [
          {
            "name": "Stanford University",
            "degree": "Master's",
            "title": "Computer Science",
            "startDate": "2012",
            "endDate": "2014"
          }
        ],
        "score": 0.92,
        "insights": {
          "match_reasoning": "Strong match based on..."
        }
      }
    ],
    "offset": 0,
    "limit": 10,
    "total_stored": 47,
    "total_estimate": 2500,
    "has_more": true,
    "next_cursor": "eyJvIjoxMCwi...",
    "from_cache": false,
    "credits_charged": 7
  }
}
```

### 结果字段

| 字段 | 类型 | 说明 |
|-------|------|-------------|
| `displayname` | string | 人员全名 |
| `headline` | string | 当前职位头衔/简介 |
| `bio` | string | 职业简介 |
| `location` | string | 地理位置 |
| `gender` | string | `"male"` 或 `"female"` |
| `estimated_age` | integer | 估计年龄 |
| `total_experience_years` | integer | 总工作经验年数 |
| `is_decision_maker` | integer | 此人是否拥有决策权（1 = 是） |
| `is_top_universities` | boolean | 此人是否就读于顶尖排名大学 |
| `languages` | array | 所说语言（字符串数组） |
| `interests` | object | `{work: [...], certification: [...]}` — 工作兴趣和认证 |
| `patents` | array | 持有的专利: `{title, description, date, reference, url}` |
| `best_business_email` | string | 主要商务邮箱（需 `show_emails: true`） |
| `best_personal_email` | string | 主要个人邮箱（需 `show_emails: true`） |
| `altemails` | array | 备用电子邮件地址（需 `show_emails: true`） |
| `fullphone` | array | 带类型的电话号码（需 `show_phone_numbers: true`）。每项: `{fullphone, type}` |
| `social_profiles` | object | 社交资料数据（见下文） |
| `organizations` | array | 工作经历（见下文） |
| `schools_attended` | array | 大学名称（字符串） |
| `schools_info` | array | 详细教育: `{name, degree, major, startDate, endDate}` |
| `score` | number | AI 相关性评分 0-1（需 `profile_scoring: true`） |
| `insights` | object | AI 生成的匹配推理（需 `insights: true`） |

### 社交资料对象

```json
{
  "linkedin": {
    "url": "https://www.linkedin.com/in/...",
    "username": "...",
    "connections": 1243,
    "followers": 542,
    "photo_url": "..."
  }
}
```

### 组织对象

```json
{
  "name": "Windfall Bio",
  "title": "Vice President of Software Engineering",
  "startDate": "2024-08-01",
  "endDate": null,
  "location": "San Mateo, California, United States",
  "company_website": "http://www.windfall.bio",
  "company_linkedin_url": "https://www.linkedin.com/company/windfallbio",
  "company_domain": "windfall.bio",
  "industries": ["Manufacturing"],
  "num_employees": 37,
  "num_employees_range": "11-50",
  "is_startup": true,
  "is_b2b": true,
  "is_b2c": false,
  "is_saas": false,
  "founded_in": 2022,
  "latest_funding_round": "Series A",
  "latest_funding_amount": 28000000,
  "funding_total_usd": 37000000,
  "annual_revenue": 345000,
  "specialties": ["methane", "climate", "agtech"],
  "technologies": ["Google Analytics", "AWS Lambda", "Webflow"],
  "companyDesc": "...",
  "logo_url": "..."
}
```

组织包含丰富的公司情报: 融资数据、技术栈、员工数量以及 B2B/B2C/SaaS 标志。并非每个组织都包含所有字段。

### 响应元数据字段

| 字段 | 类型 | 说明 |
|-------|------|-------------|
| `total_stored` | integer | 本次搜索存储的结果数 |
| `total_estimate` | integer | 估计的匹配资料总数 |
| `has_more` | boolean | 是否有更多结果可供分页 |
| `next_cursor` | string | 用于下一页的不透明分页令牌（`has_more` 为 true 时出现） |
| `from_cache` | boolean | 结果是否来自缓存（30 天 TTL） |
| `credits_charged` | integer | 本次请求收取的总积分 |
| `offset` | integer | 结果集中的当前偏移量 |
| `limit` | integer | 每页结果数 |

## 实用 jq 筛选器

轮询完成后，清理后的响应位于 `/tmp/nyne_search.json`:

```bash
# Search metadata
jq '.data | {total_stored, total_estimate, has_more, credits_charged, from_cache}' /tmp/nyne_search.json

# List all people (name + headline + location)
jq '.data.results[] | {displayname, headline, location}' /tmp/nyne_search.json

# All emails
jq '.data.results[] | {displayname, best_business_email, best_personal_email, altemails}' /tmp/nyne_search.json

# Phone numbers
jq '.data.results[] | {displayname, fullphone}' /tmp/nyne_search.json

# LinkedIn profiles
jq '.data.results[] | {displayname, linkedin: .social_profiles.linkedin.url}' /tmp/nyne_search.json

# Work history per person
jq '.data.results[] | {displayname, orgs: [.organizations[] | {name, title}]}' /tmp/nyne_search.json

# Decision makers only
jq '[.data.results[] | select(.is_decision_maker == true)] | length' /tmp/nyne_search.json
jq '[.data.results[] | select(.is_decision_maker == true) | {displayname, headline}]' /tmp/nyne_search.json

# Sort by relevance score (if profile_scoring enabled)
jq '[.data.results | sort_by(-.score)[] | {displayname, headline, score}]' /tmp/nyne_search.json

# Experience range
jq '.data.results[] | {displayname, total_experience_years} | select(.total_experience_years >= 10)' /tmp/nyne_search.json

# Education
jq '.data.results[] | {displayname, schools: .schools_attended}' /tmp/nyne_search.json

# Interests and certifications
jq '.data.results[] | {displayname, work_interests: .interests.work, certifications: .interests.certification}' /tmp/nyne_search.json

# Patents
jq '.data.results[] | select(.patents | length > 0) | {displayname, patents: [.patents[] | {title, date}]}' /tmp/nyne_search.json

# Company intelligence (funding, tech stack)
jq '.data.results[] | {displayname, companies: [.organizations[] | {name, funding_total_usd, latest_funding_round, num_employees, is_startup}]}' /tmp/nyne_search.json

# Get next_cursor for pagination
jq -r '.data.next_cursor' /tmp/nyne_search.json

# Count results
jq '.data.results | length' /tmp/nyne_search.json
```

## 错误处理

| HTTP 码 | 错误 | 说明 |
|-----------|-------|-------------|
| 400 | `invalid_parameters` | 无效的参数值或缺少查询 |
| 400 | `invalid_custom_filters` | 格式错误的 custom_filters 对象 |
| 401 | `invalid_credentials` | 无效的 API key/secret |
| 404 | `request_not_found` | 状态检查时 request_id 无效（仅 GET） |
| 429 | `rate_limit_exceeded` | 请求过多 |
| 429 | `insufficient_credits` | 本次搜索积分不足 |
| 500 | `internal_error` | 服务器错误 |

## 搜索层级及各自使用时机

### 快速搜索 — `type: "light"`（每结果 1 积分）
基本搜索，3-40 秒内出快速结果。最适合快速查询，当你需要广泛的名单且不需要深度资料数据时。**AI 功能（`insights`、`high_freshness`）在 light 类型中不可用。** profile scoring 可用。
```json
{"query": "Software engineers at Google", "type": "light", "limit": 50}
```

### 智能搜索 — `type: "medium"`
速度与质量之间的平衡层级。当你想要比 light 更好的匹配但不需要 premium 的全部深度时使用。支持所有 AI 功能。
```json
{"query": "Engineering managers in fintech", "type": "medium", "limit": 25}
```

### 专业搜索 — `type: "premium"`（每结果 5 积分）
全面搜索，需 30-300 秒。最佳质量结果，最深入的资料匹配。最高质量的 `insights` 和 `high_freshness` 结果需要它。当结果质量比速度更重要时使用。
```json
{"query": "AI researchers at top universities", "type": "premium", "limit": 10, "insights": true, "profile_scoring": true}
```

## AI 驱动的分析功能

这些功能在搜索结果之上增加智能。**Insights 和 High Freshness 在 `light` 类型搜索中不可用**——请使用 `medium` 或 `premium`。

### 查询洞察（`insights: true`，每结果 +1 积分）
为每个结果生成 AI 分析，解释**此人为何匹配你的搜索查询**。返回有关匹配相关性的结构化推理——他们的背景、角色和经验如何与你所寻找的内容契合。在大规模筛选潜在客户或评估候选人时非常宝贵。当你需要理解每个匹配背后的"为什么"而不仅是"是谁"时使用。
```json
{"query": "AI researchers in healthcare", "type": "premium", "insights": true, "limit": 10}
```

### 资料评分（`profile_scoring: true`，+1 积分）
AI 相关性评分，为每个结果分配 0 到 1 的评分，1.0 为完美匹配。用于按相关性**排序和优先处理**结果。适用于包括 light 在内的所有搜索层级。与 insights 结合可同时获得评分和解释。
```json
{"query": "Senior engineers at fintech startups", "profile_scoring": true, "limit": 25}
```

### 高新鲜度（`high_freshness: true`，+2 积分）
优先考虑**近期更新过**的资料——近期换工作、更新过 LinkedIn 或有最新活动的人。当近期度重要时使用: 招聘近期活跃的候选人、定位刚转入新角色的人，或寻找有当前联系信息的资料。**`light` 类型不可用。**
```json
{"query": "Product managers who recently changed jobs", "type": "premium", "high_freshness": true, "show_emails": true}
```

### 组合 AI 功能
叠加 insights + scoring + freshness 以获得最大智能:
```json
{
  "query": "VP of Engineering at Series B startups in San Francisco",
  "type": "premium",
  "insights": true,
  "profile_scoring": true,
  "high_freshness": true,
  "show_emails": true,
  "limit": 10
}
```

## 积分成本

积分按每次请求使用的功能收取。在缓存结果内的分页免费。

| 功能 | 积分 | 说明 |
|---------|---------|-------------|
| 快速搜索（`type: "light"`） | 1 | 基本搜索，最快响应（3-40 秒） |
| 专业搜索（`type: "premium"`） | 5 | 全面搜索，最佳质量（30-300 秒） |
| 智能排序（`profile_scoring`, boolean） | 1 | AI 驱动的结果相关性评分 |
| 候选人洞察（`insights`, boolean） | 1 | AI 生成的关于每个结果的洞察 |
| 实时资料（`high_freshness`, boolean） | 2 | 优先考虑近期更新的资料 |
| 无联系数据的筛选 | 1 | 不进行邮件/电话丰富的搜索 |
| 丰富电话（`show_phone_numbers`, boolean） | 14 | 在结果中包含电话号码。**显著增加延迟** |
| 丰富邮件（`show_emails`, boolean） | 2 | 在结果中包含电子邮件地址。**显著增加延迟** |
| 要求邮件（`require_emails`, boolean） | 1 | 仅返回有电子邮件地址的资料 |
| 要求电话（`require_phone_numbers`, boolean） | 1 | 仅返回有电话号码的资料 |
| 要求联系信息（`require_phones_or_emails`, boolean） | 1 | 仅返回有电话或邮件的资料 |
| 分页（缓存） | 0 | 初始搜索后免费（30 天缓存） |

## 速率限制

- **每分钟:** 60 个请求
- **每小时:** 1,000 个请求
- **每月:** 取决于套餐
