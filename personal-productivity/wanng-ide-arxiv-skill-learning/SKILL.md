---
name: arxiv-skill-learning
description: 协调从 arXiv 论文中持续学习新技能。用它来触发一个学习周期，获取论文、提取代码/技能并巩固它们。

---

# ArXiv Skill Learning

## Usage

```javascript
const learner = require('./index');
const result = await learner.main();
```

## Workflow

1.  **Patrol**: Checks arXiv for relevant new papers (Agent, LLM, Tool Use).
2.  **Extract**: Uses `arxiv-skill-extractor` to generate skill code.
3.  **Test**: Runs generated tests.
4.  **Solidify**: Commits the new skill to the workspace.

## Configuration

- Target Categories: cs.AI, cs.CL, cs.LG, cs.SE
- Schedule: Hourly
