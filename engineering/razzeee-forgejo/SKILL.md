---
name: forgejo
description: 使用“tea” CLI 与 Forgejo 交互。使用“tea issues”、“tea pr”、“tea actions”和“tea api”来处理问题、PR、操作和高级查询。
description_en: >-
  Use "tea" CLI to interact with Forgejo. Use "tea issues", "tea pr", "tea actions" and "tea api" to handle issues, PRs, actions and advanced queries.
description_ar: >-
  استخدم "الشاي" CLI للتفاعل مع Forgejo. استخدم "قضايا الشاي" و"العلاقات العامة للشاي" و"إجراءات الشاي" و"واجهة برمجة تطبيقات الشاي" للتعامل مع المشكلات والعلاقات العامة والإجراءات والاستعلامات المتقدمة.
description_ms: >-
  Gunakan CLI "tea" untuk berinteraksi dengan Forgejo. Gunakan "tea issues", "tea pr", "tea actions" dan "tea api" untuk mengendalikan isu, PR, tindakan dan pertanyaan lanjutan.
description_vi: >-
  Sử dụng CLI "tea" để tương tác với Forgejo. Dùng "tea issues", "tea pr", "tea actions" và "tea api" để xử lý vấn đề, PR, hành động và truy vấn nâng cao.
metadata:
  {
    "openclaw":
      {
        "emoji": "🔨",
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

# Forgejo Skill

Use the `tea` CLI to interact with Forgejo instances. The `tea` CLI is compatible with Forgejo.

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

To use `tea` with a specific Forgejo instance, you first need to add a login:

```bash
tea login add --name my-forgejo --url https://forgejo.example.com --token <your-token>
```

Then you can use `--login my-forgejo` in your commands:

```bash
tea pulls --repo owner/repo --login my-forgejo
```

List all configured logins:

```bash
tea logins
```

---

## 中文说明

# Forgejo 技能

使用 `tea` CLI 与 Forgejo 实例交互。`tea` CLI 与 Forgejo 兼容。

## Pull Request

列出处于打开状态的 pull request：

```bash
tea pulls --repo owner/repo
```

查看某个 PR 的详情：

```bash
tea pr 55 --repo owner/repo
```

## Issue

列出处于打开状态的 issue：

```bash
tea issues --repo owner/repo
```

查看某个 issue：

```bash
tea issue 123 --repo owner/repo
```

## Actions（CI/CD）

列出仓库的 secret：

```bash
tea actions secrets list --repo owner/repo
```

列出仓库的变量：

```bash
tea actions variables list --repo owner/repo
```

## 用于高级查询的 API

`tea api` 命令可用于访问其他子命令无法获取的数据。

获取带有特定字段的 PR（需要 `jq` 进行筛选）：

```bash
tea api repos/owner/repo/pulls/55 | jq '.title, .state, .user.login'
```

## 登录

要让 `tea` 配合特定的 Forgejo 实例使用，首先需要添加一个登录配置：

```bash
tea login add --name my-forgejo --url https://forgejo.example.com --token <your-token>
```

然后即可在命令中使用 `--login my-forgejo`：

```bash
tea pulls --repo owner/repo --login my-forgejo
```

列出所有已配置的登录：

```bash
tea logins
```
