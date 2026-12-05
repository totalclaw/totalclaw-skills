---
name: github
description: "Interact with GitHub using the `gh` CLI. Use `gh issue`, `gh pr`, `gh run`, and `gh api` for issues, PRs, CI runs, and advanced queries."
description_zh: "使用 `gh` CLI 与 GitHub 交互。使用 `gh issue`、`gh pr`、`gh run` 和 `gh api` 处理议题、PR、CI 运行和高级查询。"
description_ar: "تفاعل مع GitHub باستخدام `gh` CLI. استخدم `gh issue` و`gh pr` و`gh run` و`gh api` للمشكلات وطلبات السحب وتشغيلات CI والاستعلامات المتقدمة."
description_ms: "Berinteraksi dengan GitHub menggunakan CLI `gh`. Gunakan `gh issue`, `gh pr`, `gh run`, dan `gh api` untuk isu, PR, larian CI, dan pertanyaan lanjutan."
description_vi: "Tương tác với GitHub bằng CLI `gh`. Dùng `gh issue`, `gh pr`, `gh run` và `gh api` cho issue, PR, lượt chạy CI và truy vấn nâng cao."
---

# GitHub Skill

Use the `gh` CLI to interact with GitHub. Always specify `--repo owner/repo` when not in a git directory, or use URLs directly.

## Pull Requests

Check CI status on a PR:
```bash
gh pr checks 55 --repo owner/repo
```

List recent workflow runs:
```bash
gh run list --repo owner/repo --limit 10
```

View a run and see which steps failed:
```bash
gh run view <run-id> --repo owner/repo
```

View logs for failed steps only:
```bash
gh run view <run-id> --repo owner/repo --log-failed
```

## API for Advanced Queries

The `gh api` command is useful for accessing data not available through other subcommands.

Get PR with specific fields:
```bash
gh api repos/owner/repo/pulls/55 --jq '.title, .state, .user.login'
```

## JSON Output

Most commands support `--json` for structured output.  You can use `--jq` to filter:

```bash
gh issue list --repo owner/repo --json number,title --jq '.[] | "\(.number): \(.title)"'
```
