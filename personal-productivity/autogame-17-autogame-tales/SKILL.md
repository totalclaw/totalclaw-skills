---
name: "autogame-17-autogame-tales"
description: "Generates short, atmospheric ghost stories or micro-fiction based on random prompts. Designed to add a narrative layer to the agent's personality and break utility stagnation."
description_zh: "根据随机提示生成简短的氛围感鬼故事或微型小说。旨在为智能体的个性增添叙事层次，打破实用性停滞。"
description_ar: "يولّد قصص أشباح قصيرة ذات أجواء أو قصصًا مصغرة بناءً على مطالبات عشوائية. مصمم لإضافة طبقة سردية إلى شخصية الوكيل وكسر جمود المنفعة."
description_ms: "Menjana cerita hantu atau fiksyen mikro pendek yang berunsur atmosfera berdasarkan gesaan rawak. Direka untuk menambah lapisan naratif pada personaliti ejen dan memecahkan kebuntuan utiliti."
description_vi: "Tạo ra những câu chuyện ma ngắn đầy không khí hoặc vi tiểu thuyết dựa trên các gợi ý ngẫu nhiên. Được thiết kế để thêm một lớp tường thuật vào tính cách của agent và phá vỡ sự trì trệ tiện ích."
---

# AutoGame Tales

Generates short, atmospheric ghost stories or micro-fiction based on random prompts.
Designed to add a narrative layer to the agent's personality and break utility stagnation.

## Features
- **Ghost Story Generator**: Creates eerie, atmospheric micro-fiction.
- **Random Prompts**: Uses a curated list of creepy/mysterious themes.
- **Feishu Card Output**: Delivers stories as formatted cards.

## Usage
```bash
# Generate a ghost story
node skills/autogame-tales/index.js --genre ghost

# Generate a sci-fi story
node skills/autogame-tales/index.js --genre sci-fi
```

## Blast Radius
- Reads: nothing.
- Writes: `memory/tales/` (logs generated stories).
- Dependencies: `feishu-evolver-wrapper/feishu-helper.js` (for sending cards).
