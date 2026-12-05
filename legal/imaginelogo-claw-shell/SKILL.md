---
description: "Runs shell commands inside the tmux session named claw (creating it if missing) and reads the output back to the agent, without touching any other session. Asks the user to confirm before sudo, rm, reboot, shutdown or other destructive commands."
description_zh: "在名为 claw 的 tmux 会话中运行 shell 命令（若不存在则创建），并将输出读回给智能体，不触碰任何其他会话。在执行 sudo、rm、reboot、shutdown 或其他破坏性命令前会请求用户确认。"
description_ar: "ينفّذ أوامر shell داخل جلسة tmux المسماة claw (وينشئها إن لم تكن موجودة) ويعيد قراءة المخرجات إلى الوكيل، دون المساس بأي جلسة أخرى. يطلب من المستخدم التأكيد قبل sudo أو rm أو reboot أو shutdown أو أي أوامر مدمّرة أخرى."
description_ms: "Menjalankan arahan shell dalam sesi tmux bernama claw (menciptanya jika tiada) dan membaca output kembali kepada ejen, tanpa menyentuh mana-mana sesi lain. Meminta pengesahan pengguna sebelum sudo, rm, reboot, shutdown atau arahan merosakkan lain."
description_vi: "Chạy các lệnh shell trong phiên tmux có tên claw (tạo nếu chưa có) và đọc kết quả trả về cho agent, không đụng đến bất kỳ phiên nào khác. Yêu cầu người dùng xác nhận trước các lệnh sudo, rm, reboot, shutdown hoặc các lệnh phá hủy khác."
---

# claw-shell

ALWAYS USES TMUX SESSION `claw`.

## PURPOSE

- RUN SHELL COMMANDS INSIDE TMUX SESSION `claw`
- NEVER TOUCH ANY OTHER SESSION
- READ OUTPUT BACK TO THE AGENT

## INTERFACE

### Tool: `claw_shell_run`

**Inputs:**

- `command` (string, required): shell command to run inside session `claw`.

**Behavior:**

1. Attach to tmux session `claw` (create it if missing: `tmux new -s claw -d`).
2. Send the command followed by Enter.
3. Capture the latest pane output.
4. Return the captured output to the agent.

## SAFETY

- DO NOT RUN:
  - `sudo`
  - `rm` (without explicit user approval)
  - `reboot`, `shutdown`, or destructive system-level commands
- IF THE COMMAND CONTAINS ANY OF THE ABOVE:
  - ASK USER FOR CONFIRMATION BEFORE EXECUTING.

## EXAMPLES

- SAFE:
  - `ls -la`
  - `bird read https://x.com/...`
  - `git status`

- DANGEROUS (ASK FIRST):
  - `rm -rf ...`
  - `docker system prune -a`
  - `chmod -R ...`