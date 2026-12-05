---
name: truthcheck
description: |
  使用 TruthCheck CLI 验证声明、事实检查内容、检查 URL 可信度并追踪声明的来源。在以下情况下使用：(1) 用户要求事实检查或验证声明，(2) 用户想要检查 URL/来源是否可信，(3) 用户想要追踪声明的来源，(4) 用户询问错误信息或内容验证。需要：pip install tr​​​​uecheck
description_en: "Verify claims, fact-check content, check URL credibility, and trace claim origins with the TruthCheck CLI. Use when: (1) the user asks to fact-check or verify a claim, (2) the user wants to check whether a URL/source is trustworthy, (3) the user wants to trace the origin of a claim, (4) the user asks about misinformation or content verification. Requires: pip install truecheck"
description_ar: "استخدم TruthCheck CLI للتحقق من الادعاءات وتدقيق الحقائق وفحص موثوقية URL وتتبع مصدر الادعاءات. استخدمه عندما: (1) يطلب المستخدم تدقيق الحقائق أو التحقق من ادعاء، (2) يريد المستخدم فحص ما إذا كان URL/المصدر موثوقًا، (3) يريد المستخدم تتبع مصدر ادعاء، (4) يسأل المستخدم عن المعلومات المضللة أو التحقق من المحتوى. يتطلب: pip install truthcheck"
description_ms: "Sahkan dakwaan, semak fakta kandungan, semak kebolehpercayaan URL dan jejak sumber dakwaan menggunakan TruthCheck CLI. Gunakan apabila: (1) pengguna meminta semakan fakta atau pengesahan dakwaan, (2) pengguna ingin menyemak sama ada URL/sumber boleh dipercayai, (3) pengguna ingin menjejak sumber dakwaan, (4) pengguna bertanya tentang maklumat salah atau pengesahan kandungan. Memerlukan: pip install truecheck"
description_vi: "Xác minh tuyên bố, kiểm tra thông tin, kiểm tra độ tin cậy của URL và truy vết nguồn gốc tuyên bố bằng TruthCheck CLI. Dùng khi: (1) người dùng yêu cầu kiểm tra thông tin hoặc xác minh tuyên bố, (2) người dùng muốn kiểm tra xem URL/nguồn có đáng tin cậy không, (3) người dùng muốn truy vết nguồn gốc tuyên bố, (4) người dùng hỏi về thông tin sai lệch hoặc xác minh nội dung. Yêu cầu: pip install tr​​​​uecheck"
metadata: { "openclaw": { "emoji": "🔍", "requires": { "bins": ["truthcheck"] } } }
---

# TruthCheck Skill

AI content verification CLI. Verify claims, check URLs, and trace misinformation.

## Installation

Via ClawHub (recommended):
```bash
npx clawhub install truthcheck
```

Manual:
```bash
pip install truthcheck
```

## Commands

### Verify a claim
```bash
truthcheck verify "claim text" --llm gemini
```
- Returns TruthScore 0-100 with breakdown (publisher, content, corroboration, fact-checks)
- `--llm` is optional but improves accuracy
- Add `--json` for structured output

### Check URL trustworthiness
```bash
truthcheck check https://example.com
truthcheck check "text with multiple URLs"
truthcheck check -f file.txt
```
- Detects hallucinated URLs that don't exist
- Rates publisher credibility

### Trace a claim to its origin
```bash
truthcheck trace "claim text"           # balanced, ~1-2 min
truthcheck trace "claim text" --quick   # fast, ~30 sec
truthcheck trace "claim text" --deep    # thorough, ~3-5 min
```
- Finds original source and builds propagation tree

### Look up a publisher
```bash
truthcheck lookup "publisher name"
```

### Sync publisher database
```bash
truthcheck sync
```
Run periodically to keep publisher ratings current.

## Interpreting TruthScore

| Score | Label | Meaning |
|-------|-------|---------|
| 80-100 | TRUE | Strong evidence supports the claim |
| 60-79 | POSSIBLY TRUE | Some supporting evidence, inconclusive |
| 40-59 | UNCERTAIN | Mixed or insufficient evidence |
| 20-39 | POSSIBLY FALSE | Evidence leans against the claim |
| 0-19 | FALSE | Strong evidence contradicts the claim |

## LLM Integration (Optional)

TruthCheck works without any LLM, but adding `--llm` improves content analysis accuracy.

```bash
truthcheck verify "some claim" --llm gemini    # recommended, fast & free tier
truthcheck verify "some claim" --llm openai    # GPT models
truthcheck verify "some claim" --llm anthropic # Claude models
truthcheck verify "some claim" --llm ollama    # local models, fully offline
```

**Privacy:** API keys are stored in your local environment only. TruthCheck never sends your keys to any external service — they are used solely for direct API calls to the respective LLM provider.

## Environment Variables

| Variable | When needed | Description |
|----------|-------------|-------------|
| `GEMINI_API_KEY` | `--llm gemini` | Google AI API key (free tier available) |
| `OPENAI_API_KEY` | `--llm openai` | OpenAI API key |
| `ANTHROPIC_API_KEY` | `--llm anthropic` | Anthropic API key |
| `BRAVE_API_KEY` | `--search brave` | Brave Search API key |

No keys needed for `--llm ollama` (runs locally) or default DuckDuckGo search.

## Tips
- Verify commands can take 15-60 seconds depending on search results
- Without `--llm`: basic scoring using publisher reputation, corroboration, and fact-checks
- With `--llm`: adds AI content analysis for better accuracy
- `--search brave` gives better search results than default DuckDuckGo
- For batch verification, loop through claims individually
