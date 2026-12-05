---
name: get-focus-mode
description: 获取当前 macOS 焦点模式
description_en: "Get the current macOS focus mode"
description_ar: "احصل على وضع التركيز الحالي macOS"
description_ms: "Dapatkan mod fokus macOS semasa"
description_vi: "Lấy chế độ tập trung macOS hiện tại"

---

# Get Focus Mode

Returns the name of the currently active macOS Focus mode.

## Usage

```bash
~/clawd/skills/get-focus-mode/get-focus-mode.sh
```

## Output

Prints the Focus mode name to stdout:
- "No Focus" - Focus mode is off
- "Office" - Office focus is active
- "Sleep" - Sleep focus is active  
- "Do Not Disturb" - DND is active

## Requirements

- macOS
- `jq` installed
