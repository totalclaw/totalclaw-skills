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

---

## 中文说明

# Get Focus Mode

返回当前激活的 macOS 焦点模式的名称。

## 用法

```bash
~/clawd/skills/get-focus-mode/get-focus-mode.sh
```

## 输出

将焦点模式名称打印到 stdout：
- "No Focus" - 焦点模式已关闭
- "Office" - Office 焦点已激活
- "Sleep" - Sleep 焦点已激活
- "Do Not Disturb" - 勿扰模式已激活

## 要求

- macOS
- 已安装 `jq`
