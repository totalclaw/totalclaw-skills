---
name: lyrics-search
description: 使用 LrcApi 公共 API 按标题和艺术家搜索歌词。当用户要求查找、显示或打印歌曲的歌词时使用。
description_en: "Search lyrics by title and artist using LrcApi public API. Used when the user asks to find, display, or print the lyrics of a song."
description_ar: "ابحث عن الكلمات حسب العنوان والفنان باستخدام LrcApi public API. يُستخدم عندما يطلب المستخدم البحث عن كلمات الأغنية أو عرضها أو طباعتها."
description_ms: "Gunakan API awam LrcApi untuk mencari lirik mengikut tajuk dan artis. Gunakan apabila pengguna meminta untuk mencari, memaparkan atau mencetak lirik lagu."
description_vi: "Sử dụng API công khai LrcApi để tìm kiếm lời bài hát theo tiêu đề và nghệ sĩ. Dùng khi người dùng yêu cầu tìm, hiển thị hoặc in lời bài hát."

---

# Lyrics Search

Search lyrics via the LrcApi public API (`api.lrc.cx`).

## API

```
GET https://api.lrc.cx/lyrics?title={title}&artist={artist}
```

- Returns LRC format (with timestamps) as `text/plain`
- `artist` is optional but improves accuracy
- URL-encode Chinese/special characters

## Usage

1. Fetch lyrics via `web_fetch` on the API URL
2. The response is LRC format with `[mm:ss.xxx]` timestamps and metadata lines at the top
3. Strip timestamps and metadata lines (credits, producer info at `[00:00]`–`[00:24]`) for clean display
4. For printing: format as plain text with song title, artist, and credits header

## Example

```
web_fetch("https://api.lrc.cx/lyrics?title=世界赠予我的&artist=王菲")
```

## Notes

- Public API may be slow; set a reasonable timeout
- If no results, try with only `title` (omit `artist`)
- If still no results, try alternate song name spellings
