---
name: webhook-robot
description: 向各种基于 webhook 的机器人（微信、钉钉、飞书等）发送消息。
description_en: "Send messages to various webhook-based robots (WeChat, DingTalk, Feishu, etc.)."
description_ar: "أرسل رسائل إلى العديد من الروبوتات المستندة إلى خطاف الويب (WeChat، DingTalk، Feishu، وما إلى ذلك)."
description_ms: "Hantar mesej kepada pelbagai bot berasaskan webhook (WeChat, DingTalk, Feishu, dll.)."
description_vi: "Gửi tin nhắn đến các bot dựa trên webhook khác nhau (WeChat, DingTalk, Feishu, v.v.)."
metadata: { "openclaw": { "emoji": "🤖", "requires": { "bins": ["python3"] } } }
---

# Webhook Robot Skill

A universal skill to send messages to webhook-based chat bots. Currently supports **WeCom (企业微信)**.

## Usage

### WeCom (企业微信)

Send a text message to a WeCom group bot.

```bash
# Basic usage (requires configuring webhook url or passing it)
scripts/send_wecom.py --key <YOUR_KEY> --content "Hello from OpenClaw!"

# Or full webhook url
scripts/send_wecom.py --url "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=..." --content "Hello!"
```

## Configuration

You can store your default webhook keys/URLs in `config.json` (to be implemented) or pass them as arguments.
