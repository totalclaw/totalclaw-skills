---
name: docx
description: |
  全面的文档创建、编辑和分析，支持跟踪更改、注释、格式保存和文本提取。当 Claude 需要使用专业文档（.docx 文件）来执行以下操作时：(1) 创建新文档，(2) 修改或编辑内容，(3) 使用跟踪的更改，(4) 添加注释或任何其他文档任务
description_en: "Comprehensive document creation, editing, and analysis with support for tracked changes, comments, formatting preservation, and text extraction. Use when Claude needs to work with professional documents (.docx files) to: (1) create new documents, (2) modify or edit content, (3) work with tracked changes, (4) add comments, or any other document task"
description_ar: "إنشاء المستندات وتحريرها وتحليلها بشكل شامل، مع دعم تتبع التغييرات والتعليقات والحفاظ على التنسيق واستخراج النص. استخدمها عندما يحتاج Claude إلى استخدام مستندات احترافية (ملفات .docx) من أجل: (1) إنشاء مستند جديد، (2) تعديل المحتوى أو تحريره، (3) استخدام التغييرات المتتبعة، (4) إضافة تعليقات أو أي مهمة مستندات أخرى."
description_ms: "Penciptaan, penyuntingan dan analisis dokumen menyeluruh, menyokong penjejakan perubahan, komen, pemeliharaan format dan pengekstrakan teks. Digunakan apabila Claude perlu menggunakan dokumen profesional (fail .docx) untuk: (1) mencipta dokumen baharu, (2) mengubah atau menyunting kandungan, (3) menggunakan perubahan yang dijejaki, (4) menambah komen atau sebarang tugas dokumen lain"
description_vi: "Tạo, chỉnh sửa và phân tích tài liệu toàn diện, hỗ trợ theo dõi thay đổi, chú thích, giữ định dạng và trích xuất văn bản. Sử dụng khi Claude cần dùng tài liệu chuyên nghiệp (tệp .docx) để thực hiện các thao tác sau: (1) tạo tài liệu mới, (2) sửa đổi hoặc chỉnh sửa nội dung, (3) sử dụng theo dõi thay đổi, (4) thêm chú thích hoặc bất kỳ tác vụ tài liệu nào khác"
license: Proprietary. LICENSE.txt has complete terms
---

# DOCX creation, editing, and analysis

## Overview

A user may ask you to create, edit, or analyze the contents of a .docx file. A .docx file is essentially a ZIP archive containing XML files and other resources that you can read or edit. You have different tools and workflows available for different tasks.

## Workflow Decision Tree

### Reading/Analyzing Content
Use "Text extraction" or "Raw XML access" sections below

### Creating New Document
Use "Creating a new Word document" workflow

### Editing Existing Document
- **Your own document + simple changes**
  Use "Basic OOXML editing" workflow

- **Someone else's document**
  Use **"Redlining workflow"** (recommended default)

- **Legal, academic, business, or government docs**
  Use **"Redlining workflow"** (required)

## Reading and analyzing content

### Text extraction
If you just need to read the text contents of a document, you should convert the document to markdown using pandoc. Pandoc provides excellent support for preserving document structure and can show tracked changes:

```bash
# Convert document to markdown with tracked changes
pandoc --track-changes=all path-to-file.docx -o output.md
# Options: --track-changes=accept/reject/all
```

### Raw XML access
You need raw XML access for: comments, complex formatting, document structure, embedded media, and metadata. For any of these features, you'll need to unpack a document and read its raw XML contents.

#### Unpacking a file
`python ooxml/scripts/unpack.py <office_file> <output_directory>`

#### Key file structures
* `word/document.xml` - Main document contents
* `word/comments.xml` - Comments referenced in document.xml
* `word/media/` - Embedded images and media files
* Tracked changes use `<w:ins>` (insertions) and `<w:del>` (deletions) tags

## Creating a new Word document

When creating a new Word document from scratch, use **docx-js**, which allows you to create Word documents using JavaScript/TypeScript.

### Workflow
1. **MANDATORY - READ ENTIRE FILE**: Read [`docx-js.md`](docx-js.md) (~500 lines) completely from start to finish. **NEVER set any range limits when reading this file.** Read the full file content for detailed syntax, critical formatting rules, and best practices before proceeding with document creation.
2. Create a JavaScript/TypeScript file using Document, Paragraph, TextRun components (You can assume all dependencies are installed, but if not, refer to the dependencies section below)
3. Export as .docx using Packer.toBuffer()

## Editing an existing Word document

When editing an existing Word document, use the **Document library** (a Python library for OOXML manipulation). The library automatically handles infrastructure setup and provides methods for document manipulation. For complex scenarios, you can access the underlying DOM directly through the library.

### Workflow
1. **MANDATORY - READ ENTIRE FILE**: Read [`ooxml.md`](ooxml.md) (~600 lines) completely from start to finish. **NEVER set any range limits when reading this file.** Read the full file content for the Document library API and XML patterns for directly editing document files.
2. Unpack the document: `python ooxml/scripts/unpack.py <office_file> <output_directory>`
3. Create and run a Python script using the Document library (see "Document Library" section in ooxml.md)
4. Pack the final document: `python ooxml/scripts/pack.py <input_directory> <office_file>`

The Document library provides both high-level methods for common operations and direct DOM access for complex scenarios.

## Redlining workflow for document review

This workflow allows you to plan comprehensive tracked changes using markdown before implementing them in OOXML. **CRITICAL**: For complete tracked changes, you must implement ALL changes systematically.

**Batching Strategy**: Group related changes into batches of 3-10 changes. This makes debugging manageable while maintaining efficiency. Test each batch before moving to the next.

**Principle: Minimal, Precise Edits**
When implementing tracked changes, only mark text that actually changes. Repeating unchanged text makes edits harder to review and appears unprofessional. Break replacements into: [unchanged text] + [deletion] + [insertion] + [unchanged text]. Preserve the original run's RSID for unchanged text by extracting the `<w:r>` element from the original and reusing it.

Example - Changing "30 days" to "60 days" in a sentence:
```python
# BAD - Replaces entire sentence
'<w:del><w:r><w:delText>The term is 30 days.</w:delText></w:r></w:del><w:ins><w:r><w:t>The term is 60 days.</w:t></w:r></w:ins>'

# GOOD - Only marks what changed, preserves original <w:r> for unchanged text
'<w:r w:rsidR="00AB12CD"><w:t>The term is </w:t></w:r><w:del><w:r><w:delText>30</w:delText></w:r></w:del><w:ins><w:r><w:t>60</w:t></w:r></w:ins><w:r w:rsidR="00AB12CD"><w:t> days.</w:t></w:r>'
```

### Tracked changes workflow

1. **Get markdown representation**: Convert document to markdown with tracked changes preserved:
   ```bash
   pandoc --track-changes=all path-to-file.docx -o current.md
   ```

2. **Identify and group changes**: Review the document and identify ALL changes needed, organizing them into logical batches:

   **Location methods** (for finding changes in XML):
   - Section/heading numbers (e.g., "Section 3.2", "Article IV")
   - Paragraph identifiers if numbered
   - Grep patterns with unique surrounding text
   - Document structure (e.g., "first paragraph", "signature block")
   - **DO NOT use markdown line numbers** - they don't map to XML structure

   **Batch organization** (group 3-10 related changes per batch):
   - By section: "Batch 1: Section 2 amendments", "Batch 2: Section 5 updates"
   - By type: "Batch 1: Date corrections", "Batch 2: Party name changes"
   - By complexity: Start with simple text replacements, then tackle complex structural changes
   - Sequential: "Batch 1: Pages 1-3", "Batch 2: Pages 4-6"

3. **Read documentation and unpack**:
   - **MANDATORY - READ ENTIRE FILE**: Read [`ooxml.md`](ooxml.md) (~600 lines) completely from start to finish. **NEVER set any range limits when reading this file.** Pay special attention to the "Document Library" and "Tracked Change Patterns" sections.
   - **Unpack the document**: `python ooxml/scripts/unpack.py <file.docx> <dir>`
   - **Note the suggested RSID**: The unpack script will suggest an RSID to use for your tracked changes. Copy this RSID for use in step 4b.

4. **Implement changes in batches**: Group changes logically (by section, by type, or by proximity) and implement them together in a single script. This approach:
   - Makes debugging easier (smaller batch = easier to isolate errors)
   - Allows incremental progress
   - Maintains efficiency (batch size of 3-10 changes works well)

   **Suggested batch groupings:**
   - By document section (e.g., "Section 3 changes", "Definitions", "Termination clause")
   - By change type (e.g., "Date changes", "Party name updates", "Legal term replacements")
   - By proximity (e.g., "Changes on pages 1-3", "Changes in first half of document")

   For each batch of related changes:

   **a. Map text to XML**: Grep for text in `word/document.xml` to verify how text is split across `<w:r>` elements.

   **b. Create and run script**: Use `get_node` to find nodes, implement changes, then `doc.save()`. See **"Document Library"** section in ooxml.md for patterns.

   **Note**: Always grep `word/document.xml` immediately before writing a script to get current line numbers and verify text content. Line numbers change after each script run.

5. **Pack the document**: After all batches are complete, convert the unpacked directory back to .docx:
   ```bash
   python ooxml/scripts/pack.py unpacked reviewed-document.docx
   ```

6. **Final verification**: Do a comprehensive check of the complete document:
   - Convert final document to markdown:
     ```bash
     pandoc --track-changes=all reviewed-document.docx -o verification.md
     ```
   - Verify ALL changes were applied correctly:
     ```bash
     grep "original phrase" verification.md  # Should NOT find it
     grep "replacement phrase" verification.md  # Should find it
     ```
   - Check that no unintended changes were introduced


## Converting Documents to Images

To visually analyze Word documents, convert them to images using a two-step process:

1. **Convert DOCX to PDF**:
   ```bash
   soffice --headless --convert-to pdf document.docx
   ```

2. **Convert PDF pages to JPEG images**:
   ```bash
   pdftoppm -jpeg -r 150 document.pdf page
   ```
   This creates files like `page-1.jpg`, `page-2.jpg`, etc.

Options:
- `-r 150`: Sets resolution to 150 DPI (adjust for quality/size balance)
- `-jpeg`: Output JPEG format (use `-png` for PNG if preferred)
- `-f N`: First page to convert (e.g., `-f 2` starts from page 2)
- `-l N`: Last page to convert (e.g., `-l 5` stops at page 5)
- `page`: Prefix for output files

Example for specific range:
```bash
pdftoppm -jpeg -r 150 -f 2 -l 5 document.pdf page  # Converts only pages 2-5
```

## Code Style Guidelines
**IMPORTANT**: When generating code for DOCX operations:
- Write concise code
- Avoid verbose variable names and redundant operations
- Avoid unnecessary print statements

## Dependencies

Required dependencies (install if not available):

- **pandoc**: `sudo apt-get install pandoc` (for text extraction)
- **docx**: `npm install -g docx` (for creating new documents)
- **LibreOffice**: `sudo apt-get install libreoffice` (for PDF conversion)
- **Poppler**: `sudo apt-get install poppler-utils` (for pdftoppm to convert PDF to images)
- **defusedxml**: `pip install defusedxml` (for secure XML parsing)

---

## 中文说明

# DOCX 创建、编辑与分析

## 概述

用户可能会要求你创建、编辑或分析 .docx 文件的内容。.docx 文件本质上是一个 ZIP 归档，其中包含 XML 文件和其他你可以读取或编辑的资源。针对不同任务，你有不同的工具和工作流可用。

## 工作流决策树

### 读取/分析内容
使用下面的“文本提取”或“原始 XML 访问”章节

### 创建新文档
使用“创建新 Word 文档”工作流

### 编辑现有文档
- **你自己的文档 + 简单更改**
  使用“基础 OOXML 编辑”工作流

- **他人的文档**
  使用 **“红线标注工作流”**（推荐的默认方式）

- **法律、学术、商业或政府文档**
  使用 **“红线标注工作流”**（必需）

## 读取与分析内容

### 文本提取
如果你只需要读取文档的文本内容，应使用 pandoc 将文档转换为 markdown。Pandoc 对保留文档结构有出色的支持，并且可以显示跟踪的更改：

```bash
# Convert document to markdown with tracked changes
pandoc --track-changes=all path-to-file.docx -o output.md
# Options: --track-changes=accept/reject/all
```

### 原始 XML 访问
以下情况你需要原始 XML 访问：注释、复杂格式、文档结构、嵌入媒体和元数据。对于其中任何一项功能，你都需要解包文档并读取其原始 XML 内容。

#### 解包文件
`python ooxml/scripts/unpack.py <office_file> <output_directory>`

#### 关键文件结构
* `word/document.xml` - 主文档内容
* `word/comments.xml` - 在 document.xml 中引用的注释
* `word/media/` - 嵌入的图像和媒体文件
* 跟踪的更改使用 `<w:ins>`（插入）和 `<w:del>`（删除）标签

## 创建新 Word 文档

从头创建新 Word 文档时，使用 **docx-js**，它允许你用 JavaScript/TypeScript 创建 Word 文档。

### 工作流
1. **强制 - 阅读整个文件**：从头到尾完整阅读 [`docx-js.md`](docx-js.md)（约 500 行）。**阅读此文件时切勿设置任何范围限制。** 在继续创建文档之前，阅读完整文件内容以了解详细语法、关键格式规则和最佳实践。
2. 使用 Document、Paragraph、TextRun 组件创建 JavaScript/TypeScript 文件（你可以假定所有依赖已安装，如未安装则参考下面的依赖章节）
3. 使用 Packer.toBuffer() 导出为 .docx

## 编辑现有 Word 文档

编辑现有 Word 文档时，使用 **Document 库**（一个用于 OOXML 操作的 Python 库）。该库会自动处理基础设施搭建，并提供用于文档操作的方法。对于复杂场景，你可以通过该库直接访问底层 DOM。

### 工作流
1. **强制 - 阅读整个文件**：从头到尾完整阅读 [`ooxml.md`](ooxml.md)（约 600 行）。**阅读此文件时切勿设置任何范围限制。** 阅读完整文件内容以了解 Document 库 API 以及直接编辑文档文件的 XML 模式。
2. 解包文档：`python ooxml/scripts/unpack.py <office_file> <output_directory>`
3. 使用 Document 库创建并运行 Python 脚本（参见 ooxml.md 中的“Document Library”章节）
4. 打包最终文档：`python ooxml/scripts/pack.py <input_directory> <office_file>`

Document 库既提供用于常见操作的高级方法，也提供用于复杂场景的直接 DOM 访问。

## 文档审阅的红线标注工作流

此工作流允许你先用 markdown 规划全面的跟踪更改，然后再在 OOXML 中实现它们。**关键**：为了实现完整的跟踪更改，你必须系统地实现所有更改。

**批处理策略**：将相关更改分组为每批 3-10 个更改。这使调试可管理，同时保持效率。在进入下一批之前测试每一批。

**原则：最小化、精确的编辑**
实现跟踪更改时，只标记实际发生变化的文本。重复未更改的文本会使编辑更难审阅，并显得不专业。将替换拆分为：[未更改文本] + [删除] + [插入] + [未更改文本]。通过从原始内容中提取 `<w:r>` 元素并复用它，来保留未更改文本的原始 RSID。

示例 - 将句子中的 "30 days" 改为 "60 days"：
```python
# BAD - Replaces entire sentence
'<w:del><w:r><w:delText>The term is 30 days.</w:delText></w:r></w:del><w:ins><w:r><w:t>The term is 60 days.</w:t></w:r></w:ins>'

# GOOD - Only marks what changed, preserves original <w:r> for unchanged text
'<w:r w:rsidR="00AB12CD"><w:t>The term is </w:t></w:r><w:del><w:r><w:delText>30</w:delText></w:r></w:del><w:ins><w:r><w:t>60</w:t></w:r></w:ins><w:r w:rsidR="00AB12CD"><w:t> days.</w:t></w:r>'
```

### 跟踪更改工作流

1. **获取 markdown 表示**：将文档转换为保留跟踪更改的 markdown：
   ```bash
   pandoc --track-changes=all path-to-file.docx -o current.md
   ```

2. **识别并分组更改**：审阅文档并识别所有需要的更改，将其组织为逻辑批次：

   **定位方法**（用于在 XML 中查找更改）：
   - 章节/标题编号（例如 "Section 3.2"、"Article IV"）
   - 段落标识符（如有编号）
   - 带有独特周边文本的 Grep 模式
   - 文档结构（例如“第一段”、“签名块”）
   - **不要使用 markdown 行号** - 它们无法映射到 XML 结构

   **批次组织**（每批分组 3-10 个相关更改）：
   - 按章节："Batch 1: Section 2 amendments"、"Batch 2: Section 5 updates"
   - 按类型："Batch 1: Date corrections"、"Batch 2: Party name changes"
   - 按复杂度：从简单的文本替换开始，然后处理复杂的结构性更改
   - 顺序："Batch 1: Pages 1-3"、"Batch 2: Pages 4-6"

3. **阅读文档并解包**：
   - **强制 - 阅读整个文件**：从头到尾完整阅读 [`ooxml.md`](ooxml.md)（约 600 行）。**阅读此文件时切勿设置任何范围限制。** 特别注意“Document Library”和“Tracked Change Patterns”章节。
   - **解包文档**：`python ooxml/scripts/unpack.py <file.docx> <dir>`
   - **记下建议的 RSID**：解包脚本会建议一个用于你跟踪更改的 RSID。复制此 RSID 以在步骤 4b 中使用。

4. **分批实现更改**：将更改按逻辑分组（按章节、按类型或按邻近度），并在单个脚本中一起实现它们。这种方法：
   - 使调试更容易（更小的批次 = 更容易隔离错误）
   - 允许增量进展
   - 保持效率（3-10 个更改的批次规模效果良好）

   **建议的批次分组：**
   - 按文档章节（例如 "Section 3 changes"、"Definitions"、"Termination clause"）
   - 按更改类型（例如 "Date changes"、"Party name updates"、"Legal term replacements"）
   - 按邻近度（例如 "Changes on pages 1-3"、"Changes in first half of document"）

   对于每一批相关更改：

   **a. 将文本映射到 XML**：在 `word/document.xml` 中 grep 文本，以验证文本是如何跨 `<w:r>` 元素拆分的。

   **b. 创建并运行脚本**：使用 `get_node` 查找节点，实现更改，然后 `doc.save()`。参见 ooxml.md 中的 **“Document Library”** 章节以了解模式。

   **注意**：在编写脚本之前，务必立即 grep `word/document.xml` 以获取当前行号并验证文本内容。每次脚本运行后行号都会变化。

5. **打包文档**：所有批次完成后，将解包目录转换回 .docx：
   ```bash
   python ooxml/scripts/pack.py unpacked reviewed-document.docx
   ```

6. **最终验证**：对完整文档做一次全面检查：
   - 将最终文档转换为 markdown：
     ```bash
     pandoc --track-changes=all reviewed-document.docx -o verification.md
     ```
   - 验证所有更改都已正确应用：
     ```bash
     grep "original phrase" verification.md  # Should NOT find it
     grep "replacement phrase" verification.md  # Should find it
     ```
   - 检查没有引入意外更改


## 将文档转换为图像

要可视化分析 Word 文档，使用两步流程将其转换为图像：

1. **将 DOCX 转换为 PDF**：
   ```bash
   soffice --headless --convert-to pdf document.docx
   ```

2. **将 PDF 页面转换为 JPEG 图像**：
   ```bash
   pdftoppm -jpeg -r 150 document.pdf page
   ```
   这会创建诸如 `page-1.jpg`、`page-2.jpg` 等文件。

选项：
- `-r 150`：将分辨率设置为 150 DPI（调整以平衡质量/大小）
- `-jpeg`：输出 JPEG 格式（如偏好则用 `-png` 输出 PNG）
- `-f N`：要转换的第一页（例如 `-f 2` 从第 2 页开始）
- `-l N`：要转换的最后一页（例如 `-l 5` 在第 5 页停止）
- `page`：输出文件的前缀

特定范围的示例：
```bash
pdftoppm -jpeg -r 150 -f 2 -l 5 document.pdf page  # Converts only pages 2-5
```

## 代码风格指南
**重要**：为 DOCX 操作生成代码时：
- 编写简洁的代码
- 避免冗长的变量名和冗余操作
- 避免不必要的打印语句

## 依赖

必需的依赖（如不可用则安装）：

- **pandoc**：`sudo apt-get install pandoc`（用于文本提取）
- **docx**：`npm install -g docx`（用于创建新文档）
- **LibreOffice**：`sudo apt-get install libreoffice`（用于 PDF 转换）
- **Poppler**：`sudo apt-get install poppler-utils`（用于 pdftoppm 将 PDF 转换为图像）
- **defusedxml**：`pip install defusedxml`（用于安全的 XML 解析）