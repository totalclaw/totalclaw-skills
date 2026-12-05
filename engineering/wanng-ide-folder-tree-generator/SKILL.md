---
name: folder-tree-generator
description: 生成目录结构的 ASCII 树或 JSON 表示形式。当您需要可视化文件层次结构、文档文件夹内容或调试目录布局时使用。
description_en: "Generates an ASCII tree or JSON representation of the directory structure. Use when you need to visualize file hierarchy, document folder contents, or debug directory layout."
description_ar: "ينشئ شجرة ASCII أو تمثيل JSON لبنية الدليل. يُستخدم عندما تحتاج إلى تصور التسلسل الهرمي للملفات أو محتويات مجلد المستندات أو تخطيط دليل التصحيح."
description_ms: "Jana pokok ASCII atau perwakilan JSON struktur direktori. Gunakan apabila anda perlu menggambarkan hierarki fail, kandungan folder dokumen atau menyahpepijat susun atur direktori."
description_vi: "Tạo cây ASCII hoặc dạng biểu diễn JSON của cấu trúc thư mục. Dùng khi bạn cần trực quan hóa cấu trúc tệp, nội dung thư mục tài liệu hoặc gỡ lỗi bố cục thư mục."

---

# Folder Tree Generator

A utility skill to visualize directory structures in ASCII tree format or JSON.

## Usage

```bash
# Generate ASCII tree for current directory
node skills/folder-tree-generator/index.js

# Generate ASCII tree for specific directory
node skills/folder-tree-generator/index.js /path/to/dir

# Generate JSON output
node skills/folder-tree-generator/index.js --json

# Limit depth
node skills/folder-tree-generator/index.js --depth 2
```

## Options

- `--json`: Output as JSON.
- `--depth <n>`: Limit recursion depth.
- `[dir]`: Directory to scan (default: `.`).

## Examples

**ASCII Output:**
```
.
├── file1.txt
└── dir1
    ├── file2.txt
    └── file3.txt
```

**JSON Output:**
```json
{
  "name": ".",
  "type": "directory",
  "children": [
    { "name": "file1.txt", "type": "file" },
    { "name": "dir1", "type": "directory", "children": [...] }
  ]
}
```
