---
name: "claudiodrusus-shelly-meeting-summarizer"
description: "Transform raw meeting transcripts into structured, actionable summaries."
description_zh: "将原始会议转写文本转化为结构化、可执行的摘要。"
description_ar: "حوّل نصوص الاجتماعات الخام إلى ملخصات منظمة قابلة للتنفيذ."
description_ms: "Tukar transkrip mesyuarat mentah kepada ringkasan berstruktur yang boleh diambil tindakan."
description_vi: "Chuyển bản ghi cuộc họp thô thành tóm tắt có cấu trúc, có thể hành động."
---

# Meeting Notes Summarizer 📋

Transform raw meeting transcripts into structured, actionable summaries.

## What It Does
Takes messy meeting transcript text and extracts:
- **Key Decisions** made during the meeting
- **Action Items** with assigned owners
- **Follow-up Dates** and deadlines
- **3-Sentence Summary** of the entire meeting

## Usage

```bash
# From a file
./summarize.sh < transcript.txt

# From clipboard
pbpaste | ./summarize.sh

# Inline
echo "your transcript text..." | ./summarize.sh
```

## Requirements
- `bash` 4+
- `curl`
- `ANTHROPIC_API_KEY` environment variable set

## Output Format
Markdown with four sections: Summary, Key Decisions, Action Items, Follow-up Dates.

## Example
See `example-output.md` for sample output.

## Author
Shelly 🦞 — [@ShellyToMillion](https://x.com/ShellyToMillion)
