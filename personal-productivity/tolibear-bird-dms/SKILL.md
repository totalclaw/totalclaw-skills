---
name: bird-dm
description: Bird 技能的附加组件，可让您的代理检查其 X/Twitter DM 收件箱。当用户要求检查 DM、阅读 Twitter 私信、列出 DM 对话或监控其 X 收件箱时使用。
description_en: "Add-on for Bird Skill that allows your agents to check their X/Twitter DM inbox. Used when a user asks to check DMs, read Twitter DMs, list DMs Chat, or monitor their X inbox."
description_ar: "الوظيفة الإضافية لمهارة Bird التي تسمح لوكيلك بالتحقق من صندوق الوارد الخاص به على X/Twitter DM. يتم استخدامه عندما يطلب المستخدم التحقق من الرسائل المباشرة، أو قراءة الرسائل المباشرة على Twitter، أو إدراج محادثات الرسائل المباشرة، أو مراقبة صندوق الوارد X الخاص به."
description_ms: "Tambahan untuk Bird Kemahiran yang membolehkan ejen anda menyemak peti masuk DM X/Twitter. Gunakan apabila pengguna meminta untuk menyemak DM, membaca mesej peribadi Twitter, menyenaraikan DM Sembang atau memantau peti masuk X mereka."
description_vi: "Tiện ích bổ sung cho Bird Kỹ năng, cho phép tác nhân của bạn kiểm tra hộp thư đến X/Twitter DM. Sử dụng khi người dùng yêu cầu kiểm tra DM, đọc tin nhắn riêng Twitter, liệt kê DM Trò chuyện hoặc giám sát hộp thư đến X của họ."
metadata:
  openclaw:
    emoji: "💬"
    requires:
      bins: ["node"]
    install:
      - id: npm
        kind: node
        package: bird-dm
        bins: ["bird-dm"]
        label: "Install bird-dm (npm)"
---

# Bird DM

DM add-on for [bird](https://github.com/steipete/bird) - read your X/Twitter direct messages.

## Install

```bash
npm install -g bird-dm
```

## Commands

```bash
bird-dm inbox              # List DM conversations
bird-dm inbox -n 50        # More conversations
bird-dm inbox --json       # JSON output

bird-dm read <conv-id>     # Read messages
bird-dm read <id> -n 100   # More messages
bird-dm read <id> --json   # JSON output
```

## Example

**List conversations:**
```
💬 @alice, @bob
   ID: 352135192-2015310805076430848
   @alice: hey, check this out
   1/30/2026, 9:15 AM

👥 Project Team
   ID: 1234567890-9876543210
   @carol: meeting at 3pm
   1/30/2026, 8:42 AM
```

**Read messages:**
```
Conversation: 352135192-2015310805076430848

@alice • 1/29/2026, 12:12 PM
hey, wanted to share this article

@bob • 1/29/2026, 2:07 PM
thanks! checking it out now

Showing 2 of 2 messages
```

## Auth

Uses same browser cookies as bird. Run `bird check` to verify your session.

---

## 中文说明

# Bird DM

[bird](https://github.com/steipete/bird) 的私信附加组件——读取你的 X/Twitter 私信。

## 安装

```bash
npm install -g bird-dm
```

## 命令

```bash
bird-dm inbox              # List DM conversations
bird-dm inbox -n 50        # More conversations
bird-dm inbox --json       # JSON output

bird-dm read <conv-id>     # Read messages
bird-dm read <id> -n 100   # More messages
bird-dm read <id> --json   # JSON output
```

## 示例

**列出对话：**
```
💬 @alice, @bob
   ID: 352135192-2015310805076430848
   @alice: hey, check this out
   1/30/2026, 9:15 AM

👥 Project Team
   ID: 1234567890-9876543210
   @carol: meeting at 3pm
   1/30/2026, 8:42 AM
```

**读取消息：**
```
Conversation: 352135192-2015310805076430848

@alice • 1/29/2026, 12:12 PM
hey, wanted to share this article

@bob • 1/29/2026, 2:07 PM
thanks! checking it out now

Showing 2 of 2 messages
```

## 认证

使用与 bird 相同的浏览器 cookie。运行 `bird check` 以验证你的会话。
