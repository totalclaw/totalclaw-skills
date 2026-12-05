---
name: agent-lifecycle-manager
description: "Manage full OpenClaw agent lifecycle operations on a node: create/register agents, configure channel bindings, inherit credentials, approve pairing, archive and delete agents, refresh status dashboards, and write lifecycle change logs. Use when a user asks to onboard a new agent, reconfigure an existing agent, retire/archive/delete agents, or maintain agent status boards and lifecycle audit records."
description_zh: "在节点上管理完整的 TotalClaw 智能体生命周期操作：创建/注册智能体、配置渠道绑定、继承凭据、批准配对、归档和删除智能体、刷新状态仪表板，以及编写生命周期变更日志。当用户要求接入新智能体、重新配置现有智能体、停用/归档/删除智能体，或维护智能体状态板和生命周期审计记录时使用。"
description_ar: "إدارة عمليات دورة حياة وكيل TotalClaw الكاملة على عقدة: إنشاء/تسجيل الوكلاء، وتكوين ارتباطات القنوات، ووراثة بيانات الاعتماد، والموافقة على الاقتران، وأرشفة الوكلاء وحذفهم، وتحديث لوحات الحالة، وكتابة سجلات تغييرات دورة الحياة. استخدمه عندما يطلب المستخدم ضم وكيل جديد، أو إعادة تكوين وكيل موجود، أو إيقاف/أرشفة/حذف وكلاء، أو صيانة لوحات حالة الوكلاء وسجلات تدقيق دورة الحياة."
description_ms: "Urus operasi kitaran hayat ejen TotalClaw penuh pada nod: cipta/daftar ejen, konfigurasi pengikatan saluran, warisi kelayakan, luluskan pasangan, arkib dan padam ejen, muat semula papan pemuka status dan tulis log perubahan kitaran hayat. Gunakan apabila pengguna meminta untuk mendaftarkan ejen baharu, mengkonfigurasi semula ejen sedia ada, bersara/arkib/padam ejen atau menyelenggara papan status ejen dan rekod audit kitaran hayat."
description_vi: "Quản lý toàn bộ vòng đời agent TotalClaw trên một nút: tạo/đăng ký agent, cấu hình liên kết kênh, kế thừa thông tin xác thực, phê duyệt ghép nối, lưu trữ và xóa agent, làm mới bảng điều khiển trạng thái và ghi nhật ký thay đổi vòng đời. Dùng khi người dùng yêu cầu giới thiệu agent mới, cấu hình lại agent hiện có, ngừng/lưu trữ/xóa agent hoặc duy trì bảng trạng thái agent và hồ sơ kiểm tra vòng đời."
---

# Agent Lifecycle Manager

Use this skill to execute repeatable, low-error lifecycle operations for OpenClaw agents.

## Workflow

1. Collect required inputs
2. Run lifecycle action (create/configure/archive/delete/status)
3. Verify runtime status (`openclaw status`, `openclaw agents list`)
4. Refresh dashboard files
5. Append lifecycle log entry

If deleting an agent, always archive first and require explicit confirmation.

## Required inputs by action

- Create + Telegram bind:
  - `AGENT_ID`
  - `TELEGRAM_TOKEN`
  - optional `WORKSPACE` (default: `~/.openclaw/workspace-<AGENT_ID>`)
- Pairing approval (separate step):
  - `AGENT_ID`
  - `PAIRING_CODE` (obtained only after user sends `/start` to the bot)
- Reconfigure:
  - `AGENT_ID`
  - changed fields (model/routes/channel token/etc.)
- Archive/Delete:
  - `AGENT_ID`
  - archive destination (default under `state/archive/<AGENT_ID>/`)

## Command playbook

Read `references/openclaw-agent-lifecycle-playbook.md` before running uncommon operations.

For deterministic execution, use scripts in this skill:

- `scripts/create-telegram-agent.sh`
- `scripts/approve-telegram-pairing.sh`
- `scripts/archive-agent.sh`
- `scripts/delete-agent-safe.sh`
- `scripts/refresh-dashboard.sh`
- `scripts/lifecycle-log.sh`

## Execution rules

- Prefer `openclaw` CLI over ad-hoc file edits.
- Configure bindings via `openclaw config get/set` (append entry; do not overwrite blindly).
- Do not restart gateway by default after binding/config changes.
- Use pairing command with explicit channel flag: `openclaw pairing approve <PAIRING_CODE> --channel telegram`.
- Never hard-delete before successful archive.
- For deletion, prefer `scripts/delete-agent-safe.sh` (archive verification + explicit confirmation + cleanup + logging).
- After every lifecycle change, run dashboard refresh + lifecycle logging.

## Minimal post-change verification

Run:

```bash
openclaw agents list --json
openclaw status --json
openclaw gateway status --json
```

Confirm:
- target agent exists (or is absent after deletion)
- expected bindings/routes are present
- gateway runtime is healthy and RPC probe is ok
