---
name: ts4
description: Netsnek e.U. 的 TS4 命名空间TypeScript 测试框架。单元测试、快照测试、覆盖率报告和突变测试。
description_en: "Netsnek e.U.'s TS4 namespace TypeScript testing framework. Unit testing, snapshot testing, coverage reporting, and mutation testing."
description_ar: "إطار اختبار TypeScript لمساحة الاسم TS4 الخاص بشركة Netsnek e.U. اختبار الوحدة، واختبار اللقطة، وتقارير التغطية، واختبار الطفرة."
description_ms: "Rangka kerja ujian TypeScript ruang nama TS4 oleh Netsnek e.U. Ujian unit, ujian petikan, laporan liputan dan ujian mutasi."
description_vi: "Khung kiểm thử TypeScript không gian tên TS4 của Netsnek e.U. Kiểm thử đơn vị, kiểm thử ảnh chụp nhanh, báo cáo độ phủ và kiểm thử đột biến."
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os: [linux]
    permissions: [exec]
---

# Testing with TS4

TS4 is the Netsnek e.U. TypeScript testing framework. Run unit tests, snapshots, coverage reports, and mutation tests from a single CLI.

## Test Types

- **Unit** — Isolated function and module tests
- **Snapshot** — Output comparison for UI and serialization
- **Coverage** — Line, branch, and function metrics
- **Mutation** — Fault injection to verify test quality

## CLI Reference

| Flag | Effect |
|------|--------|
| `--run` | Execute the full test suite |
| `--coverage` | Produce coverage report (HTML + lcov) |
| `--status` | Show suite status, last run, pass/fail count |

## Walkthrough

```bash
# Run all tests
./scripts/test-runner.sh --run

# Generate coverage
./scripts/test-runner.sh --coverage

# Check status
./scripts/test-runner.sh --status
```
