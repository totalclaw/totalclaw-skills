---
name: adwords
description: "营销文案助手。标题公式(100个)、正文写作、AIDA框架、痛点挖掘、客户证言、落地页文案。Copywriting with 100 headline formulas, body copy, AIDA framework, pain points, testimonials, landing pages. Use when you need adwords capabilities. Triggers on: adwords."
description_en: "Marketing copywriting assistant. Title formula (100), text writing, AIDA framework, pain point mining, customer testimonials, landing page copywriting. Copywriting with 100 headline formulas, body copy, AIDA framework, pain points, testimonials, landing pages. Use when you need adwords capabilities. Triggers on: adwords."
description_ar: "مساعد كتابة الإعلانات التسويقية. صيغة العنوان (100)، كتابة النص، إطار AIDA، تعدين نقاط الألم، شهادات العملاء، كتابة نسخ الصفحة المقصودة. كتابة الإعلانات باستخدام 100 صيغة عنوان، ونسخة أساسية، وإطار عمل AIDA، ونقاط الألم، والشهادات، والصفحات المقصودة. استخدمها عندما تحتاج إلى إمكانيات Adwords. المشغلات على: adwords."
description_ms: "Pembantu penulisan pemasaran. Formula tajuk (100), penulisan badan, rangka AIDA, penggalian titik kesakitan, testimoni pelanggan, teks halaman pendaratan. Copywriting with 100 headline formulas, body copy, AIDA framework, pain points, testimonials, landing pages. Use when you need adwords capabilities. Triggers on: adwords."
description_vi: "Trợ lý viết nội dung tiếp thị. Công thức tiêu đề (100 mẫu), viết nội dung chính, khung AIDA, khai thác nỗi đau, lời chứng thực khách hàng, nội dung trang đích. Copywriting with 100 headline formulas, body copy, AIDA framework, pain points, testimonials, landing pages. Use when you need adwords capabilities. Triggers on: adwords."
---

# Copywriter ✍️

营销文案全能助手，从标题到落地页一站搞定。

## 使用方式

| 需求 | 命令 | 说明 |
| Command | Description |
|---------|-------------|
| `headline` | 标题公式库(100个)+变体生成 |
| `body` | 正文撰写(多种风格) |
| `aida` | AIDA框架文案生成 |
| `pains` | 用户痛点挖掘+文案转化 |
| `testimonial` | 客户证言/评价文案 |
| `landing` | 完整落地页文案 |

## 运行

```bash
bash scripts/copy.sh <command> [args...]
```
---
💬 Feedback & Feature Requests: https://bytesagain.com/feedback
Powered by BytesAgain | bytesagain.com

- Run `adwords help` for all commands

## Commands

Run `adwords help` to see all available commands.

## When to Use

- to automate adwords tasks in your workflow
- for batch processing adwords operations

## Output

Returns formatted output to stdout. Redirect to a file with `adwords run > output.txt`.

## Configuration

Set `ADWORDS_DIR` environment variable to change the data directory. Default: `~/.local/share/adwords/`

---

## 中文说明

# Copywriter ✍️

营销文案全能助手，从标题到落地页一站搞定。

## 使用方式

| 需求 | 命令 | 说明 |
| Command | Description |
|---------|-------------|
| `headline` | 标题公式库(100个)+变体生成 |
| `body` | 正文撰写(多种风格) |
| `aida` | AIDA框架文案生成 |
| `pains` | 用户痛点挖掘+文案转化 |
| `testimonial` | 客户证言/评价文案 |
| `landing` | 完整落地页文案 |

## 运行

```bash
bash scripts/copy.sh <command> [args...]
```
---
💬 反馈与功能需求：https://bytesagain.com/feedback
由 BytesAgain 提供支持 | bytesagain.com

- 运行 `adwords help` 查看所有命令

## 命令

运行 `adwords help` 查看所有可用命令。

## 适用场景

- 在工作流中自动化 adwords 任务
- 批量处理 adwords 操作

## 输出

将格式化后的结果输出到标准输出（stdout）。可使用 `adwords run > output.txt` 重定向到文件。

## 配置

设置 `ADWORDS_DIR` 环境变量以更改数据目录。默认值：`~/.local/share/adwords/`
