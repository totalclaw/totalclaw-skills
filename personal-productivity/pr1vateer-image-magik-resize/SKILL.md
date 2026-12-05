---
name: resize-magic
version: 0.1.0
author: Stenkil <you@example.com>
description: 使用 ImageMagick (CLI) 调整图像大小。入口点是一个 Bash 脚本。
description_en: "Resize images using ImageMagick (CLI). The entry point is a Bash script."
description_ar: "تغيير حجم الصور باستخدام ImageMagick (CLI). نقطة الدخول هي نص Bash."
description_ms: "Ubah saiz imej dengan ImageMagick (CLI). Titik masuk ialah skrip Bash."
description_vi: "Thay đổi kích thước ảnh với ImageMagick (CLI). Điểm vào là một script Bash."
entrypoint: scripts/resize.sh
metadata: { "openclaw": { "emoji": "🖼️", "requires": { "bins": ["bash"], "anyBins": ["magick","convert"] }, "install": [ { "id": "brew", "kind": "brew", "formula": "imagemagick", "bins": ["magick","convert"], "label": "Install ImageMagick (brew)" } ] } }
user-invocable: true
command-dispatch: tool
command-tool: resize
commands:
  - name: resize
    usage: resize <input-path> <geometry> [output-path]
    description: |
      Resize an image using ImageMagick.
      Geometry examples:
        - 800x        -> width 800, preserve aspect ratio
        - 800x600     -> exact geometry (may change aspect)
        - 50%         -> scale to 50% of original
        - 800x800\>   -> resize only if larger than 800x800
---
## Overview

This skill provides a single executable script `scripts/resize.sh` that the agent (or the `openclaw` CLI) can call to resize an image with ImageMagick.

## Installation (manual)
Copy the folder into your OpenClaw skills directory, e.g.:

```bash
cp -r resize-magic ~/.openclaw/skills/resize-magic

# or install via CLI if available
openclaw skill install ./resize-magic
```

---

## 中文说明

## 概述

本技能提供了一个可执行脚本 `scripts/resize.sh`，agent（或 `openclaw` CLI）可以调用它来使用 ImageMagick 调整图像大小。

## 安装（手动）

将该文件夹复制到你的 OpenClaw 技能目录，例如：

```bash
cp -r resize-magic ~/.openclaw/skills/resize-magic

# or install via CLI if available
openclaw skill install ./resize-magic
```