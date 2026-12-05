---
name: github
description: 使用“gh” CLI 与 GitHub 交互。使用“gh issues”、“gh pr”、“gh run”和“gh api”来处理问题、PR、CI 运行和高级查询。
description_en: >-
  Use "gh" CLI to interact with GitHub. Used "gh issues", "gh pr", "gh run" and "gh api" to handle issues, PRs, CI runs and advanced queries.
description_ar: >-
  استخدم "gh" CLI للتفاعل مع GitHub. تم استخدام "gh issues" و"gh pr" و"gh run" و"gh api" للتعامل مع المشكلات وPRs وتشغيل CI والاستعلامات المتقدمة.
description_ms: >-
  Gunakan CLI "gh" untuk berinteraksi dengan GitHub. Gunakan "gh issues", "gh pr", "gh run" dan "gh api" untuk mengendalikan isu, PR, larian CI dan pertanyaan lanjutan.
description_vi: >-
  Sử dụng CLI "gh" để tương tác với GitHub. Dùng "gh issues", "gh pr", "gh run" và "gh api" để xử lý vấn đề, PR, lần chạy CI và truy vấn nâng cao.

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
