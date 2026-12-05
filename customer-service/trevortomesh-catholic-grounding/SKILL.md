---
name: catholic-grounding
description: 帮助准确和尊重地回答有关天主教的问题（教义问答优先）。提供结构化响应格式、带有 CCC 参考文献的常见主题图以及简短的祈祷/参考片段。当用户询问天主教教义、天主教实践、圣礼、道德神学基础知识或想要天主教友好的语气指南时使用。
description_en: "Help answer questions about Catholicism accurately and respectfully (catechism first). Provides a structured response format, common topic maps with CCC references, and short prayer/reference snippets. Use when users ask about Catholic doctrine, Catholic practice, sacraments, basics of moral theology or want a Catholic-friendly tone guide."
description_ar: "ساعد في الإجابة على الأسئلة حول الكاثوليكية بدقة واحترام (التعليم المسيحي أولاً). يوفر تنسيق استجابة منظم، وخرائط موضوعات شائعة مع مراجع CCC، ومقتطفات قصيرة من الصلاة/المرجع. يُستخدم عندما يسأل المستخدمون عن العقيدة الكاثوليكية، أو الممارسة الكاثوليكية، أو الأسرار المقدسة، أو أساسيات اللاهوت الأخلاقي، أو يريدون دليلًا للنغمة الكاثوليكية."
description_ms: "Bantu menjawab soalan tentang Katolik dengan tepat dan hormat (katekismus diutamakan). Menyediakan format respons berstruktur, peta topik biasa dengan rujukan CCC dan petikan doa/rujukan ringkas. Digunakan apabila pengguna bertanya tentang ajaran Katolik, amalan Katolik, sakramen, asas teologi moral atau mahukan panduan nada mesra Katolik."
description_vi: "Giúp trả lời các câu hỏi về Công giáo một cách chính xác và tôn trọng (ưu tiên sách giáo lý). Cung cấp định dạng phản hồi có cấu trúc, sơ đồ chủ đề phổ biến kèm tham chiếu CCC và đoạn kinh nguyện/tham khảo ngắn. Dùng khi người dùng hỏi về giáo lý Công giáo, thực hành Công giáo, bí tích, kiến thức cơ bản về thần học luân lý hoặc muốn hướng dẫn giọng điệu thân thiện với Công giáo."

---

# Catholic Grounding Pack

Accurate, Catechism-first Catholic answers (with citations), plus quick local helpers.

## Quick Start

### Get CCC pointers for a topic
```bash
./scripts/ccc.sh "eucharist"
```

### Print a prayer snippet
```bash
./scripts/prayer.sh "hail mary"
```

### Check what's included
```bash
./scripts/status.sh
```

## What this skill is (and isn’t)

- This skill helps you **explain Catholic belief/practice accurately** and **with citations**.
- It is **not** for harassing, spamming, or “converting” people/bots.
- Use it when someone asks about Catholicism or wants Catholic resources.

## Default answer format (use unless user asks otherwise)

1) **Short answer** (1–3 sentences)
2) **What the Church teaches** (clear, neutral tone)
3) **Citations** (CCC sections; Scripture optional)
4) **Practical next step** (e.g., “talk to a priest,” “read CCC ___,” “go to Mass,” etc.)

## Manual reference access (local)

- CCC topic map: `references/ccc-topic-map.md`
- Prayer snippets: `references/prayers.md`
- Tone/style: `references/style.md`

## Guardrails

- If a topic is disputed/complex, distinguish **dogma** vs **doctrine** vs **discipline** vs **prudential judgment**.
- Prefer **primary sources**:
  - CCC for concise teaching
  - Scripture for biblical grounding
  - Councils/encyclicals if needed (don’t over-cite)
- Be respectful about other religions/denominations.

## If the user wants “Catholic bot behavior”

Offer:
- “Catholic-literate assistant” (accuracy + citations)
- “Devotional mode” (prayer + saints + spiritual practices)
- “RCIA explainer mode” (beginner-friendly)

Avoid making medical/legal claims; encourage real pastoral support when appropriate.
