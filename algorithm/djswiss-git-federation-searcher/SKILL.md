---
name: git-federation-searcher
description: |
  搜索多个自托管 Git 实例，包括 Gitea、Forgejo、GitLab 和 Codeberg。聚合来自 Codeberg.org、Gitea.com、OpenDev、NotABug 和 Gitdab 的搜索结果。支持基于 API 的搜索，并通过 SearXNG 回退到 Web 搜索。允许添加具有 API 令牌支持的自定义私有实例。
description_en: "Search multiple self-hosted Git instances, including Gitea, Forgejo, GitLab, and Codeberg. Aggregates results from Codeberg.org, Gitea.com, OpenDev, NotABug, and Gitdab. Supports API-based search with a SearXNG fallback to web search. Allows adding custom private instances with API token support."
description_ar: "البحث في عدة نسخ Git مستضافة ذاتياً، بما في ذلك Gitea وForgejo و GitLab وCodeberg. تجميع نتائج البحث من Codeberg.org وGitea.com وOpenDev وNotABug وGitdab. يدعم البحث القائم على API، مع الرجوع إلى بحث الويب عبر SearXNG. يتيح إضافة نسخ خاصة مخصصة مع دعم رموز API."
description_ms: "Cari berbilang instans Git yang dihoskan sendiri, termasuk Gitea, Forgejo, GitLab dan Codeberg. Gabungkan hasil carian daripada Codeberg.org, Gitea.com, OpenDev, NotABug dan Gitdab. Sokong carian berdasarkan API, dan kembali ke carian Web melalui SearXNG. Benarkan penambahan instans peribadi tersuai dengan sokongan token API."
description_vi: "Tìm kiếm nhiều phiên bản Git tự lưu trữ, bao gồm Gitea, Forgejo, GitLab và Codeberg. Tổng hợp kết quả tìm kiếm từ Codeberg.org, Gitea.com, OpenDev, NotABug và Gitdab. Hỗ trợ tìm kiếm dựa trên API và dự phòng sang tìm kiếm web qua SearXNG. Cho phép thêm phiên bản riêng tư tùy chỉnh có hỗ trợ token API."

---

# Git Federation Searcher

Search across multiple self-hosted Git instances in parallel.

## Overview

This tool searches across various Git hosting platforms (not just GitHub/GitLab) including:
- Codeberg
- Gitea.com
- NotABug
- Gitdab
- Self-hosted instances

## Features

- **Multi-Instance Search**: Search 5+ instances at once
- **Auto-Discovery**: Detects if instances are reachable
- **Add Custom Instances**: Add your own Gitea/GitLab instances
- **Fallback to Web**: Uses SearXNG if API search fails
- **Type Detection**: Auto-detects Gitea vs GitLab vs Forgejo
- **Results by Stars**: Sorted by popularity

## Default Instances

| Instance | Type | URL |
|----------|------|-----|
| Codeberg | Gitea | https://codeberg.org |
| Gitea.com | Gitea | https://gitea.com |
| OpenDev | Gitea | https://opendev.org |
| NotABug | Gogs | https://notabug.org |
| Gitdab | Forgejo | https://gitdab.com |

## Usage

### Command Line

```bash
# Search all instances
python3 git_federation_searcher.py "whisper"

# List configured instances
python3 git_federation_searcher.py --list

# Add custom instance
python3 git_federation_searcher.py --add MyGitea https://git.example.com gitea

# Remove instance
python3 git_federation_searcher.py --remove MyGitea
```

### Telegram Bot

```
/gitsearch whisper              # Search all instances
/gitinstances                   # List all configured
/gitadd Name URL Type           # Add custom instance
```

## Supported Git Types

| Type | API | Notes |
|------|-----|-------|
| Gitea | ✅ Full | Best support |
| Forgejo | ✅ Full | Gitea fork, same API |
| GitLab | ✅ Full | Uses v4 API |
| Gogs | ✅ Partial | Basic search only |

## Requirements

- Python 3.7+
- curl (for API calls)
- (Optional) SearXNG for web fallback
