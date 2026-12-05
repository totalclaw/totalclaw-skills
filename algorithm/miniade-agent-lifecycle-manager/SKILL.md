---
name: agent-lifecycle-manager
description: |
  管理节点上完整的 OpenClaw 代理生命周期操作：创建/注册代理、配置通道绑定、继承凭据、批准配对、存档和删除代理、刷新状态仪表板以及写入生命周期更改日志。当用户要求加入新代理、重新配置现有代理、停用/存档/删除代理或维护代理状态板和生命周期审核记录时使用。
description_en: "Manage the full OpenClaw agent lifecycle on a node: create/register agents, configure channel bindings, inherit credentials, approve pairings, archive and delete agents, refresh the status dashboard, and write lifecycle change logs. Use when the user asks to onboard a new agent, reconfigure an existing agent, deactivate/archive/delete an agent, or maintain the agent status board and lifecycle audit records."
description_ar: "عمليات دورة حياة وكيل OpenClaw الكاملة على عقدة الإدارة: إنشاء/تسجيل وكيل، تكوين ربط القناة، وراثة بيانات الاعتماد، الموافقة على الاقتران، أرشفة الوكيل وحذفه، تحديث لوحة حالة الحالة، وكتابة سجل تغييرات دورة الحياة. يُستخدم عندما يطلب المستخدم الانضمام إلى وكيل جديد، أو إعادة تكوين وكيل موجود، أو تعطيل/أرشفة/حذف وكيل، أو صيانة لوحة حالة الوكيل وسجلات تدقيق دورة الحياة."
description_ms: "Mengurus operasi kitaran hayat ejen OpenClaw penuh pada nod: cipta/d aftar ejen, konfigurasi pengikatan saluran, warisi kelayakan, luluskan pasangan, arkib dan padam ejen, muat semula papan pemuka status dan tulis log perubahan kitaran hayat. Gunakan apabila pengguna meminta untuk menyertai ejen baharu, mengkonfigurasi semula ejen sedia ada, menyahaktifkan/mengarkibkan/memadam ejen atau menyelenggara papan status ejen dan rekod audit kitaran hayat."
description_vi: "Quản lý toàn bộ hoạt động vòng đời tác nhân OpenClaw trên nút: tạo/đăng ký tác nhân, cấu hình liên kết kênh, kế thừa thông tin xác thực, phê duyệt ghép nối, lưu trữ và xóa tác nhân, làm mới bảng trạng thái và ghi nhật ký thay đổi vòng đời. Sử dụng khi người dùng yêu cầu thêm tác nhân mới, cấu hình lại tác nhân hiện có, ngừng/lưu trữ/xóa tác nhân hoặc duy trì bảng trạng thái tác nhân và hồ sơ kiểm tra vòng đời."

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
