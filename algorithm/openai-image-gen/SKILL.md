---
name: openai-image-gen
description: "通过 OpenAI Images API 批量生成图像。随机提示采样器 + `index.html` 库。"
description_en: "Generate images in batches via OpenAI Images API. Random prompt sampler + `index.html` library."
description_ar: "قم بإنشاء الصور على دفعات عبر OpenAI الصور API. عينة موجهة عشوائية + مكتبة `index.html`."
description_ms: "Jana imej secara pukal melalui OpenAI Images API. Pensampel gesaan rawak + pustaka `index.html`."
description_vi: "Tạo hàng loạt hình ảnh thông qua OpenAI Images API. Bộ lấy mẫu gợi ý ngẫu nhiên + thư viện `index.html`."

---

# OpenAI Image Gen

Generate a handful of “random but structured” prompts and render them via OpenAI Images API.

## Setup

- Needs env: `OPENAI_API_KEY`

## Run

From any directory (outputs to `~/Projects/tmp/...` when present; else `./tmp/...`):

```bash
python3 ~/Projects/agent-scripts/skills/openai-image-gen/scripts/gen.py
open ~/Projects/tmp/openai-image-gen-*/index.html
```

Useful flags:

```bash
python3 ~/Projects/agent-scripts/skills/openai-image-gen/scripts/gen.py --count 16 --model gpt-image-1.5
python3 ~/Projects/agent-scripts/skills/openai-image-gen/scripts/gen.py --prompt "ultra-detailed studio photo of a lobster astronaut" --count 4
python3 ~/Projects/agent-scripts/skills/openai-image-gen/scripts/gen.py --size 1536x1024 --quality high --out-dir ./out/images
```

## Output

- `*.png` images
- `prompts.json` (prompt ↔ file mapping)
- `index.html` (thumbnail gallery)
