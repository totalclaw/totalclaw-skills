---
name: react-doctor
description: 在进行 React 更改后运行以尽早发现问题。在检查代码、完成功能或修复 React 项目中的错误时使用。
version: 1.0.0
---

# React Doctor

Scans your React codebase for security, performance, correctness, and architecture issues. Outputs a 0-100 score with actionable diagnostics.

## Usage

```bash
npx -y react-doctor@latest . --verbose --diff
```

## Workflow

Run after making changes to catch issues early. Fix errors first, then re-run to verify the score improved.
