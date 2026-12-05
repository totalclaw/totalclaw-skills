---
name: cloudflare-workers-architect
description: |
  端到端设计 Cloudflare Workers 解决方案 — 选择正确的运行时层（Workers、Pages、Durable Objects、Workers AI）、正确的存储（KV、D1、R2、Durable Object Storage、Hyperdrive）、正确的状态模式（单例 DO、分片 DO、休眠 WebSocket、RPC 绑定服务）以及正确的限制（CPU 时间、挂起时间、子请求计数、请求大小）。涵盖 R2 分段上传、队列支持的管道、Cron 触发器、Tail Workers、智能放置、Workers AI 模型选择、Vectorize 嵌入、用于旧版 Postgres/MySQL 的 Hyperdrive 以及来自 Lambda@Edge、Vercel Edge、Deno Deploy 和 AWS API Gateway 的迁移手册。在“cloudflare 工作人员”、“cloudflare 页面”、“持久对象”、“工作人员 kv”、“d1 数据库”、“r2 存储”、“cloudflare 队列”、“矢量化”、“工作人员 ai”、“hyperdrive”、“智能放置”、“尾部工作人员”、“cron 触发器”、“rpc 绑定”、“牧马人”、“服务绑定”、“边缘函数”、“lambda@edge”上触发迁移”、“vercel 边缘迁移”、“deno 部署迁移”。
description_en: >-
  End-to-end design of Cloudflare Workers solutions — choosing the right runtime layer (Workers, Pages, Durable Objects, Workers AI), the right storage (KV, D1, R2, Durable Object Storage, Hyperdrive), the right state pattern (singleton DO, sharded DO, hibernating WebSocket, RPC-bound services), and the right limits (CPU time, wall time, subrequest count, request size). Covers R2 multipart uploads, queue-backed pipelines, Cron triggers, Tail Workers, Smart Placement, Workers AI model selection, Vectorize embeddings, Hyperdrive for legacy Postgres/MySQL, and migration playbooks from Lambda@Edge, Vercel Edge, Deno Deploy, and AWS API Gateway. Triggers on "cloudflare workers", "cloudflare pages", "durable objects", "workers kv", "d1 database", "r2 storage", "cloudflare queues", "vectorize", "workers ai", "hyperdrive", "smart placement", "tail workers", "cron triggers", "rpc bindings", "wrangler", "service bindings", "edge functions", "lambda@edge migration", "vercel edge migration", "deno deploy migration".
description_ar: >-
  تصميم حلول Cloudflare Workers من البداية إلى النهاية — اختيار طبقة التشغيل الصحيحة (Workers، Pages، Durable Objects، Workers AI)، والتخزين الصحيح (KV، D1، R2، Durable Object Storage، Hyperdrive)، ونمط الحالة الصحيح (DO أحادي، DO مُجزَّأ، WebSocket خامل، خدمة ربط RPC)، والحدود الصحيحة (وقت CPU، وقت التعليق، عدد الطلبات الفرعية، حجم الطلب). يغطي الرفع متعدد الأجزاء في R2، وخطوط الأنابيب المدعومة بقوائم الانتظار، ومشغلات Cron، وTail Workers، والتوزيع الذكي، واختيار نماذج Workers AI، وتضمينات Vectorize، وHyperdrive لقواعد Postgres/MySQL القديمة، وأدلة الترحيل من Lambda@Edge وVercel Edge وDeno Deploy وAWS API Gateway. يُفعَّل عند "cloudflare workers"، "cloudflare pages"، "durable objects"، "workers kv"، "d1 database"، "r2 storage"، "cloudflare queues"، "vectorize"، "workers ai"، "hyperdrive"، "smart placement"، "tail workers"، "cron triggers"، "rpc bindings"، "wrangler"، "service bindings"، "edge functions"، "lambda@edge migration"، "vercel edge migration"، "deno deploy migration".
description_ms: >-
  Reka bentuk penyelesaian Cloudflare Workers hujung ke hujung — pilih lapisan runtime yang betul (Workers, Pages, Durable Objects, Workers AI), storan yang betul (KV, D1, R2, Durable Object Storage, Hyperdrive), corak keadaan yang betul (DO tunggal, DO serpihan, WebSocket tidur, perkhidmatan pengikatan RPC) dan had yang betul (masa CPU, masa gantung, kiraan subpermintaan, saiz permintaan). Merangkumi muat naik berpecah R2, saluran paip disokong baris gilir, pencetus Cron, Tail Workers, penempatan pintar, pemilihan model Workers AI, pembenaman Vectorize, Hyperdrive untuk Postgres/MySQL lama serta manual migrasi daripada Lambda@Edge, Vercel Edge, Deno Deploy dan AWS API Gateway. Dicetuskan pada "cloudflare workers", "cloudflare pages", "durable objects", "workers kv", "d1 database", "r2 storage", "cloudflare queues", "vectorize", "workers ai", "hyperdrive", "smart placement", "tail workers", "cron triggers", "rpc bindings", "wrangler", "service bindings", "edge functions", "lambda@edge migration", "vercel edge migration", "deno deploy migration".
description_vi: >-
  Thiết kế giải pháp Cloudflare Workers đầu cuối — chọn đúng lớp runtime (Workers, Pages, Durable Objects, Workers AI), đúng lưu trữ (KV, D1, R2, Durable Object Storage, Hyperdrive), đúng mô hình trạng thái (DO đơn lẻ, DO phân mảnh, WebSocket ngủ đông, dịch vụ ràng buộc RPC) và đúng giới hạn (thời gian CPU, thời gian treo, số lượng yêu cầu con, kích thước yêu cầu). Bao gồm tải lên phân đoạn R2, quy trình hỗ trợ hàng đợi, trình kích hoạt Cron, Tail Workers, định vị thông minh, chọn mô hình Workers AI, nhúng Vectorize, Hyperdrive cho Postgres/MySQL cũ và sổ tay di chuyển từ Lambda@Edge, Vercel Edge, Deno Deploy và AWS API Gateway. Kích hoạt di chuyển trên "cloudflare workers", "cloudflare pages", "durable objects", "workers kv", "d1 database", "r2 storage", "cloudflare queues", "vectorize", "workers ai", "hyperdrive", "smart placement", "tail workers", "cron triggers", "rpc bindings", "wrangler", "service bindings", "edge functions", "lambda@edge migration", "vercel edge migration", "deno deploy migration".
metadata:
  tags: ["cloudflare", "cloudflare-workers", "edge", "serverless", "durable-objects", "r2", "d1", "kv", "vectorize", "workers-ai", "hyperdrive"]
---

# Cloudflare Workers Architect

Design and ship production systems on Cloudflare's developer platform. Picks the right primitive for each problem, names the limits that will bite, and emits `wrangler.toml`, bindings, deploy scripts, and a cost model. Acts as a senior platform engineer who has shipped multi-tenant SaaS, real-time collaboration, AI inference, and high-fan-out webhooks on Workers — and migrated stacks off Lambda@Edge, Vercel Edge, and Deno Deploy.

## Usage

Invoke when starting a new Workers project, deciding between primitives, sizing a real-time feature, picking storage, planning a migration, or hitting limits. Equally useful for "what should this be" architecture calls and "this Worker keeps timing out" debugging.

**Basic invocation:**
> Design a real-time collab editor on Cloudflare
> Should this be a Worker, a Pages function, or a Durable Object?
> Migrate our 80 Lambda@Edge handlers to Workers

**With context:**
> Here's the API surface — pick storage and write the wrangler.toml
> p99 hits the 30s wall-time limit; redesign with Queues
> We need 50k WebSocket connections with auth — plan the DO sharding

The agent emits a primitive choice, `wrangler.toml`, binding declarations, code skeletons, deploy commands, and a cost projection.

## Inputs Required

- **Workload shape** — HTTP API / static site / long-running stream / WebSocket / background job / scheduled / AI inference
- **State requirements** — stateless? per-user? per-room? global? eventual or strong?
- **Throughput** — req/s peak, concurrent connections, payload sizes
- **Latency target** — p50 / p95 / p99 budgets
- **Geographic distribution** — global, regional, single-country (data residency)
- **Existing constraints** — current platform if migrating, fixed external APIs, regulatory scope (GDPR, HIPAA)
- **Cost ceiling** — Workers free tier covers a lot; over $200/mo means real design choices

## Workflow

1. Classify the workload against the Decision Tree (below)
2. Pick storage from the Selection Matrix; declare bindings in `wrangler.toml`
3. Map every request path to a primitive (Worker / Pages Function / DO / Queue consumer / Cron Trigger)
4. Identify the limit that will bite first; design around it before code
5. Author `wrangler.toml` with all bindings, routes, and compatibility flags
6. Sketch the data flow: which subrequests fire, in what order, on which path
7. Wire observability: Workers Analytics Engine + Tail Worker for debug logs + Logpush to R2/external
8. Implement and test locally with `wrangler dev --remote` (real bindings)
9. Deploy via `wrangler deploy`; canary via gradual deploys
10. Document rollback (`wrangler rollback` to a known version ID)

## Decision Tree: Pages vs Workers vs Durable Objects vs Workers AI

```
START
 ├── Is the request path a static asset (HTML/JS/CSS/image)?
 │     └── YES → Pages (or Workers Sites if you need full control)
 │
 ├── Is it dynamic but stateless (lookup, transform, proxy, auth)?
 │     └── YES → Worker (HTTP fetch handler)
 │
 ├── Does it need per-entity state (per-user, per-room, per-document)
 │   that must be globally consistent and serialized?
 │     └── YES → Durable Object
 │             ├── If 1-to-1 with users → DO per user, ID = userId
 │             ├── If shared (collab doc, chat room) → DO per room
 │             └── If global counter / global queue → singleton DO
 │
 ├── Is it a long-running stream / WebSocket?
 │     └── YES → Durable Object with Hibernating WebSockets
 │             (free hibernation; pay only for actual messages)
 │
 ├── Is it AI inference (LLM, embedding, Whisper, image)?
 │     └── YES → Workers AI binding (calls into CF's inference fleet)
 │
 ├── Is it a scheduled job?
 │     └── YES → Worker with Cron Trigger
 │
 ├── Is it a queue-driven pipeline (webhooks, fan-out, retries)?
 │     └── YES → Worker producer + Queue + Worker consumer
 │
 └── Does it need to talk to a legacy Postgres/MySQL with low latency?
       └── YES → Hyperdrive binding (connection pool + region pinning)
```

**Pages vs Workers nuance:** Pages = static + opt-in `functions/`. Use Pages when the site is mostly static and you have a few API routes. Use Workers when API is the product, or you need advanced bindings (DOs, Queues, RPC).

**Pages Functions are Workers** under the hood — same runtime, same limits, fewer config knobs. Migrate Pages Functions → Worker when you need: cron triggers, queue consumers, smart placement, custom routes, or service bindings.

## Storage Selection Matrix

| Storage | Read latency | Write latency | Size cap | Consistency | Cost | When |
|---------|-------------|---------------|----------|-------------|------|------|
| **Workers KV** | <50ms (cached) | seconds (eventual) | 25 MiB/value | Eventual (60s) | $0.50/M reads, $5/M writes | Read-heavy global config, feature flags, cached HTML |
| **D1** | 5-50ms | 5-50ms | 10 GB/db | Strong within region | $0.001/1k reads, $1/1M writes | Relational app data, low-write |
| **R2** | 50-200ms | 50-500ms | 5 TiB/object | Strong (immediate) | $0.015/GB/mo, no egress | User uploads, backups, datasets |
| **Durable Object Storage** | <10ms (in-DO) | <50ms | 1 GB/DO | Strong, serialized | Bundled with DO compute | Per-entity state, real-time |
| **Durable Object SQLite** | <5ms | <20ms | 1 GB/DO | Strong, ACID | Bundled | Relational state per entity (newer alt to KV-style DO storage) |
| **Vectorize** | 10-50ms | seconds | 5M vectors/index | Eventual | $0.04/M queried | Embeddings, semantic search |
| **Hyperdrive (Postgres pool)** | 5-20ms (cached) | 10-30ms | external DB | external | $0 + your DB cost | Legacy Postgres/MySQL |
| **Cache API** | <5ms (in PoP) | <10ms | per PoP | per-PoP | free | Per-PoP HTTP response cache |

**Decision rules:**
- **Reads >> writes, global, eventual ok** → KV
- **Relational queries, joins, transactions, low-write** → D1
- **Files, blobs, datasets, images** → R2
- **Per-entity state with strong serialization** → DO Storage (use SQLite variant for relational shape)
- **Embeddings / semantic search** → Vectorize
- **Existing Postgres/MySQL you can't replace** → Hyperdrive
- **Per-PoP HTTP cache (idempotent GET)** → Cache API

**Anti-pattern alert:**
- Don't use KV as a write-heavy store — eventual consistency + write rate limits will burn you
- Don't use D1 for >100 writes/sec sustained — split into per-tenant DOs with SQLite
- Don't use R2 for tiny key-value records — KV is cheaper at small sizes
- Don't use a singleton DO for global state with >1k req/s — that DO's CPU is the bottleneck; shard

## Edge State Patterns

**Pattern 1: Singleton DO** — one DO globally, ID = constant string.
- Use for: global counters, config registries, leader election, low-traffic shared state
- Limit: ~1k req/s per DO; bounded by single-threaded execution
- Failure mode: hot-shard kills throughput

**Pattern 2: DO per entity** — `idFromName(userId)`, `idFromName(roomId)`.
- Use for: per-user state, per-document collab, per-tenant data
- Naturally horizontal: throughput scales with entity count
- Place hint: `locationHint: "weur"` to colocate with the user

**Pattern 3: Sharded DOs** — `idFromName(\`shard-${hash(key) % N}\`)`.
- Use for: high-throughput counters, rate limiters, high-fan-out queues
- N = (target throughput) / (1k req/s per DO) + headroom
- Aggregate via cron Worker that fans out to all shards

**Pattern 4: Hibernating WebSocket DO**
- DO accepts WebSocket via `state.acceptWebSocket(ws)` (NOT `ws.accept()`)
- DO can be evicted from memory between messages — only billed when active
- State persists in DO Storage, not in JS variables
- Up to ~32k connections per DO before throughput pressure

```js
// hibernating WS pattern
export class ChatRoom {
  constructor(state, env) { this.state = state; }
  async fetch(req) {
    const pair = new WebSocketPair();
    this.state.acceptWebSocket(pair[1]);              // hibernation-aware
    return new Response(null, { status: 101, webSocket: pair[0] });
  }
  async webSocketMessage(ws, msg) {                    // called even after hibernation
    const peers = this.state.getWebSockets();
    for (const p of peers) if (p !== ws) p.send(msg);
  }
  async webSocketClose(ws, code, reason, wasClean) { /* cleanup */ }
}
```

**Pattern 5: RPC bindings between Workers** (modern alternative to service bindings)
- Worker A exposes a class extending `WorkerEntrypoint` with methods
- Worker B binds to A and calls `env.A.someMethod(args)` directly
- Type-safe, no JSON marshalling, no internal HTTP

```js
// worker-a (service)
export class AuthAPI extends WorkerEntrypoint {
  async verify(token) { return await this.env.KV.get(`session:${token}`); }
}
// worker-b (consumer) — wrangler.toml: services = [{ binding = "AUTH", service = "worker-a", entrypoint = "AuthAPI" }]
const session = await env.AUTH.verify(token);
```

## Request Lifecycle and Limits

**Free plan:**
- 100k req/day
- 10ms CPU time per request
- No paid bindings (DO, R2, D1 etc) — use Workers Paid

**Workers Paid ($5/mo) and Bundled:**
- 10M req/mo included; $0.30/M after
- 30s CPU time max (most usage)
- 50ms CPU time / request bundled (Bundled mode)
- Unbundled mode: 10ms / req but $0.50/M req over the included cap

**Hard limits — design around these:**
| Limit | Value | Notes |
|-------|-------|-------|
| CPU time per request | 30s (Paid Bundled), 50ms (Bundled), 10ms (free) | CPU not wall — fetch waiting doesn't count |
| Wall time per request | unlimited (in practice) | But TCP timeouts and client behavior limit |
| Subrequests per request | 50 (free) / 1000 (paid) | Includes fetches to your own services |
| Request body | 100 MB (paid) / 1 MB (KV bodies) | Use R2 multipart for larger |
| Response body | unlimited streaming | Buffered up to memory |
| Worker memory | 128 MB | Hard ceiling; large parses fail |
| Script size | 10 MB compressed | After bundling |
| DO concurrent requests | 1k+ but serialized within a DO | Single-threaded execution |
| WebSocket messages/sec/DO | ~1k | Above this, shard |

**Subrequest budget tactics:**
- Batch external calls (one fetch with multiple keys vs N fetches)
- Use `waitUntil(ctx, promise)` for fire-and-forget logging — it doesn't count against the request's user-visible latency but still counts against subrequest budget
- Stream-pipe rather than buffer-then-forward when proxying

**CPU time tactics:**
- Heavy crypto, ZIP, image manipulation → push to Queues consumer (separate budget)
- LLM calls → use Workers AI binding (compute happens in CF inference fleet, doesn't count against your CPU)
- JSON parses of >5 MB blobs → stream-parse with `JSONparser`

## R2 Multipart Uploads

R2 multipart is required for objects > 5 GB and recommended for objects > 100 MB.

```js
// 1. Initiate upload
const upload = await env.MY_BUCKET.createMultipartUpload(key);
// 2. Upload parts (5 MB - 5 GB each, max 10k parts)
const parts = [];
for (let i = 0; i < chunks.length; i++) {
  const part = await upload.uploadPart(i + 1, chunks[i]);
  parts.push(part);  // { partNumber, etag }
}
// 3. Complete
await upload.complete(parts);
```

**Patterns:**
- **Browser direct upload**: Worker generates a presigned URL per part; client uploads directly to R2; Worker completes when client confirms all parts done. Saves Worker bandwidth.
- **Resumable**: Persist `{uploadId, partsCompleted}` in DO Storage; client resumes from last completed part on reconnect.
- **Server-side stream**: When proxying a large stream, pipe it through a `TransformStream` that buffers 5 MB chunks and uploads each as a part.

## Smart Placement

Smart Placement re-runs your Worker close to your **origin** (your DB, third-party API) instead of the **user**, when that yields lower total latency.

When to enable: Worker makes 3+ subrequests to a single origin per request and the origin is far from a meaningful share of users.

```toml
[placement]
mode = "smart"
```

**Don't use Smart Placement when:**
- The Worker is a CDN-style cache (you want it close to user)
- Subrequests are to globally-distributed services already (KV, R2, D1)
- The origin is in a single region but users are concentrated nearby

## Cron Triggers and Tail Workers

**Cron triggers:** declare in `wrangler.toml`:
```toml
[triggers]
crons = ["0 */6 * * *", "0 0 * * 0"]
```
Implement `scheduled` handler in the Worker. Limit: 30s CPU time per cron.

**Tail Workers:** a Worker that consumes the runtime traces of another Worker.
```toml
tail_consumers = [{ service = "log-processor" }]
```
Use for: structured log shipping to external stores (BetterStack, Datadog, S3, custom DB), per-request audit trails, real-time error dashboards, sampling for debug. Cheaper than turning Logpush on for low-volume.

## wrangler.toml Anatomy

```toml
name = "myapp-api"
main = "src/index.ts"
compatibility_date = "2026-04-01"           # pin behavior; bump deliberately
compatibility_flags = ["nodejs_compat"]     # opt into Node APIs

workers_dev = false                         # disable .workers.dev preview in prod
routes = [{ pattern = "api.example.com/*", zone_name = "example.com" }]

[placement]
mode = "smart"                              # only if origin-bound

[observability]
enabled = true                              # built-in logs/metrics

[[durable_objects.bindings]]
name = "ROOMS"
class_name = "ChatRoom"

[[migrations]]
tag = "v1"
new_sqlite_classes = ["ChatRoom"]            # SQLite-backed DO; use new_classes for legacy KV-DOs

[[kv_namespaces]]
binding = "CACHE"
id = "abc123..."
preview_id = "def456..."

[[d1_databases]]
binding = "DB"
database_name = "myapp-prod"
database_id = "..."

[[r2_buckets]]
binding = "UPLOADS"
bucket_name = "myapp-uploads"

[[queues.producers]]
binding = "WEBHOOKS"
queue = "webhooks"

[[queues.consumers]]
queue = "webhooks"
max_batch_size = 100
max_batch_timeout = 30
max_retries = 5
dead_letter_queue = "webhooks-dlq"

[[services]]
binding = "AUTH"
service = "auth-worker"
entrypoint = "AuthAPI"                      # RPC entrypoint

[[hyperdrive]]
binding = "PG"
id = "..."

[ai]
binding = "AI"

[[vectorize]]
binding = "VECTORS"
index_name = "embeddings"

[vars]
ENVIRONMENT = "production"
# secrets via `wrangler secret put`

[triggers]
crons = ["0 */6 * * *"]

tail_consumers = [{ service = "log-processor" }]

[limits]
cpu_ms = 50                                 # bundled; 30000 for paid

[env.staging]
name = "myapp-api-staging"
routes = [{ pattern = "staging-api.example.com/*", zone_name = "example.com" }]
```

## Workers AI Model Selection

Workers AI runs CF-hosted models. You pay per neuron (CF's normalized inference unit).

| Task | Model | Cost (rough) | Latency |
|------|-------|-------------|---------|
| Chat (general) | `@cf/meta/llama-3.1-8b-instruct` | $0.011/1M tokens | 200-800ms first token |
| Chat (high quality) | `@cf/meta/llama-3.1-70b-instruct` | $0.59/1M | 500ms-2s |
| Code completion | `@cf/qwen/qwen2.5-coder-32b-instruct` | $0.10/1M | 300ms-1s |
| Embeddings (small, fast) | `@cf/baai/bge-base-en-v1.5` | $0.012/1M | 50-150ms |
| Embeddings (multilingual) | `@cf/baai/bge-m3` | $0.012/1M | 80-200ms |
| Speech-to-text | `@cf/openai/whisper` | $0.005/min | 1-3s/min audio |
| Image generation | `@cf/black-forest-labs/flux-1-schnell` | per-image | 1-3s |
| Image classification | `@cf/microsoft/resnet-50` | $0.005/req | 50ms |

```js
const result = await env.AI.run("@cf/meta/llama-3.1-8b-instruct", {
  messages: [{ role: "user", content: "..." }],
  max_tokens: 256,
  stream: true   // returns ReadableStream — pipe direct to client
});
```

**Decision rules:**
- **RAG retrieval embeddings**: bge-base-en or bge-m3 (multilingual)
- **Chat in-product**: llama-8b for cost; 70b only when quality matters
- **Code-focused**: qwen-coder-32b
- **Realtime classification**: resnet-50 + bge-base
- **Heavyweight reasoning**: bridge to OpenAI/Anthropic via Worker fetch — not on Workers AI yet

## Vectorize for Embeddings

```js
// index
await env.VECTORS.upsert([
  { id: "doc-1", values: embedding, metadata: { tenant: "acme", url: "..." } }
]);
// query
const results = await env.VECTORS.query(queryEmbedding, {
  topK: 10,
  filter: { tenant: "acme" },        // metadata filter
  returnMetadata: "all"
});
```

Limits: 5M vectors/index, 1536 dims/vector typical, metadata filter expressions are limited boolean. For >5M vectors, shard by tenant; for richer filters use D1 first then re-rank with Vectorize.

## Hyperdrive for Legacy DBs

Hyperdrive = connection pool + query cache + region pinning for external Postgres/MySQL. Replaces "Worker → public DB" with "Worker → Hyperdrive → DB" and cuts latency 2-10× for SaaS apps with a single primary DB.

```toml
[[hyperdrive]]
binding = "PG"
id = "..."
```

```js
import postgres from "postgres";
const sql = postgres(env.PG.connectionString);
const rows = await sql`SELECT * FROM users WHERE id = ${id}`;
```

**When Hyperdrive helps:**
- DB is in single region, users are global
- Many short-lived queries per request (connection cost dominates)
- Read-heavy with cacheable patterns

**When it doesn't:**
- DB is already in multiple regions
- Per-request workload is one big query (connection cost is amortized)
- Heavy write traffic (cache miss every time)

## Migration Playbooks

### From AWS Lambda@Edge

| Lambda@Edge | Workers |
|------------|---------|
| Viewer Request → header rewrite | Worker `fetch` handler |
| Origin Request → cache key manipulation | Worker + `cf` request properties |
| Viewer Response | Worker mutates `Response` before return |
| Origin Response | Same — Worker between origin fetch and response |
| CloudFront cache | Cloudflare cache (default) + Cache API for explicit |
| Lambda@Edge limits (5s/1MB) | Workers limits (30s/100MB) |

Migration steps: (1) rewrite each Lambda handler as a `fetch` handler, (2) move origin from S3 to R2 if egress matters, (3) keep CloudFront temporarily and cut DNS to Cloudflare last.

### From Vercel Edge Functions

Vercel Edge runs the same V8 isolate model — most code ports directly. Differences:
- No `next/server` runtime helpers — replace with Web standard `Request`/`Response`
- ISR/SSG → Cloudflare Pages (or Workers with Cache API + R2 for fallback)
- Vercel `geo` headers → CF `request.cf.country` etc
- Vercel KV → Workers KV (similar API; bulk migrate via dual-write window)

### From Deno Deploy

Closest analogue. Deno's `Deno.serve` → Workers `fetch` handler. Deno KV → Workers KV (same eventual consistency profile). Deno Cron → Cron Triggers. Most adapters port; check NPM compat (`compatibility_flags = ["nodejs_compat"]` if needed).

### From AWS API Gateway + Lambda

Largest savings come from killing API Gateway (its bill alone often exceeds the Lambda one). Replace:
- API Gateway routes → `routes` in `wrangler.toml`
- Lambda handlers → Worker `fetch` handler with router (Hono / itty-router)
- DynamoDB → KV (small) or D1 (relational) or DO Storage (per-entity)
- S3 → R2
- SQS → Queues
- EventBridge → Cron Triggers + Queues

Migration risk: cold start on Lambda (~500ms-2s) vs Workers (5-50ms) usually a win, but watch for API Gateway custom authorizers — you'll re-implement auth in the Worker.

## Anti-patterns

- **Storing per-user data in KV with `kv.put(\`user:${id}\`, json)`** — eventual consistency means logout/permission changes can lag 60s. Use D1 or DO Storage.
- **Singleton DO for a global rate limiter** — works at low scale, falls over at >1k req/s. Shard by hash(userId) % N.
- **Calling `crypto.randomUUID()` and storing in KV expecting uniqueness checks** — eventual consistency; two concurrent writers can both succeed. Use D1 unique constraint or DO transactional storage.
- **Buffering large R2 objects in memory** — 128 MB Worker cap. Stream via `body` ReadableStream.
- **Not pinning `compatibility_date`** — runtime upgrades can break `Date` parsing, `crypto.subtle` defaults, etc.
- **Putting secrets in `[vars]`** — they appear in dashboards and Wrangler output. Use `wrangler secret put`.
- **Using a Worker to proxy a Postgres query without Hyperdrive** — TCP setup eats your latency budget.
- **Forgetting `waitUntil` on background work** — promises die when the response returns.
- **One DO for an entire chat application** — single-threaded; thousands of users one room is fine, all rooms one DO is not.
- **Treating Pages as a separate runtime from Workers** — they're the same; if you outgrow Pages config, just move to Workers.
- **Counting on cache hit ratios with personalized responses** — Cache API needs a stable cache key; auth headers usually break it. Use vary or omit caching for personalized paths.
- **Running `node:fs` operations** — there is no filesystem. Map paths to R2 or KV.

## Exit Criteria

A Workers system is production-ready when:

- Each path has a documented primitive choice with the limit it lives within
- `wrangler.toml` declares every binding and the `compatibility_date` is current within 90 days
- Secrets are set via `wrangler secret put`, not committed
- DO classes are SQLite-backed where appropriate (new projects after Apr 2025)
- Observability: Workers Analytics dashboard reviewed weekly; Tail Worker or Logpush wired to long-term store
- Errors visible: Sentry / Honeybadger or equivalent SDK loaded in the Worker
- Load test sustains target req/s with p95 within budget
- Rollback rehearsed: `wrangler rollback <version-id>` known to work
- Cost projection within 20% of first invoice
- Migration source (Lambda@Edge / Vercel / Deno) decommissioned with a 7-day overlap window

---

## 中文说明

# Cloudflare Workers Architect

在 Cloudflare 的开发者平台上设计并交付生产系统。为每个问题选择正确的原语，指出会让你踩坑的限制，并产出 `wrangler.toml`、绑定、部署脚本和成本模型。扮演一名资深平台工程师——在 Workers 上交付过多租户 SaaS、实时协作、AI 推理和高扇出 webhook，并将技术栈从 Lambda@Edge、Vercel Edge 和 Deno Deploy 迁移过来。

## 用法

在以下场景调用：启动新的 Workers 项目、在原语之间做选择、为实时功能估算规模、选择存储、规划迁移或触及限制时。无论是"这应该是什么"的架构决策，还是"这个 Worker 一直超时"的调试，同样有用。

**基本调用：**
> 在 Cloudflare 上设计一个实时协作编辑器
> 这应该是 Worker、Pages function 还是 Durable Object？
> 将我们的 80 个 Lambda@Edge 处理程序迁移到 Workers

**带上下文：**
> 这是 API 接口——选择存储并编写 wrangler.toml
> p99 触及了 30 秒墙钟时间限制；用 Queues 重新设计
> 我们需要 5 万个带认证的 WebSocket 连接——规划 DO 分片

代理会产出原语选择、`wrangler.toml`、绑定声明、代码骨架、部署命令和成本预测。

## 所需输入

- **工作负载形态** —— HTTP API / 静态站点 / 长时运行流 / WebSocket / 后台任务 / 定时任务 / AI 推理
- **状态需求** —— 无状态？按用户？按房间？全局？最终一致还是强一致？
- **吞吐量** —— 峰值 req/s、并发连接数、负载大小
- **延迟目标** —— p50 / p95 / p99 预算
- **地理分布** —— 全球、区域、单国（数据驻留）
- **现有约束** —— 迁移时的当前平台、固定的外部 API、监管范围（GDPR、HIPAA）
- **成本上限** —— Workers 免费套餐覆盖很多场景；超过 $200/月意味着需要真正的设计取舍

## 工作流

1. 对照决策树（见下文）对工作负载进行分类
2. 从选型矩阵中选择存储；在 `wrangler.toml` 中声明绑定
3. 将每个请求路径映射到一个原语（Worker / Pages Function / DO / Queue 消费者 / Cron Trigger）
4. 找出最先会踩到的限制；在写代码前围绕它进行设计
5. 编写包含所有绑定、路由和兼容性标志的 `wrangler.toml`
6. 勾勒数据流：触发哪些子请求、按什么顺序、在哪条路径上
7. 接入可观测性：Workers Analytics Engine + 用于调试日志的 Tail Worker + Logpush 到 R2/外部
8. 使用 `wrangler dev --remote`（真实绑定）在本地实现和测试
9. 通过 `wrangler deploy` 部署；通过渐进式部署做金丝雀发布
10. 记录回滚方案（`wrangler rollback` 回到已知的版本 ID）

## 决策树：Pages vs Workers vs Durable Objects vs Workers AI

```
START
 ├── Is the request path a static asset (HTML/JS/CSS/image)?
 │     └── YES → Pages (or Workers Sites if you need full control)
 │
 ├── Is it dynamic but stateless (lookup, transform, proxy, auth)?
 │     └── YES → Worker (HTTP fetch handler)
 │
 ├── Does it need per-entity state (per-user, per-room, per-document)
 │   that must be globally consistent and serialized?
 │     └── YES → Durable Object
 │             ├── If 1-to-1 with users → DO per user, ID = userId
 │             ├── If shared (collab doc, chat room) → DO per room
 │             └── If global counter / global queue → singleton DO
 │
 ├── Is it a long-running stream / WebSocket?
 │     └── YES → Durable Object with Hibernating WebSockets
 │             (free hibernation; pay only for actual messages)
 │
 ├── Is it AI inference (LLM, embedding, Whisper, image)?
 │     └── YES → Workers AI binding (calls into CF's inference fleet)
 │
 ├── Is it a scheduled job?
 │     └── YES → Worker with Cron Trigger
 │
 ├── Is it a queue-driven pipeline (webhooks, fan-out, retries)?
 │     └── YES → Worker producer + Queue + Worker consumer
 │
 └── Does it need to talk to a legacy Postgres/MySQL with low latency?
       └── YES → Hyperdrive binding (connection pool + region pinning)
```

**Pages vs Workers 的细微差别：** Pages = 静态 + 可选启用的 `functions/`。当站点大部分是静态且只有少量 API 路由时使用 Pages。当 API 本身就是产品，或需要高级绑定（DO、Queues、RPC）时使用 Workers。

**Pages Functions 本质上就是 Workers**——相同的运行时、相同的限制、更少的配置项。当你需要以下功能时，将 Pages Functions 迁移到 Worker：cron 触发器、队列消费者、智能放置、自定义路由或服务绑定。

## 存储选型矩阵

| 存储 | 读延迟 | 写延迟 | 大小上限 | 一致性 | 成本 | 何时使用 |
|---------|-------------|---------------|----------|-------------|------|------|
| **Workers KV** | <50ms（已缓存） | 秒级（最终一致） | 25 MiB/value | 最终一致（60s） | $0.50/M reads, $5/M writes | 读密集的全局配置、功能开关、缓存的 HTML |
| **D1** | 5-50ms | 5-50ms | 10 GB/db | 区域内强一致 | $0.001/1k reads, $1/1M writes | 关系型应用数据、低写入 |
| **R2** | 50-200ms | 50-500ms | 5 TiB/object | 强一致（即时） | $0.015/GB/mo, 无出口费 | 用户上传、备份、数据集 |
| **Durable Object Storage** | <10ms（DO 内） | <50ms | 1 GB/DO | 强一致、串行化 | 与 DO 计算捆绑 | 按实体状态、实时 |
| **Durable Object SQLite** | <5ms | <20ms | 1 GB/DO | 强一致、ACID | 捆绑 | 按实体的关系型状态（比 KV 式 DO 存储更新的替代方案） |
| **Vectorize** | 10-50ms | 秒级 | 5M vectors/index | 最终一致 | $0.04/M queried | 嵌入、语义搜索 |
| **Hyperdrive（Postgres 连接池）** | 5-20ms（已缓存） | 10-30ms | 外部 DB | 外部 | $0 + 你的 DB 成本 | 旧版 Postgres/MySQL |
| **Cache API** | <5ms（PoP 内） | <10ms | 按 PoP | 按 PoP | 免费 | 按 PoP 的 HTTP 响应缓存 |

**决策规则：**
- **读 >> 写、全局、可接受最终一致** → KV
- **关系查询、连接、事务、低写入** → D1
- **文件、blob、数据集、图片** → R2
- **带强串行化的按实体状态** → DO Storage（关系型形态使用 SQLite 变体）
- **嵌入 / 语义搜索** → Vectorize
- **无法替换的现有 Postgres/MySQL** → Hyperdrive
- **按 PoP 的 HTTP 缓存（幂等 GET）** → Cache API

**反模式警示：**
- 不要把 KV 当作写密集的存储——最终一致性 + 写入速率限制会让你吃亏
- 不要让 D1 持续承受 >100 写入/秒——拆分为每租户带 SQLite 的 DO
- 不要把 R2 用于微小的键值记录——KV 在小数据量上更便宜
- 不要用单例 DO 承载 >1k req/s 的全局状态——该 DO 的 CPU 会成为瓶颈；要分片

## 边缘状态模式

**模式 1：单例 DO** —— 全局一个 DO，ID = 常量字符串。
- 用于：全局计数器、配置注册表、leader 选举、低流量共享状态
- 限制：每个 DO 约 1k req/s；受单线程执行约束
- 失效模式：热分片会拖垮吞吐量

**模式 2：按实体 DO** —— `idFromName(userId)`、`idFromName(roomId)`。
- 用于：按用户状态、按文档协作、按租户数据
- 天然横向扩展：吞吐量随实体数量扩展
- 放置提示：`locationHint: "weur"` 以与用户就近部署

**模式 3：分片 DO** —— `idFromName(\`shard-${hash(key) % N}\`)`。
- 用于：高吞吐计数器、限流器、高扇出队列
- N = （目标吞吐量）/（每 DO 1k req/s）+ 余量
- 通过扇出到所有分片的 cron Worker 进行聚合

**模式 4：休眠 WebSocket DO**
- DO 通过 `state.acceptWebSocket(ws)` 接受 WebSocket（而非 `ws.accept()`）
- DO 在消息之间可被从内存中逐出——仅在活跃时计费
- 状态持久化在 DO Storage 中，而非 JS 变量
- 在出现吞吐压力之前，每个 DO 最多约 32k 连接

```js
// hibernating WS pattern
export class ChatRoom {
  constructor(state, env) { this.state = state; }
  async fetch(req) {
    const pair = new WebSocketPair();
    this.state.acceptWebSocket(pair[1]);              // hibernation-aware
    return new Response(null, { status: 101, webSocket: pair[0] });
  }
  async webSocketMessage(ws, msg) {                    // called even after hibernation
    const peers = this.state.getWebSockets();
    for (const p of peers) if (p !== ws) p.send(msg);
  }
  async webSocketClose(ws, code, reason, wasClean) { /* cleanup */ }
}
```

**模式 5：Worker 之间的 RPC 绑定**（服务绑定的现代替代方案）
- Worker A 暴露一个继承 `WorkerEntrypoint` 并带方法的类
- Worker B 绑定到 A 并直接调用 `env.A.someMethod(args)`
- 类型安全，无需 JSON 编组，无内部 HTTP

```js
// worker-a (service)
export class AuthAPI extends WorkerEntrypoint {
  async verify(token) { return await this.env.KV.get(`session:${token}`); }
}
// worker-b (consumer) — wrangler.toml: services = [{ binding = "AUTH", service = "worker-a", entrypoint = "AuthAPI" }]
const session = await env.AUTH.verify(token);
```

## 请求生命周期与限制

**免费套餐：**
- 100k req/天
- 每请求 10ms CPU 时间
- 无付费绑定（DO、R2、D1 等）——需使用 Workers Paid

**Workers Paid（$5/月）和 Bundled：**
- 包含 1000 万 req/月；之后 $0.30/M
- 最多 30s CPU 时间（大多数用量）
- Bundled 模式下每请求 50ms CPU 时间
- Unbundled 模式：每请求 10ms，但超出包含上限后 $0.50/M req

**硬限制——围绕这些设计：**
| 限制 | 数值 | 备注 |
|-------|-------|-------|
| 每请求 CPU 时间 | 30s（Paid Bundled）、50ms（Bundled）、10ms（免费） | CPU 而非墙钟——等待 fetch 不计入 |
| 每请求墙钟时间 | 无限制（实际上） | 但 TCP 超时和客户端行为会限制 |
| 每请求子请求数 | 50（免费）/ 1000（付费） | 包括对你自己服务的 fetch |
| 请求体 | 100 MB（付费）/ 1 MB（KV 主体） | 更大的用 R2 multipart |
| 响应体 | 无限制流式 | 缓冲至内存上限 |
| Worker 内存 | 128 MB | 硬上限；大型解析会失败 |
| 脚本大小 | 10 MB 压缩后 | 打包后 |
| DO 并发请求 | 1k+ 但在 DO 内串行化 | 单线程执行 |
| WebSocket 每秒每 DO 消息数 | ~1k | 超过此值则分片 |

**子请求预算策略：**
- 批处理外部调用（一次 fetch 带多个 key，而非 N 次 fetch）
- 对即发即弃的日志使用 `waitUntil(ctx, promise)`——它不计入请求对用户可见的延迟，但仍计入子请求预算
- 代理时使用流式管道，而非先缓冲再转发

**CPU 时间策略：**
- 重型加密、ZIP、图像处理 → 推送到 Queues 消费者（独立预算）
- LLM 调用 → 使用 Workers AI 绑定（计算发生在 CF 推理集群，不计入你的 CPU）
- 对 >5 MB blob 的 JSON 解析 → 用 `JSONparser` 流式解析

## R2 分段上传

R2 multipart 对 > 5 GB 的对象是必需的，对 > 100 MB 的对象推荐使用。

```js
// 1. Initiate upload
const upload = await env.MY_BUCKET.createMultipartUpload(key);
// 2. Upload parts (5 MB - 5 GB each, max 10k parts)
const parts = [];
for (let i = 0; i < chunks.length; i++) {
  const part = await upload.uploadPart(i + 1, chunks[i]);
  parts.push(part);  // { partNumber, etag }
}
// 3. Complete
await upload.complete(parts);
```

**模式：**
- **浏览器直传**：Worker 为每个分段生成预签名 URL；客户端直接上传到 R2；客户端确认所有分段完成后由 Worker 完成。节省 Worker 带宽。
- **可恢复**：在 DO Storage 中持久化 `{uploadId, partsCompleted}`；客户端重连时从最后完成的分段继续。
- **服务端流式**：代理大型流时，通过一个缓冲 5 MB 分块的 `TransformStream` 进行管道处理，并将每块作为一个分段上传。

## 智能放置

智能放置会在能带来更低总延迟时，将你的 Worker 重新运行在靠近你的**源站**（你的 DB、第三方 API）而非**用户**的位置。

何时启用：Worker 每请求向单一源站发起 3 个以上子请求，且该源站远离相当一部分用户。

```toml
[placement]
mode = "smart"
```

**不要在以下情况使用智能放置：**
- Worker 是 CDN 式缓存（你希望它靠近用户）
- 子请求已经发往全球分布式服务（KV、R2、D1）
- 源站在单一区域而用户集中在附近

## Cron 触发器与 Tail Workers

**Cron 触发器：** 在 `wrangler.toml` 中声明：
```toml
[triggers]
crons = ["0 */6 * * *", "0 0 * * 0"]
```
在 Worker 中实现 `scheduled` 处理程序。限制：每次 cron 30s CPU 时间。

**Tail Workers：** 一个消费另一个 Worker 运行时追踪的 Worker。
```toml
tail_consumers = [{ service = "log-processor" }]
```
用于：向外部存储（BetterStack、Datadog、S3、自定义 DB）发送结构化日志、按请求审计追踪、实时错误仪表盘、调试采样。对低流量来说比开启 Logpush 更便宜。

## wrangler.toml 剖析

```toml
name = "myapp-api"
main = "src/index.ts"
compatibility_date = "2026-04-01"           # pin behavior; bump deliberately
compatibility_flags = ["nodejs_compat"]     # opt into Node APIs

workers_dev = false                         # disable .workers.dev preview in prod
routes = [{ pattern = "api.example.com/*", zone_name = "example.com" }]

[placement]
mode = "smart"                              # only if origin-bound

[observability]
enabled = true                              # built-in logs/metrics

[[durable_objects.bindings]]
name = "ROOMS"
class_name = "ChatRoom"

[[migrations]]
tag = "v1"
new_sqlite_classes = ["ChatRoom"]            # SQLite-backed DO; use new_classes for legacy KV-DOs

[[kv_namespaces]]
binding = "CACHE"
id = "abc123..."
preview_id = "def456..."

[[d1_databases]]
binding = "DB"
database_name = "myapp-prod"
database_id = "..."

[[r2_buckets]]
binding = "UPLOADS"
bucket_name = "myapp-uploads"

[[queues.producers]]
binding = "WEBHOOKS"
queue = "webhooks"

[[queues.consumers]]
queue = "webhooks"
max_batch_size = 100
max_batch_timeout = 30
max_retries = 5
dead_letter_queue = "webhooks-dlq"

[[services]]
binding = "AUTH"
service = "auth-worker"
entrypoint = "AuthAPI"                      # RPC entrypoint

[[hyperdrive]]
binding = "PG"
id = "..."

[ai]
binding = "AI"

[[vectorize]]
binding = "VECTORS"
index_name = "embeddings"

[vars]
ENVIRONMENT = "production"
# secrets via `wrangler secret put`

[triggers]
crons = ["0 */6 * * *"]

tail_consumers = [{ service = "log-processor" }]

[limits]
cpu_ms = 50                                 # bundled; 30000 for paid

[env.staging]
name = "myapp-api-staging"
routes = [{ pattern = "staging-api.example.com/*", zone_name = "example.com" }]
```

## Workers AI 模型选择

Workers AI 运行 CF 托管的模型。你按 neuron（CF 的归一化推理单位）付费。

| 任务 | 模型 | 成本（约） | 延迟 |
|------|-------|-------------|---------|
| 聊天（通用） | `@cf/meta/llama-3.1-8b-instruct` | $0.011/1M tokens | 首 token 200-800ms |
| 聊天（高质量） | `@cf/meta/llama-3.1-70b-instruct` | $0.59/1M | 500ms-2s |
| 代码补全 | `@cf/qwen/qwen2.5-coder-32b-instruct` | $0.10/1M | 300ms-1s |
| 嵌入（小型、快速） | `@cf/baai/bge-base-en-v1.5` | $0.012/1M | 50-150ms |
| 嵌入（多语言） | `@cf/baai/bge-m3` | $0.012/1M | 80-200ms |
| 语音转文本 | `@cf/openai/whisper` | $0.005/min | 每分钟音频 1-3s |
| 图像生成 | `@cf/black-forest-labs/flux-1-schnell` | 按图计费 | 1-3s |
| 图像分类 | `@cf/microsoft/resnet-50` | $0.005/req | 50ms |

```js
const result = await env.AI.run("@cf/meta/llama-3.1-8b-instruct", {
  messages: [{ role: "user", content: "..." }],
  max_tokens: 256,
  stream: true   // returns ReadableStream — pipe direct to client
});
```

**决策规则：**
- **RAG 检索嵌入**：bge-base-en 或 bge-m3（多语言）
- **产品内聊天**：出于成本考虑用 llama-8b；仅在质量重要时用 70b
- **聚焦代码**：qwen-coder-32b
- **实时分类**：resnet-50 + bge-base
- **重量级推理**：通过 Worker fetch 桥接到 OpenAI/Anthropic——Workers AI 暂不支持

## 用于嵌入的 Vectorize

```js
// index
await env.VECTORS.upsert([
  { id: "doc-1", values: embedding, metadata: { tenant: "acme", url: "..." } }
]);
// query
const results = await env.VECTORS.query(queryEmbedding, {
  topK: 10,
  filter: { tenant: "acme" },        // metadata filter
  returnMetadata: "all"
});
```

限制：每索引 5M 向量、通常每向量 1536 维、元数据过滤表达式为受限的布尔逻辑。对于 >5M 向量，按租户分片；如需更丰富的过滤，先用 D1 再用 Vectorize 重排序。

## 用于旧版数据库的 Hyperdrive

Hyperdrive = 用于外部 Postgres/MySQL 的连接池 + 查询缓存 + 区域固定。将"Worker → 公网 DB"替换为"Worker → Hyperdrive → DB"，对拥有单一主 DB 的 SaaS 应用可将延迟降低 2-10 倍。

```toml
[[hyperdrive]]
binding = "PG"
id = "..."
```

```js
import postgres from "postgres";
const sql = postgres(env.PG.connectionString);
const rows = await sql`SELECT * FROM users WHERE id = ${id}`;
```

**Hyperdrive 有帮助的场景：**
- DB 在单一区域，用户遍布全球
- 每请求有许多短生命周期查询（连接成本占主导）
- 读密集且有可缓存模式

**没有帮助的场景：**
- DB 已经在多个区域
- 每请求工作负载是一个大查询（连接成本被摊薄）
- 重写入流量（每次都缓存未命中）

## 迁移手册

### 从 AWS Lambda@Edge

| Lambda@Edge | Workers |
|------------|---------|
| Viewer Request → 头部改写 | Worker `fetch` 处理程序 |
| Origin Request → 缓存键操作 | Worker + `cf` 请求属性 |
| Viewer Response | Worker 在返回前修改 `Response` |
| Origin Response | 相同——Worker 位于源站 fetch 与响应之间 |
| CloudFront 缓存 | Cloudflare 缓存（默认）+ Cache API 用于显式缓存 |
| Lambda@Edge 限制（5s/1MB） | Workers 限制（30s/100MB） |

迁移步骤：(1) 将每个 Lambda 处理程序改写为 `fetch` 处理程序，(2) 若出口费重要，将源站从 S3 迁到 R2，(3) 暂时保留 CloudFront，最后再将 DNS 切到 Cloudflare。

### 从 Vercel Edge Functions

Vercel Edge 运行相同的 V8 isolate 模型——大部分代码可直接移植。差异：
- 没有 `next/server` 运行时辅助函数——用 Web 标准的 `Request`/`Response` 替代
- ISR/SSG → Cloudflare Pages（或带 Cache API + R2 兜底的 Workers）
- Vercel `geo` 头部 → CF `request.cf.country` 等
- Vercel KV → Workers KV（API 类似；通过双写窗口批量迁移）

### 从 Deno Deploy

最接近的对应物。Deno 的 `Deno.serve` → Workers `fetch` 处理程序。Deno KV → Workers KV（相同的最终一致性特征）。Deno Cron → Cron Triggers。大多数适配器可移植；检查 NPM 兼容性（如需要则 `compatibility_flags = ["nodejs_compat"]`）。

### 从 AWS API Gateway + Lambda

最大的节省来自干掉 API Gateway（仅它的账单往往就超过 Lambda）。替换：
- API Gateway 路由 → `wrangler.toml` 中的 `routes`
- Lambda 处理程序 → 带路由器（Hono / itty-router）的 Worker `fetch` 处理程序
- DynamoDB → KV（小型）或 D1（关系型）或 DO Storage（按实体）
- S3 → R2
- SQS → Queues
- EventBridge → Cron Triggers + Queues

迁移风险：Lambda 冷启动（约 500ms-2s）vs Workers（5-50ms）通常是利好，但要注意 API Gateway 的自定义授权器——你需要在 Worker 中重新实现认证。

## 反模式

- **用 `kv.put(\`user:${id}\`, json)` 在 KV 中存储按用户数据**——最终一致性意味着登出/权限变更可能滞后 60s。改用 D1 或 DO Storage。
- **用单例 DO 做全局限流器**——低规模下可用，>1k req/s 时崩溃。按 hash(userId) % N 分片。
- **调用 `crypto.randomUUID()` 并存入 KV 以期望唯一性检查**——最终一致性；两个并发写入者可能都成功。改用 D1 唯一约束或 DO 事务存储。
- **在内存中缓冲大型 R2 对象**——128 MB Worker 上限。通过 `body` ReadableStream 流式处理。
- **不固定 `compatibility_date`**——运行时升级可能破坏 `Date` 解析、`crypto.subtle` 默认行为等。
- **把 secret 放进 `[vars]`**——它们会出现在仪表盘和 Wrangler 输出中。改用 `wrangler secret put`。
- **不用 Hyperdrive 而用 Worker 代理 Postgres 查询**——TCP 建立会吃掉你的延迟预算。
- **忘记对后台工作使用 `waitUntil`**——响应返回后 promise 就会被终止。
- **用一个 DO 承载整个聊天应用**——单线程；一个房间里数千用户没问题，所有房间一个 DO 不行。
- **把 Pages 当作与 Workers 不同的运行时**——它们是相同的；如果你超出了 Pages 的配置能力，直接迁到 Workers。
- **对个性化响应指望缓存命中率**——Cache API 需要稳定的缓存键；认证头通常会破坏它。对个性化路径使用 vary 或不做缓存。
- **运行 `node:fs` 操作**——没有文件系统。把路径映射到 R2 或 KV。

## 退出标准

当满足以下条件时，Workers 系统即可投入生产：

- 每条路径都有记录在案的原语选择，以及它所处的限制范围
- `wrangler.toml` 声明了每个绑定，且 `compatibility_date` 在 90 天内为当前值
- secret 通过 `wrangler secret put` 设置，而非提交到代码库
- DO 类在适当处由 SQLite 支撑（2025 年 4 月后的新项目）
- 可观测性：每周审查 Workers Analytics 仪表盘；Tail Worker 或 Logpush 接入长期存储
- 错误可见：Worker 中加载了 Sentry / Honeybadger 或等效 SDK
- 负载测试在 p95 处于预算内的情况下支撑目标 req/s
- 演练过回滚：确认 `wrangler rollback <version-id>` 可用
- 成本预测在首张发票的 20% 以内
- 迁移源（Lambda@Edge / Vercel / Deno）已下线，并有 7 天的重叠窗口
