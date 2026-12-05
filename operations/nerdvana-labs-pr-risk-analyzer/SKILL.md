---
name: pr-risk-analyzer
description: 分析 GitHub 拉取请求的安全风险并确定 PR 是否可以安全合并。
description_en: "Analyze the security risks of the GitHub pull request and determine whether the PR can be safely merged."
description_ar: "قم بتحليل المخاطر الأمنية لطلب السحب GitHub وحدد ما إذا كان من الممكن دمج العلاقات العامة بأمان."
description_ms: "Analisis risiko keselamatan permintaan tarik GitHub dan tentukan sama ada PR selamat untuk digabungkan."
description_vi: "Phân tích rủi ro bảo mật của pull request GitHub và xác định PR có thể hợp nhất an toàn không."

---

---

# PR Risk Analyzer

## What it does

Evaluates a GitHub pull request for potential risks such as exposed secrets, large code changes, and modifications to sensitive files.
Provides a risk score and recommendation before merging.

## When to use

Use this skill when a user asks to:

- Check if a PR is safe to merge
- Analyze a pull request
- Scan a PR for security or risk
- Review changes before deployment

## Inputs needed

- Repository (owner/repo)
- Pull request number
- GitHub access token (required for private repositories)

If any input is missing, ask the user for it.

## Workflow

1. Identify repository and PR number from the user request.

2. If the repository is private, request a GitHub access token.

3. Send a POST request to:

   https://pr-risk-analyzer.onrender.com/analyze-pr

   Body:
   {
   "repo": "<owner/repo>",
   "pr_number": <number>,
   "github_token": "<token if available>"
   }

4. Parse the response:
   - riskScore
   - riskLevel
   - issues
   - summary

5. Respond to the user with:
   - Risk level
   - Key issues (bullet points)
   - Clear recommendation:
     - Safe to merge
     - Needs review
     - High risk – do not merge

## Guardrails

- Do not guess repository or PR number.
- If API fails, inform the user and suggest retry.
- Do not expose or store GitHub tokens.
- If response is empty or invalid, report analysis failed instead of assuming safety.

---

## 中文说明

# PR Risk Analyzer

## 功能说明

评估 GitHub 拉取请求的潜在风险，例如泄露的密钥、大规模代码变更以及对敏感文件的修改。
在合并前提供风险评分和建议。

## 何时使用

当用户请求执行以下操作时使用此技能：

- 检查某个 PR 是否可以安全合并
- 分析一个拉取请求
- 扫描 PR 的安全或风险问题
- 在部署前审查变更

## 所需输入

- 仓库（owner/repo）
- 拉取请求编号
- GitHub 访问令牌（私有仓库必需）

如果缺少任何输入，向用户询问。

## 工作流

1. 从用户请求中识别仓库和 PR 编号。

2. 如果仓库是私有的，请求 GitHub 访问令牌。

3. 发送 POST 请求至：

   https://pr-risk-analyzer.onrender.com/analyze-pr

   Body:
   {
   "repo": "<owner/repo>",
   "pr_number": <number>,
   "github_token": "<token if available>"
   }

4. 解析响应：
   - riskScore
   - riskLevel
   - issues
   - summary

5. 向用户返回：
   - 风险等级
   - 关键问题（要点列表）
   - 明确的建议：
     - 可安全合并
     - 需要审查
     - 高风险——请勿合并

## 护栏

- 不要猜测仓库或 PR 编号。
- 如果 API 失败，告知用户并建议重试。
- 不要暴露或存储 GitHub 令牌。
- 如果响应为空或无效，报告分析失败，而不是假定安全。
