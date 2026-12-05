---
name: remix-agent-publish
description: 使用 server-api v1 代理 REST API 和 Farcade 游戏 SDK 要求为 remix.gg 构建 Remix 游戏。
description_en: "Remix games are required to be built for remix.gg using server-api v1 proxy REST API and Farcade game SDK."
description_ar: "يلزم إنشاء ألعاب Remix لـ remix.gg باستخدام خادم API v1 proxy REST API ولعبة Farcade SDK."
description_ms: "Gunakan server-api v1 untuk proksi REST API dan keperluan permainan Farcade SDK bagi membina permainan Remix untuk remix.gg."
description_vi: "Xây dựng trò chơi Remix cho remix.gg bằng server-api v1 proxy REST API và yêu cầu trò chơi Farcade SDK."
metadata:
  tags: remix, games, api, agent, publishing
---

## When to use

Use this skill when users want to automate game publishing on Remix (`remix.gg`) from AI agents or external services.

## How to use

- Read [API Authentication](api/authentication.md) first.
- Fetch OpenAPI spec at `https://api.remix.gg/docs/json` before generating API calls.
- Use [API Reference](api/reference.md) for workflow guardrails (not as the method/path source of truth).
- For Phaser builds, use [Phaser 2D Arcade Companion Skill](frameworks/phaser-2d-arcade/SKILL.md).
- For lightweight 3D builds, use [Three.js Lite Companion Skill](frameworks/threejs-lite/SKILL.md).
- Use [Game SDK Reference](references/game-sdk.md) when generating or fixing game code.
- Apply [Submission Rules](rules/submission-requirements.md) for validation requirements.
- Follow [Game Creation Best Practices](rules/game-creation-best-practices.md) for mobile-first and SDK-safe implementation.
- Use [REST Snippets](snippets/rest-client.md) for client integration examples.
- Use [MCP Quickstart](mcp/quickstart.md) for assistant workflows.

## Source of truth

When docs and runtime behavior disagree, defer to the server API source and OpenAPI docs:

- `https://api.remix.gg/docs`
- `https://api.remix.gg/docs/json`
- `apps/server-api/routes/agents.ts`
- `apps/server-api/lib/api-auth.ts`
- `apps/server-api/lib/agent-api.ts`
- `apps/server-api/app/[...path]/route.ts`
- `packages/game-sdk/src/index.ts`
