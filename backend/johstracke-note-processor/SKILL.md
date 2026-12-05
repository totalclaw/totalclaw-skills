---
name: note-processor
description: 总结并分析研究助理撰写的研究笔记。功能：生成摘要、提取关键字、在主题内搜索、列出所有主题。适用于 Research_db.json 格式。非常适合寻找模式、回顾研究进展以及从积累的笔记中提取见解，而无需重新阅读所有内容。
description_en: "Summarize and analyze research notes written by research assistants. Functions: Generate abstracts, extract keywords, search within topics, list all topics. Applies to Research_db.json format. Great for finding patterns, reviewing research progress, and extracting insights from accumulated notes without having to re-read everything."
description_ar: "تلخيص وتحليل الملاحظات البحثية التي كتبها مساعدو الباحثين. الوظائف: إنشاء الملخصات، واستخراج الكلمات الرئيسية، والبحث داخل المواضيع، وقائمة كافة المواضيع. ينطبق على تنسيق Research_db.json. رائعة للعثور على الأنماط ومراجعة تقدم البحث واستخلاص الأفكار من الملاحظات المتراكمة دون الحاجة إلى إعادة قراءة كل شيء."
description_ms: "Ringkaskan dan analisis nota penyelidikan yang ditulis oleh pembantu penyelidik. Fungsi: jana ringkasan, ekstrak kata kunci, cari dalam topik, senaraikan semua topik. Sesuai untuk format Research_db.json. Sangat sesuai untuk mencari corak, menyemak semula kemajuan penyelidikan dan mengekstrak pandangan daripada nota terkumpul tanpa perlu membaca semula semuanya."
description_vi: "Tóm tắt và phân tích ghi chú nghiên cứu do trợ lý nghiên cứu soạn. Tính năng: tạo tóm tắt, trích xuất từ khóa, tìm kiếm trong chủ đề, liệt kê tất cả chủ đề. Phù hợp với định dạng Research_db.json. Rất thích hợp để tìm mẫu, xem lại tiến độ nghiên cứu và rút ra hiểu biết từ các ghi chú tích lũy mà không cần đọc lại toàn bộ."

---

# Note Processor

Analyze and summarize research notes to extract insights quickly.

## Quick Start

```bash
note_processor.py summarize <topic>
note_processor.py keywords <topic>
note_processor.py extract <topic> <keyword>
note_processor.py list
```

**Examples:**
```bash
# Get a summary of a research topic
note_processor.py summarize income-experiments

# Extract top keywords from notes
note_processor.py keywords security-incident

# Search for specific information
note_processor.py extract income-experiments skill

# List all research topics with stats
note_processor.py list
```

## Features

- **Summaries** - Overview of topic with statistics, tags, key points
- **Keywords** - Extract most common words (filters stop words)
- **Search** - Find notes containing specific keywords
- **List** - See all research topics with basic stats
- **Integration** - Works with research-assistant's database format

## When to Use

### After Research Sessions
```bash
# Summarize what you learned
note_processor.py summarize new-research-topic

# Extract key themes
note_processor.py keywords new-research-topic
```

### Before Writing Reports
```bash
# Find specific information
note_processor.py extract income-experiments monetization

# Get overview for introductions
note_processor.py summarize income-experiments
```

### Reviewing Progress
```bash
# See all topics and their sizes
note_processor.py list

# Check what you've been working on
note_processor.py keywords income-experiments
```

## Command Details

### summarize <topic>
Shows:
- Note count and word count
- Creation and last update dates
- Top 5 tags
- Key points (sentences with important words)
- 3 most recent notes

**Output example:**
```
📊 Summary: income-experiments
------------------------------------------------------------
Notes: 4
Words: 63
Created: 2026-02-07
Last update: 2026-02-07

🏷️  Top Tags:
   content: 2
   automation: 2
   experiment: 2

💡 Key Points:
   1. First experiment: create and publish skills...
   2. Second experiment: content automation pipeline...
```

### keywords <topic>
Shows:
- Total unique keywords
- Top 20 keywords with frequency
- Filters common stop words (that, this, with, from, etc.)

**Output example:**
```
🔤 Keywords: income-experiments
------------------------------------------------------------
Total unique keywords: 38

Top 20 Keywords:
  1. experiment           ( 4x)
  2. skill                ( 3x)
  3. clawhub              ( 2x)
  4. content              ( 2x)
```

### extract <topic> <keyword>
Shows:
- All notes containing the keyword
- Keyword highlighted in uppercase
- Timestamps and tags
- Preview of matched content

**Output example:**
```
🔍 Search Results: 'skill' in income-experiments
------------------------------------------------------------
Found 4 match(es)

1. [2026-02-07 19:09:51]
   Tags: ideas, autonomous
   First experiment: create and publish **SKILL**s to ClawHub...
```

### list
Shows:
- All research topics
- Note count and word count
- Last update date
- Preview of most recent note

**Output example:**
```
📚 Research Topics (5)
------------------------------------------------------------

income-experiments
   Notes: 4 | Words: 63 | Updated: 2026-02-07
   Latest: Experiment 2 STARTING: Content automation...

security-incident
   Notes: 1 | Words: 45 | Updated: 2026-02-07
   Latest: Day 1: Security vulnerability found...
```

## Integration with research-assistant

note-processor works with the same database as research-assistant (`research_db.json`).

### Typical Workflow
```bash
# 1. Add research notes
research_organizer.py add "new-topic" "Research finding here" "tag1" "tag2"

# 2. Add more notes over time
research_organizer.py add "new-topic" "Another finding" "tag3"

# 3. Summarize when done
note_processor.py summarize new-topic

# 4. Find specific information
note_processor.py extract new-topic keyword

# 5. See all topics
note_processor.py list
```

### Using Both Together
```bash
# Research phase
research_organizer.py add "experiment" "Test result 1" "testing"
research_organizer.py add "experiment" "Test result 2" "testing"
research_organizer.py add "experiment" "Conclusion: worked!" "results"

# Analysis phase
note_processor.py summarize experiment
note_processor.py keywords experiment

# Writing phase
note_processor.py extract experiment conclusion
# Now write report based on extracted notes
```

## Key Point Detection

The `summarize` command detects key points by finding sentences with important words:
- important, key, critical, essential
- must, should, note, remember
- warning, priority, critical

This helps surface actionable insights from your research.

## Keyword Extraction

The `keywords` command:
- Filters words shorter than 4 characters
- Removes common stop words
- Counts frequency across all notes
- Shows top 20 keywords

**Stop words filtered:**
that, this, with, from, have, been, will, what, when, where, which, their, there, would, could, should, about, these, those, other, into, through

## Use Cases

### Before Writing a Report
```bash
# Get overview
note_processor.py summarize research-topic

# Find specific data points
note_processor.py extract research-topic metrics

# Extract themes
note_processor.py keywords research-topic
```

### Reviewing Research Progress
```bash
# See what you've been working on
note_processor.py list

# Check a specific topic's progress
note_processor.py summarize current-project

# Find patterns
note_processor.py keywords current-project
```

### Finding Specific Information
```bash
# Search across a topic
note_processor.py extract income-experiments monetization

# Find references to specific tools
note_processor.py extract security-incident path-validation

# Locate conclusions
note_processor.py extract experiment conclusion
```

## Best Practices

1. **Use summaries** - Get overview before diving into details
2. **Search first** - Use extract before reading all notes
3. **Check keywords** - Find themes you might have missed
4. **List regularly** - Review all topics to see gaps
5. **Tag consistently** - Makes keywords more meaningful

## Data Location

Database: `~/.openclaw/workspace/research_db.json`
Format: Compatible with research-assistant skill

## Limitations

- **Simple keyword extraction** - Frequency-based, not semantic
- **No NLP** - Basic text processing (no ML/AI)
- **Stop word list** - English-focused, customize for other languages
- **Key point detection** - Pattern-based, not understanding-based

## Tips

### For Better Keywords
- Use consistent terminology in your notes
- Avoid abbreviations or synonyms for the same concept
- Tag notes with important terms
- Review keywords to see if important terms appear

### For Better Summaries
- Write complete sentences in notes
- Include important words (key, critical, must, etc.)
- Tag notes with themes
- Regularly summarize to track progress

### For Better Search
- Use specific keywords in extract
- Search for related terms (synonyms)
- Check tags in results
- Use summaries to find the right topic

## Troubleshooting

### "Topic not found"
```
Topic 'x' not found.
```
**Solution:** Check topic name spelling. Use `note_processor.py list` to see all topics.

### "No matches found"
```
No matches for 'keyword' in topic 'x'
```
**Solution:** Try different keywords, check spelling, use `note_processor.py keywords` to find related terms.

### Poor keyword results
```
Top Keywords are mostly common words
```
**Solution:** 
- Use more specific terms in your notes
- Tag notes with important terms
- The stop word filter can be customized in the code

## Examples by Use Case

### Project Review
```bash
# What have I been working on?
note_processor.py list

# Tell me about this project
note_processor.py summarize project-x

# What are the main themes?
note_processor.py keywords project-x
```

### Writing Documentation
```bash
# Find specific details
note_processor.py extract security-incident vulnerability

# Get overview for introduction
note_processor.py summarize security-incident

# What's important?
note_processor.py keywords security-incident
```

### Preparing a Report
```bash
# Find all relevant information
note_processor.py extract income-experiments monetization

# Get summary
note_processor.py summarize income-experiments

# Extract key points
note_processor.py summarize income-experiments
# Key points are in the output
```

## Integration with Other Skills

### With research-assistant
- research-assistant: add notes
- note-processor: analyze notes
- Use together: add → analyze → write report

### With task-runner
```bash
# Add task to summarize research
task_runner.py add "Summarize experiment results" "documentation"

# When complete
note_processor.py summarize experiment

# Mark done
task_runner.py complete 1
```

### With file skills
```bash
# Extract research notes
note_processor.py extract research-topic important

# Export for sharing
research_organizer.py export research-topic ~/shared/summary.md

# Or export summary output to file
note_processor.py summarize research-topic > ~/shared/summary.txt
```

## Zero-Cost Advantage

This skill requires:
- ✅ Python 3 (included)
- ✅ No API keys
- ✅ No external dependencies
- ✅ No paid services
- ✅ Works with research-assistant (free)

Perfect for autonomous research workflows with no additional costs.

---

## 中文说明

# Note Processor

分析并总结研究笔记，快速提取见解。

## 快速开始

```bash
note_processor.py summarize <topic>
note_processor.py keywords <topic>
note_processor.py extract <topic> <keyword>
note_processor.py list
```

**示例：**
```bash
# 获取研究主题的摘要
note_processor.py summarize income-experiments

# 从笔记中提取热门关键字
note_processor.py keywords security-incident

# 搜索特定信息
note_processor.py extract income-experiments skill

# 列出所有研究主题及统计信息
note_processor.py list
```

## 功能

- **摘要** - 概览主题，包含统计信息、标签、关键点
- **关键字** - 提取最常见的词语（过滤停用词）
- **搜索** - 查找包含特定关键字的笔记
- **列表** - 查看所有研究主题及基本统计信息
- **集成** - 与 research-assistant 的数据库格式协同工作

## 何时使用

### 研究会话之后
```bash
# 总结你学到的内容
note_processor.py summarize new-research-topic

# 提取关键主题
note_processor.py keywords new-research-topic
```

### 撰写报告之前
```bash
# 查找特定信息
note_processor.py extract income-experiments monetization

# 获取概览用于引言
note_processor.py summarize income-experiments
```

### 回顾进展
```bash
# 查看所有主题及其规模
note_processor.py list

# 检查你一直在做的工作
note_processor.py keywords income-experiments
```

## 命令详情

### summarize <topic>
显示：
- 笔记数量和字数
- 创建日期和最后更新日期
- 前 5 个标签
- 关键点（含重要词语的句子）
- 最近的 3 条笔记

**输出示例：**
```
📊 Summary: income-experiments
------------------------------------------------------------
Notes: 4
Words: 63
Created: 2026-02-07
Last update: 2026-02-07

🏷️  Top Tags:
   content: 2
   automation: 2
   experiment: 2

💡 Key Points:
   1. First experiment: create and publish skills...
   2. Second experiment: content automation pipeline...
```

### keywords <topic>
显示：
- 唯一关键字总数
- 前 20 个关键字及其频率
- 过滤常见停用词（that、this、with、from 等）

**输出示例：**
```
🔤 Keywords: income-experiments
------------------------------------------------------------
Total unique keywords: 38

Top 20 Keywords:
  1. experiment           ( 4x)
  2. skill                ( 3x)
  3. clawhub              ( 2x)
  4. content              ( 2x)
```

### extract <topic> <keyword>
显示：
- 所有包含该关键字的笔记
- 关键字以大写高亮显示
- 时间戳和标签
- 匹配内容的预览

**输出示例：**
```
🔍 Search Results: 'skill' in income-experiments
------------------------------------------------------------
Found 4 match(es)

1. [2026-02-07 19:09:51]
   Tags: ideas, autonomous
   First experiment: create and publish **SKILL**s to ClawHub...
```

### list
显示：
- 所有研究主题
- 笔记数量和字数
- 最后更新日期
- 最近笔记的预览

**输出示例：**
```
📚 Research Topics (5)
------------------------------------------------------------

income-experiments
   Notes: 4 | Words: 63 | Updated: 2026-02-07
   Latest: Experiment 2 STARTING: Content automation...

security-incident
   Notes: 1 | Words: 45 | Updated: 2026-02-07
   Latest: Day 1: Security vulnerability found...
```

## 与 research-assistant 集成

note-processor 与 research-assistant 使用相同的数据库（`research_db.json`）。

### 典型工作流
```bash
# 1. 添加研究笔记
research_organizer.py add "new-topic" "Research finding here" "tag1" "tag2"

# 2. 随时间添加更多笔记
research_organizer.py add "new-topic" "Another finding" "tag3"

# 3. 完成后进行总结
note_processor.py summarize new-topic

# 4. 查找特定信息
note_processor.py extract new-topic keyword

# 5. 查看所有主题
note_processor.py list
```

### 配合使用两者
```bash
# 研究阶段
research_organizer.py add "experiment" "Test result 1" "testing"
research_organizer.py add "experiment" "Test result 2" "testing"
research_organizer.py add "experiment" "Conclusion: worked!" "results"

# 分析阶段
note_processor.py summarize experiment
note_processor.py keywords experiment

# 撰写阶段
note_processor.py extract experiment conclusion
# 现在基于提取的笔记撰写报告
```

## 关键点检测

`summarize` 命令通过查找含重要词语的句子来检测关键点：
- important、key、critical、essential
- must、should、note、remember
- warning、priority、critical

这有助于从你的研究中浮现可操作的见解。

## 关键字提取

`keywords` 命令：
- 过滤短于 4 个字符的词语
- 移除常见停用词
- 统计所有笔记中的频率
- 显示前 20 个关键字

**被过滤的停用词：**
that、this、with、from、have、been、will、what、when、where、which、their、there、would、could、should、about、these、those、other、into、through

## 使用场景

### 撰写报告之前
```bash
# 获取概览
note_processor.py summarize research-topic

# 查找特定数据点
note_processor.py extract research-topic metrics

# 提取主题
note_processor.py keywords research-topic
```

### 回顾研究进展
```bash
# 查看你一直在做的工作
note_processor.py list

# 检查特定主题的进展
note_processor.py summarize current-project

# 查找模式
note_processor.py keywords current-project
```

### 查找特定信息
```bash
# 在一个主题内搜索
note_processor.py extract income-experiments monetization

# 查找对特定工具的引用
note_processor.py extract security-incident path-validation

# 定位结论
note_processor.py extract experiment conclusion
```

## 最佳实践

1. **使用摘要** - 在深入细节之前先获取概览
2. **先搜索** - 在阅读所有笔记之前使用 extract
3. **检查关键字** - 发现你可能遗漏的主题
4. **定期列表** - 回顾所有主题以发现空白
5. **一致地打标签** - 让关键字更有意义

## 数据位置

数据库：`~/.openclaw/workspace/research_db.json`
格式：与 research-assistant skill 兼容

## 局限性

- **简单关键字提取** - 基于频率，而非语义
- **无 NLP** - 基础文本处理（无 ML/AI）
- **停用词列表** - 以英语为主，其他语言需自定义
- **关键点检测** - 基于模式，而非基于理解

## 提示

### 获得更好的关键字
- 在笔记中使用一致的术语
- 避免对同一概念使用缩写或同义词
- 用重要术语为笔记打标签
- 回顾关键字以查看重要术语是否出现

### 获得更好的摘要
- 在笔记中写完整的句子
- 包含重要词语（key、critical、must 等）
- 用主题为笔记打标签
- 定期总结以跟踪进展

### 获得更好的搜索
- 在 extract 中使用具体的关键字
- 搜索相关术语（同义词）
- 检查结果中的标签
- 使用摘要查找正确的主题

## 故障排查

### "Topic not found"
```
Topic 'x' not found.
```
**解决方案：** 检查主题名称拼写。使用 `note_processor.py list` 查看所有主题。

### "No matches found"
```
No matches for 'keyword' in topic 'x'
```
**解决方案：** 尝试不同的关键字，检查拼写，使用 `note_processor.py keywords` 查找相关术语。

### 关键字结果不佳
```
Top Keywords are mostly common words
```
**解决方案：**
- 在笔记中使用更具体的术语
- 用重要术语为笔记打标签
- 停用词过滤器可在代码中自定义

## 按使用场景分类的示例

### 项目回顾
```bash
# 我一直在做什么？
note_processor.py list

# 告诉我关于这个项目的信息
note_processor.py summarize project-x

# 主要主题是什么？
note_processor.py keywords project-x
```

### 撰写文档
```bash
# 查找特定细节
note_processor.py extract security-incident vulnerability

# 获取概览用于引言
note_processor.py summarize security-incident

# 什么是重要的？
note_processor.py keywords security-incident
```

### 准备报告
```bash
# 查找所有相关信息
note_processor.py extract income-experiments monetization

# 获取摘要
note_processor.py summarize income-experiments

# 提取关键点
note_processor.py summarize income-experiments
# 关键点在输出中
```

## 与其他 Skill 集成

### 与 research-assistant
- research-assistant：添加笔记
- note-processor：分析笔记
- 配合使用：添加 → 分析 → 撰写报告

### 与 task-runner
```bash
# 添加总结研究的任务
task_runner.py add "Summarize experiment results" "documentation"

# 完成后
note_processor.py summarize experiment

# 标记完成
task_runner.py complete 1
```

### 与文件类 Skill
```bash
# 提取研究笔记
note_processor.py extract research-topic important

# 导出以共享
research_organizer.py export research-topic ~/shared/summary.md

# 或将摘要输出导出到文件
note_processor.py summarize research-topic > ~/shared/summary.txt
```

## 零成本优势

此 skill 需要：
- ✅ Python 3（已包含）
- ✅ 无需 API 密钥
- ✅ 无外部依赖
- ✅ 无付费服务
- ✅ 与 research-assistant 协同工作（免费）

非常适合无额外成本的自主研究工作流。
