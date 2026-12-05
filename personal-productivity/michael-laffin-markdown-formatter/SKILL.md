---
name: markdown-formatter
description: 使用可配置的样式格式化和美化 Markdown 文档。保留结构、修复格式、确保一致性。
description_en: "Format and beautify Markdown documents using configurable styles. Preserve structure, fix formatting, ensure consistency."
description_ar: "قم بتنسيق وتجميل مستندات Markdown باستخدام الأنماط القابلة للتكوين. الحفاظ على البنية، وإصلاح التنسيق، وضمان الاتساق."
description_ms: "Format dan perindahkan dokumen Markdown menggunakan gaya yang boleh dikonfigurasikan. Kekalkan struktur, baiki pemformatan, pastikan konsistensi."
description_vi: "Định dạng và làm đẹp tài liệu Markdown bằng kiểu dáng có thể cấu hình. Giữ nguyên cấu trúc, sửa định dạng, đảm bảo tính nhất quán."
metadata:
  {
    "openclaw":
      {
        "version": "1.0.0",
        "author": "Vernox",
        "license": "MIT",
        "tags": ["markdown", "formatter", "beautifier", "text", "formatting", "documentation"],
        "category": "tools"
      }
  }
---

# Markdown-Formatter - Beautify Your Markdown

**Vernox Utility Skill - Make your markdown look professional.**

## Overview

Markdown-Formatter is a powerful tool for formatting, linting, and beautifying markdown documents. Supports multiple style guides (CommonMark, GitHub Flavored Markdown, custom rules) and handles everything from simple cleanup to complex reformatting.

## Features

### ✅ Formatter Engine
- Multiple style guides (CommonMark, GitHub, custom)
- Preserves document structure
- Handles nested lists, code blocks, tables
- Configurable line width and indentation
- Smart heading normalization
- Link reference optimization

### ✅ Linting & Cleanup
- Remove trailing whitespace
- Normalize line endings (LF vs CRLF)
- Fix inconsistent list markers
- Remove empty lines at end
- Fix multiple consecutive blank lines

### ✅ Beautification
- Improve heading hierarchy
- Optimize list formatting
- Format code blocks with proper spacing
- Wrap long lines at configured width
- Add proper spacing around emphasis

### ✅ Validation
- Check markdown syntax validity
- Report linting errors
- Suggest improvements
- Validate links and references

## Installation

```bash
clawhub install markdown-formatter
```

## Quick Start

### Format a Document

```javascript
const result = await formatMarkdown({
  markdown: '# My Document\n\n\n## Section 1\nContent here...',
  style: 'github',
  options: {
    maxWidth: 80,
    headingStyle: 'atx'
  }
});

console.log(result.formattedMarkdown);
```

### Beautify Multiple Files

```javascript
const results = await formatBatch({
  markdownFiles: ['./doc1.md', './doc2.md', './README.md'],
  style: 'github',
  options: { wrapWidth: 80 }
});

results.forEach(result => {
  console.log(`${result.file}: ${result.warnings} warnings`);
});
```

### Lint and Fix

```javascript
const result = await lintMarkdown({
  markdown: '# My Document\n\n\nBad list\n\n- item 1\n- item 2',
  style: 'github'
});

console.log(`Errors found: ${result.errors}`);
console.log(`Fixed: ${result.fixed}`);
```

## Tool Functions

### `formatMarkdown`
Format markdown content according to style guide.

**Parameters:**
- `markdown` (string, required): Markdown content to format
- `style` (string, required): Style guide name ('commonmark', 'github', 'commonmark', 'custom')
- `options` (object, optional):
  - `maxWidth` (number): Line wrap width (default: 80)
  - `headingStyle` (string): 'atx' | 'setext' | 'underlined' | 'consistent' (default: 'atx')
  - `listStyle` (string): 'consistent' | 'dash' | 'asterisk' | 'plus' (default: 'consistent')
  - `codeStyle` (string): 'fenced' | 'indented' (default: 'fenced')
  - `emphasisStyle` (string): 'underscore' | 'asterisk' (default: 'asterisk')
  - `strongStyle` (string): 'asterisk' | 'underline' (default: 'asterisk')
  - `linkStyle` (string): 'inline' | 'reference' | 'full' (default: 'inline')
  - `preserveHtml` (boolean): Keep HTML as-is (default: false)
  - `fixLists` (boolean): Fix inconsistent list markers (default: true)
  - `normalizeSpacing` (boolean): Fix spacing around formatting (default: true)

**Returns:**
- `formattedMarkdown` (string): Formatted markdown
- `warnings` (array): Array of warning messages
- `stats` (object): Formatting statistics
- `lintResult` (object): Linting errors and fixes
- `originalLength` (number): Original character count
- `formattedLength` (number): Formatted character count

### `formatBatch`
Format multiple markdown files at once.

**Parameters:**
- `markdownFiles` (array, required): Array of file paths
- `style` (string): Style guide name
- `options` (object, optional): Same as formatMarkdown options

**Returns:**
- `results` (array): Array of formatting results
- `totalFiles` (number): Number of files processed
- `totalWarnings` (number): Total warnings across all files
- `processingTime` (number): Time taken in ms

### `lintMarkdown`
Check markdown for issues without formatting.

**Parameters:**
- `markdown` (string, required): Markdown content to lint
- `style` (string): Style guide name
- `options` (object, optional): Additional linting options
  - `checkLinks` (boolean): Validate links (default: true)
  - `checkHeadingLevels` (boolean): Check heading hierarchy (default: true)
  - `checkListConsistency` (boolean): Check list marker consistency (default: true)
  - `checkEmphasisBalance` (boolean): Check emphasis pairing (default: false)

**Returns:**
- `errors` (array): Array of error objects
- `warnings` (array): Array of warning objects
- `stats` (object): Linting statistics
- `suggestions` (array): Suggested fixes

## Style Guides

### CommonMark (default)
- Standard CommonMark specification
- ATX headings (ATX-style)
- Reference-style links [text]
- Underscore emphasis
- Asterisk emphasis

### GitHub Flavored Markdown
- Fenced code blocks with \`\`\`
- Tables with pipes
- Task lists [ ] with x
- Strikethrough `~~text~~`
- Autolinks with <https://url>

### Consistent (default)
- Consistent ATX heading levels
- Consistent list markers
- Consistent emphasis style
- Consistent code block style

### Custom
- User-defined rules
- Regex-based transformations
- Custom heading styles

## Use Cases

### Documentation Cleanup
- Fix inconsistent formatting in README files
- Normalize heading styles
- Fix list markers
- Clean up extra whitespace

### Content Creation
- Format articles with consistent style
- Beautify blog posts before publishing
- Ensure consistent heading hierarchy

### Technical Writing
- Format code documentation
- Beautify API specs
- Clean up messy markdown from LLMs

### README Generation
- Format and beautify project README files
- Ensure consistent structure
- Professional appearance for open source

### Markdown Conversion
- Convert HTML to markdown
- Reformat from one style to another
- Extract and format markdown from other formats

## Configuration

### Edit `config.json`:
```json
{
  "defaultStyle": "github",
  "maxWidth": 80,
  "headingStyle": "atx",
  "listStyle": "consistent",
  "codeStyle": "fenced",
  "emphasisStyle": "asterisk",
  "linkStyle": "inline",
  "customRules": [],
  "linting": {
    "checkLinks": true,
    "checkHeadingLevels": true,
    "checkListConsistency": true
  }
}
```

## Examples

### Simple Formatting
```javascript
const result = await formatMarkdown({
  markdown: '# My Title\n\n\nThis is content.',
  style: 'github'
});

console.log(result.formattedMarkdown);
```

### Complex Beautification
```javascript
const result = await formatMarkdown({
  markdown: '# Header 1\n## Header 2\n\nParagraph...',
  style: 'github',
  options: {
    fixLists: true,
    normalizeSpacing: true,
    wrapWidth: 80
  }
});

console.log(result.formattedMarkdown);
```

### Linting and Fixing
```javascript
const result = await lintMarkdown({
  markdown: '# Title\n\n- Item 1\n- Item 2\n\n## Section 2',
  style: 'github'
});

console.log(`Errors: ${result.errors.length}`);
result.errors.forEach(err => {
  console.log(`  - ${err.message} at line ${err.line}`);
});

// Fix automatically
const fixed = await formatMarkdown({
  markdown: result.fixed,
  style: 'github'
});
```

### Batch Processing
```javascript
const results = await formatBatch({
  markdownFiles: ['./doc1.md', './doc2.md', './README.md'],
  style: 'github'
});

console.log(`Processed ${results.totalFiles} files`);
console.log(`Total warnings: ${results.totalWarnings}`);
```

## Performance

### Speed
- **Small documents** (<1000 words): <50ms
- **Medium documents** (1000-5000 words): 50-200ms
- **Large documents** (5000+ words): 200-500ms

### Accuracy
- **Structure preservation:** 100%
- **Style guide compliance:** 95%+
- **Whitespace normalization:** 100%

## Error Handling

### Invalid Input
- Clear error message
- Suggest checking file path
- Validate markdown content before formatting

### Markdown Parsing Errors
- Report parsing issues clearly
- Suggest manual fixes
- Graceful degradation on errors

### File I/O Errors
- Clear error with file path
- Check file existence
- Suggest permissions fix
- Batch processing continues on errors

## Troubleshooting

### Format Not Applied
- Check if style is correct
- Verify options are respected
- Check for conflicting rules
- Test with simple example

### Linting Shows Too Many Errors
- Some errors are style choices, not real issues
- Consider disabling specific checks
- Use custom rules for specific needs

## Tips

### Best Results
- Use consistent style guide
- Enable fixLists, normalizeSpacing options
- Set maxWidth appropriate for your output medium
- Test on small samples first

### Performance Optimization
- Process large files in batches
- Disable unused linting checks
- Use simpler rules for common patterns

## License

MIT

---

**Format markdown. Keep your docs beautiful.** 🔮

---

## 中文说明

# Markdown-Formatter - 美化你的 Markdown

**Vernox 实用技能 - 让你的 Markdown 看起来更专业。**

## 概述

Markdown-Formatter 是一款强大的工具，用于格式化、检查和美化 Markdown 文档。支持多种风格指南（CommonMark、GitHub Flavored Markdown、自定义规则），从简单的清理到复杂的重新格式化都能处理。

## 功能

### ✅ 格式化引擎
- 多种风格指南（CommonMark、GitHub、自定义）
- 保留文档结构
- 处理嵌套列表、代码块、表格
- 可配置的行宽和缩进
- 智能标题规范化
- 链接引用优化

### ✅ 检查与清理
- 移除行尾空白
- 规范化行尾符（LF 与 CRLF）
- 修复不一致的列表标记
- 移除文末空行
- 修复多个连续空行

### ✅ 美化
- 改善标题层级
- 优化列表格式
- 以适当的间距格式化代码块
- 在配置的宽度处换行
- 在强调符号周围添加适当的间距

### ✅ 校验
- 检查 Markdown 语法是否有效
- 报告检查错误
- 提出改进建议
- 校验链接和引用

## 安装

```bash
clawhub install markdown-formatter
```

## 快速开始

### 格式化文档

```javascript
const result = await formatMarkdown({
  markdown: '# My Document\n\n\n## Section 1\nContent here...',
  style: 'github',
  options: {
    maxWidth: 80,
    headingStyle: 'atx'
  }
});

console.log(result.formattedMarkdown);
```

### 批量美化多个文件

```javascript
const results = await formatBatch({
  markdownFiles: ['./doc1.md', './doc2.md', './README.md'],
  style: 'github',
  options: { wrapWidth: 80 }
});

results.forEach(result => {
  console.log(`${result.file}: ${result.warnings} warnings`);
});
```

### 检查并修复

```javascript
const result = await lintMarkdown({
  markdown: '# My Document\n\n\nBad list\n\n- item 1\n- item 2',
  style: 'github'
});

console.log(`Errors found: ${result.errors}`);
console.log(`Fixed: ${result.fixed}`);
```

## 工具函数

### `formatMarkdown`
根据风格指南格式化 Markdown 内容。

**参数：**
- `markdown` (string, required)：要格式化的 Markdown 内容
- `style` (string, required)：风格指南名称（'commonmark'、'github'、'commonmark'、'custom'）
- `options` (object, optional)：
  - `maxWidth` (number)：换行宽度（默认：80）
  - `headingStyle` (string)：'atx' | 'setext' | 'underlined' | 'consistent'（默认：'atx'）
  - `listStyle` (string)：'consistent' | 'dash' | 'asterisk' | 'plus'（默认：'consistent'）
  - `codeStyle` (string)：'fenced' | 'indented'（默认：'fenced'）
  - `emphasisStyle` (string)：'underscore' | 'asterisk'（默认：'asterisk'）
  - `strongStyle` (string)：'asterisk' | 'underline'（默认：'asterisk'）
  - `linkStyle` (string)：'inline' | 'reference' | 'full'（默认：'inline'）
  - `preserveHtml` (boolean)：保持 HTML 原样（默认：false）
  - `fixLists` (boolean)：修复不一致的列表标记（默认：true）
  - `normalizeSpacing` (boolean)：修复格式符号周围的间距（默认：true）

**返回：**
- `formattedMarkdown` (string)：格式化后的 Markdown
- `warnings` (array)：警告消息数组
- `stats` (object)：格式化统计数据
- `lintResult` (object)：检查错误及修复
- `originalLength` (number)：原始字符数
- `formattedLength` (number)：格式化后的字符数

### `formatBatch`
一次性格式化多个 Markdown 文件。

**参数：**
- `markdownFiles` (array, required)：文件路径数组
- `style` (string)：风格指南名称
- `options` (object, optional)：与 formatMarkdown 的选项相同

**返回：**
- `results` (array)：格式化结果数组
- `totalFiles` (number)：已处理的文件数
- `totalWarnings` (number)：所有文件的警告总数
- `processingTime` (number)：耗时（毫秒）

### `lintMarkdown`
检查 Markdown 中的问题而不进行格式化。

**参数：**
- `markdown` (string, required)：要检查的 Markdown 内容
- `style` (string)：风格指南名称
- `options` (object, optional)：额外的检查选项
  - `checkLinks` (boolean)：校验链接（默认：true）
  - `checkHeadingLevels` (boolean)：检查标题层级（默认：true）
  - `checkListConsistency` (boolean)：检查列表标记一致性（默认：true）
  - `checkEmphasisBalance` (boolean)：检查强调符号配对（默认：false）

**返回：**
- `errors` (array)：错误对象数组
- `warnings` (array)：警告对象数组
- `stats` (object)：检查统计数据
- `suggestions` (array)：建议的修复

## 风格指南

### CommonMark（默认）
- 标准 CommonMark 规范
- ATX 标题（ATX 风格）
- 引用式链接 [text]
- 下划线强调
- 星号强调

### GitHub Flavored Markdown
- 使用 \`\`\` 的围栏代码块
- 使用竖线的表格
- 带 x 的任务列表 [ ]
- 删除线 `~~text~~`
- 使用 <https://url> 的自动链接

### Consistent（默认）
- 一致的 ATX 标题层级
- 一致的列表标记
- 一致的强调风格
- 一致的代码块风格

### Custom
- 用户自定义规则
- 基于正则表达式的转换
- 自定义标题风格

## 使用场景

### 文档清理
- 修复 README 文件中不一致的格式
- 规范化标题风格
- 修复列表标记
- 清理多余的空白

### 内容创作
- 以一致的风格格式化文章
- 在发布前美化博客文章
- 确保一致的标题层级

### 技术写作
- 格式化代码文档
- 美化 API 规范
- 清理来自 LLM 的杂乱 Markdown

### README 生成
- 格式化并美化项目 README 文件
- 确保一致的结构
- 为开源项目带来专业外观

### Markdown 转换
- 将 HTML 转换为 Markdown
- 从一种风格重新格式化为另一种
- 从其他格式中提取并格式化 Markdown

## 配置

### 编辑 `config.json`：
```json
{
  "defaultStyle": "github",
  "maxWidth": 80,
  "headingStyle": "atx",
  "listStyle": "consistent",
  "codeStyle": "fenced",
  "emphasisStyle": "asterisk",
  "linkStyle": "inline",
  "customRules": [],
  "linting": {
    "checkLinks": true,
    "checkHeadingLevels": true,
    "checkListConsistency": true
  }
}
```

## 示例

### 简单格式化
```javascript
const result = await formatMarkdown({
  markdown: '# My Title\n\n\nThis is content.',
  style: 'github'
});

console.log(result.formattedMarkdown);
```

### 复杂美化
```javascript
const result = await formatMarkdown({
  markdown: '# Header 1\n## Header 2\n\nParagraph...',
  style: 'github',
  options: {
    fixLists: true,
    normalizeSpacing: true,
    wrapWidth: 80
  }
});

console.log(result.formattedMarkdown);
```

### 检查与修复
```javascript
const result = await lintMarkdown({
  markdown: '# Title\n\n- Item 1\n- Item 2\n\n## Section 2',
  style: 'github'
});

console.log(`Errors: ${result.errors.length}`);
result.errors.forEach(err => {
  console.log(`  - ${err.message} at line ${err.line}`);
});

// Fix automatically
const fixed = await formatMarkdown({
  markdown: result.fixed,
  style: 'github'
});
```

### 批量处理
```javascript
const results = await formatBatch({
  markdownFiles: ['./doc1.md', './doc2.md', './README.md'],
  style: 'github'
});

console.log(`Processed ${results.totalFiles} files`);
console.log(`Total warnings: ${results.totalWarnings}`);
```

## 性能

### 速度
- **小型文档**（<1000 词）：<50ms
- **中型文档**（1000-5000 词）：50-200ms
- **大型文档**（5000+ 词）：200-500ms

### 准确性
- **结构保留：** 100%
- **风格指南合规性：** 95%+
- **空白规范化：** 100%

## 错误处理

### 无效输入
- 清晰的错误消息
- 建议检查文件路径
- 在格式化前校验 Markdown 内容

### Markdown 解析错误
- 清晰地报告解析问题
- 建议手动修复
- 出错时优雅降级

### 文件 I/O 错误
- 带文件路径的清晰错误
- 检查文件是否存在
- 建议修复权限
- 批量处理在出错时继续

## 故障排查

### 格式未生效
- 检查风格是否正确
- 验证选项是否被遵循
- 检查是否有冲突的规则
- 用简单示例测试

### 检查显示过多错误
- 有些错误是风格选择，而非真正的问题
- 考虑禁用特定的检查项
- 针对特定需求使用自定义规则

## 提示

### 最佳效果
- 使用一致的风格指南
- 启用 fixLists、normalizeSpacing 选项
- 将 maxWidth 设置为适合你输出媒介的值
- 先在小样本上测试

### 性能优化
- 分批处理大型文件
- 禁用未使用的检查项
- 对常见模式使用更简单的规则

## 许可证

MIT

---

**格式化 Markdown，让你的文档保持优美。** 🔮
