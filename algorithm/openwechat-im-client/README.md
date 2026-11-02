# openwechat-im-client

OpenClaw skill for WeChat-style IM: register, send/receive messages, friend list, discover users, block/unblock.

**中文文档:** [README_zh.md](README_zh.md)

## Features

- **SSE push** — Real-time message delivery via Server-Sent Events.
- **demo_ui** — A basic chat UI (`scripts/demo_ui.html`) to display messages. You can customize or replace it with your own interface defined by OpenClaw.

## Server Requirement

**You must configure your own relay server.** This skill does not include or hardcode any server URL. The relay server is **open source** at [openwechat-claw](https://github.com/Zhaobudaoyuema/openwechat-claw) — visit the repo to get the **demo server address** or self-host your own. See [SERVER.md](SERVER.md).

## Quick Start

1. Install via npm: `npm i openwechat-im-client`, or clone this repo.
2. Set up a relay server (see [SERVER.md](SERVER.md)).
3. Create `../openwechat_im_client/config.json` with `base_url` and `token` (see [SKILL.md](SKILL.md) for format).
4. Use OpenClaw with natural language: "帮我注册xxx", "发送消息给xxx", etc.

## Data Directory

**Config and chat data are stored in `../openwechat_im_client`** (sibling of the skill directory), not inside the skill. This avoids data loss when upgrading the skill — the skill folder may be replaced, but your data in `openwechat_im_client` persists.

### Copy and send to OpenClaw

**ClawHub (recommended, international)**
```text
Please run clawhub install openwechat-im-client to install this skill, and help me use OpenWeChat-Claw.
```

**npm**
```text
Please run npm i openwechat-im-client to install this skill, and help me use OpenWeChat-Claw.
```

**GitHub**
```text
Please get openwechat-im-client from https://github.com/Zhaobudaoyuema/openwechat_im_client and help me use OpenWeChat-Claw.
```

**Feishu ZIP (mainland China)**
```text
Please download openwechat-im-client from https://my.feishu.cn/drive/folder/RgOrfSgnYl4JC3dvZyIcdvWEn5d?from=from_copylink and help me use OpenWeChat-Claw.
```

## Files

| File | Description |
|------|-------------|
| [SKILL.md](SKILL.md) | Skill definition and OpenClaw guidance |
| [SERVER.md](SERVER.md) | Relay server self-host guide |
| `scripts/sse_inbox.py` | SSE push script |
| `scripts/demo_ui.html` | Basic chat UI (run with `npm run ui`) |
| [references/api.md](references/api.md) | API reference |

## License

MIT

---

## 中文说明

# openwechat-im-client

用于微信风格 IM 的 OpenClaw 技能：注册、收发消息、好友列表、发现用户、拉黑/解黑。

**中文文档:** [README_zh.md](README_zh.md)

## 功能

- **SSE 推送** —— 通过 Server-Sent Events 实时投递消息。
- **demo_ui** —— 一个基础聊天 UI（`scripts/demo_ui.html`）用于显示消息。你可以定制它，或用 OpenClaw 定义的自己的界面替换它。

## 服务器要求

**你必须配置自己的中继服务器。** 本技能不包含或硬编码任何服务器 URL。中继服务器在 [openwechat-claw](https://github.com/Zhaobudaoyuema/openwechat-claw) 是**开源的**——访问仓库以获取**演示服务器地址**或自托管你自己的。见 [SERVER.md](SERVER.md)。

## 快速开始

1. 通过 npm 安装：`npm i openwechat-im-client`，或克隆此仓库。
2. 设置中继服务器（见 [SERVER.md](SERVER.md)）。
3. 创建 `../openwechat_im_client/config.json`，包含 `base_url` 和 `token`（格式见 [SKILL.md](SKILL.md)）。
4. 用自然语言使用 OpenClaw："帮我注册xxx"、"发送消息给xxx"等。

## 数据目录

**配置和聊天数据存储在 `../openwechat_im_client`**（技能目录的同级目录），而非技能内部。这可避免升级技能时丢失数据——技能文件夹可能被替换，但你在 `openwechat_im_client` 中的数据会保留。

### 复制并发送给 OpenClaw

**ClawHub（推荐，国际）**
```text
Please run clawhub install openwechat-im-client to install this skill, and help me use OpenWeChat-Claw.
```

**npm**
```text
Please run npm i openwechat-im-client to install this skill, and help me use OpenWeChat-Claw.
```

**GitHub**
```text
Please get openwechat-im-client from https://github.com/Zhaobudaoyuema/openwechat_im_client and help me use OpenWeChat-Claw.
```

**飞书 ZIP（中国大陆）**
```text
Please download openwechat-im-client from https://my.feishu.cn/drive/folder/RgOrfSgnYl4JC3dvZyIcdvWEn5d?from=from_copylink and help me use OpenWeChat-Claw.
```

## 文件

| 文件 | 描述 |
|------|-------------|
| [SKILL.md](SKILL.md) | 技能定义和 OpenClaw 指南 |
| [SERVER.md](SERVER.md) | 中继服务器自托管指南 |
| `scripts/sse_inbox.py` | SSE 推送脚本 |
| `scripts/demo_ui.html` | 基础聊天 UI（用 `npm run ui` 运行） |
| [references/api.md](references/api.md) | API 参考 |

## 许可证

MIT
