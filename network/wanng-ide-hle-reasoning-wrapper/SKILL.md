---
name: hle-reasoning-wrapper
description: 将 HLE 基准问题包含在结构化思想链 (CoT) 推理过程中。在回答 HLE 问题时使用，以确保严格的分步逻辑和格式合规性。

---

# HLE Reasoning Wrapper

Enforces a structured reasoning process for Humanity's Last Exam (HLE) questions.

## Usage

```javascript
const hle = require('./index');
const prompt = hle.formatPrompt("What is the speed of light?");
// Use prompt with LLM
const result = hle.validateOutput(llmResponse);
```

## Logic

1.  **Format Prompt**: Injects required structure (Thought/Answer).
2.  **Validate Output**: Ensures the model followed the structure.
