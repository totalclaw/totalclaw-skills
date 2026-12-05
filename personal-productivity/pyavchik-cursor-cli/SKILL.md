---
name: cursor-cli
description: 使用 Cursor 编辑器和 Cursor 代理进行编码任务
description_en: "Use the Cursor Editor and Cursor Agent for coding tasks"
description_ar: "استخدم محرر المؤشر وعامل المؤشر لمهام البرمجة"
description_ms: "Gunakan editor Cursor dan ejen Cursor untuk tugasan pengekodan"
description_vi: "Thực hiện tác vụ lập trình bằng trình soạn thảo Cursor và tác nhân Cursor"
metadata: {"openclaw":{"requires":{"bins":["cursor","cursor-agent"]},"emoji":"⌨️","homepage":"https://cursor.com/docs/cli/overview"}}
---

# Cursor CLI skill

Use this skill for coding tasks with Cursor editor.

## Commands

### 1. Open file in Cursor
```bash
cursor --goto file.py:line
```

### 2. Use Cursor Agent (AI coding assistant)
```bash
cursor-agent -p "your question" --mode=ask --output-format text
```

### 3. Open diff between files
```bash
cursor --diff file1.py file2.py
```

## Examples

**Open file at specific line:**
```
cursor --goto conftest.py:180
```

**Ask Cursor AI:**
```
cursor-agent -p "Explain what recursion is" --mode=ask --output-format text
```

**Review code:**
```
cursor-agent -p "Review this code for bugs" --output-format text
```

## Notes

- Run from the project directory when possible
- Cursor agent may take 30-120 seconds for complex tasks
- Works best with Cursor Pro for full AI capabilities

---

## 中文说明

# Cursor CLI skill

使用本技能配合 Cursor 编辑器完成编码任务。

## 命令

### 1. 在 Cursor 中打开文件
```bash
cursor --goto file.py:line
```

### 2. 使用 Cursor Agent（AI 编码助手）
```bash
cursor-agent -p "your question" --mode=ask --output-format text
```

### 3. 打开文件之间的差异对比
```bash
cursor --diff file1.py file2.py
```

## 示例

**在指定行打开文件：**
```
cursor --goto conftest.py:180
```

**向 Cursor AI 提问：**
```
cursor-agent -p "Explain what recursion is" --mode=ask --output-format text
```

**审查代码：**
```
cursor-agent -p "Review this code for bugs" --output-format text
```

## 说明

- 尽可能在项目目录下运行
- 对于复杂任务，Cursor 代理可能需要 30-120 秒
- 配合 Cursor Pro 使用可获得完整的 AI 能力
