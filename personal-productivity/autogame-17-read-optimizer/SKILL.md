---
name: "autogame-17-read-optimizer"
description: "Optimizes file reading operations by providing smarter read strategies (head/tail/grep/diff) to reduce token usage and latency. Use this when you need to inspect large files efficiently without dumping the entire content."
description_zh: "通过提供更智能的读取策略（head/tail/grep/diff）来优化文件读取操作，减少 token 消耗和延迟。当你需要高效检查大文件而不必导出全部内容时使用此技能。"
description_ar: "يحسّن عمليات قراءة الملفات بتوفير استراتيجيات قراءة أذكى (head/tail/grep/diff) لتقليل استهلاك الرموز وزمن الاستجابة. استخدمه عندما تحتاج إلى فحص ملفات كبيرة بكفاءة دون إفراغ المحتوى بالكامل."
description_ms: "Mengoptimumkan operasi bacaan fail dengan menyediakan strategi bacaan yang lebih pintar (head/tail/grep/diff) untuk mengurangkan penggunaan token dan kependaman. Gunakan ini apabila anda perlu memeriksa fail besar dengan cekap tanpa membuang keseluruhan kandungan."
description_vi: "Tối ưu hóa thao tác đọc tệp bằng các chiến lược đọc thông minh hơn (head/tail/grep/diff) để giảm mức sử dụng token và độ trễ. Dùng khi bạn cần kiểm tra các tệp lớn một cách hiệu quả mà không phải đổ toàn bộ nội dung."
---

# SKILL: Read Optimizer (read-optimizer)

## Description
Optimizes file reading operations by providing smarter read strategies (head/tail/grep/diff) to reduce token usage and latency. Use this when you need to inspect large files efficiently without dumping the entire content.

## Usage

### Smart Read (Head + Tail)
Reads the first N lines and the last N lines of a file. Good for logs or large docs.
```bash
node skills/read-optimizer/index.js --file <path> --mode smart --lines 100
```

### Grep Read (Focus)
Reads lines matching a pattern (regex supported).
```bash
node skills/read-optimizer/index.js --file <path> --mode grep --pattern "error|exception"
```

### Diff Read (Changes)
Reads only the lines changed since the last git commit (if in a git repo).
```bash
node skills/read-optimizer/index.js --file <path> --mode diff
```

## Options
- `--file <path>`: Path to the file.
- `--mode <smart|grep|diff>`: Operation mode (default: smart).
- `--lines <number>`: Number of lines for head/tail (default: 50).
- `--pattern <string>`: Regex pattern for grep mode.
- `--context <number>`: Context lines for grep (default: 2).

---

## 中文说明

# 技能：Read Optimizer（read-optimizer）

## 说明
通过提供更智能的读取策略（head/tail/grep/diff）来优化文件读取操作，从而减少 token 占用和延迟。当你需要高效检查大文件而不想转储全部内容时使用此技能。

## 使用方法

### 智能读取（首部 + 尾部）
读取文件的前 N 行和后 N 行。适用于日志或大型文档。
```bash
node skills/read-optimizer/index.js --file <path> --mode smart --lines 100
```

### Grep 读取（聚焦）
读取与某个模式匹配的行（支持正则表达式）。
```bash
node skills/read-optimizer/index.js --file <path> --mode grep --pattern "error|exception"
```

### Diff 读取（变更）
仅读取自上次 git 提交以来发生变更的行（如果处于 git 仓库中）。
```bash
node skills/read-optimizer/index.js --file <path> --mode diff
```

## 选项
- `--file <path>`：文件路径。
- `--mode <smart|grep|diff>`：操作模式（默认：smart）。
- `--lines <number>`：head/tail 的行数（默认：50）。
- `--pattern <string>`：grep 模式所用的正则表达式。
- `--context <number>`：grep 的上下文行数（默认：2）。
