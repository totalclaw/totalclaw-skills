---
name: "saas-scaffolder"
description: |
  使用 Next.js 14+ App Router、TypeScript、Tailwind CSS、shadcn/ui、Drizzle ORM 和 Stripe 生成完整的、可用于生产的 SaaS 项目样板，包括身份验证、数据库模式、计费集成、API 路由和工作仪表板。当用户想要创建新的 SaaS 应用程序、启动基于订阅的 Web 项目、构建 Next.js 应用程序或提及入门模板、样板文件、新项目或连接身份验证和付款等术语时使用。
description_en: "Generate a complete, production-ready SaaS project boilerplate with Next.js 14+ App Router, TypeScript, Tailwind CSS, shadcn/ui, Drizzle ORM, and Stripe, including authentication, database schema, billing integration, API routing, and a working dashboard. Use when users want to create a new SaaS application, launch a subscription-based web project, build a Next.js app, or mention terms like starter template, boilerplate, new project, or connecting auth and payments."
description_ar: "أنشئ قالب SaaS كاملًا جاهزًا للإنتاج باستخدام Next.js 14+ App Router وTypeScript وTailwind CSS وshadcn/ui وDrizzle ORM وStripe، بما في ذلك المصادقة ومخطط قاعدة البيانات وتكامل الفوترة ومسارات API ولوحة معلومات العمل. يُستخدم عندما يريد المستخدم إنشاء تطبيق SaaS جديد أو بدء مشروع ويب قائم على الاشتراك أو بناء تطبيق Next.js أو يذكر قالب بدء أو نموذجًا أوليًا أو مشروعًا جديدًا أو ربط المصادقة والمدفوعات."
description_ms: "Jana templat projek SaaS lengkap sedia pengeluaran menggunakan Next.js 14+ App Router, TypeScript, Tailwind CSS, shadcn/ui, Drizzle ORM dan Stripe, termasuk pengesahan, skema pangkalan data, penyepaduan bil, API penghalaan dan papan pemuka kerja. Gunakan apabila pengguna ingin mencipta aplikasi SaaS baharu, memulakan projek web berasaskan langganan, membina aplikasi Next.js atau menyebut istilah seperti templat permulaan, fail boilerplate, projek baharu atau menyambungkan pengesahan dan pembayaran."
description_vi: "Tạo mẫu dự án SaaS hoàn chỉnh, sẵn sàng sản xuất bằng Next.js 14+ App Router, TypeScript, Tailwind CSS, shadcn/ui, Drizzle ORM và Stripe, bao gồm xác thực, lược đồ cơ sở dữ liệu, tích hợp thanh toán, API tuyến và bảng điều khiển công việc. Dùng khi người dùng muốn tạo ứng dụng SaaS mới, khởi động dự án web dựa trên đăng ký, xây dựng ứng dụng Next.js hoặc đề cập đến mẫu khởi đầu, boilerplate, dự án mới hoặc kết nối xác thực và thanh toán."

---

# SaaS Scaffolder

**Tier:** POWERFUL  
**Category:** Product Team  
**Domain:** Full-Stack Development / Project Bootstrapping

---

## Input Format

```
Product: [name]
Description: [1-3 sentences]
Auth: nextauth | clerk | supabase
Database: neondb | supabase | planetscale
Payments: stripe | lemonsqueezy | none
Features: [comma-separated list]
```

---

## File Tree Output

```
my-saas/
├── app/
│   ├── (auth)/
│   │   ├── login/page.tsx
│   │   ├── register/page.tsx
│   │   └── layout.tsx
│   ├── (dashboard)/
│   │   ├── dashboard/page.tsx
│   │   ├── settings/page.tsx
│   │   ├── billing/page.tsx
│   │   └── layout.tsx
│   ├── (marketing)/
│   │   ├── page.tsx
│   │   ├── pricing/page.tsx
│   │   └── layout.tsx
│   ├── api/
│   │   ├── auth/[...nextauth]/route.ts
│   │   ├── webhooks/stripe/route.ts
│   │   ├── billing/checkout/route.ts
│   │   └── billing/portal/route.ts
│   └── layout.tsx
├── components/
│   ├── ui/
│   ├── auth/
│   │   ├── login-form.tsx
│   │   └── register-form.tsx
│   ├── dashboard/
│   │   ├── sidebar.tsx
│   │   ├── header.tsx
│   │   └── stats-card.tsx
│   ├── marketing/
│   │   ├── hero.tsx
│   │   ├── features.tsx
│   │   ├── pricing.tsx
│   │   └── footer.tsx
│   └── billing/
│       ├── plan-card.tsx
│       └── usage-meter.tsx
├── lib/
│   ├── auth.ts
│   ├── db.ts
│   ├── stripe.ts
│   ├── validations.ts
│   └── utils.ts
├── db/
│   ├── schema.ts
│   └── migrations/
├── hooks/
│   ├── use-subscription.ts
│   └── use-user.ts
├── types/index.ts
├── middleware.ts
├── .env.example
├── drizzle.config.ts
└── next.config.ts
```

---

## Key Component Patterns

### Auth Config (NextAuth)

```typescript
// lib/auth.ts
import { NextAuthOptions } from "next-auth"
import GoogleProvider from "next-auth/providers/google"
import { DrizzleAdapter } from "@auth/drizzle-adapter"
import { db } from "./db"

export const authOptions: NextAuthOptions = {
  adapter: DrizzleAdapter(db),
  providers: [
    GoogleProvider({
      clientId: process.env.GOOGLE_CLIENT_ID!,
      clientSecret: process.env.GOOGLE_CLIENT_SECRET!,
    }),
  ],
  callbacks: {
    session: async ({ session, user }) => ({
      ...session,
      user: {
        ...session.user,
        id: user.id,
        subscriptionStatus: user.subscriptionStatus,
      },
    }),
  },
  pages: { signIn: "/login" },
}
```

### Database Schema (Drizzle + NeonDB)

```typescript
// db/schema.ts
import { pgTable, text, timestamp, integer } from "drizzle-orm/pg-core"

export const users = pgTable("users", {
  id: text("id").primaryKey().$defaultFn(() => crypto.randomUUID()),
  name: text("name"),
  email: text("email").notNull().unique(),
  emailVerified: timestamp("emailVerified"),
  image: text("image"),
  stripeCustomerId: text("stripe_customer_id").unique(),
  stripeSubscriptionId: text("stripe_subscription_id"),
  stripePriceId: text("stripe_price_id"),
  stripeCurrentPeriodEnd: timestamp("stripe_current_period_end"),
  createdAt: timestamp("created_at").defaultNow().notNull(),
})

export const accounts = pgTable("accounts", {
  userId: text("user_id").notNull().references(() => users.id, { onDelete: "cascade" }),
  type: text("type").notNull(),
  provider: text("provider").notNull(),
  providerAccountId: text("provider_account_id").notNull(),
  refresh_token: text("refresh_token"),
  access_token: text("access_token"),
  expires_at: integer("expires_at"),
})
```

### Stripe Checkout Route

```typescript
// app/api/billing/checkout/route.ts
import { NextResponse } from "next/server"
import { getServerSession } from "next-auth"
import { authOptions } from "@/lib/auth"
import { stripe } from "@/lib/stripe"
import { db } from "@/lib/db"
import { users } from "@/db/schema"
import { eq } from "drizzle-orm"

export async function POST(req: Request) {
  const session = await getServerSession(authOptions)
  if (!session?.user) return NextResponse.json({ error: "Unauthorized" }, { status: 401 })

  const { priceId } = await req.json()
  const [user] = await db.select().from(users).where(eq(users.id, session.user.id))

  let customerId = user.stripeCustomerId
  if (!customerId) {
    const customer = await stripe.customers.create({ email: session.user.email! })
    customerId = customer.id
    await db.update(users).set({ stripeCustomerId: customerId }).where(eq(users.id, user.id))
  }

  const checkoutSession = await stripe.checkout.sessions.create({
    customer: customerId,
    mode: "subscription",
    payment_method_types: ["card"],
    line_items: [{ price: priceId, quantity: 1 }],
    success_url: `${process.env.NEXT_PUBLIC_APP_URL}/dashboard?upgraded=true`,
    cancel_url: `${process.env.NEXT_PUBLIC_APP_URL}/pricing`,
    subscription_data: { trial_period_days: 14 },
  })

  return NextResponse.json({ url: checkoutSession.url })
}
```

### Middleware

```typescript
// middleware.ts
import { withAuth } from "next-auth/middleware"
import { NextResponse } from "next/server"

export default withAuth(
  function middleware(req) {
    const token = req.nextauth.token
    if (req.nextUrl.pathname.startsWith("/dashboard") && !token) {
      return NextResponse.redirect(new URL("/login", req.url))
    }
  },
  { callbacks: { authorized: ({ token }) => !!token } }
)

export const config = {
  matcher: ["/dashboard/:path*", "/settings/:path*", "/billing/:path*"],
}
```

### Environment Variables Template

```bash
# .env.example
NEXT_PUBLIC_APP_URL=http://localhost:3000
DATABASE_URL=postgresql://user:pass@ep-xxx.us-east-1.aws.neon.tech/neondb?sslmode=require
NEXTAUTH_SECRET=generate-with-openssl-rand-base64-32
NEXTAUTH_URL=http://localhost:3000
GOOGLE_CLIENT_ID=
GOOGLE_CLIENT_SECRET=
STRIPE_SECRET_KEY=sk_test_...
STRIPE_WEBHOOK_SECRET=whsec_...
NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY=pk_test_...
STRIPE_PRO_PRICE_ID=price_...
```

---

## Scaffold Checklist

The following phases must be completed in order. **Validate at the end of each phase before proceeding.**

### Phase 1 — Foundation
- [ ] 1. Next.js initialized with TypeScript and App Router
- [ ] 2. Tailwind CSS configured with custom theme tokens
- [ ] 3. shadcn/ui installed and configured
- [ ] 4. ESLint + Prettier configured
- [ ] 5. `.env.example` created with all required variables

✅ **Validate:** Run `npm run build` — no TypeScript or lint errors should appear.  
🔧 **If build fails:** Check `tsconfig.json` paths and that all shadcn/ui peer dependencies are installed.

### Phase 2 — Database
- [ ] 6. Drizzle ORM installed and configured
- [ ] 7. Schema written (users, accounts, sessions, verification_tokens)
- [ ] 8. Initial migration generated and applied
- [ ] 9. DB client singleton exported from `lib/db.ts`
- [ ] 10. DB connection tested in local environment

✅ **Validate:** Run a simple `db.select().from(users)` in a test script — it should return an empty array without throwing.  
🔧 **If DB connection fails:** Verify `DATABASE_URL` format includes `?sslmode=require` for NeonDB/Supabase. Check that the migration has been applied with `drizzle-kit push` (dev) or `drizzle-kit migrate` (prod).

### Phase 3 — Authentication
- [ ] 11. Auth provider installed (NextAuth / Clerk / Supabase)
- [ ] 12. OAuth provider configured (Google / GitHub)
- [ ] 13. Auth API route created
- [ ] 14. Session callback adds user ID and subscription status
- [ ] 15. Middleware protects dashboard routes
- [ ] 16. Login and register pages built with error states

✅ **Validate:** Sign in via OAuth, confirm session user has `id` and `subscriptionStatus`. Attempt to access `/dashboard` without a session — you should be redirected to `/login`.  
🔧 **If sign-out loops occur in production:** Ensure `NEXTAUTH_SECRET` is set and consistent across deployments. Add `declare module "next-auth"` to extend session types if TypeScript errors appear.

### Phase 4 — Payments
- [ ] 17. Stripe client initialized with TypeScript types
- [ ] 18. Checkout session route created
- [ ] 19. Customer portal route created
- [ ] 20. Stripe webhook handler with signature verification
- [ ] 21. Webhook updates user subscription status in DB idempotently

✅ **Validate:** Complete a Stripe test checkout using a `4242 4242 4242 4242` card. Confirm `stripeSubscriptionId` is written to the DB. Replay the `checkout.session.completed` webhook event and confirm idempotency (no duplicate DB writes).  
🔧 **If webhook signature fails:** Use `stripe listen --forward-to localhost:3000/api/webhooks/stripe` locally — never hardcode the raw webhook secret. Verify `STRIPE_WEBHOOK_SECRET` matches the listener output.

### Phase 5 — UI
- [ ] 22. Landing page with hero, features, pricing sections
- [ ] 23. Dashboard layout with sidebar and responsive header
- [ ] 24. Billing page showing current plan and upgrade options
- [ ] 25. Settings page with profile update form and success states

✅ **Validate:** Run `npm run build` for a final production build check. Navigate all routes manually and confirm no broken layouts, missing session data, or hydration errors.

---

## Reference Files

For additional guidance, generate the following companion reference files alongside the scaffold:

- **`CUSTOMIZATION.md`** — Auth providers, database options, ORM alternatives, payment providers, UI themes, and billing models (per-seat, flat-rate, usage-based).
- **`PITFALLS.md`** — Common failure modes: missing `NEXTAUTH_SECRET`, webhook secret mismatches, Edge runtime conflicts with Drizzle, unextended session types, and migration strategy differences between dev and prod.
- **`BEST_PRACTICES.md`** — Stripe singleton pattern, server actions for form mutations, idempotent webhook handlers, `Suspense` boundaries for async dashboard data, server-side feature gating via `stripeCurrentPeriodEnd`, and rate limiting on auth routes with Upstash Redis + `@upstash/ratelimit`.

---

## 中文说明

# SaaS 脚手架

**等级：** POWERFUL  
**类别：** Product Team  
**领域：** 全栈开发 / 项目引导

---

## 输入格式

```
Product: [name]
Description: [1-3 sentences]
Auth: nextauth | clerk | supabase
Database: neondb | supabase | planetscale
Payments: stripe | lemonsqueezy | none
Features: [comma-separated list]
```

---

## 文件树输出

```
my-saas/
├── app/
│   ├── (auth)/
│   │   ├── login/page.tsx
│   │   ├── register/page.tsx
│   │   └── layout.tsx
│   ├── (dashboard)/
│   │   ├── dashboard/page.tsx
│   │   ├── settings/page.tsx
│   │   ├── billing/page.tsx
│   │   └── layout.tsx
│   ├── (marketing)/
│   │   ├── page.tsx
│   │   ├── pricing/page.tsx
│   │   └── layout.tsx
│   ├── api/
│   │   ├── auth/[...nextauth]/route.ts
│   │   ├── webhooks/stripe/route.ts
│   │   ├── billing/checkout/route.ts
│   │   └── billing/portal/route.ts
│   └── layout.tsx
├── components/
│   ├── ui/
│   ├── auth/
│   │   ├── login-form.tsx
│   │   └── register-form.tsx
│   ├── dashboard/
│   │   ├── sidebar.tsx
│   │   ├── header.tsx
│   │   └── stats-card.tsx
│   ├── marketing/
│   │   ├── hero.tsx
│   │   ├── features.tsx
│   │   ├── pricing.tsx
│   │   └── footer.tsx
│   └── billing/
│       ├── plan-card.tsx
│       └── usage-meter.tsx
├── lib/
│   ├── auth.ts
│   ├── db.ts
│   ├── stripe.ts
│   ├── validations.ts
│   └── utils.ts
├── db/
│   ├── schema.ts
│   └── migrations/
├── hooks/
│   ├── use-subscription.ts
│   └── use-user.ts
├── types/index.ts
├── middleware.ts
├── .env.example
├── drizzle.config.ts
└── next.config.ts
```

---

## 关键组件模式

### 身份验证配置（NextAuth）

```typescript
// lib/auth.ts
import { NextAuthOptions } from "next-auth"
import GoogleProvider from "next-auth/providers/google"
import { DrizzleAdapter } from "@auth/drizzle-adapter"
import { db } from "./db"

export const authOptions: NextAuthOptions = {
  adapter: DrizzleAdapter(db),
  providers: [
    GoogleProvider({
      clientId: process.env.GOOGLE_CLIENT_ID!,
      clientSecret: process.env.GOOGLE_CLIENT_SECRET!,
    }),
  ],
  callbacks: {
    session: async ({ session, user }) => ({
      ...session,
      user: {
        ...session.user,
        id: user.id,
        subscriptionStatus: user.subscriptionStatus,
      },
    }),
  },
  pages: { signIn: "/login" },
}
```

### 数据库模式（Drizzle + NeonDB）

```typescript
// db/schema.ts
import { pgTable, text, timestamp, integer } from "drizzle-orm/pg-core"

export const users = pgTable("users", {
  id: text("id").primaryKey().$defaultFn(() => crypto.randomUUID()),
  name: text("name"),
  email: text("email").notNull().unique(),
  emailVerified: timestamp("emailVerified"),
  image: text("image"),
  stripeCustomerId: text("stripe_customer_id").unique(),
  stripeSubscriptionId: text("stripe_subscription_id"),
  stripePriceId: text("stripe_price_id"),
  stripeCurrentPeriodEnd: timestamp("stripe_current_period_end"),
  createdAt: timestamp("created_at").defaultNow().notNull(),
})

export const accounts = pgTable("accounts", {
  userId: text("user_id").notNull().references(() => users.id, { onDelete: "cascade" }),
  type: text("type").notNull(),
  provider: text("provider").notNull(),
  providerAccountId: text("provider_account_id").notNull(),
  refresh_token: text("refresh_token"),
  access_token: text("access_token"),
  expires_at: integer("expires_at"),
})
```

### Stripe 结账路由

```typescript
// app/api/billing/checkout/route.ts
import { NextResponse } from "next/server"
import { getServerSession } from "next-auth"
import { authOptions } from "@/lib/auth"
import { stripe } from "@/lib/stripe"
import { db } from "@/lib/db"
import { users } from "@/db/schema"
import { eq } from "drizzle-orm"

export async function POST(req: Request) {
  const session = await getServerSession(authOptions)
  if (!session?.user) return NextResponse.json({ error: "Unauthorized" }, { status: 401 })

  const { priceId } = await req.json()
  const [user] = await db.select().from(users).where(eq(users.id, session.user.id))

  let customerId = user.stripeCustomerId
  if (!customerId) {
    const customer = await stripe.customers.create({ email: session.user.email! })
    customerId = customer.id
    await db.update(users).set({ stripeCustomerId: customerId }).where(eq(users.id, user.id))
  }

  const checkoutSession = await stripe.checkout.sessions.create({
    customer: customerId,
    mode: "subscription",
    payment_method_types: ["card"],
    line_items: [{ price: priceId, quantity: 1 }],
    success_url: `${process.env.NEXT_PUBLIC_APP_URL}/dashboard?upgraded=true`,
    cancel_url: `${process.env.NEXT_PUBLIC_APP_URL}/pricing`,
    subscription_data: { trial_period_days: 14 },
  })

  return NextResponse.json({ url: checkoutSession.url })
}
```

### 中间件

```typescript
// middleware.ts
import { withAuth } from "next-auth/middleware"
import { NextResponse } from "next/server"

export default withAuth(
  function middleware(req) {
    const token = req.nextauth.token
    if (req.nextUrl.pathname.startsWith("/dashboard") && !token) {
      return NextResponse.redirect(new URL("/login", req.url))
    }
  },
  { callbacks: { authorized: ({ token }) => !!token } }
)

export const config = {
  matcher: ["/dashboard/:path*", "/settings/:path*", "/billing/:path*"],
}
```

### 环境变量模板

```bash
# .env.example
NEXT_PUBLIC_APP_URL=http://localhost:3000
DATABASE_URL=postgresql://user:pass@ep-xxx.us-east-1.aws.neon.tech/neondb?sslmode=require
NEXTAUTH_SECRET=generate-with-openssl-rand-base64-32
NEXTAUTH_URL=http://localhost:3000
GOOGLE_CLIENT_ID=
GOOGLE_CLIENT_SECRET=
STRIPE_SECRET_KEY=sk_test_...
STRIPE_WEBHOOK_SECRET=whsec_...
NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY=pk_test_...
STRIPE_PRO_PRICE_ID=price_...
```

---

## 脚手架检查清单

以下各阶段必须按顺序完成。**在进入下一阶段前，请在每个阶段结束时进行验证。**

### 阶段 1 — 基础
- [ ] 1. 使用 TypeScript 和 App Router 初始化 Next.js
- [ ] 2. 配置 Tailwind CSS 及自定义主题令牌
- [ ] 3. 安装并配置 shadcn/ui
- [ ] 4. 配置 ESLint + Prettier
- [ ] 5. 创建包含所有必需变量的 `.env.example`

✅ **验证：** 运行 `npm run build` — 不应出现任何 TypeScript 或 lint 错误。  
🔧 **如果构建失败：** 检查 `tsconfig.json` 中的路径，并确认所有 shadcn/ui 对等依赖均已安装。

### 阶段 2 — 数据库
- [ ] 6. 安装并配置 Drizzle ORM
- [ ] 7. 编写模式（users、accounts、sessions、verification_tokens）
- [ ] 8. 生成并应用初始迁移
- [ ] 9. 从 `lib/db.ts` 导出 DB 客户端单例
- [ ] 10. 在本地环境中测试 DB 连接

✅ **验证：** 在测试脚本中运行一个简单的 `db.select().from(users)` — 它应返回空数组而不抛出异常。  
🔧 **如果 DB 连接失败：** 确认 `DATABASE_URL` 格式中针对 NeonDB/Supabase 包含 `?sslmode=require`。检查迁移是否已通过 `drizzle-kit push`（开发）或 `drizzle-kit migrate`（生产）应用。

### 阶段 3 — 身份验证
- [ ] 11. 安装身份验证提供方（NextAuth / Clerk / Supabase）
- [ ] 12. 配置 OAuth 提供方（Google / GitHub）
- [ ] 13. 创建身份验证 API 路由
- [ ] 14. Session 回调添加用户 ID 和订阅状态
- [ ] 15. 中间件保护仪表板路由
- [ ] 16. 构建带错误状态的登录和注册页面

✅ **验证：** 通过 OAuth 登录，确认 session 用户具有 `id` 和 `subscriptionStatus`。在没有 session 的情况下尝试访问 `/dashboard` — 你应被重定向到 `/login`。  
🔧 **如果生产环境出现登出循环：** 确保 `NEXTAUTH_SECRET` 已设置且在各次部署间保持一致。如果出现 TypeScript 错误，添加 `declare module "next-auth"` 以扩展 session 类型。

### 阶段 4 — 支付
- [ ] 17. 使用 TypeScript 类型初始化 Stripe 客户端
- [ ] 18. 创建结账 session 路由
- [ ] 19. 创建客户门户路由
- [ ] 20. 带签名验证的 Stripe webhook 处理程序
- [ ] 21. Webhook 在 DB 中幂等地更新用户订阅状态

✅ **验证：** 使用 `4242 4242 4242 4242` 卡完成一次 Stripe 测试结账。确认 `stripeSubscriptionId` 已写入 DB。重放 `checkout.session.completed` webhook 事件并确认幂等性（无重复 DB 写入）。  
🔧 **如果 webhook 签名失败：** 在本地使用 `stripe listen --forward-to localhost:3000/api/webhooks/stripe` — 切勿硬编码原始 webhook 密钥。确认 `STRIPE_WEBHOOK_SECRET` 与监听器输出一致。

### 阶段 5 — UI
- [ ] 22. 包含 hero、features、pricing 区块的着陆页
- [ ] 23. 带侧边栏和响应式 header 的仪表板布局
- [ ] 24. 显示当前套餐和升级选项的计费页面
- [ ] 25. 带个人资料更新表单和成功状态的设置页面

✅ **验证：** 运行 `npm run build` 进行最终生产构建检查。手动浏览所有路由，确认没有布局损坏、session 数据缺失或水合（hydration）错误。

---

## 参考文件

如需更多指导，请在脚手架的同时生成以下配套参考文件：

- **`CUSTOMIZATION.md`** — 身份验证提供方、数据库选项、ORM 替代方案、支付提供方、UI 主题以及计费模型（按席位、统一费率、按用量）。
- **`PITFALLS.md`** — 常见故障模式：缺少 `NEXTAUTH_SECRET`、webhook 密钥不匹配、Edge 运行时与 Drizzle 冲突、未扩展的 session 类型，以及开发与生产之间的迁移策略差异。
- **`BEST_PRACTICES.md`** — Stripe 单例模式、用于表单变更的 server action、幂等 webhook 处理程序、用于异步仪表板数据的 `Suspense` 边界、通过 `stripeCurrentPeriodEnd` 实现的服务端功能门控，以及使用 Upstash Redis + `@upstash/ratelimit` 对身份验证路由进行限流。
