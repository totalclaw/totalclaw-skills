---
name: telegram-history
description: |
  通过 MTProto 用户 API (Telethon) 获取 Telegram 聊天消息历史记录。当需要从机器人 API 无法访问的任何 Telegram 聊天、群组或论坛主题中读取旧消息时使用。支持按聊天 ID、论坛主题/线程、消息计数、分页和 JSON 输出获取。需要用户使用电话号码 + 2FA 一次性登录。
description_en: "Fetch Telegram chat message history via MTProto user API (Telethon). Use when you need to read old messages from any Telegram chat, group, or forum topic that the bot API cannot access. Supports fetching by chat ID, forum topic/thread, message count, pagination, and JSON output. Requires a one-time user login with phone number + 2FA."
description_ar: "الحصول على سجل رسائل محادثات Telegram عبر مستخدم MTProto API (Telethon). يُستخدم عند الحاجة إلى قراءة الرسائل القديمة من أي محادثة أو مجموعة أو موضوع منتدى في Telegram لا يمكن للبوت API الوصول إليه. يدعم الجلب حسب معرّف المحادثة، وموضوع/سلسلة المنتدى، وعدد الرسائل، والترقيم الصفحي، وإخراج JSON. يتطلب تسجيل دخول لمرة واحدة للمستخدم برقم الهاتف + 2FA."
description_ms: "Dapatkan sejarah mesej sembang Telegram melalui API pengguna MTProto (Telethon). Gunakan apabila perlu membaca mesej lama daripada mana-mana sembang, kumpulan atau topik forum Telegram yang tidak dapat diakses oleh API bot. Menyokong pengambilan mengikut ID sembang, topik/benang forum, kiraan mesej, penomboran halaman dan output JSON. Memerlukan pengguna log masuk sekali guna dengan nombor telefon + 2FA."
description_vi: "Lấy lịch sử tin nhắn trò chuyện Telegram thông qua API người dùng MTProto (Telethon). Sử dụng khi cần đọc tin nhắn cũ từ bất kỳ cuộc trò chuyện, nhóm hoặc chủ đề diễn đàn Telegram nào mà API bot không thể truy cập. Hỗ trợ lấy theo ID trò chuyện, chủ đề/luồng diễn đàn, số lượng tin nhắn, phân trang và đầu ra JSON. Yêu cầu đăng nhập một lần của người dùng bằng số điện thoại + 2FA."

---

# Telegram History

Fetch message history from any Telegram chat using MTProto (Telethon). The Bot API cannot read chat history — this skill uses the user API instead.

## Setup

### 1. Install Telethon
```bash
pip3 install telethon
```

### 2. Get API credentials
Go to https://my.telegram.org/apps and create an app. Save credentials in the skill directory:
```bash
cat > <skill-dir>/api_credentials.json << 'EOF'
{"api_id": YOUR_API_ID, "api_hash": "YOUR_API_HASH"}
EOF
```

### 3. Login (one-time)

All paths below are relative to the skill directory.

```bash
# Step 1: Request a login code (sent to your Telegram app)
python3 scripts/login.py send +1234567890

# Output: Code sent! phone_code_hash: abc123
# Output: Run: python3 login.py verify +1234567890 <code> abc123

# Step 2: Verify with the code you received
# IMPORTANT: Do NOT send the code via Telegram — Telegram detects shared codes and blocks login.
# Use a file, another messenger, or run the command directly in terminal.
python3 scripts/login.py verify +1234567890 <CODE> <PHONE_CODE_HASH>

# If 2FA is enabled, append your password:
python3 scripts/login.py verify +1234567890 <CODE> <PHONE_CODE_HASH> <2FA_PASSWORD>

# Check login status:
python3 scripts/login.py check +1234567890
```

Session persists in `session/` — no need to re-login after initial setup.

## Usage

```bash
# Fetch last 50 messages from a chat
python3 scripts/tg_history.py history <chat_id> --limit 50

# Fetch from a forum topic
python3 scripts/tg_history.py history <chat_id> --topic <topic_id> --limit 30

# JSON output
python3 scripts/tg_history.py history <chat_id> --json

# Paginate (messages before a specific ID)
python3 scripts/tg_history.py history <chat_id> --offset-id <msg_id> --limit 50
```

## Notes

- Group chat IDs use `-100` prefix (e.g., `-1001234567890`)
- Forum topic IDs = the thread/topic message ID
- Sender names are resolved automatically
- All paths (session, credentials) are resolved relative to the skill directory — works regardless of install location
