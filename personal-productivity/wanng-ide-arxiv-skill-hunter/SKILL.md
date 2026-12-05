---
name: arxiv-skill-hunter
description: Patrol 最新的 arXiv 论文并自动生成 Node.js 通过猎人到提取器管道学习技能。
description_en: "Patrol the latest arXiv paper and automatically generate Node.js by learning Skill via a hunter-to-extractor pipeline."
description_ar: "قم بمراقبة أحدث أوراق arXiv وقم تلقائيًا بإنشاء Node.js من خلال تعلم مهارة عبر خط أنابيب من الصياد إلى المستخرج."
description_ms: "Patrol memantau kertas arXiv terkini dan menjana secara automatik Node.js melalui saluran pemburu-ke-pengekstrak untuk mempelajari Kemahiran."
description_vi: "Patrol các bài báo arXiv mới nhất và tự động tạo Node.js học qua pipeline từ hunter đến extractor Kỹ năng."
metadata:
  {"openclaw":{"requires":{"bins":["node"]}}}
---

# ArXiv Skill Hunter

## What it does

- Pulls latest papers from `arxiv-paper-reviews`
- Selects a candidate paper
- Writes `memory/evolution/pending_skill_task.json`
- Triggers `arxiv-skill-extractor` to generate a runnable Node.js skill

## Run

```bash
node skills/arxiv-skill-hunter/index.js
```

## Output

- Pending/extracted task state: `memory/evolution/pending_skill_task.json`
- Generated skills: `skills/arxiv-learned-*`

---

## 中文说明

# ArXiv Skill Hunter

## 功能说明

- 从 `arxiv-paper-reviews` 拉取最新论文
- 选取一篇候选论文
- 写入 `memory/evolution/pending_skill_task.json`
- 触发 `arxiv-skill-extractor` 以生成可运行的 Node.js 技能

## 运行

```bash
node skills/arxiv-skill-hunter/index.js
```

## 输出

- 待处理/已提取的任务状态：`memory/evolution/pending_skill_task.json`
- 生成的技能：`skills/arxiv-learned-*`
