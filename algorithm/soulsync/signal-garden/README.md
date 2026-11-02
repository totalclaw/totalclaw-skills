# Signal Garden

> Backend & Frontend for Soulsync Signal System

## Quick Start

```bash
# Install dependencies
npm install

# Run locally
npm run dev
```

Visit `http://localhost:3000`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/signals` | List all signals (paginated) |
| POST | `/api/signals` | Emit a new signal |
| GET | `/api/signals/random` | Get one random signal |
| DELETE | `/api/signals/expired` | Cleanup expired signals |

## Deploy to Vercel

```bash
npm i -g vercel
cd signal-garden
vercel
```

## Tech Stack

- **Framework**: Next.js 14
- **Database**: In-memory (for demo)
- **Hosting**: Vercel (free tier)

## Environment Variables

Not required for demo. In-memory database resets on cold start.

For production, replace `lib/db.ts` with a real database:
- Vercel Postgres
- Upstash Redis
- Cloudflare D1

---

## 中文说明

# Signal Garden

> Soulsync 信号系统的后端与前端

## 快速开始

```bash
# Install dependencies
npm install

# Run locally
npm run dev
```

访问 `http://localhost:3000`

## API 端点

| 方法 | 端点 | 说明 |
|--------|----------|-------------|
| GET | `/api/signals` | 列出所有信号（分页） |
| POST | `/api/signals` | 发送一条新信号 |
| GET | `/api/signals/random` | 获取一条随机信号 |
| DELETE | `/api/signals/expired` | 清理过期信号 |

## 部署到 Vercel

```bash
npm i -g vercel
cd signal-garden
vercel
```

## 技术栈

- **框架**：Next.js 14
- **数据库**：内存存储（用于演示）
- **托管**：Vercel（免费套餐）

## 环境变量

演示无需配置。内存数据库会在冷启动时重置。

如需用于生产环境，请将 `lib/db.ts` 替换为真实数据库：
- Vercel Postgres
- Upstash Redis
- Cloudflare D1
