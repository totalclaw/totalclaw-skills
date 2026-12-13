---
name: "user520512-email-autoreply"
description: "Generate context-aware email replies."
description_zh: "生成结合上下文的邮件回复。"
description_ar: "إنشاء ردود بريد إلكتروني واعية بالسياق."
description_ms: "Jana balasan e-mel yang peka konteks."
description_vi: "Tạo trả lời email theo ngữ cảnh."
---

# Email Auto-Reply Generator

Generate context-aware email replies.

## Usage

```bash
npx email-autoreply
```

## API

```typescript
import { generateReply } from 'email-autoreply';

const reply = await generateReply({
  scenario: "product-inquiry",
  tone: "professional",
  originalEmail: "你们的产品多少钱？"
});
```
