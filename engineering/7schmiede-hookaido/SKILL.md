---
name: claw-skill-hookaido
description: |
  从外部服务接收传入的 Webhooks 并触发自动化、集成和事件驱动的工作流程。操作 Hookaido v2 入站/出站/内部 Webhook 流、队列分类、MCP 工作流程、发布验证和 HTTP/gRPC 拉取工作人员。当任务涉及 Hookaidofile 创作、队列后端选择（`sqlite`、`memory`、`postgres`）、`hookaido` CLI 命令（`run`、`config fmt`、`config validate`、`mcpserve`）、通过 HTTP 或 gRPC 进行拉取操作（`dequeue`/`ack`/`nack`/`extend`）、管理 API 积压/DLQ 处理或用于入口和交付的生产强化时使用。
description_en: "Receive incoming Webhooks from external services and trigger automations, integrations, and event-driven workflows. Operate Hookaido v2 inbound/outbound/internal Webhook flows, queue classification, MCP workflows, publish validation, and HTTP/gRPC pull workers. Use when the task involves Hookaidofile authoring, queue backend selection (`sqlite`, `memory`, `postgres`), `hookaido` CLI commands (`run`, `config fmt`, `config validate`, `mcpserve`), pull operations via HTTP or gRPC (`dequeue`/`ack`/`nack`/`extend`), managing API backlog/DLQ handling, or production hardening for ingress and delivery."
description_ar: "استقبال Webhooks الواردة من خدمات خارجية وتفعيل الأتمتة والتكاملات وسير العمل المدفوع بالأحداث. تشغيل تدفقات Webhook الواردة/الصادرة/الداخلية في Hookaido v2، تصنيف قوائم الانتظار، سير عمل MCP، التحقق من النشر وعمال السحب عبر HTTP/gRPC. استخدمه عندما تتضمن المهمة تأليف Hookaidofile، اختيار خلفية قائمة الانتظار (`sqlite`، `memory`، `postgres`)، أوامر `hookaido` CLI (`run`، `config fmt`، `config validate`، `mcpserve`)، عمليات السحب عبر HTTP أو gRPC (`dequeue`/`ack`/`nack`/`extend`)، إدارة تراكم API/معالجة DLQ أو تقوية الإنتاج للاستقبال والتسليم."
description_ms: "Terima Webhook masuk daripada perkhidmatan luaran dan cetuskan automasi, integrasi dan Aliran Kerja aliran dipacu peristiwa. Kendalikan aliran Webhook masuk/keluar/dalaman Hookaido v2, klasifikasi baris gilir, MCP Aliran Kerja, pengesahan terbitan dan pekerja tarik HTTP/gRPC. Gunakan apabila tugas melibatkan penciptaan Hookaidofile, pemilihan backend baris gilir (`sqlite`, `memory`, `postgres`), arahan `hookaido` CLI (`run`, `config fmt`, `config validate`, `mcpserve`), operasi tarik melalui HTTP atau gRPC (`dequeue`/`ack`/`nack`/`extend`), pengurusan tunggakan/DLQ API atau pengukuhan pengeluaran untuk kemasukan dan penghantaran."
description_vi: "Nhận Webhook đến từ dịch vụ bên ngoài và kích hoạt tự động hóa, tích hợp và quy trình hướng sự kiện. Vận hành luồng Webhook đầu vào/đầu ra/nội bộ của Hookaido v2, phân loại hàng đợi, quy trình MCP Quy trình, xác thực xuất bản và worker kéo HTTP/gRPC. Dùng khi tác vụ liên quan đến tạo tệp Hookaido, chọn backend hàng đợi (`sqlite`, `memory`, `postgres`), lệnh `hookaido` CLI (`run`, `config fmt`, `config validate`, `mcpserve`), thao tác kéo qua HTTP hoặc gRPC (`dequeue`/`ack`/`nack`/`extend`), quản lý xử lý tồn đọng/DLQ của API hoặc tăng cường bảo mật cho đầu vào và phân phối."
metadata: {"openclaw":{"homepage":"https://github.com/7schmiede/claw-skill-hookaido","requires":{"bins":["hookaido"]},"install":[{"id":"download-darwin-amd64","kind":"download","os":["darwin"],"url":"https://github.com/nuetzliches/hookaido/releases/download/v2.0.0/hookaido_v2.0.0_darwin_amd64.tar.gz","archive":"tar.gz","extract":true,"stripComponents":1,"targetDir":"~/.local/bin","bins":["hookaido"],"label":"Download hookaido v2.0.0 (macOS amd64)"},{"id":"download-darwin-arm64","kind":"download","os":["darwin"],"url":"https://github.com/nuetzliches/hookaido/releases/download/v2.0.0/hookaido_v2.0.0_darwin_arm64.tar.gz","archive":"tar.gz","extract":true,"stripComponents":1,"targetDir":"~/.local/bin","bins":["hookaido"],"label":"Download hookaido v2.0.0 (macOS arm64)"},{"id":"download-linux-amd64","kind":"download","os":["linux"],"url":"https://github.com/nuetzliches/hookaido/releases/download/v2.0.0/hookaido_v2.0.0_linux_amd64.tar.gz","archive":"tar.gz","extract":true,"stripComponents":1,"targetDir":"~/.local/bin","bins":["hookaido"],"label":"Download hookaido v2.0.0 (Linux amd64)"},{"id":"download-linux-arm64","kind":"download","os":["linux"],"url":"https://github.com/nuetzliches/hookaido/releases/download/v2.0.0/hookaido_v2.0.0_linux_arm64.tar.gz","archive":"tar.gz","extract":true,"stripComponents":1,"targetDir":"~/.local/bin","bins":["hookaido"],"label":"Download hookaido v2.0.0 (Linux arm64)"},{"id":"download-windows-amd64","kind":"download","os":["win32"],"url":"https://github.com/nuetzliches/hookaido/releases/download/v2.0.0/hookaido_v2.0.0_windows_amd64.zip","archive":"zip","extract":true,"targetDir":"~/.openclaw/tools/hookaido","bins":["hookaido"],"label":"Download hookaido v2.0.0 (Windows amd64)"},{"id":"download-windows-arm64","kind":"download","os":["win32"],"url":"https://github.com/nuetzliches/hookaido/releases/download/v2.0.0/hookaido_v2.0.0_windows_arm64.zip","archive":"zip","extract":true,"targetDir":"~/.openclaw/tools/hookaido","bins":["hookaido"],"label":"Download hookaido v2.0.0 (Windows arm64)"}]}}
---

# Hookaido

## Overview

Implement and troubleshoot Hookaido with a config-first workflow: edit `Hookaidofile`, validate, run, exercise ingress/pull flows, then diagnose queue health and DLQ behavior.
Treat Hookaido v2.0.0's modular architecture as additive in this skill: keep the existing workflow intact by default, and opt into modules such as `postgres`, gRPC workers, or release verification only when they materially help the task.
Use conservative, reversible changes and validate before runtime operations.

## Workflow

1. Confirm target topology: inbound+pull (HTTP or gRPC), push outbound, or internal queue, plus the queue backend (`sqlite`, `memory`, or `postgres`).
2. Choose runtime mode and ensure `hookaido` exists where tools execute.
   - Host-binary mode: use the install action from `metadata.openclaw.install`.
   - Host fallback: run `bash {baseDir}/scripts/install_hookaido.sh` (pinned `v2.0.0`, SHA256-verified).
   - Public repo/source mode: use the public upstream repo `github.com/nuetzliches/hookaido` via `go install github.com/nuetzliches/hookaido/cmd/hookaido@v2.0.0` when a source-based install is preferred.
   - Docker-sandbox mode: use a sandbox image that already includes `hookaido` (preferred), or install inside sandbox via `agents.defaults.sandbox.docker.setupCommand`.
   - Keep host install actions available as fallback and to satisfy `metadata.openclaw.requires.bins`.
3. Inspect and update `Hookaidofile` minimally.
4. Run format and validation before starting or reloading:
   - `hookaido config fmt --config ./Hookaidofile`
   - `hookaido config validate --config ./Hookaidofile`
   - `hookaido config validate --config ./Hookaidofile --strict-secrets` when secret refs or Vault-backed config are involved.
5. Start runtime and verify health:
   - `hookaido run --config ./Hookaidofile --db ./.data/hookaido.db`
   - `hookaido run --config ./Hookaidofile --postgres-dsn "$HOOKAIDO_POSTGRES_DSN"` when `queue postgres` is selected.
   - `curl http://127.0.0.1:2019/healthz?details=1`
6. Validate end-to-end behavior:
   - ingress request accepted and queued
   - consumer `dequeue`/`ack`/`nack`/`extend` path works (HTTP pull, batch `ack`/`nack`, plus gRPC pull when enabled)
7. For incidents, inspect backlog and DLQ first, then mutate.

## Task Playbooks

### Configure Ingress and Pull Consumption

1. Define a route with explicit auth and pull path (HTTP pull, optional gRPC pull worker listener).
2. Keep secrets in env/file refs, never inline.
3. Verify route and global pull auth are consistent.
4. Test with a real webhook payload and a dequeue/ack cycle, using batch `ack`/`nack` when worker throughput matters.

Prefer this baseline:

```hcl
ingress {
  listen :8080
}

pull_api {
  listen :9443
  grpc_listen :9943 # optional gRPC pull-worker listener
  auth token env:HOOKAIDO_PULL_TOKEN
}

/webhooks/github {
  auth hmac env:HOOKAIDO_INGRESS_SECRET
  pull { path /pull/github }
}
```

### Configure Push Delivery

1. Use push delivery only when inbound connectivity to the service is acceptable.
2. Set timeout and retry policy explicitly.
3. Validate downstream idempotency since delivery is at-least-once.

```hcl
/webhooks/stripe {
  auth hmac env:STRIPE_SIGNING_SECRET
  deliver "https://billing.internal/stripe" {
    retry exponential max 8 base 2s cap 2m jitter 0.2
    timeout 10s
  }
}
```

### Configure Queue Backends

1. Default to `sqlite` unless the task explicitly needs ephemeral dev mode or shared Postgres storage.
2. Treat `memory` and `postgres` as additive v2 modules, not replacements for existing sqlite workflows.
3. When using `postgres`, document the DSN source and validate health plus backlog endpoints after startup.

Prefer these patterns:

```hcl
queue sqlite

queue memory

queue postgres
```

### Operate Queue and DLQ

1. Start with health details and backlog endpoints.
2. Inspect DLQ before requeue or delete.
3. If requeueing many items, explain expected impact and rollback path.
4. Require clear operator reason strings for mutating admin calls.

Use:

- `GET /healthz?details=1`
- `GET /backlog/trends`
- `GET /dlq`
- `POST /dlq/requeue`
- `POST /dlq/delete`

### Use MCP Mode for AI Operations

1. Default to `--role read` for diagnostics.
2. Enable mutations only with explicit operator intent:
   - `--enable-mutations --role operate --principal <identity>`
3. Enable runtime control only for admin workflows:
   - `--enable-runtime-control --role admin --pid-file <path>`
4. Include `reason` for mutation calls and keep it specific.

### Verify Public Releases

1. Prefer official release assets from the public Hookaido repo.
2. When supply-chain assurance matters, validate checksums, signature material, and provenance before rollout.
3. Keep verification optional by default so existing skill flows do not become heavier unless the task requires it.

Use:

- `hookaido verify-release --checksums ./hookaido_v2.0.0_checksums.txt --require-provenance`

## Validation Checklist

- `hookaido config validate` returns success before runtime start/reload.
- `hookaido config validate --strict-secrets` is used when secret refs, Vault, or public-release rollout validation matters.
- Health endpoint is reachable and reports expected queue/backend state.
- Pull consumer can `dequeue`, `ack`, `nack`, and `extend` with valid token (HTTP and optional gRPC transport), including batch `ack`/`nack` when enabled.
- For push mode, retry/timeout behavior is explicitly configured.
- For `queue postgres`, runtime is started with `--postgres-dsn` or `HOOKAIDO_POSTGRES_DSN`.
- Any DLQ mutation is scoped, justified, and logged.

## Safety Rules

- Do not disable auth to "make tests pass."
- Do not suggest direct mutations before read-only diagnostics.
- Treat queue operations as at-least-once; require idempotent handlers.
- Keep secrets in `env:` or `file:` refs.

## References

- Read `references/operations.md` for command snippets and API payload templates.
