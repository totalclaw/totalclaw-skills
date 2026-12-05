---
name: apple-contacts
description: 从 macOS Contacts.app 查找联系人。将电话号码解析为姓名、查找联系信息或搜索地址簿时使用。
description_en: "Find contacts from macOS Contacts.app. Use when parsing phone numbers into names, looking up contact information, or searching the address book."
description_ar: "ابحث عن جهات الاتصال من macOS Contacts.app. يُستخدم عند تحليل أرقام الهواتف إلى أسماء، أو البحث عن معلومات الاتصال، أو البحث في دفتر العناوين."
description_ms: "Cari kenalan daripada macOS Contacts.app. Gunakan apabila menyelesaikan nombor telefon kepada nama, mencari maklumat kenalan atau mencari dalam buku alamat."
description_vi: "Tìm kiếm liên hệ từ macOS Contacts.app. Dùng khi phân giải số điện thoại thành tên, tìm thông tin liên hệ hoặc tìm kiếm trong danh bạ."
metadata: {"clawdbot":{"emoji":"👤","os":["darwin"]}}
---

# Apple Contacts

Query Contacts.app via AppleScript.

## Quick Lookups

```bash
# By phone (name only)
osascript -e 'tell application "Contacts" to get name of every person whose value of phones contains "+1XXXXXXXXXX"'

# By name
osascript -e 'tell application "Contacts" to get name of every person whose name contains "John"'

# List all
osascript -e 'tell application "Contacts" to get name of every person'
```

## Full Contact Info

⚠️ Don't use `first person whose` — buggy. Use this pattern:

```bash
# By phone
osascript -e 'tell application "Contacts"
  set matches to every person whose value of phones contains "+1XXXXXXXXXX"
  if length of matches > 0 then
    set p to item 1 of matches
    return {name of p, value of phones of p, value of emails of p}
  end if
end tell'

# By name
osascript -e 'tell application "Contacts"
  set matches to every person whose name contains "John"
  if length of matches > 0 then
    set p to item 1 of matches
    return {name of p, value of phones of p, value of emails of p}
  end if
end tell'
```

## Phone Lookup

⚠️ **Exact string match required** — must match stored format exactly.

| Stored | Search | Works? |
|--------|--------|--------|
| `+1XXXXXXXXXX` | `+1XXXXXXXXXX` | ✅ |
| `+1XXXXXXXXXX` | `XXXXXXXXXX` | ❌ |

Try with `+1` prefix first. If fails, search by name instead.

## Name Search

- Case-insensitive
- Partial match with `contains`
- Exact match: use `is` instead of `contains`

## Output

Returns comma-separated: `name, phone1, [phone2...], email1, [email2...]`

No match = empty output (not an error).
