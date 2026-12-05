---
name: codeberg
description: 使用“tea” CLI 与 Codeberg 交互。使用“tea issues”、“tea pr”、“tea actions”和“tea api”来处理问题、PR、操作和高级查询。
description_en: >-
  Use "tea" CLI to interact with Codeberg. Use "tea issues", "tea pr", "tea actions" and "tea api" to handle issues, PRs, actions and advanced queries.
description_ar: >-
  استخدم "tea" CLI للتفاعل مع Codeberg. استخدم "قضايا الشاي" و"العلاقات العامة للشاي" و"إجراءات الشاي" و"واجهة برمجة تطبيقات الشاي" للتعامل مع المشكلات والعلاقات العامة والإجراءات والاستعلامات المتقدمة.
description_ms: >-
  Gunakan CLI "tea" untuk berinteraksi dengan Codeberg. Gunakan "tea issues", "tea pr", "tea actions" dan "tea api" untuk mengendalikan isu, PR, tindakan dan pertanyaan lanjutan.
description_vi: >-
  Sử dụng CLI "tea" để tương tác với Codeberg. Dùng "tea issues", "tea pr", "tea actions" và "tea api" để xử lý vấn đề, PR, hành động và truy vấn nâng cao.
metadata:
  {
    "openclaw":
      {
        "emoji": "🏔️",
        "requires": { "bins": ["tea"] },
        "install":
          [
            {
              "id": "brew",
              "kind": "brew",
              "formula": "tea",
              "bins": ["tea"],
              "label": "Install Tea CLI (brew)",
            },
            {
              "id": "go",
              "kind": "go",
              "module": "code.gitea.io/tea@latest",
              "bins": ["tea"],
              "label": "Install Tea CLI (go)",
            },
          ],
      },
  }
---

# Codeberg Skill

Use the `tea` CLI to interact with Codeberg. Codeberg is a Forgejo instance, and the `tea` CLI is fully compatible with it.

## Pull Requests

List open pull requests:

```bash
tea pulls --repo owner/repo
```

Check details of a PR:

```bash
tea pr 55 --repo owner/repo
```

## Issues

List open issues:

```bash
tea issues --repo owner/repo
```

View an issue:

```bash
tea issue 123 --repo owner/repo
```

## Actions (CI/CD)

List repository secrets:

```bash
tea actions secrets list --repo owner/repo
```

List repository variables:

```bash
tea actions variables list --repo owner/repo
```

## API for Advanced Queries

The `tea api` command is useful for accessing data not available through other subcommands.

Get PR with specific fields (requires `jq` for filtering):

```bash
tea api repos/owner/repo/pulls/55 | jq '.title, .state, .user.login'
```

## Logins

To use `tea` with Codeberg, you first need to add your login:

```bash
tea login add --name codeberg --url https://codeberg.org --token <your-token>
```

Then you can use `--login codeberg` in your commands:

```bash
tea pulls --repo owner/repo --login codeberg
```

List all configured logins:

```bash
tea logins
```
