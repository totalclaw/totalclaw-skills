---
name: js-eyes
description: AI 代理的浏览器自动化 — 通过 WebSocket 控制选项卡、提取内容、执行脚本和管理 cookie。
description_en: "Browser automation for AI agents — control tabs, extract content, execute scripts, and manage cookies via WebSocket."
description_ar: "أتمتة المتصفح لوكلاء الذكاء الاصطناعي - التحكم في علامات التبويب واستخراج المحتوى وتنفيذ البرامج النصية وإدارة ملفات تعريف الارتباط عبر WebSocket."
description_ms: "Automasi pelayar untuk ejen AI — kawal tab, ekstrak kandungan, laksanakan skrip dan urus kuki melalui WebSocket."
description_vi: "Tự động hóa trình duyệt cho tác nhân AI — điều khiển tab, trích xuất nội dung, thực thi script và quản lý cookie qua WebSocket."
version: 1.4.3
metadata:
  openclaw:
    emoji: "\U0001F441"
    homepage: https://github.com/imjszhang/js-eyes
    os:
      - windows
      - macos
      - linux
    requires:
      bins:
        - node
    install:
      - kind: node
        package: ws
        bins: []
---

# JS Eyes

Browser extension + WebSocket server that gives AI agents full browser automation capabilities.

## What it does

JS Eyes connects a browser extension (Chrome / Edge / Firefox) to an AI agent framework via WebSocket, enabling the agent to:

- List and manage browser tabs
- Open URLs and navigate pages
- Extract full HTML content from any tab
- Execute arbitrary JavaScript in page context
- Read cookies for any domain
- Monitor connected browser clients

## Architecture

```
Browser Extension  <── WebSocket ──>  JS-Eyes Server  <── WebSocket ──>  AI Agent (OpenClaw)
 (Chrome/Edge/FF)                     (Node.js)                         (Plugin: index.mjs)
```

The browser extension runs in the user's browser and maintains a persistent WebSocket connection to the JS-Eyes server. The OpenClaw plugin connects to the same server and exposes 7 AI tools + a background service + CLI commands.

## Provided AI Tools

| Tool | Description |
|------|-------------|
| `js_eyes_get_tabs` | List all open browser tabs with ID, URL, title |
| `js_eyes_list_clients` | List connected browser extension clients |
| `js_eyes_open_url` | Open a URL in new or existing tab |
| `js_eyes_close_tab` | Close a tab by ID |
| `js_eyes_get_html` | Get full HTML content of a tab |
| `js_eyes_execute_script` | Run JavaScript in a tab and return result |
| `js_eyes_get_cookies` | Get all cookies for a tab's domain |

## CLI Commands

```
openclaw js-eyes status          # Server connection status
openclaw js-eyes tabs            # List all browser tabs
openclaw js-eyes server start    # Start the built-in server
openclaw js-eyes server stop     # Stop the built-in server
```

## Skill Bundle Structure

This skill bundle is published from the repository root and contains all files required to run the OpenClaw plugin:

```
js-eyes/
├── SKILL.md                        ← Skill entry point (this file)
├── package.json                    ← Root package — declares ws dependency
├── LICENSE
├── openclaw-plugin/
│   ├── openclaw.plugin.json        ← Plugin manifest (ID, config schema, UI hints)
│   ├── package.json                ← ESM module descriptor, declares entry point
│   └── index.mjs                   ← Plugin logic — registers 7 AI tools, 1 service, CLI
├── server/
│   ├── index.js                    ← HTTP + WebSocket server
│   ├── ws-handler.js               ← Connection and message handling
│   └── package.json
└── clients/
    └── js-eyes-client.js           ← Node.js client SDK for browser automation
```

> `openclaw-plugin/index.mjs` imports from `../server/` and `../clients/` via relative paths, so the directory layout above must be preserved — `openclaw-plugin/` cannot be used in isolation.

## Prerequisites

- **Node.js** >= 16
- **A supported browser**: Chrome 88+ / Edge 88+ / Firefox 58+

## Deploy to .openclaw

Install the skill via ClawHub:

```bash
clawhub install js-eyes
```

ClawHub installs into `./skills` under your current working directory (or your configured OpenClaw workspace). The bundle is self-contained — it includes the plugin, WebSocket server, and client SDK.

**1. Install Node.js dependencies** — the `ws` package is required at runtime:

```bash
cd ./skills/js-eyes   # from the dir where you ran clawhub install; or ~/.openclaw/skills/js-eyes if using legacy sync
npm install
```

> Run `npm install` if `ws` was not auto-installed via the Skills UI.

**2. Register the plugin** in `~/.openclaw/openclaw.json`. The path must point to the `openclaw-plugin` subdirectory inside the skill, **not** the skill root:

| Install method | `<SKILL_ROOT>` | Plugin path for `plugins.load.paths` |
|----------------|----------------|--------------------------------------|
| ClawHub (workspace) | `./skills/js-eyes` or `$WORKSPACE/skills/js-eyes` | `./skills/js-eyes/openclaw-plugin` (use absolute path if needed) |
| ClawHub (legacy sync) | `~/.openclaw/skills/js-eyes` | `~/.openclaw/skills/js-eyes/openclaw-plugin` |

Example config (replace the path with your actual install location — use `pwd` after `cd` into the skill to get the absolute path). If you already have other plugins, **append** this path to the existing `paths` array:

```json
{
  "plugins": {
    "load": {
      "paths": ["/path/to/skills/js-eyes/openclaw-plugin"]
    },
    "entries": {
      "js-eyes": {
        "enabled": true,
        "config": {
          "serverPort": 18080,
          "autoStartServer": true
        }
      }
    }
  }
}
```

> **Path note**: `index.mjs` imports from `../server/` and `../clients/` relative to itself, so the bundle directory layout must be preserved. Point `paths` at the `openclaw-plugin` subdirectory only.

**3. Restart OpenClaw** to load the plugin.

> **For developers**: clone the [full repository](https://github.com/imjszhang/js-eyes) and point `plugins.load.paths` to the `openclaw-plugin` directory inside your clone.

## Browser Extension Setup

The plugin talks to browsers through the JS Eyes extension. Install it separately (independent of ClawHub):

1. Download from [GitHub Releases](https://github.com/imjszhang/js-eyes/releases/latest):
   - **Chrome / Edge**: `js-eyes-chrome-vX.Y.Z.zip` — open `chrome://extensions/` (or `edge://extensions/`), enable Developer mode, click "Load unpacked", select the extracted folder
   - **Firefox**: `js-eyes-firefox-vX.Y.Z.xpi` — drag and drop into the browser window

2. Click the JS Eyes extension icon in the toolbar, enter `http://localhost:18080` as the server address, click **Connect** — the status should turn green.

## Verify

Run the CLI command to confirm everything is working:

```bash
openclaw js-eyes status
```

Expected output:

```
=== JS-Eyes Server Status ===
  Uptime: ...s
  Browser extensions: 1
  Automation clients: ...
```

You can also ask the AI agent to list your browser tabs — it should invoke `js_eyes_get_tabs` and return the tab list.

## Plugin Configuration

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `serverHost` | string | `"localhost"` | Server listen address |
| `serverPort` | number | `18080` | Server port (must match extension config) |
| `autoStartServer` | boolean | `true` | Auto-start server when plugin loads |
| `requestTimeout` | number | `60` | Per-request timeout in seconds |

## Troubleshooting

| Symptom | Cause | Fix |
|---------|-------|-----|
| Extension shows "Disconnected" | Server not running | Check `openclaw js-eyes status`; ensure `autoStartServer` is `true` |
| `js_eyes_get_tabs` returns empty | No extension connected | Click extension icon, verify address is correct, click Connect |
| `Cannot find module 'ws'` | Dependencies not installed | Run `npm install` in the skill root (where `package.json` declares `ws`) |
| Tools not appearing in OpenClaw | Plugin path wrong or not enabled | Ensure `plugins.load.paths` points to the `openclaw-plugin` subdirectory, not the skill root |
| Plugin path not found (Windows) | Path format | Use forward slashes in JSON, e.g. `C:/Users/you/skills/js-eyes/openclaw-plugin` |

## Links

- Source: <https://github.com/imjszhang/js-eyes>
- Releases: <https://github.com/imjszhang/js-eyes/releases>
- ClawHub: <https://clawhub.ai/skills/js-eyes>
- Author: [@imjszhang](https://x.com/imjszhang)
- License: MIT

---

## 中文说明

# JS Eyes

浏览器扩展 + WebSocket 服务器，为 AI 代理提供完整的浏览器自动化能力。

## 功能简介

JS Eyes 通过 WebSocket 将浏览器扩展（Chrome / Edge / Firefox）连接到 AI 代理框架，使代理能够：

- 列出和管理浏览器标签页
- 打开 URL 和导航页面
- 从任何标签页提取完整的 HTML 内容
- 在页面上下文中执行任意 JavaScript
- 读取任何域的 cookie
- 监控已连接的浏览器客户端

## 架构

```
Browser Extension  <── WebSocket ──>  JS-Eyes Server  <── WebSocket ──>  AI Agent (OpenClaw)
 (Chrome/Edge/FF)                     (Node.js)                         (Plugin: index.mjs)
```

浏览器扩展运行在用户的浏览器中，并与 JS-Eyes 服务器维持一个持久的 WebSocket 连接。OpenClaw 插件连接到同一服务器，并暴露 7 个 AI 工具 + 一个后台服务 + CLI 命令。

## 提供的 AI 工具

| 工具 | 描述 |
|------|------|
| `js_eyes_get_tabs` | 列出所有打开的浏览器标签页，含 ID、URL、标题 |
| `js_eyes_list_clients` | 列出已连接的浏览器扩展客户端 |
| `js_eyes_open_url` | 在新标签页或现有标签页中打开 URL |
| `js_eyes_close_tab` | 按 ID 关闭标签页 |
| `js_eyes_get_html` | 获取标签页的完整 HTML 内容 |
| `js_eyes_execute_script` | 在标签页中运行 JavaScript 并返回结果 |
| `js_eyes_get_cookies` | 获取标签页所属域的所有 cookie |

## CLI 命令

```
openclaw js-eyes status          # Server connection status
openclaw js-eyes tabs            # List all browser tabs
openclaw js-eyes server start    # Start the built-in server
openclaw js-eyes server stop     # Stop the built-in server
```

## 技能包结构

此技能包从仓库根目录发布，包含运行 OpenClaw 插件所需的所有文件：

```
js-eyes/
├── SKILL.md                        ← Skill entry point (this file)
├── package.json                    ← Root package — declares ws dependency
├── LICENSE
├── openclaw-plugin/
│   ├── openclaw.plugin.json        ← Plugin manifest (ID, config schema, UI hints)
│   ├── package.json                ← ESM module descriptor, declares entry point
│   └── index.mjs                   ← Plugin logic — registers 7 AI tools, 1 service, CLI
├── server/
│   ├── index.js                    ← HTTP + WebSocket server
│   ├── ws-handler.js               ← Connection and message handling
│   └── package.json
└── clients/
    └── js-eyes-client.js           ← Node.js client SDK for browser automation
```

> `openclaw-plugin/index.mjs` 通过相对路径从 `../server/` 和 `../clients/` 导入，因此必须保留上述目录布局——`openclaw-plugin/` 不能单独使用。

## 前置条件

- **Node.js** >= 16
- **支持的浏览器**：Chrome 88+ / Edge 88+ / Firefox 58+

## 部署到 .openclaw

通过 ClawHub 安装技能：

```bash
clawhub install js-eyes
```

ClawHub 会安装到当前工作目录下的 `./skills`（或你配置的 OpenClaw 工作区）。该技能包是自包含的——它包含插件、WebSocket 服务器和客户端 SDK。

**1. 安装 Node.js 依赖**——运行时需要 `ws` 包：

```bash
cd ./skills/js-eyes   # from the dir where you ran clawhub install; or ~/.openclaw/skills/js-eyes if using legacy sync
npm install
```

> 如果 `ws` 没有通过 Skills UI 自动安装，请运行 `npm install`。

**2. 在 `~/.openclaw/openclaw.json` 中注册插件**。路径必须指向技能内部的 `openclaw-plugin` 子目录，**而非**技能根目录：

| 安装方式 | `<SKILL_ROOT>` | `plugins.load.paths` 的插件路径 |
|----------------|----------------|--------------------------------------|
| ClawHub（工作区） | `./skills/js-eyes` 或 `$WORKSPACE/skills/js-eyes` | `./skills/js-eyes/openclaw-plugin`（如有需要请使用绝对路径） |
| ClawHub（旧版同步） | `~/.openclaw/skills/js-eyes` | `~/.openclaw/skills/js-eyes/openclaw-plugin` |

配置示例（请将路径替换为你的实际安装位置——`cd` 进入技能目录后使用 `pwd` 获取绝对路径）。如果你已有其他插件，请将此路径**追加**到现有的 `paths` 数组中：

```json
{
  "plugins": {
    "load": {
      "paths": ["/path/to/skills/js-eyes/openclaw-plugin"]
    },
    "entries": {
      "js-eyes": {
        "enabled": true,
        "config": {
          "serverPort": 18080,
          "autoStartServer": true
        }
      }
    }
  }
}
```

> **路径说明**：`index.mjs` 相对于自身从 `../server/` 和 `../clients/` 导入，因此必须保留技能包目录布局。仅将 `paths` 指向 `openclaw-plugin` 子目录。

**3. 重启 OpenClaw** 以加载插件。

> **面向开发者**：克隆[完整仓库](https://github.com/imjszhang/js-eyes)，并将 `plugins.load.paths` 指向你克隆副本内的 `openclaw-plugin` 目录。

## 浏览器扩展设置

插件通过 JS Eyes 扩展与浏览器通信。请单独安装它（独立于 ClawHub）：

1. 从 [GitHub Releases](https://github.com/imjszhang/js-eyes/releases/latest) 下载：
   - **Chrome / Edge**：`js-eyes-chrome-vX.Y.Z.zip` —— 打开 `chrome://extensions/`（或 `edge://extensions/`），启用开发者模式，点击 "Load unpacked"，选择解压后的文件夹
   - **Firefox**：`js-eyes-firefox-vX.Y.Z.xpi` —— 拖放到浏览器窗口中

2. 点击工具栏中的 JS Eyes 扩展图标，输入 `http://localhost:18080` 作为服务器地址，点击 **Connect**——状态应变为绿色。

## 验证

运行 CLI 命令确认一切正常：

```bash
openclaw js-eyes status
```

预期输出：

```
=== JS-Eyes Server Status ===
  Uptime: ...s
  Browser extensions: 1
  Automation clients: ...
```

你也可以要求 AI 代理列出你的浏览器标签页——它应调用 `js_eyes_get_tabs` 并返回标签页列表。

## 插件配置

| 选项 | 类型 | 默认值 | 描述 |
|--------|------|---------|-------------|
| `serverHost` | string | `"localhost"` | 服务器监听地址 |
| `serverPort` | number | `18080` | 服务器端口（必须与扩展配置匹配） |
| `autoStartServer` | boolean | `true` | 插件加载时自动启动服务器 |
| `requestTimeout` | number | `60` | 每个请求的超时时间（秒） |

## 故障排查

| 症状 | 原因 | 修复 |
|---------|-------|-----|
| 扩展显示 "Disconnected" | 服务器未运行 | 检查 `openclaw js-eyes status`；确保 `autoStartServer` 为 `true` |
| `js_eyes_get_tabs` 返回空 | 没有连接的扩展 | 点击扩展图标，确认地址正确，点击 Connect |
| `Cannot find module 'ws'` | 依赖未安装 | 在技能根目录（`package.json` 声明 `ws` 的位置）运行 `npm install` |
| 工具未出现在 OpenClaw 中 | 插件路径错误或未启用 | 确保 `plugins.load.paths` 指向 `openclaw-plugin` 子目录，而非技能根目录 |
| 找不到插件路径（Windows） | 路径格式 | 在 JSON 中使用正斜杠，例如 `C:/Users/you/skills/js-eyes/openclaw-plugin` |

## 链接

- 源代码：<https://github.com/imjszhang/js-eyes>
- 发布版本：<https://github.com/imjszhang/js-eyes/releases>
- ClawHub：<https://clawhub.ai/skills/js-eyes>
- 作者：[@imjszhang](https://x.com/imjszhang)
- 许可证：MIT
