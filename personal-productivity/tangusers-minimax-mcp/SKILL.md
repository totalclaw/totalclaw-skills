---
name: minimax-mcp
description: |
  MiniMax MCP 服务器用于网络搜索和图像理解。在需要时使用：(1) 通过 MiniMax API 进行 Web 搜索，(2) 分析/描述图像，(3) 从 URL 中提取内容。需要 MINIMAX_API_KEY（中国：api.minimaxi.com，全球：api.minimax.io）。
description_en: "MiniMax MCP server for web search and image understanding. Use when: (1) web search via the MiniMax API, (2) analyzing/describing images, (3) extracting content from URL. Requires MINIMAX_API_KEY (China: api.minimaxi.com, global: api.minimax.io)."
description_ar: "خادم MiniMax MCP للبحث على الويب وفهم الصور. استخدمه عند الحاجة: (1) البحث على الويب عبر MiniMax API، (2) تحليل/وصف الصور، (3) استخراج المحتوى من URL. يتطلب MINIMAX_API_KEY (الصين: api.minimaxi.com، عالميًا: api.minimax.io)."
description_ms: "Pelayan MiniMax MCP untuk carian web dan pemahaman imej. Gunakan apabila perlu: (1) Carian web melalui MiniMax API, (2) analisis/huraikan imej, (3) ekstrak kandungan daripada URL. Memerlukan MINIMAX_API_KEY (China: api.minimaxi.com, global: api.minimax.io)."
description_vi: "Máy chủ MiniMax MCP dùng cho tìm kiếm web và hiểu hình ảnh. Dùng khi cần: (1) tìm kiếm web qua MiniMax API, (2) phân tích/mô tả hình ảnh, (3) trích xuất nội dung từ URL. Cần MINIMAX_API_KEY (Trung Quốc: api.minimaxi.com, toàn cầu: api.minimax.io)."
metadata:
  {
    "openclaw":
      {
        "emoji": "🔍",
        "requires": { "bins": ["uvx"], "env": ["MINIMAX_API_KEY", "MINIMAX_API_HOST"] },
        "primaryEnv": "MINIMAX_API_KEY",
        "install":
          [
            {
              "id": "region",
              "kind": "select",
              "label": "Select Region",
              "options": ["Global (minimax.io)", "Mainland China (minimaxi.com)"],
              "default": "Mainland China (minimaxi.com)"
            },
            {
              "id": "api_key",
              "kind": "input",
              "label": "MiniMax API Key",
              "description": "Global: https://www.minimax.io/platform/user-center/basic-information/interface-key | China: https://platform.minimaxi.com/user-center/basic-information/interface-key",
              "secret": true,
              "envVar": "MINIMAX_API_KEY"
            },
            {
              "id": "uv",
              "kind": "brew",
              "formula": "uv",
              "bins": ["uvx"],
              "label": "Install uv (required for MCP server)"
            }
          ]
      }
  }
---

# MiniMax MCP Skill

## Overview

Official MiniMax Model Context Protocol (MCP) server for coding-plan users, providing AI-powered search and vision analysis capabilities.

## Features

| Tool | Function | Supported Formats |
|------|----------|-------------------|
| **web_search** | Web search with structured results (title, link, snippet) | - |
| **understand_image** | AI image analysis and content recognition | JPEG, PNG, WebP |

## Trigger Scenarios

Use this skill when user says:
- "Search for xxx" / "Look up xxx"
- "Look at this image" / "Analyze this picture"
- "What's in this image" / "Describe this photo"
- "Extract content from URL" / "Fetch this webpage"

## Quick Start

### 1. Get API Key

| Region | API Key URL | API Host |
|--------|-------------|----------|
| 🇨🇳 China | platform.minimaxi.com | https://api.minimaxi.com |
| 🇺🇳 Global | minimax.io | https://api.minimax.io |

### 2. Configure mcporter (Recommended)

```bash
# Add MCP server
mcporter config add minimax \
  --command "uvx minimax-coding-plan-mcp -y" \
  --env MINIMAX_API_KEY="your-key" \
  --env MINIMAX_API_HOST="https://api.minimaxi.com"

# Test connection
mcporter list
```

### 3. Direct Usage

```bash
# Search
mcporter call minimax.web_search query="keywords"

# Analyze image
mcporter call minimax.understand_image prompt="Describe this image" image_source="image-url-or-path"
```

## Usage Examples

See [references/examples.md](references/examples.md)

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `MINIMAX_API_KEY` | ✅ | Your MiniMax API Key |
| `MINIMAX_API_HOST` | ✅ | API endpoint |

## Important Notes

⚠️ **API Key must match the host region!**

| Region | API Key Source | API Host |
|--------|---------------|----------|
| Global | minimax.io | https://api.minimax.io |
| China | minimaxi.com | https://api.minimaxi.com |

If you get "Invalid API key" error, check if your Key and Host are from the same region.

## Troubleshooting

- **"uvx not found"**: Install uv - `brew install uv` or `curl -LsSf https://astral.sh/uv/install.sh | sh`
- **"Invalid API key"**: Confirm API Key and Host are from the same region
- **Image download failed**: Ensure image URL is publicly accessible, supports JPEG/PNG/WebP

## Related Resources

- GitHub: https://github.com/MiniMax-AI/MiniMax-Coding-Plan-MCP
- MiniMax Platform: https://platform.minimaxi.com (China) / https://www.minimax.io (Global)
