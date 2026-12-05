---
name: opdscli
description: 使用 opdscli CLI 从 OPDS 目录浏览、搜索和下载电子书。在添加/管理目录、搜索书籍、下载电子书或浏览最新添加内容时使用。
description_en: "Use opdscli CLI to browse, search, and download ebooks from the OPDS catalog. Use when adding/managing catalogs, searching for books, downloading e-books, or browsing the latest additions."
description_ar: "استخدم opdscli CLI لتصفح الكتب الإلكترونية والبحث فيها وتنزيلها من كتالوج OPDS. يُستخدم عند إضافة/إدارة الكتالوجات أو البحث عن الكتب أو تنزيل الكتب الإلكترونية أو تصفح أحدث الإضافات."
description_ms: "Gunakan opdscli CLI untuk melayari, mencari dan memuat turun e-buku daripada katalog OPDS. Gunakan apabila menambah/mengurus katalog, mencari buku, memuat turun e-buku atau melayari kandungan terkini."
description_vi: "Duyệt, tìm kiếm và tải sách điện tử từ danh mục OPDS bằng opdscli CLI. Sử dụng khi thêm/quản lý danh mục, tìm kiếm sách, tải sách điện tử hoặc duyệt nội dung mới thêm."
homepage: https://github.com/rafadc/opdscli
metadata: {"clawdbot":{"emoji":"📚","requires":{"bins":["opdscli"]},"install":[{"id":"brew","kind":"brew","tap":"rafadc/opdscli","formula":"opdscli","bins":["opdscli"],"label":"Install opdscli (brew)"}]}}
---

# opdscli

OPDS catalog browser and ebook downloader. Follow the CLI reference below.

## References

- `references/cli-reference.md` (commands, flags, and examples)

## Workflow

1. Verify CLI present: `opdscli --version`.
2. Check configured catalogs: `opdscli catalog list`.
3. If no catalogs configured, add one (see cli-reference for auth options).
4. Set a default catalog if needed: `opdscli catalog set-default <name>`.
5. Search, browse, or download as requested.

## Common patterns

### Add a public catalog

```bash
opdscli catalog add gutenberg https://m.gutenberg.org/ebooks.opds/
```

### Add a catalog with authentication

```bash
# Basic auth (will prompt for credentials)
opdscli catalog add mylib https://my-library.example.com/opds --auth-type basic

# Bearer token
opdscli catalog add mylib https://my-library.example.com/opds --auth-type bearer
```

### Search and download

```bash
opdscli search "don quixote"
opdscli download "Don Quixote"
opdscli download "Don Quixote" --format pdf --output ~/Books
```

### Browse latest additions

```bash
opdscli latest
opdscli latest --limit 50
```

## Guardrails

- Config lives at `~/.config/opdscli.yaml`. Do not edit it directly; use `opdscli catalog` subcommands.
- Credentials stored in config are plaintext. Never log or echo catalog config that may contain passwords or tokens.
- When downloading, respect the user's preferred format and output directory.
- If a search returns no results, suggest increasing `--depth` or checking the catalog URL.
- Use `--verbose` for debugging connection issues, `--quiet` when piping output.
