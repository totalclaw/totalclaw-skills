---
name: delete-agent-with-telegram-group
description: |
  安全彻底地删除 OpenClaw 代理及其工件。当用户要求完全删除代理时使用，包括工作区、~/.openclaw/agents 下的代理文件、绑定、Telegram 组路由配置、专用 Telegram 组和相关的 cron 作业。始终通过脚本运行本地清理，并首先进行试运行；如果请求删除 Telegram 群组，则在进行任何浏览器/会话控制或不可逆转的群组删除之前，需要单独明确确认。
description_en: "Safely and thoroughly delete a OpenClaw agent and its artifacts. Use when the user requests complete agent deletion, including the workspace, agent files under ~/.openclaw/agents, bindings, Telegram group routing config, dedicated Telegram groups, and related cron jobs. Always run local cleanup via script and do a dry run first; if deletion of a Telegram group is requested, separate explicit confirmation is required before any browser/session control or irreversible group deletion."
description_ar: "حذف وكيل OpenClaw ومخلفاته بأمان وبشكل كامل. يُستخدم عندما يطلب المستخدم حذف الوكيل بالكامل، بما في ذلك مساحة العمل، وملفات الوكيل تحت ~/.openclaw/agents، والارتباطات، وتكوين توجيه مجموعة Telegram، ومجموعة Telegram المخصصة، ومهام cron ذات الصلة. شغّل التنظيف المحلي دائمًا عبر سكربت، وقم بتشغيل تجريبي أولًا؛ وإذا طُلب حذف مجموعة Telegram، فستحتاج إلى تأكيد صريح منفصل قبل أي تحكم بالمتصفح/الجلسة أو حذف مجموعة لا رجعة فيه."
description_ms: "Padam agen OpenClaw dan artifaknya secara selamat dan menyeluruh. Gunakan apabila pengguna meminta pemadaman agen sepenuhnya, termasuk Ruang Kerja, fail agen di bawah ~/.openclaw/agents, pengikatan, konfigurasi penghalaan kumpulan Telegram khusus, kumpulan Telegram khusus dan tugas cron berkaitan. Sentiasa jalankan pembersihan tempatan melalui skrip, dan lakukan percubaan kering dahulu; jika pemadaman kumpulan Telegram diminta, pengesahan eksplisit berasingan diperlukan sebelum sebarang kawalan pelayar/Sesi atau pemadaman kumpulan tidak boleh balik."
description_vi: "Xóa tác nhân OpenClaw và các thành phần của nó một cách an toàn và triệt để. Dùng khi người dùng yêu cầu xóa hoàn toàn tác nhân, bao gồm Không gian làm việc, tệp tác nhân dưới ~/.openclaw/agents, ràng buộc, cấu hình định tuyến nhóm Telegram, nhóm Telegram chuyên dụng và các tác vụ cron liên quan. Luôn chạy dọn dẹp cục bộ qua script và chạy thử trước; nếu yêu cầu xóa nhóm Telegram, cần xác nhận rõ ràng riêng biệt trước khi thực hiện bất kỳ điều khiển trình duyệt/Phiên hoặc xóa nhóm không thể đảo ngược."

---

# Delete Agent (Clean)

Permanently remove an agent and its related local config/files.

## Safety Rules

- This is destructive. Always require explicit user confirmation.
- Enforce 3-step gate:
  1) run `--dry-run`,
  2) explicit confirmation for local deletion,
  3) separate explicit confirmation for Telegram browser/session-controlled group deletion.
- Ask user whether to also delete the dedicated Telegram group.
- Never auto-delete Telegram groups without the separate confirmation.
- Prefer script execution for local cleanup (stable, low token).

## Inputs

Collect:
- `agent_id` (required)
- `delete_workspace` (yes/no)
- `delete_telegram_group_config` (yes/no; usually yes)
- `delete_telegram_group` (yes/no; requires explicit confirmation)
- `delete_cron_jobs` (yes/no; usually yes)

## Script-first Commands

Dry-run:

```bash
python3 scripts/delete_agent.py --agent-id <agent_id> --dry-run
```

Execute (after confirmation):

```bash
python3 scripts/delete_agent.py --agent-id <agent_id> --yes --delete-workspace --delete-telegram-group-config --delete-cron-jobs
```

## Script Safety Guardrails

- `scripts/delete_agent.py` validates `agent_id` format: `[a-z0-9-]+`.
- It refuses deletion when target paths are outside allowed directories.
- Workspace deletion is allowed only when path is under user home and folder name starts with `claw-`.
- It creates backup files before writing config changes.

## What the script removes

- Agent entry in `~/.openclaw/openclaw.json` (`agents.list`)
- Agent bindings (`bindings[]` with matching `agentId`)
- Telegram group routing entries linked by those bindings
  - `channels.telegram.groups.<chat_id>`
- Agent directory:
  - `~/.openclaw/agents/<agent_id>`
- Workspace directory from agent config (if `--delete-workspace`)
- Cron jobs owned by this agent from `~/.openclaw/cron/jobs.json` (if `--delete-cron-jobs`)

## Dedicated Telegram Group Deletion

This skill does not bundle Telegram deletion automation code; it uses external browser automation tooling or manual user actions.

After local script deletion and only if user confirmed `delete_telegram_group=yes`:

1. Require a separate explicit confirmation: user agrees to browser/session control and irreversible group deletion.
2. Identify dedicated group `chat_id` from removed bindings.
3. Use browser automation (Telegram Web) to open the group and run `Delete Group`.
4. In Telegram delete dialog, enable `Delete for all members` when available, then confirm deletion.
5. Report final group status clearly: `deleted` / `left-only` / `pending-manual`.

## Post-step

- Surface backup files created by the script (`openclaw.json.bak.*`, `jobs.json.bak.*`) so user can retain recovery points.
- If gateway reload is available, let hot reload apply.
- If not applied, ask for explicit confirmation before restarting gateway, then verify logs.
- Return concise summary with removed items.
