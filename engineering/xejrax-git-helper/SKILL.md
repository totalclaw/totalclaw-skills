---
name: git-helper
description: 常见的 git 操作作为技能（状态、拉取、推送、分支、日志）
description_en: "Common git operations as Skill (status, pull, push, branch, log)"
description_ar: "عمليات git الشائعة مثل مهارة (الحالة، السحب، الدفع، الفرع، السجل)"
description_ms: "Operasi git biasa sebagai Kemahiran (status, tarik, tolak, cawangan, log)"
description_vi: "Các thao tác git phổ biến dưới dạng Kỹ năng (trạng thái, kéo, đẩy, nhánh, nhật ký)"
metadata:
  {
    "openclaw":
      {
        "emoji": "🔀",
        "requires": { "bins": ["git"] },
        "install": [],
      },
  }
---

# Git Helper

Common git operations as a skill. Provides convenient wrappers for frequently used git commands including status, pull, push, branch management, and log viewing.

## Commands

```bash
# Show working tree status
git-helper status

# Pull latest changes
git-helper pull

# Push local commits
git-helper push

# List or manage branches
git-helper branch

# View commit log with optional limit
git-helper log [--limit 10]
```

## Install

No installation needed. `git` is always present on the system.
