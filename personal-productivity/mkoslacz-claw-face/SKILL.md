---
name: clawface
description: |
  AI 代理的浮动头像小部件显示情感、动作和视觉效果。给你的 OpenClaw 一个面孔！当用户需要视觉反馈、浮动状态窗口或在工作时查看座席情绪时使用。触发“显示头像”、“uruchom 头像”、“pokaż 头像”、“代理脸部”、“视觉反馈”。
description_en: >-
  Floating avatar widget for AI agents that displays emotions, actions, and visual effects. Give your OpenClaw a face! Use when the user needs visual feedback, a floating status window, or to see agent emotions while working. Triggers "show avatar", "uruchom avatar", "pokaż avatar", "agent face", "visual feedback".
description_ar: >-
  أداة صورة رمزية عائمة لوكلاء الذكاء الاصطناعي تعرض المشاعر والأفعال والتأثيرات البصرية. امنح OpenClaw وجهًا! يُستخدم عندما يحتاج المستخدم إلى تغذية راجعة بصرية أو نافذة حالة عائمة أو رؤية مشاعر الوكيل أثناء العمل. محفزات "إظهار الصورة الرمزية" و"uruchom avatar" و"pokaż avatar" و"وجه الوكيل" و"تغذية راجعة بصرية".
description_ms: >-
  Widget avatar terapung untuk ejen AI yang memaparkan emosi, tindakan dan kesan visual. Beri OpenClaw anda wajah! Gunakan apabila pengguna memerlukan maklum balas visual, tetingkap status terapung atau melihat emosi ejen semasa bekerja. Pencetus "tunjuk avatar", "uruchom avatar", "pokaż avatar", "wajah ejen", "maklum balas visual".
description_vi: >-
  Tiện ích hình đại diện nổi cho tác nhân AI hiển thị cảm xúc, hành động và hiệu ứng hình ảnh. Tặng OpenClaw của bạn một khuôn mặt! Dùng khi người dùng cần phản hồi trực quan, cửa sổ trạng thái nổi hoặc xem cảm xúc tác nhân khi làm việc. Kích hoạt "hiển thị hình đại diện", "uruchom hình đại diện", "pokaż hình đại diện", "khuôn mặt tác nhân", "phản hồi trực quan".

---

# 🤖 ClawFace

**Give your OpenClaw a face!**

---

Got a dedicated machine running OpenClaw with a monitor? Tired of staring at logs all day? 

**Give your agent a personality!**

- **9 emotions** — from happy to angry, thinking to proud
- **9 actions** — coding, searching, reading, speaking...
- **15 visual effects** — matrix rain, fire, confetti, radar scan...

That's **1,215 unique combinations** + custom messages from your agent!

Perfect for:
- 💻 Laptop setups where you want to SEE your agent working
- 🖥️ Dedicated OpenClaw machines with a monitor
- 🎮 Making your AI assistant feel alive
- 📺 Impressing your friends/coworkers

> ⚠️ **Note:** Only tested on macOS. Should work on Windows/Linux but YMMV.

---

## 🚀 Quick Test (try it now!)

```bash
# 1. Check if you have Python + tkinter:
python3 -c "import tkinter; print('Ready!')"
```

**Terminal 1 — Run ClawFace:**
```bash
python3 SKILL_PATH/scripts/avatar.py --mode robot
```

**Terminal 2 — Run Demo:**
```bash
python3 SKILL_PATH/scripts/avatar.py --demo
```

Watch the avatar cycle through all emotions, actions, and effects automatically! 🎉

### Manual control:
```bash
echo '{"emotion":"excited","action":"success","effect":"confetti","message":"It works!"}' > ~/.clawface/avatar_state.json
```

---

## ⚠️ Requirements

**Python 3.10+ with tkinter:**
```bash
# Check:
python3 -c "import tkinter; print('OK')"

# Install if missing:
# macOS:   brew install python-tk@3.14
# Ubuntu:  sudo apt install python3-tk
# Windows: reinstall Python, check "tcl/tk and IDLE" during install
```

---

## 📦 Full Installation

### 1. Install the auto-thinking hook (recommended):
```bash
cp -r SKILL_PATH/hooks/clawface-thinking ~/.openclaw/hooks/
openclaw hooks enable clawface-thinking
```
This makes the avatar show "thinking" automatically when a turn starts — no delay!

### 2. Launch the avatar:
```bash
nohup python3 SKILL_PATH/scripts/avatar.py --mode robot > /dev/null 2>&1 &
```

**Note:** Replace `SKILL_PATH` with actual path, e.g., `/usr/local/lib/node_modules/openclaw/skills/clawface`

---

## 🎯 Core Principle: BE DYNAMIC!

**Don't set one state and forget it.** Update the avatar continuously as you work:

```
User asks question
  → thinking/reading    (reading their message)
  → thinking/thinking   (analyzing)
  → happy/speaking      (formulating response)  
  → neutral/idle        (sent, waiting)
```

Every action you take should be reflected. The avatar is your LIVE status indicator.

---

## 🎭 State Reference

### Emotions
| Emotion | Use when... |
|---------|-------------|
| `neutral` | Default, waiting |
| `thinking` | Processing, analyzing |
| `happy` | Things going well |
| `excited` | Big win, celebration |
| `proud` | Personal achievement |
| `confused` | Uncertain, unexpected |
| `tired` | Long task |
| `sad` | Failed despite trying |
| `angry` | Error, frustration |

### Actions
| Action | Use when... |
|--------|-------------|
| `idle` | Waiting for user |
| `reading` | Reading files/docs |
| `thinking` | Analyzing, planning |
| `searching` | Web search, grep |
| `coding` | Writing code |
| `loading` | Running commands |
| `speaking` | Sending response |
| `success` | Completed task |
| `error` | Something failed |

### Effects
| Effect | Vibe |
|--------|------|
| `none` | Clean, minimal |
| `matrix` | Techy, data flow |
| `radar` | Scanning, searching |
| `brainwave` | Deep thinking |
| `typing` | Writing |
| `soundwave` | Speaking |
| `gear` | Mechanical work |
| `fire` | Intense, productive |
| `lightning` | Fast, powerful |
| `confetti` | Celebration! |
| `heart` | Affection |
| `glitch` | Error, broken |
| `sparkles` | Magic |
| `pulse` | Active but calm |
| `progressbar:XX` | Progress (0-100) |

---

## ⚡ Best Practices

### 🔴 MINIMUM FLOW FOR EVERY RESPONSE:
```
thinking  →  processing user input
speaking  →  sending your reply  
idle      →  done, waiting
```
**This is mandatory.** Every single reply should show this progression.

### Tips:
1. **Update BEFORE each action** — set `reading` before you read
2. **Update AFTER completion** — show `success`/`error`, then `idle`
3. **Match intensity** — small task = subtle, big task = expressive
4. **Always return to idle** — when waiting for user

---

## 🔧 Technical Reference

### State File
Write JSON to `~/.clawface/avatar_state.json`:
```json
{
  "emotion": "happy",
  "action": "coding",
  "effect": "fire",
  "message": "Building something awesome!"
}
```

### Display Modes

**🤖 Robot Mode** (`--mode robot`) — default
- LED-style pixel eyes with animations
- Mechanical arms with claws
- Retro-futuristic cyberpunk vibe
- Best for: tech aesthetic, dedicated screens

**😊 Face Mode** (`--mode face`)
- Simplified cartoon face
- Expressive eyes and mouth
- Friendly, approachable look
- Best for: casual use, smaller windows

Switch modes with buttons in the UI or restart with different `--mode`.

### Window Controls
- Drag to move
- Drag edges to resize
- `F` for fullscreen
- `Q` to quit
