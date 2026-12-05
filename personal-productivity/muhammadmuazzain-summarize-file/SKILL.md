---
name: Summarize File
description: 从工作区/路径读取文本文件并生成简洁的摘要。处理日志、报告、CSV、多行内容。
description_en: "Read a text file from the Workspace/ path and generate a concise summary. Handle logs, reports, CSV, multi-line content."
description_ar: "اقرأ ملفًا نصيًا من مساحة العمل/المسار وقم بإنشاء ملخص موجز. يعالج السجلات والتقارير وCSV والمحتوى متعدد الأسطر."
description_ms: "Baca fail teks daripada Ruang Kerja/laluan dan jana ringkasan padat. Proses log, laporan, CSV, kandungan berbilang baris."
description_vi: "Đọc tệp văn bản từ Không gian làm việc/đường dẫn và tạo bản tóm tắt ngắn gọn. Xử lý nhật ký, báo cáo, CSV, nội dung nhiều dòng."
version: 1.0.0
author: Your Name
triggers: ["summarize file", "summarize-file", "tl;dr file"]
os: [win32, darwin, linux]
requires.tools: ["workspace.read"]
security: L1
---

# Summarize-File Skill

## Purpose
Extracts key insights from text files (logs, reports, notes) and returns 2-3 sentence summaries. Ignores boilerplate/empty lines.

## Usage Examples
User: summarize file C:\Users\user\Desktop\report.txt
Claw: File contains Q1 sales report: Revenue up 12% YoY, expenses flat, net profit +8%. Key risks: supply chain delays.

User: summarize file workspace/error.log
Claw: Error log (Feb 22): 14 auth failures (IP 192.168.1.50), 2 DB timeouts, no critical crashes.

text

## How It Works
1. Reads file content via workspace.read tool
2. Strips empty lines, headers, timestamps  
3. Feeds to LLM with summarization prompt
4. Returns concise 2-3 sentence summary

## Security & Privacy
- **L1 Risk**: Read-only file access
- No network calls, no external APIs
- Local processing only
- File paths validated (no ../ escapes)

## External Endpoints
None. Purely local file → LLM → text.

## Trust Statement
This skill reads local files and summarizes locally. No data leaves your machine.

---

## 中文说明

# Summarize-File Skill

## 目的
从文本文件（日志、报告、笔记）中提取关键洞察，并返回 2-3 句话的摘要。忽略样板内容/空行。

## 使用示例
User: summarize file C:\Users\user\Desktop\report.txt
Claw: File contains Q1 sales report: Revenue up 12% YoY, expenses flat, net profit +8%. Key risks: supply chain delays.

User: summarize file workspace/error.log
Claw: Error log (Feb 22): 14 auth failures (IP 192.168.1.50), 2 DB timeouts, no critical crashes.

text

## 工作原理
1. 通过 workspace.read 工具读取文件内容
2. 剥离空行、标题、时间戳
3. 使用摘要提示词输入 LLM
4. 返回简洁的 2-3 句话摘要

## 安全与隐私
- **L1 风险**：只读文件访问
- 无网络调用、无外部 API
- 仅本地处理
- 文件路径经过验证（不允许 ../ 越界）

## 外部端点
无。纯本地文件 → LLM → 文本。

## 信任声明
此 skill 在本地读取并摘要本地文件。没有数据离开你的机器。