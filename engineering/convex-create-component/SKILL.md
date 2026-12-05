---
name: convex-create-component
description: 使用独立的表和面向应用程序的 API 构建可重用的 Convex 组件。
  Use for new components, reusable backend modules, integrations, or component
  boundary work.
description_en: "Build reusable Convex components using isolated tables and app-facing APIs. Use for new components, reusable backend modules, integrations, or component boundary work."
description_ar: "ابنِ مكونات Convex قابلة لإعادة الاستخدام باستخدام جداول مستقلة وواجهات برمجة تطبيقات موجهة للتطبيقات. استخدمه للمكونات الجديدة أو وحدات الخلفية القابلة لإعادة الاستخدام أو التكاملات أو العمل على حدود المكونات."
description_ms: "Membina komponen Convex boleh guna semula menggunakan jadual berasingan dan API berorientasikan aplikasi. Gunakan untuk komponen baharu, modul backend boleh guna semula, integrasi atau kerja sempadan komponen."
description_vi: "Xây dựng các thành phần Convex có thể tái sử dụng với bảng độc lập và API hướng ứng dụng. Dùng cho thành phần mới, mô-đun backend tái sử dụng, tích hợp hoặc công việc ranh giới thành phần."
---

# Convex Create Component

Create reusable Convex components with clear boundaries and a small app-facing
API.

## When to Use

- Creating a new Convex component in an existing app
- Extracting reusable backend logic into a component
- Building a third-party integration that should own its own tables and
  workflows
- Packaging Convex functionality for reuse across multiple apps

## When Not to Use

- One-off business logic that belongs in the main app
- Thin utilities that do not need Convex tables or functions
- App-level orchestration that should stay in `convex/`
- Cases where a normal TypeScript library is enough

## Workflow

1. Ask the user what they are building and what the end goal is. If the repo
   already makes the answer obvious, say so and confirm before proceeding.
2. Choose the shape using the decision tree below and read the matching
   reference file.
3. Decide whether a component is justified. Prefer normal app code or a regular
   library if the feature does not need isolated tables, backend functions, or
   reusable persistent state.
4. Make a short plan for:
   - what tables the component owns
   - what public functions it exposes
   - what data must be passed in from the app (auth, env vars, parent IDs)
   - what stays in the app as wrappers or HTTP mounts
5. Create the component structure with `convex.config.ts`, `schema.ts`, and
   function files.
6. Implement functions using the component's own `./_generated/server` imports,
   not the app's generated files.
7. Wire the component into the app with `app.use(...)`. If the app does not
   already have `convex/convex.config.ts`, create it.
8. Call the component from the app through `components.<name>` using
   `ctx.runQuery`, `ctx.runMutation`, or `ctx.runAction`.
9. If React clients, HTTP callers, or public APIs need access, create wrapper
   functions in the app instead of exposing component functions directly.
10. Run `npx convex dev` and fix codegen, type, or boundary issues before
    finishing.

## Choose the Shape

Ask the user, then pick one path:

| Goal                                              | Shape            | Reference                           |
| ------------------------------------------------- | ---------------- | ----------------------------------- |
| Component for this app only                       | Local            | `references/local-components.md`    |
| Publish or share across apps                      | Packaged         | `references/packaged-components.md` |
| User explicitly needs local + shared library code | Hybrid           | `references/hybrid-components.md`   |
| Not sure                                          | Default to local | `references/local-components.md`    |

Read exactly one reference file before proceeding.

## Default Approach

Unless the user explicitly wants an npm package, default to a local component:

- Put it under `convex/components/<componentName>/`
- Define it with `defineComponent(...)` in its own `convex.config.ts`
- Install it from the app's `convex/convex.config.ts` with `app.use(...)`
- Let `npx convex dev` generate the component's own `_generated/` files

## Component Skeleton

A minimal local component with a table and two functions, plus the app wiring.

```ts
// convex/components/notifications/convex.config.ts
import { defineComponent } from "convex/server";

export default defineComponent("notifications");
```

```ts
// convex/components/notifications/schema.ts
import { defineSchema, defineTable } from "convex/server";
import { v } from "convex/values";

export default defineSchema({
  notifications: defineTable({
    userId: v.string(),
    message: v.string(),
    read: v.boolean(),
  }).index("by_user", ["userId"]),
});
```

```ts
// convex/components/notifications/lib.ts
import { v } from "convex/values";
import { mutation, query } from "./_generated/server.js";

export const send = mutation({
  args: { userId: v.string(), message: v.string() },
  returns: v.id("notifications"),
  handler: async (ctx, args) => {
    return await ctx.db.insert("notifications", {
      userId: args.userId,
      message: args.message,
      read: false,
    });
  },
});

export const listUnread = query({
  args: { userId: v.string() },
  returns: v.array(
    v.object({
      _id: v.id("notifications"),
      _creationTime: v.number(),
      userId: v.string(),
      message: v.string(),
      read: v.boolean(),
    }),
  ),
  handler: async (ctx, args) => {
    return await ctx.db
      .query("notifications")
      .withIndex("by_user", (q) => q.eq("userId", args.userId))
      .filter((q) => q.eq(q.field("read"), false))
      .collect();
  },
});
```

```ts
// convex/convex.config.ts
import { defineApp } from "convex/server";
import notifications from "./components/notifications/convex.config.js";

const app = defineApp();
app.use(notifications);

export default app;
```

```ts
// convex/notifications.ts  (app-side wrapper)
import { v } from "convex/values";
import { mutation, query } from "./_generated/server";
import { components } from "./_generated/api";
import { getAuthUserId } from "@convex-dev/auth/server";

export const sendNotification = mutation({
  args: { message: v.string() },
  returns: v.null(),
  handler: async (ctx, args) => {
    const userId = await getAuthUserId(ctx);
    if (!userId) throw new Error("Not authenticated");

    await ctx.runMutation(components.notifications.lib.send, {
      userId,
      message: args.message,
    });
    return null;
  },
});

export const myUnread = query({
  args: {},
  handler: async (ctx) => {
    const userId = await getAuthUserId(ctx);
    if (!userId) throw new Error("Not authenticated");

    return await ctx.runQuery(components.notifications.lib.listUnread, {
      userId,
    });
  },
});
```

Note the reference path shape: a function in
`convex/components/notifications/lib.ts` is called as
`components.notifications.lib.send` from the app.

## Critical Rules

- Keep authentication in the app, because `ctx.auth` is not available inside
  components.
- Keep environment access in the app, because component functions cannot read
  `process.env`.
- Pass parent app IDs across the boundary as strings, because `Id` types become
  plain strings in the app-facing `ComponentApi`.
- Do not use `v.id("parentTable")` for app-owned tables inside component args or
  schema, because the component has no access to the app's table namespace.
- Import `query`, `mutation`, and `action` from the component's own
  `./_generated/server`, not the app's generated files.
- Do not expose component functions directly to clients. Create app wrappers
  when client access is needed, because components are internal and need
  auth/env wiring the app provides.
- If the component defines HTTP handlers, mount the routes in the app's
  `convex/http.ts`, because components cannot register their own HTTP routes.
- If the component needs pagination, use `paginator` from `convex-helpers`
  instead of built-in `.paginate()`, because `.paginate()` does not work across
  the component boundary.
- Add `args` and `returns` validators to all public component functions, because
  the component boundary requires explicit type contracts.

## Patterns

### Authentication and environment access

```ts
// Bad: component code cannot rely on app auth or env
const identity = await ctx.auth.getUserIdentity();
const apiKey = process.env.OPENAI_API_KEY;
```

```ts
// Good: the app resolves auth and env, then passes explicit values
const userId = await getAuthUserId(ctx);
if (!userId) throw new Error("Not authenticated");

await ctx.runAction(components.translator.translate, {
  userId,
  apiKey: process.env.OPENAI_API_KEY,
  text: args.text,
});
```

### Client-facing API

```ts
// Bad: assuming a component function is directly callable by clients
export const send = components.notifications.send;
```

```ts
// Good: re-export through an app mutation or query
export const sendNotification = mutation({
  args: { message: v.string() },
  returns: v.null(),
  handler: async (ctx, args) => {
    const userId = await getAuthUserId(ctx);
    if (!userId) throw new Error("Not authenticated");

    await ctx.runMutation(components.notifications.lib.send, {
      userId,
      message: args.message,
    });
    return null;
  },
});
```

### IDs across the boundary

```ts
// Bad: parent app table IDs are not valid component validators
args: {
  userId: v.id("users");
}
```

```ts
// Good: treat parent-owned IDs as strings at the boundary
args: {
  userId: v.string();
}
```

### Advanced Patterns

For additional patterns including function handles for callbacks, deriving
validators from schema, static configuration with a globals table, and
class-based client wrappers, see `references/advanced-patterns.md`.

## Validation

Try validation in this order:

1. `npx convex codegen --component-dir convex/components/<name>`
2. `npx convex codegen`
3. `npx convex dev`

Important:

- Fresh repos may fail these commands until `CONVEX_DEPLOYMENT` is configured.
- Until codegen runs, component-local `./_generated/*` imports and app-side
  `components.<name>...` references will not typecheck.
- If validation blocks on Convex login or deployment setup, stop and ask the
  user for that exact step instead of guessing.

## Reference Files

Read exactly one of these after the user confirms the goal:

- `references/local-components.md`
- `references/packaged-components.md`
- `references/hybrid-components.md`

Official docs:
[Authoring Components](https://docs.convex.dev/components/authoring)

## Checklist

- [ ] Asked the user what they want to build and confirmed the shape
- [ ] Read the matching reference file
- [ ] Confirmed a component is the right abstraction
- [ ] Planned tables, public API, boundaries, and app wrappers
- [ ] Component lives under `convex/components/<name>/` (or package layout if
      publishing)
- [ ] Component imports from its own `./_generated/server`
- [ ] Auth, env access, and HTTP routes stay in the app
- [ ] Parent app IDs cross the boundary as `v.string()`
- [ ] Public functions have `args` and `returns` validators
- [ ] Ran `npx convex dev` and fixed codegen or type issues

---

## 中文说明

# Convex 创建组件

创建可重用的 Convex 组件，具备清晰的边界和精简的面向应用的 API。

## 何时使用

- 在现有应用中创建新的 Convex 组件
- 将可重用的后端逻辑提取为组件
- 构建应当拥有自己的表和工作流的第三方集成
- 将 Convex 功能打包以在多个应用间复用

## 何时不要使用

- 应当归属于主应用的一次性业务逻辑
- 不需要 Convex 表或函数的轻量工具
- 应当保留在 `convex/` 中的应用级编排
- 普通 TypeScript 库就足够的场景

## 工作流程

1. 询问用户在构建什么以及最终目标是什么。如果仓库已经使得答案显而易见，请说明并在继续前确认。
2. 使用下面的决策树选择形态，并阅读对应的参考文件。
3. 判断组件是否合理。如果该功能不需要隔离的表、后端函数或可复用的持久化状态，优先选择普通应用代码或常规库。
4. 制定一个简短的计划，明确：
   - 组件拥有哪些表
   - 它暴露哪些公共函数
   - 哪些数据必须由应用传入（认证、环境变量、父级 ID）
   - 哪些作为包装器或 HTTP 挂载点留在应用中
5. 用 `convex.config.ts`、`schema.ts` 和函数文件创建组件结构。
6. 使用组件自身的 `./_generated/server` 导入来实现函数，而不是应用生成的文件。
7. 通过 `app.use(...)` 将组件接入应用。如果应用还没有 `convex/convex.config.ts`，则创建它。
8. 通过 `components.<name>`，使用 `ctx.runQuery`、`ctx.runMutation` 或 `ctx.runAction` 从应用中调用组件。
9. 如果 React 客户端、HTTP 调用方或公共 API 需要访问，请在应用中创建包装函数，而不是直接暴露组件函数。
10. 运行 `npx convex dev`，并在完成前修复代码生成、类型或边界问题。

## 选择形态

询问用户后，选择一条路径：

| 目标                                              | 形态             | 参考                                |
| ------------------------------------------------- | ---------------- | ----------------------------------- |
| 仅供本应用使用的组件                              | 本地             | `references/local-components.md`    |
| 发布或在多个应用间共享                            | 打包             | `references/packaged-components.md` |
| 用户明确需要本地 + 共享库代码                     | 混合             | `references/hybrid-components.md`   |
| 不确定                                            | 默认本地         | `references/local-components.md`    |

继续前请恰好阅读一个参考文件。

## 默认方法

除非用户明确想要 npm 包，否则默认使用本地组件：

- 将其放在 `convex/components/<componentName>/` 下
- 在其自身的 `convex.config.ts` 中用 `defineComponent(...)` 定义它
- 在应用的 `convex/convex.config.ts` 中用 `app.use(...)` 安装它
- 让 `npx convex dev` 生成组件自身的 `_generated/` 文件

## 组件骨架

一个带有一张表和两个函数的最小本地组件，外加应用接线。

```ts
// convex/components/notifications/convex.config.ts
import { defineComponent } from "convex/server";

export default defineComponent("notifications");
```

```ts
// convex/components/notifications/schema.ts
import { defineSchema, defineTable } from "convex/server";
import { v } from "convex/values";

export default defineSchema({
  notifications: defineTable({
    userId: v.string(),
    message: v.string(),
    read: v.boolean(),
  }).index("by_user", ["userId"]),
});
```

```ts
// convex/components/notifications/lib.ts
import { v } from "convex/values";
import { mutation, query } from "./_generated/server.js";

export const send = mutation({
  args: { userId: v.string(), message: v.string() },
  returns: v.id("notifications"),
  handler: async (ctx, args) => {
    return await ctx.db.insert("notifications", {
      userId: args.userId,
      message: args.message,
      read: false,
    });
  },
});

export const listUnread = query({
  args: { userId: v.string() },
  returns: v.array(
    v.object({
      _id: v.id("notifications"),
      _creationTime: v.number(),
      userId: v.string(),
      message: v.string(),
      read: v.boolean(),
    }),
  ),
  handler: async (ctx, args) => {
    return await ctx.db
      .query("notifications")
      .withIndex("by_user", (q) => q.eq("userId", args.userId))
      .filter((q) => q.eq(q.field("read"), false))
      .collect();
  },
});
```

```ts
// convex/convex.config.ts
import { defineApp } from "convex/server";
import notifications from "./components/notifications/convex.config.js";

const app = defineApp();
app.use(notifications);

export default app;
```

```ts
// convex/notifications.ts  (app-side wrapper)
import { v } from "convex/values";
import { mutation, query } from "./_generated/server";
import { components } from "./_generated/api";
import { getAuthUserId } from "@convex-dev/auth/server";

export const sendNotification = mutation({
  args: { message: v.string() },
  returns: v.null(),
  handler: async (ctx, args) => {
    const userId = await getAuthUserId(ctx);
    if (!userId) throw new Error("Not authenticated");

    await ctx.runMutation(components.notifications.lib.send, {
      userId,
      message: args.message,
    });
    return null;
  },
});

export const myUnread = query({
  args: {},
  handler: async (ctx) => {
    const userId = await getAuthUserId(ctx);
    if (!userId) throw new Error("Not authenticated");

    return await ctx.runQuery(components.notifications.lib.listUnread, {
      userId,
    });
  },
});
```

注意引用路径的形态：位于 `convex/components/notifications/lib.ts` 中的函数从应用中以
`components.notifications.lib.send` 的形式被调用。

## 关键规则

- 将认证保留在应用中，因为在组件内部无法使用 `ctx.auth`。
- 将环境访问保留在应用中，因为组件函数无法读取 `process.env`。
- 将父级应用 ID 以字符串形式跨边界传递，因为 `Id` 类型在面向应用的 `ComponentApi` 中会变成普通字符串。
- 不要在组件参数或 schema 中对应用拥有的表使用 `v.id("parentTable")`，因为组件无法访问应用的表命名空间。
- 从组件自身的 `./_generated/server` 导入 `query`、`mutation` 和 `action`，而不是应用生成的文件。
- 不要将组件函数直接暴露给客户端。需要客户端访问时创建应用包装器，因为组件是内部的，需要应用提供的认证/环境接线。
- 如果组件定义了 HTTP 处理器，请在应用的 `convex/http.ts` 中挂载路由，因为组件无法注册自己的 HTTP 路由。
- 如果组件需要分页，请使用 `convex-helpers` 中的 `paginator`，而不是内置的 `.paginate()`，因为 `.paginate()` 无法跨组件边界工作。
- 为所有公共组件函数添加 `args` 和 `returns` 验证器，因为组件边界需要明确的类型契约。

## 模式

### 认证与环境访问

```ts
// Bad: component code cannot rely on app auth or env
const identity = await ctx.auth.getUserIdentity();
const apiKey = process.env.OPENAI_API_KEY;
```

```ts
// Good: the app resolves auth and env, then passes explicit values
const userId = await getAuthUserId(ctx);
if (!userId) throw new Error("Not authenticated");

await ctx.runAction(components.translator.translate, {
  userId,
  apiKey: process.env.OPENAI_API_KEY,
  text: args.text,
});
```

### 面向客户端的 API

```ts
// Bad: assuming a component function is directly callable by clients
export const send = components.notifications.send;
```

```ts
// Good: re-export through an app mutation or query
export const sendNotification = mutation({
  args: { message: v.string() },
  returns: v.null(),
  handler: async (ctx, args) => {
    const userId = await getAuthUserId(ctx);
    if (!userId) throw new Error("Not authenticated");

    await ctx.runMutation(components.notifications.lib.send, {
      userId,
      message: args.message,
    });
    return null;
  },
});
```

### 跨边界的 ID

```ts
// Bad: parent app table IDs are not valid component validators
args: {
  userId: v.id("users");
}
```

```ts
// Good: treat parent-owned IDs as strings at the boundary
args: {
  userId: v.string();
}
```

### 高级模式

关于更多模式，包括用于回调的函数句柄、从 schema 派生验证器、用 globals 表实现静态配置，以及基于类的客户端包装器，参见 `references/advanced-patterns.md`。

## 验证

按以下顺序尝试验证：

1. `npx convex codegen --component-dir convex/components/<name>`
2. `npx convex codegen`
3. `npx convex dev`

重要提示：

- 在 `CONVEX_DEPLOYMENT` 配置好之前，全新的仓库可能会让这些命令失败。
- 在代码生成运行之前，组件本地的 `./_generated/*` 导入和应用侧的 `components.<name>...` 引用将无法通过类型检查。
- 如果验证因 Convex 登录或部署设置而受阻，请停止并向用户询问该具体步骤，而不是猜测。

## 参考文件

在用户确认目标后，恰好阅读以下其中之一：

- `references/local-components.md`
- `references/packaged-components.md`
- `references/hybrid-components.md`

官方文档：
[Authoring Components](https://docs.convex.dev/components/authoring)

## 检查清单

- [ ] 询问用户想构建什么并确认了形态
- [ ] 阅读了匹配的参考文件
- [ ] 确认组件是正确的抽象
- [ ] 规划了表、公共 API、边界和应用包装器
- [ ] 组件位于 `convex/components/<name>/` 下（如发布则采用包布局）
- [ ] 组件从其自身的 `./_generated/server` 导入
- [ ] 认证、环境访问和 HTTP 路由保留在应用中
- [ ] 父级应用 ID 以 `v.string()` 跨边界
- [ ] 公共函数具备 `args` 和 `returns` 验证器
- [ ] 运行了 `npx convex dev` 并修复了代码生成或类型问题
