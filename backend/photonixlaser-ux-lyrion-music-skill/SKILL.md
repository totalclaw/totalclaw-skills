---
name: lyrion-music
description: 通过 JSON-RPC API 控制 Lyrion 音乐服务器 (LMS)。使用此技能进行播放控制（播放/暂停/停止）、音量、播放列表管理、播放器选择和音乐数据库查询。需要端口 9000 上的 LMS。
description_en: "Control Lyrion Music Server (LMS) via JSON-RPC API. Use this Skill for playback control (play/pause/stop), volume, playlist management, player selection and music database queries. Requires LMS on port 9000."
description_ar: "التحكم في خادم موسيقى Lyrion (LMS) عبر JSON-RPC API. استخدم هذا مهارة للتحكم في التشغيل (تشغيل/إيقاف مؤقت/إيقاف) ومستوى الصوت وإدارة قائمة التشغيل واختيار المشغل واستعلامات قاعدة بيانات الموسيقى. يتطلب LMS على المنفذ 9000."
description_ms: "Kawal pelayan muzik Lyrion (LMS) melalui JSON-RPC API. Gunakan Kemahiran ini untuk kawalan main balik (main/jeda/henti), kelantangan, pengurusan senarai main, pemilihan pemain dan pertanyaan pangkalan data muzik. Memerlukan LMS pada port 9000."
description_vi: "Điều khiển máy chủ nhạc Lyrion (LMS) qua JSON-RPC API. Dùng Kỹ năng này để điều khiển phát (phát/tạm dừng/dừng), âm lượng, quản lý danh sách phát, chọn trình phát và truy vấn cơ sở dữ liệu nhạc. Cần LMS trên cổng 9000."

---

# Lyrion Music Server Skill

Steuerung des Lyrion Music Servers (ehemals Logitech Media Server) über JSON-RPC API.

## Konfiguration

Standard-Host: `192.168.20.40:9000` (konfigurierbar über LYRION_HOST Umgebungsvariable)

## Verwendung

Nutze das Skript `scripts/lyrion.sh` für alle Operationen:

```bash
./skills/lyrion-music/scripts/lyrion.sh <befehl> [parameter]
```

### Befehle

**Player-Verwaltung:**
- `players` - Liste aller Player
- `status [player_id]` - Aktueller Status eines Players

**Wiedergabe-Steuerung:**
- `play [player_id]` - Wiedergabe starten
- `pause [player_id]` - Pause umschalten
- `stop [player_id]` - Stoppen
- `power [player_id] [on|off]` - Player ein/ausschalten

**Lautstärke:**
- `volume [player_id] [0-100|+|-]` - Lautstärke setzen/ändern
- `mute [player_id]` - Stummschalten

**Playlist:**
- `playlist [player_id]` - Aktuelle Playlist anzeigen
- `clear [player_id]` - Playlist leeren
- `add [player_id] <url/pfad>` - Titel zur Playlist hinzufügen
- `playtrack [player_id] <index>` - Bestimmten Titel abspielen

**Datenbank:**
- `artists` - Künstler auflisten
- `albums [artist_id]` - Alben auflisten
- `songs [album_id]` - Titel auflisten
- `search <suchbegriff>` - Globale Suche

## API Referenz

Siehe [references/api.md](references/api.md) für vollständige API-Dokumentation.

## Beispiele

```bash
# Alle Player anzeigen
./skills/lyrion-music/scripts/lyrion.sh players

# Wiedergabe im Wohnzimmer starten (Player ID erforderlich)
./skills/lyrion-music/scripts/lyrion.sh play aa:bb:cc:dd:ee:ff

# Lautstärke auf 50% setzen
./skills/lyrion-music/scripts/lyrion.sh volume aa:bb:cc:dd:ee:ff 50

# Playlist leeren und Album abspielen
./skills/lyrion-music/scripts/lyrion.sh clear aa:bb:cc:dd:ee:ff
./skills/lyrion-music/scripts/lyrion.sh add aa:bb:cc:dd:ee:ff "db:album.id=123"
./skills/lyrion-music/scripts/lyrion.sh play aa:bb:cc:dd:ee:ff
```
