---
name: phone-caller
description: |
  使用 ElevenLabs 语音 + GPT Brain + Twilio 拨打由 AI 驱动的拨出电话。支持单向预先录制的消息和实时双向对话，其中人工智能实时聆听、思考和响应。 Use when asked to call someone, leave a voice message, schedule a morning call, have an AI make a reservation or appointment, run a voice campaign, or set up interactive phone conversations.需要 Twilio + ElevenLabs 凭据。触发“呼叫”、“电话”、“语音留言”、“预订”、“电话预订”、“安排通话”、“打电话并告诉他们”。
description_en: >-
  Make AI-powered outbound calls with ElevenLabs Voice + GPT Brain + Twilio. Supports one-way pre-recorded messages and real-time two-way conversations where the AI listens, thinks, and responds live. Use when asked to call someone, leave a voice message, schedule a morning call, have an AI make a reservation or appointment, run a voice campaign, or set up interactive phone conversations. Requires Twilio + ElevenLabs credentials. Triggers "call", "phone", "voice message", "reservation", "phone booking", "schedule a call", "call and tell them".
description_ar: >-
  استخدم ElevenLabs Voice + GPT Brain + Twilio لإجراء مكالمات صادرة مدعومة بالذكاء الاصطناعي. يدعم الرسائل المسجلة مسبقًا أحادية الاتجاه والمحادثات الثنائية في الوقت الفعلي، حيث يستمع الذكاء الاصطناعي ويفكر ويستجيب في الوقت الفعلي. استخدمه عند طلب الاتصال بشخص ما، أو ترك رسالة صوتية، أو جدولة مكالمة صباحية، أو جعل الذكاء الاصطناعي يجري حجزًا أو موعدًا، أو تشغيل حملة صوتية، أو إعداد محادثات هاتفية تفاعلية. يتطلب بيانات اعتماد Twilio + ElevenLabs. يُفعَّل لـ "اتصل"، و"هاتف"، و"رسالة صوتية"، و"حجز"، و"حجز هاتفي"، و"جدولة مكالمة"، و"اتصل وأخبرهم".
description_ms: "Buat panggilan keluar dikuasakan AI menggunakan ElevenLabs Voice + GPT Brain + Twilio. Menyokong mesej pra-rakaman sehala dan Sembang dua hala masa nyata di mana AI mendengar, berfikir dan bertindak balas secara langsung. Gunakan apabila diminta menghubungi seseorang, meninggalkan mesej suara, menjadualkan panggilan pagi, meminta AI membuat tempahan atau janji temu, menjalankan kempen suara atau menyediakan perbualan telefon interaktif. Memerlukan kelayakan Twilio + ElevenLabs. Pencetus: 'hubungi', 'telefon', 'mesej suara', 'tempahan', 'tempahan telefon', 'jadualkan panggilan', 'telefon dan beritahu mereka'."
description_vi: >-
  Thực hiện cuộc gọi đi do AI điều khiển bằng ElevenLabs Voice + GPT Brain + Twilio. Hỗ trợ tin nhắn ghi sẵn một chiều và Trò chuyện hai chiều trực tiếp, trong đó AI lắng nghe, suy nghĩ và phản hồi theo thời gian thực. Dùng khi được yêu cầu gọi cho ai đó, để lại tin nhắn thoại, lên lịch cuộc gọi buổi sáng, để AI đặt chỗ hoặc hẹn, chạy chiến dịch thoại hoặc thiết lập hội thoại điện thoại tương tác. Cần thông tin xác thực Twilio + ElevenLabs. Kích hoạt "gọi", "điện thoại", "tin nhắn thoại", "đặt chỗ", "đặt chỗ qua điện thoại", "lên lịch cuộc gọi", "gọi và nói với họ".

---

# phone-caller

Make AI-powered outbound calls via Twilio, voiced by ElevenLabs, with optional live GPT-powered conversation.

## Two Modes

**Mode 1: One-way message** — Generate audio with ElevenLabs, upload it, play it on a Twilio call. Simple, fast, no server needed.

**Mode 2: Interactive conversation** — Start `server.py`, call with a webhook URL. The AI listens to responses (Twilio STT), thinks (GPT), and speaks back (ElevenLabs) in real-time. Ends with auto-summary sent via iMessage.

## Required Credentials (env vars)

```bash
ELEVENLABS_API_KEY   # from elevenlabs.io
TWILIO_ACCOUNT_SID   # from console.twilio.com (starts with AC...)
TWILIO_AUTH_TOKEN    # from console.twilio.com
TWILIO_PHONE_NUMBER  # your Twilio number e.g. +12025551234
OPENAI_API_KEY       # for interactive mode brain
```

## Mode 1: One-way Call

```bash
python3 scripts/one_way_call.py \
  --to "+13105551234" \
  --text "Hey! Just calling to say good morning." \
  --voice "tyepWYJJwJM9TTFIg5U7"   # optional, defaults to Clara (Australian female)
```

See `references/voices.md` for curated voice IDs.

## Mode 2: Interactive Conversation

### Step 1 — Start a tunnel (needed so Twilio can reach your server)
```bash
npx localtunnel --port 5050 --subdomain my-caller
# Note the URL: https://my-caller.loca.lt
```

### Step 2 — Start the server
```bash
export CLARA_PUBLIC_URL="https://my-caller.loca.lt"
python3 scripts/server.py
```

### Step 3 — Make the call
```bash
python3 scripts/interactive_call.py \
  --to "+13105551234" \
  --url "https://my-caller.loca.lt" \
  --persona "You are calling a restaurant to book a table for 2 at 8pm tonight." \
  --opening "Hi! I'd like to make a reservation for two people this evening around 8pm. Do you have availability?"
```

When the call ends, a GPT-generated summary is automatically sent via iMessage to `MASTER_PHONE` env var.

## Scheduling a Call

Use macOS cron for timed calls:
```bash
# Add to crontab — this example calls at 8:45 AM
crontab -e
45 8 24 2 * python3 /path/to/scripts/one_way_call.py --to "+1..." --text "Good morning!" >> /tmp/call.log 2>&1
```

## Voice Selection

- Default: **Clara** `tyepWYJJwJM9TTFIg5U7` — Australian female, warm, clear, professional
- See `references/voices.md` for full curated list with IDs and descriptions

## Key Notes

- **Twilio trial accounts**: Can only call verified numbers. Upgrade or verify numbers at console.twilio.com → Verified Caller IDs
- **Audio hosting**: Scripts use tmpfiles.org for one-off calls (60 min TTL). For scheduled calls, server.py serves audio at `/audio/<file>` via the tunnel
- **localtunnel**: Free, no account needed. ngrok requires a free account + authtoken
- **Interactive mode latency**: ~3-5s per turn (ElevenLabs TTS + GPT + audio upload). Normal for phone conversations
