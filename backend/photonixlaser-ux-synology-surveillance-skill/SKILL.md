---
name: synology-surveillance
description: 通过 Web API 控制 Synology Surveillance Station 摄像机。使用此技能进行快照、直播、录制、PTZ 控制和事件监控。需要带有 Surveillance Station 的 Synology NAS。
description_en: "Control Synology Surveillance Station cameras via the web API. Use this Skill for snapshots, live streaming, recording, PTZ control and event monitoring. Requires Synology NAS with Surveillance Station."
description_ar: "التحكم بكاميرات محطة المراقبة Synology عبر الويب API. استخدم هذا مهارة للقطات والبث المباشر والتسجيل والتحكم في PTZ ومراقبة الأحداث. يتطلب Synology NAS مع محطة المراقبة."
description_ms: "Kawal kamera Synology Surveillance Station melalui Web API. Gunakan Kemahiran ini untuk tangkapan, strim langsung, rakaman, kawalan PTZ dan pemantauan peristiwa. Memerlukan Synology NAS dengan Surveillance Station."
description_vi: "Điều khiển camera Synology Surveillance Station qua Web API. Sử dụng Kỹ năng này để chụp ảnh, phát trực tiếp, ghi hình, điều khiển PTZ và giám sát sự kiện. Yêu cầu NAS Synology có Surveillance Station."

---

# Synology Surveillance Station Skill

Steuere deine Überwachungskameras über die Synology Surveillance Station API.

## Voraussetzungen

1. **Synology NAS** mit installierter Surveillance Station
2. **Benutzer** mit Surveillance Station-Rechten
3. **2FA deaktiviert** für den API-Benutzer
4. **jq** installiert (`apt install jq`)

## Schnellstart

### 1. Konfiguration in TOOLS.md

Füge die Verbindungsdaten zu `TOOLS.md` hinzu:

```markdown
### Synology Surveillance
- **Host:** 192.168.1.100 (deine NAS IP)
- **Port:** 5000 (HTTP) oder 5001 (HTTPS)
- **User:** surveillance_user
- **Pass:** dein_passwort
- **HTTPS:** false (true falls HTTPS aktiviert)
```

### 2. Login testen

```bash
./scripts/syno-surveillance.sh login
```

### 3. Kameras anzeigen

```bash
./scripts/syno-surveillance.sh cameras
```

Output:
```
ID: 1, Name: Eingang, Status: 1
ID: 2, Name: Garten, Status: 1
ID: 3, Name: Garage, Status: 0
```

### 4. Snapshot erstellen

```bash
./scripts/syno-surveillance.sh snapshot 1
```

Speichert: `syno_snapshot_1_1738972800.jpg`

### 5. Ereignisse anzeigen

```bash
# Letzte 10 Ereignisse
./scripts/syno-surveillance.sh events

# Letzte 50 Ereignisse
./scripts/syno-surveillance.sh events 50
```

## Verfügbare Befehle

| Befehl | Beschreibung |
|--------|--------------|
| `login` | Session erstellen (wird automatisch bei anderen Befehlen ausgeführt) |
| `logout` | Session beenden |
| `cameras` | Alle Kameras mit ID und Status auflisten |
| `snapshot <id>` | Snapshot einer Kamera erstellen |
| `record <id> start\|stop` | Aufnahme starten/stoppen |
| `events [limit]` | Ereignis-Log anzeigen |
| `stream <id>` | Live-Stream URL generieren |
| `ptz <id> <direction>` | PTZ-Kamera bewegen (left/right/up/down/zoomin/zoomout) |
| `preset <id> <num>` | PTZ-Voreinstellung anfahren |

## Umgebungsvariablen

| Variable | Standard | Beschreibung |
|----------|----------|--------------|
| `SYNOLOGY_HOST` | 192.168.1.100 | NAS IP/Hostname |
| `SYNOLOGY_PORT` | 5000 | NAS Port |
| `SYNOLOGY_USER` | admin | Username |
| `SYNOLOGY_PASS` | (leer) | Passwort |
| `SYNOLOGY_HTTPS` | false | HTTPS verwenden |

## Direkte API-Calls

Falls das Script nicht passt, direkt mit curl:

```bash
# Login
curl -c cookies.txt "http://192.168.1.100:5000/webapi/auth.cgi?api=SYNO.API.Auth&method=login&version=3&account=USER&passwd=PASS&session=SurveillanceStation&format=cookie"

# Snapshot
curl -b cookies.txt "http://192.168.1.100:5000/webapi/entry.cgi?api=SYNO.SurveillanceStation.Camera&method=GetSnapshot&version=1&cameraId=1" -o snapshot.jpg
```

## API Details

Für komplexere Operationen: [references/api.md](references/api.md)

## Home Assistant Integration

Für Home Assistant Nutzer: Der Skill kann auch für HA Automatisierungen genutzt werden:

```yaml
shell_command:
  syno_snapshot: "/pfad/zu/syno-surveillance.sh snapshot {{ camera_id }}"
```

## Troubleshooting

- **Login failed**: Passwort prüfen, 2FA deaktivieren
- **Permission denied**: Benutzer braucht Surveillance Station-Rechte
- **Camera not found**: Kamera-ID prüfen mit `cameras` Befehl
- **Empty snapshot**: Kamera offline oder keine Lizenz verfügbar

## Lizenz-Hinweis

Surveillance Station benötigt pro Kamera eine Lizenz (2 kostenlose inklusive bei den meisten NAS-Modellen).
