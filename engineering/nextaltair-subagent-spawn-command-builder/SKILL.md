---
name: subagent-spawn-command-builder
description: 从 JSON 配置文件构建 session_spawn 命令有效负载。当您需要可重用的子代理配置文件（模型/思考/超时/清理/agentId/标签）和命令就绪的 JSON 而不执行生成时使用。
description_en: "Build the session_spawn command payload from the JSON configuration file. Use when you need a reusable subagent configuration file (models/thinks/timeouts/cleanup/agentId/tags) and command-ready JSON without performing a build."
description_ar: "أنشئ حمولة أمر session_spawn من ملف التكوين JSON. استخدمه عندما تحتاج إلى ملف تكوين وكيل فرعي قابل لإعادة الاستخدام (النماذج/التفكير/المهلات/التنظيف/agentId/العلامات) وJSON جاهز للأوامر دون إجراء إنشاء."
description_ms: "Bina muatan arahan session_spawn daripada fail konfigurasi JSON. Gunakan apabila anda memerlukan profil sub-ejen boleh guna semula (model/thinking/timeout/cleanup/agentId/label) dan JSON sedia arahan tanpa melaksanakan penjanaan."
description_vi: "Xây dựng payload lệnh session_spawn từ tệp cấu hình JSON. Sử dụng khi bạn cần hồ sơ tác nhân con có thể tái sử dụng (model/thinking/timeout/cleanup/agentId/nhãn) và JSON sẵn sàng cho lệnh mà không thực thi việc tạo."

---

# subagent-spawn-command-builder

Generate `sessions_spawn` payload JSON from profile config.
This skill does not execute `sessions_spawn`; it only builds payload/command JSON.

## Files

- Profile template: `state/spawn-profiles.template.json`
- Active profile config: `state/spawn-profiles.json`
- Builder script: `scripts/build_spawn_payload.mjs`
- Builder log: `state/build-log.jsonl`

## Supported sessions_spawn parameters

- `task` (required)
- `label` (optional)
- `agentId` (optional)
- `model` (optional)
- `thinking` (optional)
- `runTimeoutSeconds` (optional)
- `cleanup` (`keep|delete`, optional)

## Setup

```bash
cp skills/subagent-spawn-command-builder/state/spawn-profiles.template.json \
   skills/subagent-spawn-command-builder/state/spawn-profiles.json
```

Then edit `spawn-profiles.json`.

## Generate payload

```bash
skills/subagent-spawn-command-builder/scripts/build_spawn_payload.mjs \
  --profile heartbeat \
  --task "Analyze recent context and return a compact summary" \
  --label heartbeat-test
```

The script prints JSON directly usable for `sessions_spawn`.

## Merge/priority rule

Value resolution order is:

1. CLI option (`--model`, `--thinking`, etc.)
2. Profile value (`profiles.<name>.*`)
3. Defaults value (`defaults.*`)

`task` always comes from CLI `--task`.

## CLI options

Note: this builder is Node.js (`.mjs`) based. If generated tasks include Python execution steps, write commands with `python3` (not `python`).

- `--profile` (required)
- `--task` (required)
- `--label`
- `--agent-id`
- `--model`
- `--thinking`
- `--run-timeout-seconds`
- `--cleanup keep|delete`
