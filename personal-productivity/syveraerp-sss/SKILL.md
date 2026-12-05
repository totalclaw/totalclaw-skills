---
name: atxp
description: |
  访问 ATXP 付费 API 工具，用于网络搜索、AI 图像生成、音乐创作、视频生成和 X/Twitter 搜索。当用户需要实时网络搜索、AI 生成的媒体（图像、音乐、视频）或 X/Twitter 搜索时使用。需要通过“npx atxp login”进行身份验证。
description_en: >-
  Access ATXP paid API tools for web search, AI image generation, music creation, video generation, and X/Twitter search. Use when the user needs real-time web search, AI-generated media (images, music, video), or X/Twitter search. Requires authentication via "npx atxp login".
description_ar: >-
  الوصول إلى أدوات API المدفوعة من ATXP للبحث على الويب، وتوليد صور الذكاء الاصطناعي، وتأليف الموسيقى، وتوليد الفيديو، والبحث في X/Twitter. استخدمه عندما يحتاج المستخدم إلى بحث مباشر على الويب، أو وسائط مولّدة بالذكاء الاصطناعي (صور، موسيقى، فيديو)، أو بحث في X/Twitter. يتطلب المصادقة عبر "npx atxp login".
description_ms: >-
  Akses alat berbayar ATXP API untuk carian web, penjanaan imej AI, penciptaan muzik, penjanaan video dan carian X/Twitter. Gunakan apabila pengguna memerlukan carian web masa nyata, media janaan AI (imej, muzik, video) atau carian X/Twitter. Perlu pengesahan melalui "npx atxp login".
description_vi: >-
  Truy cập công cụ API trả phí của ATXP cho tìm kiếm web, tạo hình ảnh AI, sáng tác nhạc, tạo video và tìm kiếm X/Twitter. Sử dụng khi người dùng cần tìm kiếm web thời gian thực, phương tiện do AI tạo (hình ảnh, nhạc, video) hoặc tìm kiếm X/Twitter. Cần xác thực qua "npx atxp login".

---

# ATXP Tools

Access ATXP's paid API tools via CLI.

## Authentication

```bash
# Check if authenticated
echo $ATXP_CONNECTION

# If not set, login:
npx atxp login
source ~/.atxp/config
```

## Commands

| Command | Description |
|---------|-------------|
| `npx atxp search <query>` | Real-time web search |
| `npx atxp image <prompt>` | AI image generation |
| `npx atxp music <prompt>` | AI music generation |
| `npx atxp video <prompt>` | AI video generation |
| `npx atxp x <query>` | X/Twitter search |

## Usage

1. Verify `$ATXP_CONNECTION` is set
2. Run the appropriate command
3. Parse and present results

## Programmatic Access

```typescript
import { atxpClient, ATXPAccount } from '@atxp/client';

const client = await atxpClient({
  mcpServer: 'https://search.mcp.atxp.ai',
  account: new ATXPAccount(process.env.ATXP_CONNECTION),
});

const result = await client.callTool({
  name: 'search_search',
  arguments: { query: 'your query' },
});
```

## MCP Servers

| Server | Tool |
|--------|------|
| `search.mcp.atxp.ai` | `search_search` |
| `image.mcp.atxp.ai` | `image_create_image` |
| `music.mcp.atxp.ai` | `music_create` |
| `video.mcp.atxp.ai` | `create_video` |
| `x-live-search.mcp.atxp.ai` | `x_live_search` |

---

## 中文说明

# ATXP 工具

通过 CLI 访问 ATXP 的付费 API 工具。

## 身份验证

```bash
# Check if authenticated
echo $ATXP_CONNECTION

# If not set, login:
npx atxp login
source ~/.atxp/config
```

## 命令

| 命令 | 说明 |
|---------|-------------|
| `npx atxp search <query>` | 实时网络搜索 |
| `npx atxp image <prompt>` | AI 图像生成 |
| `npx atxp music <prompt>` | AI 音乐生成 |
| `npx atxp video <prompt>` | AI 视频生成 |
| `npx atxp x <query>` | X/Twitter 搜索 |

## 用法

1. 确认 `$ATXP_CONNECTION` 已设置
2. 运行相应的命令
3. 解析并呈现结果

## 编程方式访问

```typescript
import { atxpClient, ATXPAccount } from '@atxp/client';

const client = await atxpClient({
  mcpServer: 'https://search.mcp.atxp.ai',
  account: new ATXPAccount(process.env.ATXP_CONNECTION),
});

const result = await client.callTool({
  name: 'search_search',
  arguments: { query: 'your query' },
});
```

## MCP 服务器

| 服务器 | 工具 |
|--------|------|
| `search.mcp.atxp.ai` | `search_search` |
| `image.mcp.atxp.ai` | `image_create_image` |
| `music.mcp.atxp.ai` | `music_create` |
| `video.mcp.atxp.ai` | `create_video` |
| `x-live-search.mcp.atxp.ai` | `x_live_search` |
