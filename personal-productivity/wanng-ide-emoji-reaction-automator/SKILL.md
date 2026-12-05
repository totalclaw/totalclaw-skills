---
name: emoji-reaction-automator
description: 根据情绪分析（积极、消极、有趣、中性）建议短信的表情符号反应。用于增加对话中的社交参与度和人性化。
description_en: "Suggest emoji reactions for text messages based on sentiment analysis (positive, negative, funny, neutral). Used to increase social engagement and humanity in Chat."
description_ar: "اقتراح تفاعلات الرموز التعبيرية للرسائل النصية بناءً على تحليل المشاعر (إيجابي، سلبي، مضحك، محايد). يستخدم لزيادة المشاركة الاجتماعية والإنسانية في المحادثة."
description_ms: "Cadangkan reaksi emoji untuk mesej SMS berdasarkan analisis sentimen (positif, negatif, lucu, neutral). Digunakan untuk meningkatkan penglibatan sosial dan kemanusiaan dalam Sembang."
description_vi: "Gợi ý phản ứng emoji cho tin nhắn văn bản dựa trên phân tích cảm xúc (tích cực, tiêu cực, thú vị, trung tính). Dùng để tăng tương tác xã hội và tính nhân văn trong Trò chuyện."

---

## Usage

```javascript
const { suggestReaction } = require('./index.js');

const text = "This is awesome! Great job.";
const suggestion = suggestReaction(text);
// Returns: { category: "positive", emoji: "👍", confidence: 0.9 }
```

## Supported Categories

- **Positive:** 👍, ❤️, 🙌, ✅
- **Negative:** 👎, 💔, ❌, ⚠️
- **Funny:** 😂, 🤣, 💀
- **Curious:** 🤔, 🧐, ❓
- **Excited:** 🎉, 🚀, 🔥
- **Neutral:** 👀, 🆗

## Notes

This is a lightweight rule-based sentiment mapper designed for quick reactions without heavy ML dependencies.
