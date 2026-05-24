---
name: presale-service-bootstrap
description: 在编码之前搭建一个新的售前服务基础（docs/config/plans/readiness）。在启动新的售前自动化服务、重建项目上下文或准备可重用的一次性执行工件时使用。

---

Create the service foundation before any implementation.

## Execute
1. Create the minimal repo structure: `docs/`, `config/`, `src/`, `tests/`, `prompts/`, `scripts/`.
2. Build canonical context docs from templates.
3. Build at least one implementation plan with gap-check, acceptance scenarios, verification matrix, and summary snapshots.
4. Build one-pass launch docs and readiness checklist.
5. Freeze non-goals and constraints in writing.

## Use deterministic scaffold tool first
Run `tools/new-presale-service.ps1` from this skill pack when possible.

## Then fill definitions
Read and apply:
- `references/workflow.md`
- `references/artifacts.md`

## Required quality gates
- No definitions -> no coding.
- No readiness checklist -> no one-pass launch.
- No verification matrix template in plans -> no implementation approval.