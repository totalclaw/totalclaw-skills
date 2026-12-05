---
name: cyber-security-engineer
description: OpenClaw 权限治理和强化的安全工程工作流程。用于最低权限执行、优先批准特权操作、空闲超时控制、端口 + 出口监控以及符合 ISO 27001/NIST 的合规性报告和缓解措施。
description_en: "OpenClaw Security engineering Workflow for authority management and enhancement. Used for least privilege execution, prior approval of privileged operations, idle timeout control, port + egress monitoring, and ISO 27001/NIST compliant compliance reporting and mitigation."
description_ar: "سير عمل هندسة الأمان في OpenClaw لحوكمة الأذونات وتعزيزها. يُستخدم لتنفيذ أقل الامتيازات، والموافقة المسبقة على العمليات المميزة، والتحكم في مهلة الخمول، ومراقبة المنفذ + الخروج، وإعداد تقارير الامتثال المتوافقة مع ISO 27001/NIST والتخفيف من آثارها."
description_ms: "Aliran kerja tadbir urus kebenaran dan kejuruteraan keselamatan yang diperkukuh untuk OpenClaw. Untuk pelaksanaan keistimewaan minimum, kelulusan keutamaan untuk operasi istimewa, kawalan tamat masa melahu, pemantauan port + keluar, serta laporan pematuhan dan langkah mitigasi ISO 27001/NIST."
description_vi: "Quy trình quản trị quyền và kỹ thuật bảo mật tăng cường của OpenClaw. Dùng cho thực thi đặc quyền tối thiểu, phê duyệt ưu tiên các thao tác đặc quyền, kiểm soát thời gian chờ nhàn rỗi, giám sát cổng + lưu lượng ra và báo cáo tuân thủ ISO 27001/NIST cùng các biện pháp giảm thiểu."

---

# Cyber Security Engineer

Implement these controls in every security-sensitive task:

1. Keep default execution in normal (non-root) mode.
2. Request explicit user approval before any elevated command.
3. Scope elevation to the minimum command set required for the active task.
4. Drop elevated state immediately after the privileged command completes.
5. Expire elevated state after 30 idle minutes and require re-approval.
6. Monitor listening network ports and flag insecure or unapproved exposure.
7. Monitor outbound connections and flag destinations not in the egress allowlist.
8. If no approved baseline exists, generate one and require user review/pruning.
9. Benchmark controls against ISO 27001 and NIST and report violations with mitigations.

## Non-Goals (Web Browsing)

- Do not use web browsing / web search as part of this skill. Keep assessments and recommendations based on local host/OpenClaw state and the bundled references in this skill.

## Files To Use

- `references/least-privilege-policy.md`
- `references/port-monitoring-policy.md`
- `references/compliance-controls-map.json`
- `references/approved_ports.template.json`
- `references/command-policy.template.json`
- `references/prompt-policy.template.json`
- `references/egress-allowlist.template.json`
- `scripts/preflight_check.py`
- `scripts/root_session_guard.py`
- `scripts/audit_logger.py`
- `scripts/command_policy.py`
- `scripts/prompt_policy.py`
- `scripts/guarded_privileged_exec.py`
- `scripts/install-openclaw-runtime-hook.sh`
- `scripts/port_monitor.py`
- `scripts/generate_approved_ports.py`
- `scripts/egress_monitor.py`
- `scripts/notify_on_violation.py`
- `scripts/compliance_dashboard.py`
- `scripts/live_assessment.py`

## Behavior

- Never keep root/elevated access open between unrelated tasks.
- Never execute root commands without an explicit approval step in the current flow.
- Enforce command allow/deny policy when configured.
- Require confirmation when untrusted content sources are detected (`OPENCLAW_UNTRUSTED_SOURCE=1` + prompt policy).
- Enforce task session id scoping when configured (`OPENCLAW_REQUIRE_SESSION_ID=1`).
- If timeout is exceeded, force session expiration and approval renewal.
- Log privileged actions to `~/.openclaw/security/privileged-audit.jsonl` (best-effort).
- Flag listening ports not present in the approved baseline and recommend secure alternatives for insecure ports.
- Flag outbound destinations not present in the egress allowlist.

## Output Contract

When reporting status, include:

- The specific `check_id`(s) affected, `status`, `risk`, and concise evidence.
- Concrete mitigations (what to change, where) and any owners/due dates if present.
- For network findings: port, bind address, process/service, and why it is flagged (unapproved/insecure/public).

