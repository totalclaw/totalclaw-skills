---
name: materials-cli
description: 使用声明渲染和 AI 将 JSON 模式渲染为图像并根据提示生成模式。
description_en: "Use declarative rendering and AI to render the JSON pattern as an image and generate patterns based on prompts."
description_ar: "استخدم العرض التعريفي والذكاء الاصطناعي لعرض نمط JSON كصورة وإنشاء أنماط بناءً على المطالبات."
description_ms: "Gunakan pemaparan deklaratif dan AI untuk memaparkan corak JSON sebagai imej dan menjana corak berdasarkan gesaan."
description_vi: "Kết xuất mẫu JSON thành hình ảnh bằng kết xuất khai báo và AI, đồng thời tạo mẫu dựa trên lời nhắc."
version: 1.0.8
metadata:
  clawdbot:
    requires:
      env:
        - OPENAI_API_KEY
      bins:
        - node
    primaryEnv: OPENAI_API_KEY
---
# Materials CLI

Use this skill when the user wants to render JSON schemas to images (PNG/JPG), validate render-data schemas, or generate schemas from natural-language prompts and then render them.

## Commands

- **render** — Render a JSON schema file to an image.
- **generate** — Use AI (OpenAI) to generate a schema from a prompt, then render it.
- **validate** — Validate a JSON schema against the declare-render data schema.

## When to use

- User asks to "render a schema to image", "turn JSON into a picture", or "draw from schema".
- User wants to "generate an image from a description" or "create a schema from a prompt" and render it.
- User wants to "validate" a JSON file against the render data schema.

## Usage

Run via Node (from the project or after `npm install -g materials-cli`):

```bash
materials render <schema-path> [options]
materials generate "<prompt>" [options]
materials validate <schema-path> [options]
```

### Render

- `materials render schema.json -o output.png`
- Options: `-s, --schema <path>`, `-o, --output <path>` (default `./output.png`), `-f, --format <png|jpg>`, `-w, --width`, `-h, --height`, `--output-schema <path>`, `-i, --interactive`

### Generate (AI)

- `materials generate "A red circle with text Hello" -o out.png`
- Options: `-o, --output`, `-f, --format`, `-w, --width`, `-h, --height`, `--output-schema`, `--model`, `--api-key`, `--base-url`, `-i, --interactive`
- Uses `OPENAI_API_KEY` (and optionally `OPENAI_MODEL`, `OPENAI_BASE_URL`) if not passed via flags.

### Validate

- `materials validate schema.json`
- Options: `-s, --schema <path>`, `-i, --interactive`

## CLI help

```
Usage: materials <command> [options]

Commands:
  render <schema>     Render a JSON schema file to an image
  generate <prompt>   Use AI to generate a schema, then render
  validate <schema>   Validate a schema against the render data schema

Examples:
  materials render schema.json -o output.png
  materials generate "A red circle with text Hello"
  materials validate schema.json
```

## Schema format

The JSON schema follows the declare-render format: root has `id`, `width`, `height`, and `layers`. Layer types include text, image, and shape. Use `materials validate <file>` to check a schema before rendering.

---

## 中文说明

# Materials CLI

当用户希望将 JSON 模式渲染为图像（PNG/JPG）、校验 render-data 模式，或从自然语言提示生成模式再进行渲染时，使用本技能。

## 命令

- **render** —— 将 JSON 模式文件渲染为图像。
- **generate** —— 使用 AI（OpenAI）从提示生成模式，然后渲染它。
- **validate** —— 对照 declare-render 数据模式校验 JSON 模式。

## 何时使用

- 用户要求"将模式渲染为图像"、"把 JSON 变成图片"或"根据模式绘图"。
- 用户希望"根据描述生成图像"或"从提示创建模式"并渲染它。
- 用户希望对照 render 数据模式"校验"某个 JSON 文件。

## 用法

通过 Node 运行（从项目中，或在 `npm install -g materials-cli` 之后）：

```bash
materials render <schema-path> [options]
materials generate "<prompt>" [options]
materials validate <schema-path> [options]
```

### Render

- `materials render schema.json -o output.png`
- 选项：`-s, --schema <path>`、`-o, --output <path>`（默认 `./output.png`）、`-f, --format <png|jpg>`、`-w, --width`、`-h, --height`、`--output-schema <path>`、`-i, --interactive`

### Generate（AI）

- `materials generate "A red circle with text Hello" -o out.png`
- 选项：`-o, --output`、`-f, --format`、`-w, --width`、`-h, --height`、`--output-schema`、`--model`、`--api-key`、`--base-url`、`-i, --interactive`
- 如果未通过标志传入，则使用 `OPENAI_API_KEY`（以及可选的 `OPENAI_MODEL`、`OPENAI_BASE_URL`）。

### Validate

- `materials validate schema.json`
- 选项：`-s, --schema <path>`、`-i, --interactive`

## CLI 帮助

```
Usage: materials <command> [options]

Commands:
  render <schema>     Render a JSON schema file to an image
  generate <prompt>   Use AI to generate a schema, then render
  validate <schema>   Validate a schema against the render data schema

Examples:
  materials render schema.json -o output.png
  materials generate "A red circle with text Hello"
  materials validate schema.json
```

## 模式格式

JSON 模式遵循 declare-render 格式：根包含 `id`、`width`、`height` 和 `layers`。图层类型包括 text、image 和 shape。在渲染前使用 `materials validate <file>` 检查模式。
