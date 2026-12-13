---
name: "d-wwei-local-task-runner"
description: "This skill provides a mechanism to execute Node.js code snippets or full scripts locally on the host machine. It is the default execution method when subagent spawning is unavailable or inefficient."
description_zh: "该技能提供一种在主机本地执行Node.js代码片段或完整脚本的机制。当子智能体生成不可用或效率低下时，它是默认的执行方法。"
description_ar: "توفر هذه المهارة آلية لتنفيذ مقتطفات شيفرة Node.js أو نصوص كاملة محليًا على الجهاز المضيف. وهي طريقة التنفيذ الافتراضية عندما يكون إنشاء وكلاء فرعيين غير متاح أو غير فعّال."
description_ms: "Kemahiran ini menyediakan mekanisme untuk melaksanakan coretan kod Node.js atau skrip penuh secara setempat pada mesin hos. Ia ialah kaedah pelaksanaan lalai apabila penjanaan subagen tidak tersedia atau tidak cekap."
description_vi: "Skill này cung cấp cơ chế thực thi các đoạn mã Node.js hoặc toàn bộ script cục bộ trên máy chủ. Đây là phương thức thực thi mặc định khi việc khởi tạo subagent không khả dụng hoặc không hiệu quả."
---

# Local Task Runner

This skill provides a mechanism to execute Node.js code snippets or full scripts locally on the host machine.
It is the **default execution method** when subagent spawning is unavailable or inefficient.

## Purpose

- **Replace Subagents**: Instead of spawning a full subagent for simple tasks, use this skill to run code directly.
- **Safety**: Isolates execution logic, handles cleanup, and enforces timeouts.
- **Convenience**: No manual file management required (`write` + `exec` + `rm`).

## Usage

When you need to perform a calculation, check system status, or run a utility script:

1.  Construct the Node.js code as a string.
2.  Call `run_task` (or execute via CLI) with the code.

### Command Line Interface

```bash
# Execute a task
node skills/local-task-runner/index.js run --code "console.log('Hello World')"

# Execute with timeout (ms)
node skills/local-task-runner/index.js run --code "while(true){}" --timeout 5000
```

### Response Format

Success:
```
[TASK: <id>] Completed in 123ms
--- STDOUT ---
...
```

Error:
```
[TASK: <id>] Failed in 123ms
Error: ...
--- STDERR ---
...
```
