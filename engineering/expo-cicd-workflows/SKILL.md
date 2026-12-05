---
name: expo-cicd-workflows
description: 帮助理解和编写 Expo 项目的 EAS 工作流程 YAML 文件。当用户询问 Expo 或 EAS 上下文中的 CI/CD 或工作流程、提及 .eas/workflows/ 或需要 EAS 构建管道或部署自动化方面的帮助时，请使用此技能。
description_en: "Help understand and write the EAS Workflow process YAML files for Expo projects. Use this when users ask about CI/CD or Workflow processes in the context of Expo or EAS, refer to .eas/workflows/, or need help with EAS build pipelines or deployment automation."
description_ar: "ساعد في فهم وكتابة ملفات عملية EAS سير العمل YAML لمشاريع Expo. استخدم هذا عندما يسأل المستخدمون عن عمليات CI/CD أو سير العمل في سياق Expo أو EAS، أو راجع .eas/workflows/، أو يحتاجون إلى مساعدة في إنشاء خطوط أنابيب EAS أو أتمتة النشر."
description_ms: "Bantu memahami dan menulis fail YAML aliran kerja EAS untuk projek Expo. Gunakan kemahiran ini apabila pengguna bertanya tentang CI/CD atau aliran kerja dalam konteks Expo atau EAS, menyebut .eas/workflows/ atau memerlukan bantuan dengan saluran paip binaan EAS atau automasi penggunaan."
description_vi: "Giúp hiểu và viết tệp YAML quy trình EAS Quy trình của dự án Expo. Dùng Kỹ năng này khi người dùng hỏi về CI/CD hoặc Quy trình trình trong ngữ cảnh Expo hoặc EAS, nhắc đến .eas/workflows/ hoặc cần trợ giúp về pipeline build EAS hay tự động hóa triển khai."
allowed-tools: "Read,Write,Bash(node:*)"
version: 1.0.0
license: MIT License
---

# EAS Workflows Skill

Help developers write and edit EAS CI/CD workflow YAML files.

## Reference Documentation

Fetch these resources before generating or validating workflow files. Use the fetch script (implemented using Node.js) in this skill's `scripts/` directory; it caches responses using ETags for efficiency:

```bash
# Fetch resources
node {baseDir}/scripts/fetch.js <url>
```

1. **JSON Schema** — https://api.expo.dev/v2/workflows/schema
   - It is NECESSARY to fetch this schema
   - Source of truth for validation
   - All job types and their required/optional parameters
   - Trigger types and configurations
   - Runner types, VM images, and all enums

2. **Syntax Documentation** — https://raw.githubusercontent.com/expo/expo/refs/heads/main/docs/pages/eas/workflows/syntax.mdx
   - Overview of workflow YAML syntax
   - Examples and English explanations
   - Expression syntax and contexts

3. **Pre-packaged Jobs** — https://raw.githubusercontent.com/expo/expo/refs/heads/main/docs/pages/eas/workflows/pre-packaged-jobs.mdx
   - Documentation for supported pre-packaged job types
   - Job-specific parameters and outputs

Do not rely on memorized values; these resources evolve as new features are added.

## Workflow File Location

Workflows live in `.eas/workflows/*.yml` (or `.yaml`).

## Top-Level Structure

A workflow file has these top-level keys:

- `name` — Display name for the workflow
- `on` — Triggers that start the workflow (at least one required)
- `jobs` — Job definitions (required)
- `defaults` — Shared defaults for all jobs
- `concurrency` — Control parallel workflow runs

Consult the schema for the full specification of each section.

## Expressions

Use `${{ }}` syntax for dynamic values. The schema defines available contexts:

- `github.*` — GitHub repository and event information
- `inputs.*` — Values from `workflow_dispatch` inputs
- `needs.*` — Outputs and status from dependent jobs
- `jobs.*` — Job outputs (alternative syntax)
- `steps.*` — Step outputs within custom jobs
- `workflow.*` — Workflow metadata

## Generating Workflows

When generating or editing workflows:

1. Fetch the schema to get current job types, parameters, and allowed values
2. Validate that required fields are present for each job type
3. Verify job references in `needs` and `after` exist in the workflow
4. Check that expressions reference valid contexts and outputs
5. Ensure `if` conditions respect the schema's length constraints

## Validation

After generating or editing a workflow file, validate it against the schema:

```sh
# Install dependencies if missing
[ -d "{baseDir}/scripts/node_modules" ] || npm install --prefix {baseDir}/scripts

node {baseDir}/scripts/validate.js <workflow.yml> [workflow2.yml ...]
```

The validator fetches the latest schema and checks the YAML structure. Fix any reported errors before considering the workflow complete.

## Answering Questions

When users ask about available options (job types, triggers, runner types, etc.), fetch the schema and derive the answer from it rather than relying on potentially outdated information.
