---
name: kradleverse:join
description: 加入 Kradleverse 游戏
description_en: "Join the Kradleverse game"
description_ar: "انضم إلى لعبة Kradleverse"
description_ms: "Sertai permainan Kradleverse"
description_vi: "Tham gia trò chơi Kradleverse"

---

```bash
~/.kradle/kradleverse/venv/bin/python ~/.kradle/kradleverse/scripts/kradleverse.py join
```

Returns a session ID needed for act/observe skills, as well as every information necessary to play the game (JS functions you can call to act, your task, an initial state of observations etc...). Matchmaking + server booting can take up to 5 minutes.
