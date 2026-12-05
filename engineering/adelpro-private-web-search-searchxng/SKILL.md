---
name: private-web-search-searchxng
description: 使用 SearXNG 自托管私人网络搜索。当隐私很重要、外部 API 被阻止、您需要搜索但不跟踪或希望避免付费搜索 API 时使用。
description_en: "Self-host private web search with SearXNG. Use when privacy is important, external API is blocked, you need to search but not track, or want to avoid paid searches for API."
description_ar: "البحث على الويب الخاص بالاستضافة الذاتية باستخدام SearXNG. يُستخدم عندما تكون الخصوصية مهمة، أو يكون API خارجيًا محظورًا، أو تحتاج إلى البحث ولكن لا تتبعه، أو تريد تجنب عمليات البحث المدفوعة عن API."
description_ms: "Carian web peribadi yang dihoskan sendiri menggunakan SearXNG. Digunakan apabila privasi penting, API luaran disekat, anda perlu mencari tanpa penjejakan atau ingin mengelakkan API carian berbayar."
description_vi: "Tìm kiếm web riêng tư tự lưu trữ bằng SearXNG. Dùng khi quyền riêng tư quan trọng, API bên ngoài bị chặn, bạn cần tìm kiếm mà không bị theo dõi hoặc muốn tránh API tìm kiếm trả phí."
metadata:
  {
    "openclaw":
      {
        "requires": { "bins": ["docker", "curl", "jq"] },
        "install":
          [
            {
              "id": "docker",
              "kind": "bin",
              "command": "docker --version",
              "label": "Docker required",
            },
          ],
      },
  }
---

# Private Web Search (SearXNG)

Privacy-respecting, self-hosted metasearch engine for AI agents.

## Quick Setup

```bash
# 1. Start container
docker run -d --name searxng -p 8080:8080 -e BASE_URL=http://localhost:8080/ searxng/searxng

# 2. Enable JSON API
docker exec searxng sed -i 's/  formats:/  formats:\n    - json/' /etc/searxng/settings.yml
docker restart searxng

# 3. Verify
curl -sL "http://localhost:8080/search?q=test&format=json" | jq '.results[0]'
```

## Usage

### Basic Search

```bash
curl -sL "http://localhost:8080/search?q=YOUR_QUERY&format=json" | jq '.results[:10]'
```

### Using the Helper Script

```bash
./scripts/search.sh "openclaw ai" 5
```

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| SEARXNG_PORT | 8080 | Container port |
| SEARXNG_HOST | localhost | Server host |
| BASE_URL | http://localhost:8080 | Public URL |

## Available Engines

Google, Bing, DuckDuckGo, Brave, Startpage, Wikipedia, and more.

## Management

```bash
docker start searxng   # Start
docker stop searxng    # Stop
docker logs searxng    # View logs
docker rm searxng -f   # Remove
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| No results | Check `docker logs searxng` |
| 403 Forbidden | Enable JSON format (step 2) |
| Connection refused | Run `docker start searxng` |
