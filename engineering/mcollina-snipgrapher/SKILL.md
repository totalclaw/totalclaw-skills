---
name: snipgrapher
description: 配置并使用 snipgrapher 生成精美的代码片段图像
description_en: "Configure and use snipgrapher to generate beautiful code snippet images"
description_ar: "قم بتكوين واستخدام snipgrapher لإنشاء صور جميلة لمقتطفات التعليمات البرمجية"
description_ms: "Konfigurasikan dan gunakan snipgrapher untuk menghasilkan imej coretan kod yang cantik"
description_vi: "Cấu hình và sử dụng snipgrapher để tạo hình ảnh đoạn mã đẹp mắt"
metadata:
  tags: snipgrapher, snippets, images, svg, png, webp, cli
---

## When to use

Use this skill when you need to:
- Generate image snippets from source code
- Configure reusable snippet rendering defaults
- Batch-render snippet assets for docs, social posts, or changelogs
- Use published `snipgrapher` from npm to generate snippet images

## How to use

Read these rule files in order:

- [rules/setup-and-configuration.md](rules/setup-and-configuration.md) - Install, select executable, initialize config, and define profiles
- [rules/rendering-workflows.md](rules/rendering-workflows.md) - Render single snippets, batch jobs, watch mode, and output practices

## Core principles

- **Configure first**: establish a project config before repeated renders
- **Reproducible output**: prefer named profiles and explicit output paths
- **Portable commands**: use command patterns that work with installed binaries and `npx`
- **Automation-friendly**: rely on CLI flags/config/env precedence intentionally
