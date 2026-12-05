---
name: recruitly-mcp
description: 通过 MCP 在 Recruitly CRM 中搜索候选人、管理工作、查看渠道、跟踪计费和团队绩效。
description_en: "Search candidates, manage jobs, view pipeline, track billing and team performance in Recruitly CRM with MCP."
description_ar: "ابحث عن المرشحين، وقم بإدارة الوظائف، وعرض المسار، وتتبع الفواتير وأداء الفريق في Recruitly CRM باستخدام MCP."
description_ms: "Cari calon, urus pekerjaan, lihat saluran, jejak bil dan prestasi pasukan dalam Recruitly CRM melalui MCP."
description_vi: "Tìm kiếm ứng viên, quản lý công việc, xem pipeline, theo dõi thanh toán và hiệu suất nhóm trong Recruitly CRM thông qua MCP."
homepage: https://recruitly.io
metadata:
  openclaw:
    emoji: "🎯"
    requires:
      bins:
        - mcporter
      env:
        - RECRUITLY_TOKEN
---

# Recruitly CRM

Access your Recruitly recruitment CRM via MCP — search candidates, manage jobs, view pipelines, and track team performance from any messaging app.

## Setup

### 1. Get your token

Sign in at [mcp.recruitly.dev](https://mcp.recruitly.dev) using your Recruitly account (Google, Microsoft, or email). Your OAuth token is issued automatically.

### 2. Configure mcporter

Add to `config/mcporter.json`:

```json
{
  "mcpServers": {
    "recruitly": {
      "baseUrl": "https://mcp.recruitly.dev/mcp",
      "description": "Recruitly CRM",
      "headers": {
        "Authorization": "Bearer ${RECRUITLY_TOKEN}"
      }
    }
  }
}
```

### 3. Set your token

```bash
export RECRUITLY_TOKEN="your_oauth_token_here"
```

## Available Tools

### Discovery

| Tool | Description |
|------|-------------|
| **list_options** | Returns all field options (job statuses, candidate statuses, activity types) for your account. Call this first before filtering by status or type. |

### Search & List

| Tool | Description |
|------|-------------|
| **search_candidates** | Search candidates by keyword, location, skills, or job title |
| **search_contacts** | Search contacts (clients, hiring managers) by name, company, or email |
| **search_companies** | Search companies by name, industry, or location |
| **list_jobs** | List jobs with optional status and keyword filters |
| **list_pipelines** | List hiring pipelines (deal flows) |

### Detail

| Tool | Description |
|------|-------------|
| **get_record** | Get a specific candidate, contact, company, or job by ID |

## Usage Examples

**Find candidates:**
> "Find React developers in London"

Calls `search_candidates` with query "React" and location "London".

**Check open jobs:**
> "Show me all open jobs"

Calls `list_options` to get the exact status label for open jobs, then `list_jobs` with that status.

**Pipeline overview:**
> "What's in my pipeline?"

Calls `list_pipelines` and summarises stage counts.

**Company lookup:**
> "Find me details on Acme Corp"

Calls `search_companies` with query "Acme Corp", then `get_record` for the full company profile.

**Weekly report:**
> "Give me a summary of new candidates this week"

Calls `search_candidates` with recent date filters and summarises by skills and location.

## Notes

- All data respects your Recruitly account permissions and team visibility rules
- Status and type values are tenant-configured (may be in any language) — always call `list_options` first
- Search results are capped at 50 per request; use pagination for larger result sets
- Works on Recruitly's free plan — no upgrade needed

## Links

- [Recruitly](https://recruitly.io)
- [MCP Server](https://recruitly.io/mcp)
