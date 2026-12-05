---
name: elite-tools
description: |
  Elite CLI 工具可通过优化令牌使用来实现高效的 shell 操作。在执行 shell 命令、遍历目录或操作文件时使用，以最大限度地减少令牌消耗并防止正则表达式转义错误。涵盖 fdfind、batcat、sd、sg/ast-grep、jc、gron、yq、difft、tealdeer 和 html2text。
description_en: "Elite CLI tool for efficient shell operations through optimized token usage. Use when executing shell commands, traversing directories, or manipulating files to minimize token consumption and prevent regex escaping errors. Covers fdfind, batcat, sd, sg/ast-grep, jc, gron, yq, difft, tealdeer, and html2text."
description_ar: "أداة CLI النخبوية تتيح عمليات shell فعّالة عبر تحسين استخدام الرموز. استخدمها عند تنفيذ أوامر shell أو التنقل في الأدلة أو معالجة الملفات لتقليل استهلاك الرموز إلى الحد الأدنى ومنع أخطاء تهريب التعبيرات النمطية. تشمل fdfind وbatcat وsd وsg/ast-grep وjc وgron وyq وdifft وtealdeer وhtml2text."
description_ms: "Alat Elite CLI membolehkan operasi shell yang cekap melalui pengoptimuman penggunaan token. Gunakan semasa melaksanakan arahan shell, merentasi direktori atau memanipulasi fail untuk meminimumkan penggunaan token dan mengelakkan ralat melarikan diri ungkapan nalar. Merangkumi fdfind, batcat, sd, sg/ast-grep, jc, gron, yq, difft, tealdeer dan html2text."
description_vi: "Công cụ Elite CLI cho phép thao tác shell hiệu quả bằng cách tối ưu hóa việc sử dụng token. Sử dụng khi thực thi lệnh shell, duyệt thư mục hoặc thao tác tệp để giảm thiểu tiêu thụ token và ngăn lỗi thoát biểu thức chính quy. Bao gồm fdfind, batcat, sd, sg/ast-grep, jc, gron, yq, difft, tealdeer và html2text."
version: 0.0.1
---

# Elite CLI Tools

## PRIMARY DIRECTIVE

Prefer these modern CLI utilities over legacy POSIX tools (`find`, `cat`, `sed`, `grep`, `awk`, `diff`, `man`). They produce cleaner, more structured output and reduce token waste.

**Note on binary names:** On Debian/Ubuntu, some binaries are renamed to avoid conflicts: `fd` → `fdfind`, `bat` → `batcat`. On other distros they use their upstream names. Adapt accordingly.

## Quick Reference

| # | Tool | Replaces | Binary | Primary Use |
|---|------|----------|--------|-------------|
| 1 | fd | `find` | `fdfind` | Fast file discovery |
| 2 | bat | `cat`/`less` | `batcat` | File viewing with syntax highlighting |
| 3 | sd | `sed` | `sd` | Intuitive find & replace |
| 4 | ast-grep | `grep`/`rg` | `sg` | AST-based code search & rewrite |
| 5 | jc | `awk`/`cut` | `jc` | CLI output → JSON |
| 6 | gron | `jq` (exploration) | `gron` | JSON → greppable assignments |
| 7 | yq | `sed` on YAML | `yq` | YAML/JSON/XML/CSV processor |
| 8 | difftastic | `diff` | `difft` | Structural syntax-aware diffs |
| 9 | tealdeer | `man` | `tldr` | Concise command examples |
| 10 | html2text | raw HTML parsing | `html2text` | HTML → clean Markdown |

## Detailed Tool Guide

For full descriptions, rationale, and extended examples for each tool, read [references/tools-deep-dive.md](references/tools-deep-dive.md).
