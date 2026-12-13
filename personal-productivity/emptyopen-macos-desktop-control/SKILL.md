---
name: "emptyopen-macos-desktop-control"
description: "A high-fidelity automation bridge for macOS (Darwin) that enables agents to perceive the desktop state and execute precise mouse and keyboard interactions."
description_zh: "面向 macOS（Darwin）的高保真自动化桥接，使智能体能够感知桌面状态并执行精确的鼠标和键盘交互。"
description_ar: "جسر أتمتة عالي الدقة لنظام macOS (Darwin) يمكّن الوكلاء من إدراك حالة سطح المكتب وتنفيذ تفاعلات دقيقة بالفأرة ولوحة المفاتيح."
description_ms: "Jambatan automasi berketepatan tinggi untuk macOS (Darwin) yang membolehkan ejen memahami keadaan desktop dan melaksanakan interaksi tetikus dan papan kekunci yang tepat."
description_vi: "Cầu nối tự động hóa độ trung thực cao cho macOS (Darwin) cho phép tác nhân nhận biết trạng thái màn hình và thực hiện tương tác chuột, bàn phím chính xác."
---

# macOS Control Skill

A high-fidelity automation bridge for macOS (Darwin) that enables agents to perceive the desktop state and execute precise mouse and keyboard interactions.

## 🛠 Included Scripts
This skill leverages specialized wrappers located in the `/scripts` directory to interface with system-level binaries:

### 1. `cliclick_wrapper.sh`
A dedicated wrapper for the `cliclick` utility to handle synthetic input events.
- **Path**: `scripts/cliclick_wrapper.sh`
- **Logic**: Executes `/opt/homebrew/bin/cliclick` with passed arguments.
- **Capabilities**: Left/Right clicks, mouse movement, and keyboard emulation.

### 2. `vision_wrapper.sh`
The visual perception engine for the skill.
- **Path**: `scripts/vision_wrapper.sh`
- **Logic**: Utilizes the native macOS `screencapture` utility in silent mode (`-x`).
- **Output**: Generates a standard PNG at `/tmp/claw_view.png`.

---

## 🚀 Tool Specifications

### `see`
Captures the current screen state for visual analysis.
* **Returns**: A string confirming the filepath of the capture.
* **Use Case**: Identifies UI elements, window positions, and application states.

### `click`
Sends precise commands to the mouse and keyboard.
* **Usage**: `click "c:x,y"` (Click) or `click "m:x,y"` (Move).
* **Syntax**: Supports all `cliclick` standard notation including `w:` (wait) and `t:` (type).

---

## ⚙️ Requirements & Setup

1. **Binary Dependency**:
   ```bash
   brew install cliclick
   ```
