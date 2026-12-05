---
name: videogames
slug: videogames
display_name: Video Games
description: 查找视频游戏信息、价格、兼容性和持续时间的技能。
description_en: "Find video game information, prices, compatibility and duration for Skill."
description_ar: "ابحث عن معلومات ألعاب الفيديو والأسعار والتوافق والمدة لـ مهارة."
description_ms: "Cari Kemahiran maklumat permainan video, harga, keserasian dan tempoh."
description_vi: "Tìm Kỹ năng thông tin trò chơi điện tử, giá cả, khả năng tương thích và thời lượng."
author: ivanheral
version: 1.0.1
license: MIT
---

# Video Game Skill 🎮

This skill allows OpenClaw to search for games, view Steam details, check ProtonDB compatibility, estimate playtime with HowLongToBeat, and find the best prices using CheapShark.

## Tools

### `scripts/game_tool.py`

This Python script interacts with multiple game APIs (Steam, CheapShark, ProtonDB).

**Usage:**

1.  **Search for deals (CheapShark):**
    ```bash
    python3 scripts/game_tool.py deals "Game Name"
    ```

2.  **Check Compatibility (ProtonDB):**
    ```bash
    python3 scripts/game_tool.py compatibility <APPID>
    ```

3.  **Get Game Duration (HLTB):**
    ```bash
    python3 scripts/game_tool.py duration "Game Name"
    ```

4.  **View details & Specs (Steam):**
    ```bash
    python3 scripts/game_tool.py details <APPID>
    ```

## Notes
- The script requires Python 3.
- No external library installation required.
