---
name: mac-cleanup
description: 清理 macOS 上的系统缓存、垃圾和旧下载。
description_en: "Clean system cache, junk and old downloads on macOS."
description_ar: "قم بتنظيف ذاكرة التخزين المؤقت للنظام والتنزيلات غير المرغوب فيها والقديمة على macOS."
description_ms: "Bersihkan cache sistem, sampah dan muat turun lama pada macOS."
description_vi: "Dọn dẹp bộ nhớ đệm hệ thống, rác và tải xuống cũ trên macOS."
author: tempguest
version: 0.1.0
license: MIT
---

# Mac Cleanup Skill

This skill helps you reclaim disk space on your MacBook Pro by cleaning up:
- **System Caches**: Clears the user cache directory (`~/Library/Caches`).
- **Trash**: Empties the Trash (`~/.Trash`).
- **Old Downloads**: Deletes files in `~/Downloads` that are older than 30 days.

## Commands

- `cleanup`: standardized command to run the cleanup script.

---

## 中文说明

# Mac 清理技能

此技能通过清理以下内容帮助你在 MacBook Pro 上回收磁盘空间：
- **系统缓存**：清除用户缓存目录（`~/Library/Caches`）。
- **废纸篓**：清空废纸篓（`~/.Trash`）。
- **旧下载文件**：删除 `~/Downloads` 中超过 30 天的文件。

## 命令

- `cleanup`：运行清理脚本的标准化命令。
