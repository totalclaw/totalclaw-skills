---
name: bring-recipes
description: "当用户想要浏览 Bring! 的食谱灵感时使用！购物应用程序。用于发现食谱、查看食谱详细信息（名称、作者、类型、图像）或按标签过滤。注意 - 不能进口成分（API 限制）。"
description_en: "Used when users want to browse recipe inspiration from Bring! Shopping app. Use to discover recipes, view recipe details (name, author, type, image) or filter by tags. NOTE - Ingredients cannot be imported (API restriction)."
description_ar: "يُستخدم عندما يرغب المستخدمون في تصفح الوصفة الملهمة من Bring! تطبيق التسوق. استخدمه لاكتشاف الوصفات وعرض تفاصيل الوصفة (الاسم والمؤلف والنوع والصورة) أو التصفية حسب العلامات. ملاحظة - لا يمكن استيراد المكونات (تقييد API)."
description_ms: "Apabila pengguna ingin melayari inspirasi resipi dalam aplikasi beli-belah Bring!. Digunakan untuk menemui resipi, melihat butiran resipi (nama, pengarang, jenis, imej) atau menapis mengikut tag. Nota - bahan tidak boleh diimport (had API)."
description_vi: "Dùng khi người dùng muốn khám phá cảm hứng công thức nấu ăn trong ứng dụng mua sắm Bring!. Dùng để khám phá công thức, xem chi tiết công thức (tên, tác giả, loại, hình ảnh) hoặc lọc theo thẻ. Lưu ý - không thể nhập nguyên liệu (giới hạn API)."

---

# Bring! Recipe Browser CLI

## Overview

CLI for browsing Bring! recipe inspirations. **Browse-only tool** - the Bring! Inspirations API does not provide ingredient lists.

## When to Use

**Use this skill when:**
- User wants to discover Bring! recipes
- Browsing recipe inspirations
- Viewing recipe metadata (names, authors, types, images, links)
- Filtering recipes by tags (all, mine)
- Need JSON output of recipes for scripting

**Don't use when:**
- User wants to add ingredients to shopping list (API limitation)
- Managing shopping lists directly
- Need full recipe details with ingredients

## Quick Reference

| Command | Purpose |
|---------|---------|
| `bring-recipes list` | Browse recipe inspirations (default) |
| `bring-recipes filters` | Show available filter tags |
| `bring-recipes list --filter mine` | Show your personal recipes |
| `bring-recipes list --json` | JSON output for scripting |

**Environment variables:**
```bash
export BRING_EMAIL="your@email.com"
export BRING_PASSWORD="yourpassword"
```

## Installation

```bash
cd skills/bring-recipes
npm install
```

## Common Workflows

**Browse all recipes:**
```bash
node index.js list --limit 10
```

**Filter your recipes:**
```bash
node index.js list --filter mine
```

**Get JSON for scripting:**
```bash
node index.js list --json | jq -r '.[] | .content.name'
```

**Check available filters:**
```bash
node index.js filters
```

## Flags Reference

| Flag | Description |
|------|-------------|
| `-f, --filter <tags>` | Filter tags: all, mine |
| `--limit <n>` | Max recipes (default: 10) |
| `--json` | JSON output |
| `--no-color` | Disable colors |
| `-q, --quiet` | Minimal output |
| `-v, --verbose` | Debug output |

## API Limitations

⚠️ **Critical:** The Bring! `getInspirations()` API returns only metadata:
- ✅ Recipe names, authors, types
- ✅ Images, links, tags, like counts
- ❌ **Ingredient lists** (not provided)

This is a Bring! API limitation, not a CLI bug. The CLI is designed for **browsing and discovering** recipes only.

## Recipe Types

- **TEMPLATE** - Bring! templates (e.g., "Sunday Brunch")
- **RECIPE** - Parsed recipes from partners
- **POST** - Promotional content

## Common Mistakes

**Expecting ingredients:**
The API does not provide ingredient lists. Use the CLI for discovery, then manually add items.

**Looking for seasonal filters:**
The API has no seasonal tags. Only "all" and "mine" filters are available.

**Assuming all recipes have names:**
POST types may be "Untitled Recipe" - this is normal API behavior.

## Implementation Notes

- Uses `node-bring-api` v2.0.2+ with `getInspirations()` API
- Requires Node.js 18.0.0+
- No seasonal filtering (API limitation)
- Browse-only functionality
- JSON mode available for automation

## Real-World Use

- **Recipe discovery:** Browse what's available in Bring!
- **Inspiration browsing:** See trending recipes and templates
- **Personal collection:** Filter your saved recipes
- **Integration:** JSON output for external tools
