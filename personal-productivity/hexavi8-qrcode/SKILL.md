---
name: qrcode
description: 生成具有自定义颜色、形状和纠错功能的样式 QR 码 (SVG/PNG/JPG)。代理应显示生成的文件。安全：所有输出都保存到工作区根目录。
description_en: "Generate styled QR codes (SVG/PNG/JPG) with custom colors, shapes and error correction. The agent should display the generated files. Security: All output is saved to the Workspace root directory."
description_ar: "قم بإنشاء رموز QR مصممة (SVG/PNG/JPG) بألوان وأشكال مخصصة وتصحيح الأخطاء. يجب على الوكيل عرض الملفات التي تم إنشاؤها. الأمان: يتم حفظ كافة المخرجات في الدليل الجذر لمساحة العمل."
description_ms: "Jana kod QR bergaya (SVG/PNG/JPG) dengan warna, bentuk dan pembetulan ralat tersuai. Ejen harus memaparkan fail yang dijana. Keselamatan: semua output disimpan ke direktori akar Ruang Kerja."
description_vi: "Tạo mã QR có kiểu dáng tùy chỉnh màu sắc, hình dạng và sửa lỗi (SVG/PNG/JPG). Tác nhân nên hiển thị tệp đã tạo. An toàn: mọi đầu ra được lưu vào thư mục gốc Không gian làm việc."
homepage: https://github.com/HeXavi8/skills
metadata:
  {
    "clawdbot":
      {
        "emoji": "",
        "requires": { "bins": ["node"], "packages": ["qrcode", "sharp"] },
        "primaryEnv": null,
      },
  }
---

# QRCode Generator

Generate customizable QR codes from text or URLs. Supports multiple formats (SVG/PNG/JPG) with styling options.

## Agent Instructions

**After generating QR codes, you MUST:**

1. Display the generated file using appropriate markdown syntax:
   - For images (PNG/JPG): `![QR Code](sandbox:/path/to/file.png)`
   - For SVG: Display as image or provide download link
2. Confirm the file path and format to the user
3. Offer to regenerate with different styling if needed

## Quick Start

```bash
# Basic usage (auto-generated filename)
node {baseDir}/scripts/generate.mjs "Hello World"

# Custom styled QR code
node {baseDir}/scripts/generate.mjs "https://example.com" -o myqr.svg --dot circle --eye rounded --color "#2563eb"

# High-resolution transparent PNG
node {baseDir}/scripts/generate.mjs "Contact Info" --format png --size 2048 --transparent

# Print-quality JPEG
node {baseDir}/scripts/generate.mjs "https://example.com" --format jpg -o qr.jpg --size 2048 --quality 95
```

## Options

### Output

- `-o, --out <filename>` - Output filename (workspace root only). Default: `qrcode_<text>_<timestamp>.<ext>`
- `--format <svg|png|jpg>` - Output format (default: `svg`)

### Dimensions

- `--size <px>` - Base pixel size (default: `1024`, max: `10000`)
- `--scale <n>` - Resolution multiplier (default: `1`, max: `10`)
- `--margin <modules>` - Quiet zone size (default: `4`, max: `100`)

### Styling

- `--dot <square|circle>` - Data module shape (default: `square`)
- `--eye <square|circle|rounded>` - Finder pattern style (default: `square`)
- `--color <#RRGGBB>` - Foreground color (default: `#000000`)
- `--background <#RRGGBB>` - Background color (default: `#ffffff`)
- `--transparent` - Transparent background (PNG only, ignored for SVG/JPG)

### Quality

- `--ec <L|M|Q|H>` - Error correction: Low/Medium/Quality/High (default: `M`)
  - **L (~7%)**: Clean environments, maximum data capacity
  - **M (~15%)**: General use, balanced capacity/reliability
  - **Q (~25%)**: Styled QR codes, moderate damage tolerance
  - **H (~30%)**: Logo embedding, heavy styling, outdoor use
- `--quality <1-100>` - JPEG compression quality (default: `80`)

## File Handling

**Security-enforced workspace root output:**

- All files saved to workspace root directory only
- Path components stripped: `-o ../path/file.svg` → `workspace/file.svg`
- Auto-generated filenames include sanitized text and timestamp
- Maximum text length: 4096 characters

## Installation

```bash
cd {baseDir}
npm install
```

**Dependencies:** `qrcode` (matrix generation), `sharp` (image conversion)

**Platform notes:** macOS requires Xcode Command Line Tools. See [sharp docs](https://sharp.pixelplumbing.com/install) for other platforms.

## Examples

### WiFi QR Code

```bash
node {baseDir}/scripts/generate.mjs "WIFI:S:MyNetwork;T:WPA;P:password123;;" --format png -o wifi.png --size 1024
```

### Styled Business Card

```bash
node {baseDir}/scripts/generate.mjs "BEGIN:VCARD
VERSION:3.0
FN:John Doe
TEL:+1234567890
EMAIL:john@example.com
END:VCARD" --dot circle --eye rounded --color "#1e40af" --background "#eff6ff" -o contact.svg
```

### High-Resolution Print

```bash
node {baseDir}/scripts/generate.mjs "https://example.com" --format jpg --size 4096 --quality 95 --ec H -o print.jpg
```

### Transparent Logo Overlay

```bash
node {baseDir}/scripts/generate.mjs "https://example.com" --format png --size 2048 --transparent --margin 2 -o overlay.png
```

### Logo Embedding (Requires High Error Correction)

```bash
# Use --ec H when QR code will have logo overlay (covers ~20-30% of center)
node {baseDir}/scripts/generate.mjs "https://example.com" --format png --size 2048 --ec H -o logo-base.png
```

## Security Features

- ✅ **Path traversal protection** - All outputs forced to workspace root
- ✅ **Symlink attack prevention** - Atomic writes with verification
- ✅ **Input validation** - Length limits (4096 chars), character whitelisting
- ✅ **Filename sanitization** - Dangerous characters stripped from filenames
- ✅ **Resource limits** - Max size/scale to prevent DoS attacks

## Troubleshooting

| Issue               | Solution                                                                                                                   |
| ------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| `npm install` fails | Install build tools:`xcode-select --install` (macOS) or see [sharp install guide](https://sharp.pixelplumbing.com/install) |
| QR code won't scan  | Increase `--size`, use higher error correction (`--ec H`), or simplify styling                                             |
| Colors not working  | Use hex format `#RRGGBB` (e.g., `#FF5733`), not RGB or color names                                                         |
| File too large      | Reduce `--size`, `--scale`, or increase `--quality` for JPG                                                                |
| Permission denied   | Check workspace directory write permissions                                                                                |

## Error Correction Levels Explained

Error correction allows QR codes to remain scannable even when partially damaged or obscured:

| Level | Recovery Capacity | Data Capacity | Use Case                                                   |
| ----- | ----------------- | ------------- | ---------------------------------------------------------- |
| `L`   | ~7% damage        | Maximum       | Clean environments, screen display, maximum data           |
| `M`   | ~15% damage       | High          | **General use (default)**, standard printing               |
| `Q`   | ~25% damage       | Medium        | Styled designs (circles/rounded), possible minor damage    |
| `H`   | ~30% damage       | Minimum       | Logo embedding, outdoor use, heavy styling, print-on-print |

**Key principle:** Higher error correction = more damage tolerance but less data capacity.

**When to use H level:**

- Embedding logos (covers 20-30% of center)
- Circular dots or rounded eyes
- Outdoor/weathered environments
- Low-quality printing
- Stickers that may peel/scratch

## Format Comparison

| Format | Transparency | Quality  | File Size  | Use Case                   |
| ------ | ------------ | -------- | ---------- | -------------------------- |
| SVG    | ✅           | Infinite | Smallest   | Web, scalable graphics     |
| PNG    | ✅           | Lossless | Medium     | Digital displays, overlays |
| JPG    | ❌           | Lossy    | Smallest\* | Print, photos, email       |

\*With compression

## Tips

- **Scanning distance**: Use `--size 1024` for mobile (1-2m), `--size 2048+` for print/posters
- **Styling vs. reliability**: Higher `--ec` levels compensate for `--dot circle` or `--eye rounded`
- **Transparent backgrounds**: Use PNG format with `--transparent`; JPG always uses white/specified background
- **File size optimization**: SVG for web, JPG with `--quality 80-85` for print
- **Data capacity**: L/M/Q/H levels affect max alphanumeric capacity: ~4296/3391/2420/1852 chars (Version 40)
- **Logo placement**: Use `--ec H` and leave center area clear (approximately 30% of QR code)

## Common Use Cases

| Scenario                  | Recommended Settings                                             |
| ------------------------- | ---------------------------------------------------------------- |
| Website URL               | `--format png --size 1024 --ec M`                                |
| WiFi credentials          | `--format png --size 1024 --ec M`                                |
| Business card (vCard)     | `--format svg --dot circle --eye rounded --ec Q`                 |
| Print poster              | `--format jpg --size 4096 --quality 95 --ec H`                   |
| Logo overlay base         | `--format png --size 2048 --ec H --transparent`                  |
| Email signature           | `--format png --size 512 --ec M`                                 |
| Product packaging         | `--format svg --ec H` (scalable for any print size)              |
| Outdoor signage           | `--format jpg --size 2048+ --ec H --quality 90`                  |
| Social media profile      | `--format png --size 1024 --transparent --dot circle --ec Q`     |
| Payment QR (high density) | `--format png --size 2048 --ec L --margin 2` (maximize capacity) |

---

## 中文说明

# QRCode Generator

从文本或 URL 生成可自定义的 QR 码。支持多种格式 (SVG/PNG/JPG) 并提供样式选项。

## 代理指令

**生成 QR 码后，你必须：**

1. 使用适当的 markdown 语法显示生成的文件：
   - 对于图像 (PNG/JPG)：`![QR Code](sandbox:/path/to/file.png)`
   - 对于 SVG：显示为图像或提供下载链接
2. 向用户确认文件路径和格式
3. 如有需要，主动提出使用不同样式重新生成

## 快速开始

```bash
# Basic usage (auto-generated filename)
node {baseDir}/scripts/generate.mjs "Hello World"

# Custom styled QR code
node {baseDir}/scripts/generate.mjs "https://example.com" -o myqr.svg --dot circle --eye rounded --color "#2563eb"

# High-resolution transparent PNG
node {baseDir}/scripts/generate.mjs "Contact Info" --format png --size 2048 --transparent

# Print-quality JPEG
node {baseDir}/scripts/generate.mjs "https://example.com" --format jpg -o qr.jpg --size 2048 --quality 95
```

## 选项

### 输出

- `-o, --out <filename>` - 输出文件名（仅限工作区根目录）。默认：`qrcode_<text>_<timestamp>.<ext>`
- `--format <svg|png|jpg>` - 输出格式（默认：`svg`）

### 尺寸

- `--size <px>` - 基础像素大小（默认：`1024`，最大：`10000`）
- `--scale <n>` - 分辨率倍数（默认：`1`，最大：`10`）
- `--margin <modules>` - 静默区大小（默认：`4`，最大：`100`）

### 样式

- `--dot <square|circle>` - 数据模块形状（默认：`square`）
- `--eye <square|circle|rounded>` - 定位图案样式（默认：`square`）
- `--color <#RRGGBB>` - 前景色（默认：`#000000`）
- `--background <#RRGGBB>` - 背景色（默认：`#ffffff`）
- `--transparent` - 透明背景（仅限 PNG，SVG/JPG 会忽略）

### 质量

- `--ec <L|M|Q|H>` - 纠错：Low/Medium/Quality/High（默认：`M`）
  - **L (~7%)**：清洁环境，最大数据容量
  - **M (~15%)**：通用场景，容量/可靠性均衡
  - **Q (~25%)**：样式化 QR 码，中等损坏容忍度
  - **H (~30%)**：嵌入 logo、重度样式化、户外使用
- `--quality <1-100>` - JPEG 压缩质量（默认：`80`）

## 文件处理

**强制执行的工作区根目录输出安全机制：**

- 所有文件仅保存到工作区根目录
- 路径组件会被剥离：`-o ../path/file.svg` → `workspace/file.svg`
- 自动生成的文件名包含经过清理的文本和时间戳
- 最大文本长度：4096 个字符

## 安装

```bash
cd {baseDir}
npm install
```

**依赖：** `qrcode`（矩阵生成）、`sharp`（图像转换）

**平台说明：** macOS 需要 Xcode Command Line Tools。其他平台请参阅 [sharp docs](https://sharp.pixelplumbing.com/install)。

## 示例

### WiFi QR 码

```bash
node {baseDir}/scripts/generate.mjs "WIFI:S:MyNetwork;T:WPA;P:password123;;" --format png -o wifi.png --size 1024
```

### 样式化名片

```bash
node {baseDir}/scripts/generate.mjs "BEGIN:VCARD
VERSION:3.0
FN:John Doe
TEL:+1234567890
EMAIL:john@example.com
END:VCARD" --dot circle --eye rounded --color "#1e40af" --background "#eff6ff" -o contact.svg
```

### 高分辨率打印

```bash
node {baseDir}/scripts/generate.mjs "https://example.com" --format jpg --size 4096 --quality 95 --ec H -o print.jpg
```

### 透明 Logo 叠加

```bash
node {baseDir}/scripts/generate.mjs "https://example.com" --format png --size 2048 --transparent --margin 2 -o overlay.png
```

### Logo 嵌入（需要高纠错）

```bash
# Use --ec H when QR code will have logo overlay (covers ~20-30% of center)
node {baseDir}/scripts/generate.mjs "https://example.com" --format png --size 2048 --ec H -o logo-base.png
```

## 安全特性

- ✅ **路径遍历保护** - 所有输出强制写入工作区根目录
- ✅ **符号链接攻击防护** - 带验证的原子写入
- ✅ **输入验证** - 长度限制（4096 字符）、字符白名单
- ✅ **文件名清理** - 从文件名中剥离危险字符
- ✅ **资源限制** - 最大大小/倍数以防止 DoS 攻击

## 故障排查

| 问题                | 解决方案                                                                                                                   |
| ------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| `npm install` 失败 | 安装构建工具：`xcode-select --install` (macOS) 或参阅 [sharp install guide](https://sharp.pixelplumbing.com/install) |
| QR 码无法扫描  | 增大 `--size`、使用更高纠错级别 (`--ec H`)，或简化样式                                             |
| 颜色不生效  | 使用十六进制格式 `#RRGGBB`（例如 `#FF5733`），而非 RGB 或颜色名称                                                         |
| 文件过大      | 减小 `--size`、`--scale`，或为 JPG 提高 `--quality`                                                |
| 权限被拒绝   | 检查工作区目录的写入权限                                                                                                |

## 纠错级别详解

纠错使 QR 码即使在部分损坏或遮挡的情况下仍可扫描：

| 级别 | 恢复能力 | 数据容量 | 使用场景                                                   |
| ----- | ----------------- | ------------- | ---------------------------------------------------------- |
| `L`   | ~7% 损坏        | 最大       | 清洁环境、屏幕显示、最大数据           |
| `M`   | ~15% 损坏       | 高          | **通用场景（默认）**、标准打印               |
| `Q`   | ~25% 损坏       | 中        | 样式化设计（圆形/圆角）、可能的轻微损坏    |
| `H`   | ~30% 损坏       | 最小       | Logo 嵌入、户外使用、重度样式化、套印 |

**关键原则：** 纠错越高 = 损坏容忍度越高，但数据容量越低。

**何时使用 H 级别：**

- 嵌入 logo（覆盖中心 20-30%）
- 圆形点或圆角定位点
- 户外/风化环境
- 低质量打印
- 可能剥落/刮擦的贴纸

## 格式对比

| 格式 | 透明度 | 质量  | 文件大小  | 使用场景                   |
| ------ | ------------ | -------- | ---------- | -------------------------- |
| SVG    | ✅           | 无限 | 最小   | 网页、可缩放图形     |
| PNG    | ✅           | 无损 | 中     | 数字显示、叠加 |
| JPG    | ❌           | 有损    | 最小\* | 打印、照片、邮件 |

\*经过压缩

## 提示

- **扫描距离**：移动端使用 `--size 1024`（1-2m），打印/海报使用 `--size 2048+`
- **样式与可靠性**：更高的 `--ec` 级别可补偿 `--dot circle` 或 `--eye rounded`
- **透明背景**：使用 PNG 格式配合 `--transparent`；JPG 始终使用白色/指定背景
- **文件大小优化**：网页用 SVG，打印用 JPG 配合 `--quality 80-85`
- **数据容量**：L/M/Q/H 级别影响最大字母数字容量：约 4296/3391/2420/1852 字符（Version 40）
- **Logo 放置**：使用 `--ec H` 并保持中心区域清晰（约占 QR 码的 30%）

## 常见使用场景

| 场景                  | 推荐设置                                             |
| ------------------------- | ---------------------------------------------------------------- |
| 网站 URL               | `--format png --size 1024 --ec M`                                |
| WiFi 凭据          | `--format png --size 1024 --ec M`                                |
| 名片 (vCard)     | `--format svg --dot circle --eye rounded --ec Q`                 |
| 打印海报              | `--format jpg --size 4096 --quality 95 --ec H`                   |
| Logo 叠加底图         | `--format png --size 2048 --ec H --transparent`                  |
| 邮件签名           | `--format png --size 512 --ec M`                                 |
| 产品包装         | `--format svg --ec H`（可缩放至任意打印尺寸）              |
| 户外标牌           | `--format jpg --size 2048+ --ec H --quality 90`                  |
| 社交媒体头像      | `--format png --size 1024 --transparent --dot circle --ec Q`     |
| 支付 QR（高密度） | `--format png --size 2048 --ec L --margin 2`（最大化容量） |
