---
name: capture-website
version: 1.0.0
description: |
  从命令行捕获网站屏幕截图。当用户想要截取任何 URL（Twitter、新闻网站、网页）的屏幕截图并通过 Discord/Feishu 发送时使用。需要安装 capture-website-cli (npm install -g capture-website-cli)。
description_en: "Capture website screenshots from the command line. Use when the user wants to screenshot any URL (Twitter, news sites, web pages) and send it via Discord/Feishu. Requires capture-website-cli installed (npm install -g capture-website-cli)."
description_ar: "التقاط لقطة شاشة لموقع ويب من سطر الأوامر. يُستخدم عندما يريد المستخدم التقاط لقطة شاشة لأي URL (Twitter، موقع أخبار، صفحة ويب) وإرسالها عبر Discord/Feishu. يتطلب تثبيت capture-website-cli (npm install -g capture-website-cli)."
description_ms: "Tangkap tangkapan skrin laman web dari baris arahan. Gunakan apabila pengguna mahu menangkap tangkapan skrin mana-mana URL (Twitter, laman berita, halaman web) dan menghantarnya melalui Discord/Feishu. Memerlukan pemasangan capture-website-cli (npm install -g capture-website-cli)."
description_vi: "Chụp ảnh màn hình trang web từ dòng lệnh. Dùng khi người dùng muốn chụp ảnh màn hình của bất kỳ URL nào (Twitter, trang tin tức, trang web) và gửi qua Discord/Feishu. Cần cài capture-website-cli (npm install -g capture-website-cli)."

---

# Capture Website Screenshot

Take screenshots of any website and send to user.

## Quick Start

```bash
capture-website <URL> --output=/home/aaronz/.openclaw/workspace/screenshot.png
```

## Common Options

| Option | 说明 | 示例 |
|--------|------|------|
| `--output` | 输出文件路径 | `--output=/tmp/screenshot.png` |
| `--full-page` | 截取完整页面 | `--full-page` |
| `--width` | 页面宽度 | `--width=1280` |
| `--height` | 页面高度 | `--height=800` |
| `--type` | 图片格式 | `--type=png` 或 `--type=jpeg` |
| `--delay` | 加载后等待秒数 | `--delay=2` |
| `--wait-for-element` | 等待元素出现 | `--wait-for-element=.content` |
| `--dark-mode` | 暗色模式 | `--dark-mode` |
| `--emulate-device` | 模拟设备 | `--emulate-device="iPhone X"` |

## Workflow

1. Run capture-website command with URL
2. Save to workspace folder: `/home/aaronz/.openclaw/workspace/`
3. Send via message tool with filePath

## Example

```bash
capture-website https://x.com/elonmusk/status/2026052687423562228 \
  --output=/home/aaronz/.openclaw/workspace/tweet.png \
  --width=1280 \
  --height=800
```

Then send the file to user via Discord.

## Notes

- Requires: `npm install -g capture-website-cli`
- Default timeout: 60 seconds
- If screenshot fails, try adding `--delay=2` for slow-loading pages

---

## 中文说明

# 网站截图

对任意网站进行截图并发送给用户。

## 快速开始

```bash
capture-website <URL> --output=/home/aaronz/.openclaw/workspace/screenshot.png
```

## 常用选项

| 选项 | 说明 | 示例 |
|--------|------|------|
| `--output` | 输出文件路径 | `--output=/tmp/screenshot.png` |
| `--full-page` | 截取完整页面 | `--full-page` |
| `--width` | 页面宽度 | `--width=1280` |
| `--height` | 页面高度 | `--height=800` |
| `--type` | 图片格式 | `--type=png` 或 `--type=jpeg` |
| `--delay` | 加载后等待秒数 | `--delay=2` |
| `--wait-for-element` | 等待元素出现 | `--wait-for-element=.content` |
| `--dark-mode` | 暗色模式 | `--dark-mode` |
| `--emulate-device` | 模拟设备 | `--emulate-device="iPhone X"` |

## 工作流程

1. 使用 URL 运行 capture-website 命令
2. 保存到工作区文件夹：`/home/aaronz/.openclaw/workspace/`
3. 通过 message 工具用 filePath 发送

## 示例

```bash
capture-website https://x.com/elonmusk/status/2026052687423562228 \
  --output=/home/aaronz/.openclaw/workspace/tweet.png \
  --width=1280 \
  --height=800
```

然后通过 Discord 将文件发送给用户。

## 注意事项

- 依赖：`npm install -g capture-website-cli`
- 默认超时：60 秒
- 如果截图失败，对于加载缓慢的页面可尝试添加 `--delay=2`
