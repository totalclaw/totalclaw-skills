---
name: removebg-api
description: 使用带有 API 密钥身份验证和透明 PNG 输出的remove.bg API 删除图像背景。当需要高质量的剪切并且可以接受云处理时使用。
description_en: "Remove image background using remove.bg API with API key authentication and transparent PNG output. Use when high quality cuts are required and cloud processing is acceptable."
description_ar: "قم بإزالة خلفية الصورة باستخدام Remove.bg API مع مصادقة المفتاح API وإخراج PNG الشفاف. يُستخدم عندما تكون هناك حاجة إلى عمليات قطع عالية الجودة وتكون المعالجة السحابية مقبولة."
description_ms: "Buang latar belakang imej menggunakan remove.bg API dengan pengesahan kunci API dan output PNG telus. Digunakan apabila potongan berkualiti tinggi diperlukan dan pemprosesan awan boleh diterima."
description_vi: "Xóa nền ảnh bằng remove.bg API với xác thực khóa API và đầu ra PNG trong suốt. Dùng khi cần cắt chất lượng cao và có thể chấp nhận xử lý trên đám mây."
metadata:
  {
    "openclaw": {
      "requires": { "bins": ["uv", "python3"], "env": ["REMOVE_BG_API_KEY"] },
      "primaryEnv": "REMOVE_BG_API_KEY"
    }
  }
---

# removebg-api

Use remove.bg for high-quality background removal.

## API key setup

1. Create/sign in at `https://www.remove.bg/dashboard#api-key`
2. Create an API key
3. Configure `REMOVE_BG_API_KEY` in OpenClaw config (`openclaw.json`) so it is present in runtime environment.

## Important

- Skill metadata (`requires.env`) declares that `REMOVE_BG_API_KEY` is required.
- Metadata does **not** auto-load shell env files.
- Preferred: provide key via OpenClaw config-managed environment.

## Usage (preferred: uv)

Run from the skill directory:

```bash
uv run scripts/removebg_api.py --input /path/in.jpg --output /path/out.png
```

Options:

- `--size auto|preview|full|4k` (default: `auto`)
- `--format png|jpg|zip` (default: `png`)
Security defaults:

- `--input` must be a real image file *inside the OpenClaw workspace*.
- Allowed input types: `.png`, `.jpg`, `.jpeg`, `.webp` (extension + magic-byte validation).
- `--output` must be under `outputs/removebg-api/` inside the workspace.
- Large/abusive files are rejected (size + dimension limits).
- This prevents arbitrary file read/write outside normal skill boundaries.

Example:

```bash
uv run scripts/removebg_api.py --input ./input.jpg --output ./output.png --size auto --format png
```

## Fallback (without uv)

```bash
python3 scripts/removebg_api.py --input ./input.jpg --output ./output.png
```

## Output

- Writes result file to `--output`
- Prints `MEDIA:` line for chat workflows

## Notes

- API usage may consume free credits / paid quota.
- No absolute-path requirement for skill docs; use local paths in examples.

---

## 中文说明

# removebg-api

使用 remove.bg 实现高质量的背景移除。

## API 密钥设置

1. 在 `https://www.remove.bg/dashboard#api-key` 创建账号/登录
2. 创建一个 API 密钥
3. 在 OpenClaw 配置（`openclaw.json`）中配置 `REMOVE_BG_API_KEY`，使其在运行时环境中可用。

## 重要事项

- 技能元数据（`requires.env`）声明了 `REMOVE_BG_API_KEY` 为必需项。
- 元数据**不会**自动加载 shell 环境变量文件。
- 推荐方式：通过 OpenClaw 配置托管的环境提供密钥。

## 用法（推荐：uv）

在技能目录下运行：

```bash
uv run scripts/removebg_api.py --input /path/in.jpg --output /path/out.png
```

选项：

- `--size auto|preview|full|4k`（默认：`auto`）
- `--format png|jpg|zip`（默认：`png`）
安全默认设置：

- `--input` 必须是 *OpenClaw 工作区内* 的真实图像文件。
- 允许的输入类型：`.png`、`.jpg`、`.jpeg`、`.webp`（扩展名 + 魔数字节校验）。
- `--output` 必须位于工作区内的 `outputs/removebg-api/` 目录下。
- 过大/滥用性的文件会被拒绝（大小 + 尺寸限制）。
- 这可防止在正常技能边界之外进行任意文件读写。

示例：

```bash
uv run scripts/removebg_api.py --input ./input.jpg --output ./output.png --size auto --format png
```

## 回退方案（不使用 uv）

```bash
python3 scripts/removebg_api.py --input ./input.jpg --output ./output.png
```

## 输出

- 将结果文件写入 `--output`
- 为聊天工作流打印 `MEDIA:` 行

## 备注

- API 使用可能会消耗免费额度 / 付费配额。
- 技能文档无需绝对路径要求；示例中使用本地路径即可。
