---
name: arxiv-skill-extractor
description: 自动执行从 arXiv 论文中提取可重用技能代码的过程。使用此技能将纸面上的见解转化为实际的 OpenClaw 技能。
description_en: "Automate the process of extracting reusable Skill code from arXiv papers. Use this Skill to turn paper insights into real-world OpenClaw Skill."
description_ar: "أتمتة عملية استخراج كود مهارة القابل لإعادة الاستخدام من أوراق arXiv. استخدم هذا مهارة لتحويل الرؤى الورقية إلى OpenClaw مهارة في العالم الحقيقي."
description_ms: "Laksanakan secara automatik proses mengekstrak kod Kemahiran boleh guna semula daripada kertas arXiv. Gunakan Kemahiran ini untuk mengubah pandangan di atas kertas menjadi OpenClaw Kemahiran sebenar."
description_vi: "Tự động thực hiện quá trình trích xuất mã Kỹ năng có thể tái sử dụng từ các bài báo arXiv. Sử dụng Kỹ năng này để chuyển đổi hiểu biết trên giấy thành OpenClaw Kỹ năng thực tế."

---

# ArXiv Skill Extractor

This skill wraps `arxiv-paper-reviews` and provides an automated pipeline for:
1.  Fetching papers.
2.  Extracting key algorithms.
3.  Generating skill templates.

## Usage

### Extract Skill from a Paper

```javascript
const { extractSkill } = require("./skills/arxiv-skill-extractor/index.js");

async function run() {
  const result = await extractSkill("4711d67c242a5ecba2751e6b");
  console.log(result);
}

run();
```

### Automation

Run the default extraction loop (uses `local_task:arxiv_skill_learning` config):

```bash
# 自动读取 pending_skill_task.json 中的 paper_key
node skills/arxiv-skill-extractor/index.js

# 或直接指定 paper_key
node skills/arxiv-skill-extractor/index.js 4711d67c242a5ecba2751e6b
```

## Why?

We need to continuously learn from new research. Manual reading is slow. This skill bridges the gap between paper knowledge and executable code.
