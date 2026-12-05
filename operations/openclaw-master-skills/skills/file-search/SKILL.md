---
name: file-search
description: "Fast file-name and content search using `fd` and `rg` (ripgrep)."
description_zh: "使用 `fd` 和 `rg`（ripgrep）进行快速文件名和内容搜索。"
description_ar: "بحث سريع عن أسماء الملفات ومحتواها باستخدام `fd` و`rg` (ripgrep)."
description_ms: "Carian nama fail dan kandungan yang pantas menggunakan `fd` dan `rg` (ripgrep)."
description_vi: "Tìm kiếm tên tệp và nội dung nhanh bằng `fd` và `rg` (ripgrep)."
metadata:
  {
    "openclaw":
      {
        "emoji": "🔍",
        "requires": { "bins": ["fd", "rg"] },
        "install":
          [
            {
              "id": "dnf-fd",
              "kind": "dnf",
              "package": "fd-find",
              "bins": ["fd"],
              "label": "Install fd-find (dnf)",
            },
            {
              "id": "dnf-rg",
              "kind": "dnf",
              "package": "ripgrep",
              "bins": ["rg"],
              "label": "Install ripgrep (dnf)",
            },
          ],
      },
  }
---

# File Search Skill

Fast file-name and content search using `fd` and `rg` (ripgrep).

## Find Files by Name

Search for files matching a pattern:

```bash
fd "\.rs$" /home/xrx/projects
```

Find files by exact name:

```bash
fd -g "Cargo.toml" /home/xrx/projects
```

## Search File Contents

Search for a regex pattern across files:

```bash
rg "TODO|FIXME" /home/xrx/projects
```

Search with context lines:

```bash
rg -C 3 "fn main" /home/xrx/projects --type rust
```

## Install

```bash
sudo dnf install fd-find ripgrep
```
