---
name: 0x0-messenger
description: 使用一次性 PIN 发送和接收 P2P 消息。没有服务器，没有帐户。用于代理之间的消息传递、审批流程和通知。
description_en: "Send and receive P2P messages using a one-time PIN. No server, no account. Used for messaging between agents, approval processes, and notifications."
description_ar: "إرسال واستقبال رسائل P2P باستخدام رقم التعريف الشخصي لمرة واحدة. لا يوجد خادم، لا حساب. يُستخدم للمراسلة بين الوكلاء وعمليات الموافقة والإشعارات."
description_ms: "Hantar dan terima mesej P2P menggunakan PIN sekali guna. Tiada pelayan, tiada akaun. Untuk pemesejan antara ejen, aliran kelulusan dan pemberitahuan."
description_vi: "Gửi và nhận tin nhắn P2P bằng mã PIN dùng một lần. Không máy chủ, không tài khoản. Dùng cho nhắn tin giữa các tác nhân, quy trình phê duyệt và thông báo."
homepage: https://0x0.contact
metadata: {"openclaw":{"requires":{"bins":["c0x0","node"],"env":[]},"emoji":"📡"}}
---

# 0x0 Messenger

Install once: `npm install -g @0x0contact/c0x0` and `c0x0 init`

## Check your identity

```bash
c0x0 whoami          # your number + active PINs
```

## Create a PIN and share it

```bash
c0x0 pin new --label "deploy-bot"     # creates e.g. "a3f9"
c0x0 pin new --expires 1h             # auto-expires after 1 hour
c0x0 pin new --once                   # expires after first message received
```

Share as: `0x0://0x0-816-8172-8198/a3f9`

## Send a message

```bash
c0x0 send 0x0-293-4471-0038 a3f9 "build passed, ready to deploy"
```

Queues for 72h if peer is offline.

## Interactive channel (stdin/stdout JSON)

```bash
c0x0 pipe 0x0-293-4471-0038 a3f9
```

Send:
```json
{"type": "message", "content": "deploy to prod? (yes/no)"}
{"type": "disconnect"}
```
Receive:
```json
{"type": "connected", "peer": "0x0-293-4471-0038"}
{"type": "message", "from": "0x0-293-4471-0038", "content": "yes"}
```

## Listen for incoming messages

```bash
c0x0 listen          # waits on all active PINs, emits JSON events
c0x0 inbox --json    # check inbox without connecting
c0x0 read a3f9       # read message history for a PIN
```

## Receive from anyone (public PIN)

```bash
c0x0 pin new --public --label "inbox"   # share this PIN openly
c0x0 requests                            # list incoming threads
c0x0 approve <shortKey> "welcome!"       # reply → private channel created
```

## Contacts

```bash
c0x0 contact add 0x0://0x0-293-4471-0038/a3f9
c0x0 contact list
```

## Revoke when done

```bash
c0x0 pin revoke a3f9
```
