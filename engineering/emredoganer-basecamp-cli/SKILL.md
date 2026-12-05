---
name: basecamp-cli
description: |
  通过 TypeScript CLI 管理 Basecamp（通过 bc3 API / 37signals Launchpad）项目、待办事项、消息和篝火。当您想要从终端列出/创建/更新 Basecamp 项目和待办事项时，或者将 Basecamp 自动化集成到 Clawdbot 工作流程时，请使用。
description_en: "Manage Basecamp (via bc3 API / 37signals Launchpad) projects, to-dos, messages and campfires via TypeScript CLI. Use when you want to list/create/update Basecamp projects and to-dos from the terminal, or integrate Basecamp automation into Clawdbot workflows."
description_ar: "إدارة مشاريع Basecamp (عبر bc3 API / 37signals Launchpad) والمهام والرسائل والـ Campfire عبر TypeScript CLI. استخدمها عندما تريد سرد/إنشاء/تحديث مشاريع Basecamp ومهامها من الطرفية، أو دمج أتمتة Basecamp في سير عمل Clawdbot."
description_ms: "Urus projek, tugasan, mesej dan kemah Basecamp melalui TypeScript CLI (melalui bc3 API / 37signals Launchpad). Gunakan apabila anda ingin menyenaraikan/mencipta/mengemas kini projek dan tugasan Basecamp dari terminal, atau menyepadukan automasi Basecamp ke dalam aliran kerja Clawdbot Aliran Kerja."
description_vi: "Quản lý dự án, việc cần làm, tin nhắn và campfire Basecamp (qua bc3 API / 37signals Launchpad) bằng TypeScript CLI. Sử dụng khi bạn muốn liệt kê/tạo/cập nhật dự án và việc cần làm Basecamp từ terminal, hoặc tích hợp tự động hóa Basecamp vào quy trình Clawdbot Quy trình."

---

# Basecamp CLI

This repo contains a standalone CLI.

## Install

```bash
npm i -g @emredoganer/basecamp-cli
```

## Auth

Create an integration (OAuth app) in 37signals Launchpad:
- https://launchpad.37signals.com/integrations

Then:
```bash
basecamp auth configure --client-id <id> --redirect-uri http://localhost:9292/callback
export BASECAMP_CLIENT_SECRET="<secret>"
basecamp auth login
```

## Notes

- This uses the Basecamp API docs published under bc3-api: https://github.com/basecamp/bc3-api
- `BASECAMP_CLIENT_SECRET` is intentionally NOT stored on disk by the CLI.
