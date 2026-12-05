---
name: glin-profanity
description: 具有 leetspeak、Unicode 同形文字和 ML 驱动的检测功能的脏话检测和内容审核库。在过滤用户生成的内容、审核评论、检查文本是否有脏话、审查消息或在应用程序中构建内容审核时使用。支持 24 种语言。
description_en: "A profanity detection and content moderation library with leetspeak, Unicode homographs, and ML-driven detection. Use when filtering user-generated content, moderating comments, checking text for profanity, moderating messages, or building content moderation into your application. Supports 24 languages."
description_ar: "مكتبة للكشف عن الألفاظ النابية والإشراف على المحتوى باستخدام leetspeak ونماذج Unicode المتجانسة والكشف القائم على التعلم الآلي. يُستخدم عند تصفية المحتوى الذي أنشأه المستخدم، أو الإشراف على التعليقات، أو التحقق من النص بحثًا عن لغة نابية، أو الإشراف على الرسائل، أو إنشاء الإشراف على المحتوى في التطبيق الخاص بك. يدعم 24 لغة."
description_ms: "Pustaka pengesanan kata kesat dan penyederhanaan kandungan dengan leetspeak, homograf Unicode dan pengesanan dipacu ML. Gunakan semasa menapis kandungan janaan pengguna, menyederhanakan ulasan, menyemak teks untuk kata kesat, menyemak mesej atau membina penyederhanaan kandungan dalam aplikasi. Menyokong 24 bahasa."
description_vi: "Thư viện kiểm duyệt nội dung và phát hiện ngôn từ thô tục với leetspeak, ký tự đồng hình Unicode và phát hiện dựa trên ML. Dùng khi lọc nội dung do người dùng tạo, kiểm duyệt bình luận, kiểm tra văn bản có ngôn từ thô tục, rà soát tin nhắn hoặc xây dựng kiểm duyệt nội dung trong ứng dụng. Hỗ trợ 24 ngôn ngữ."

---

# Glin Profanity - Content Moderation Library

Profanity detection library that catches evasion attempts like leetspeak (`f4ck`, `sh1t`), Unicode tricks (Cyrillic lookalikes), and obfuscated text.

## Installation

```bash
# JavaScript/TypeScript
npm install glin-profanity

# Python
pip install glin-profanity
```

## Quick Usage

### JavaScript/TypeScript

```javascript
import { checkProfanity, Filter } from 'glin-profanity';

// Simple check
const result = checkProfanity("Your text here", {
  detectLeetspeak: true,
  normalizeUnicode: true,
  languages: ['english']
});

result.containsProfanity  // boolean
result.profaneWords       // array of detected words
result.processedText      // censored version

// With Filter instance
const filter = new Filter({
  replaceWith: '***',
  detectLeetspeak: true,
  normalizeUnicode: true
});

filter.isProfane("text")           // boolean
filter.checkProfanity("text")      // full result object
```

### Python

```python
from glin_profanity import Filter

filter = Filter({
    "languages": ["english"],
    "replace_with": "***",
    "detect_leetspeak": True
})

filter.is_profane("text")           # True/False
filter.check_profanity("text")      # Full result dict
```

### React Hook

```tsx
import { useProfanityChecker } from 'glin-profanity';

function ChatInput() {
  const { result, checkText } = useProfanityChecker({
    detectLeetspeak: true
  });

  return (
    <input onChange={(e) => checkText(e.target.value)} />
  );
}
```

## Key Features

| Feature | Description |
|---------|-------------|
| Leetspeak detection | `f4ck`, `sh1t`, `@$$` patterns |
| Unicode normalization | Cyrillic `fսck` → `fuck` |
| 24 languages | Including Arabic, Chinese, Russian, Hindi |
| Context whitelists | Medical, gaming, technical domains |
| ML integration | Optional TensorFlow.js toxicity detection |
| Result caching | LRU cache for performance |

## Configuration Options

```javascript
const filter = new Filter({
  languages: ['english', 'spanish'],     // Languages to check
  detectLeetspeak: true,                 // Catch f4ck, sh1t
  leetspeakLevel: 'moderate',            // basic | moderate | aggressive
  normalizeUnicode: true,                // Catch Unicode tricks
  replaceWith: '*',                      // Replacement character
  preserveFirstLetter: false,            // f*** vs ****
  customWords: ['badword'],              // Add custom words
  ignoreWords: ['hell'],                 // Whitelist words
  cacheSize: 1000                        // LRU cache entries
});
```

## Context-Aware Analysis

```javascript
import { analyzeContext } from 'glin-profanity';

const result = analyzeContext("The patient has a breast tumor", {
  domain: 'medical',        // medical | gaming | technical | educational
  contextWindow: 3,         // Words around match to consider
  confidenceThreshold: 0.7  // Minimum confidence to flag
});
```

## Batch Processing

```javascript
import { batchCheck } from 'glin-profanity';

const results = batchCheck([
  "Comment 1",
  "Comment 2",
  "Comment 3"
], { returnOnlyFlagged: true });
```

## ML-Powered Detection (Optional)

```javascript
import { loadToxicityModel, checkToxicity } from 'glin-profanity/ml';

await loadToxicityModel({ threshold: 0.9 });

const result = await checkToxicity("You're the worst");
// { toxic: true, categories: { toxicity: 0.92, insult: 0.87 } }
```

## Common Patterns

### Chat/Comment Moderation
```javascript
const filter = new Filter({
  detectLeetspeak: true,
  normalizeUnicode: true,
  languages: ['english']
});

bot.on('message', (msg) => {
  if (filter.isProfane(msg.text)) {
    deleteMessage(msg);
    warnUser(msg.author);
  }
});
```

### Content Validation Before Publish
```javascript
const result = filter.checkProfanity(userContent);

if (result.containsProfanity) {
  return {
    valid: false,
    issues: result.profaneWords,
    suggestion: result.processedText  // Censored version
  };
}
```

## Resources

- Docs: https://www.typeweaver.com/docs/glin-profanity
- Demo: https://www.glincker.com/tools/glin-profanity
- GitHub: https://github.com/GLINCKER/glin-profanity
- npm: https://www.npmjs.com/package/glin-profanity
- PyPI: https://pypi.org/project/glin-profanity/
