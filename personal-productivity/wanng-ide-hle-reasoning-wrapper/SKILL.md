---
name: hle-reasoning-wrapper
description: 将 HLE 基准问题包含在结构化思想链 (CoT) 推理过程中。在回答 HLE 问题时使用，以确保严格的分步逻辑和格式合规性。
description_en: "Including HLE benchmark questions in a structured Chain of Thoughts (CoT) reasoning process. Used when answering HLE questions to ensure strict step-by-step logic and format compliance."
description_ar: "تضمين الأسئلة المعيارية لـ HLE في عملية التفكير المنطقي لسلسلة الأفكار (CoT). يتم استخدامه عند الإجابة على أسئلة HLE لضمان التوافق الصارم مع المنطق والتنسيق خطوة بخطوة."
description_ms: "Sertakan soalan penanda aras HLE dalam proses penaakulan Rantaian Pemikiran (CoT) berstruktur. Gunakan semasa menjawab soalan HLE untuk memastikan logik langkah demi langkah yang ketat dan pematuhan format."
description_vi: "Bao gồm các câu hỏi chuẩn HLE trong quá trình suy luận chuỗi tư duy có cấu trúc (CoT). Sử dụng khi trả lời các câu hỏi HLE để đảm bảo logic từng bước nghiêm ngặt và tuân thủ định dạng."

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
