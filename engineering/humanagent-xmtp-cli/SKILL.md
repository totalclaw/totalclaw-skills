---
name: xmtp-cli
description: |
  运行 XMTP CLI 并编写脚本，以测试、调试 XMTP 对话、组和消息并与之交互。
  当用户需要来自 CLI 的 init、send、list、groups、debug、sync、permissions 或 content 命令时使用。
description_en: "Run XMTP CLI and write scripts to test, debug, and interact with XMTP conversations, groups, and messages. Use when the user needs init, send, list, groups, debug, sync, permissions, or content commands from CLI."
description_ar: "تشغيل XMTP CLI وكتابة سكريبتات لاختبار وتصحيح والتفاعل مع محادثات ومجموعات ورسائل XMTP. يُستخدم عندما يحتاج المستخدم إلى أوامر init أو send أو list أو groups أو debug أو sync أو permissions أو content من CLI."
description_ms: "Jalankan CLI XMTP dan tulis skrip untuk menguji, menyahpepijat dan berinteraksi dengan Sembang, kumpulan dan mesej XMTP. Gunakan apabila pengguna memerlukan arahan init, send, list, groups, debug, sync, permissions atau content daripada CLI."
description_vi: "Chạy XMTP CLI và viết script để kiểm thử, gỡ lỗi và tương tác với XMTP Trò chuyện, nhóm và tin nhắn. Dùng khi người dùng cần các lệnh init, send, list, groups, debug, sync, permissions hoặc content từ CLI."
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# XMTP CLI

Use the `xmtp` command to test, debug, and interact with XMTP conversations, groups, and messages from the command line. This skill is the entry point; use the sub-skills below for specific CLI tasks.

## When to apply

- Testing or debugging XMTP from the command line
- Sending messages or creating and managing groups
- Listing or finding conversations, members, and messages
- Syncing conversations and messages
- Managing group permissions
- Demonstrating content types (text, markdown, attachment, transaction, deeplink, miniapp)

## Sub-skills

| Sub-skill | Use when |
|-----------|----------|
| **setup** | Initialize CLI and configure env (init, env variables) |
| **groups** | Create DM or group, update group metadata |
| **send** | Send messages to address or group |
| **list** | List conversations, members, messages; find by address or inbox |
| **debug** | Get info, resolve address, inspect inbox |
| **sync** | Sync conversations or sync all |
| **permissions** | List/info group permissions, update permissions |
| **content** | Demo text, markdown, attachment, transaction, deeplink, miniapp |
| **debugging** | Enable CLI debug logging (XMTP_FORCE_DEBUG env) |

## How to use

1. Pick the sub-skill that matches the task (e.g. send message → **send**).
2. Read that sub-skill’s `SKILL.md` and its `rules/` for step-by-step guidance.

## Install

```bash
npm install -g @xmtp/cli
# or
pnpm add -g @xmtp/cli
# or
yarn global add @xmtp/cli
```

## Run without install

```bash
npx @xmtp/cli <command> <arguments>
# or pnpx / yarn dlx
```

## Help

```bash
xmtp --help
xmtp <command> --help
```

Full documentation: [docs.xmtp.org](https://docs.xmtp.org)
