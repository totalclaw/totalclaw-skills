---
name: tdd-helper
description: 轻量级助手，用于为非确定性代理强制执行 TDD 式循环。
description_en: "A lightweight helper for enforcing TDD-style loops for non-deterministic agents."
description_ar: "مساعد خفيف الوزن لفرض حلقات نمط TDD للعوامل غير الحتمية."
description_ms: "Pembantu ringan untuk menguatkuasakan gelung gaya TDD bagi ejen bukan deterministik."
description_vi: "Trợ lý nhẹ để thực thi vòng lặp kiểu TDD cho các tác nhân không xác định."
metadata:
  {
    "openclaw": {
      "requires": { "bins": ["python3", "pytest"] },
      "category": "development"
    }
  }
---

# tdd-helper

Lightweight helper to enforce TDD-style loops for non-deterministic agents.

## Features
- `tdd.py` wraps a task: fails if tests are absent or failing, refuses to run "prod" code first.
- Watches for lint/warnings (optional) and blocks on warnings-as-errors.
- Simple config via env or JSON.

## Usage
```bash
# Define tests in tests/ or specify via --tests
python tdd.py --tests tests/ --run "python your_script.py"
```

---

## 中文说明

# tdd-helper

为非确定性代理强制执行 TDD 式循环的轻量级助手。

## 特性
- `tdd.py` 包裹一个任务：如果测试缺失或失败则报错，并拒绝先运行“生产”代码。
- 监视 lint/警告（可选），并在“警告即错误”时进行阻断。
- 通过环境变量或 JSON 进行简单配置。

## 用法
```bash
# Define tests in tests/ or specify via --tests
python tdd.py --tests tests/ --run "python your_script.py"
```
