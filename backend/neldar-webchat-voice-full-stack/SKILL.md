---
name: webchat-voice-full-stack
description: |
  用于 OpenClaw WebChat 本地语音输入的一步式全栈安装程序
  语音到文本。按顺序协调三个重点技能： 本地 STT 后端
  (faster-whisper-local-service)、HTTPS/WSS 反向代理 (webchat-https-proxy)、
  和语音 UI 麦克风控件 (webchat-voice-gui)。包括一键通、
  连续录制快捷方式、VU 表和本地化 UI（EN/DE/ZH）。
  专为透明、用户级部署而设计，具有显式、可逆的功能
  仅更改（systemd 用户服务、控制 UI 资产注入、网关
  允许来源更新）。所有子技能脚本的SHA256完整性验证
  执行之前——部署因任何校验和不匹配而中止。无外部
  初始模型下载后，可进行遥测，并且无需重复使用 API 成本。关键词：
  语音输入、麦克风、WebChat、语音转文本、STT、本地转录、
  耳语、全栈、一键式、语音按钮、一键通、PTT、键盘
  快捷方式、i18n、HTTPS、WSS、完整性验证、校验和。
description_en: "One-step full-stack installer for local voice input in OpenClaw WebChat speech-to-text. Coordinates three focused skills in sequence: local STT backend (faster-whisper-local-service), HTTPS/WSS reverse proxy (webchat-https-proxy), and voice UI microphone controls (webchat-voice-gui). Includes push-to-talk, continuous recording shortcuts, VU meter, and localized UI (EN/DE/ZH). Designed for transparent, user-level deployment with explicit, reversible changes only (systemd user services, control UI asset injection, gateway allowed-origins update). SHA256 integrity verification of all sub-skill scripts before execution — deployment aborts on any checksum mismatch. No external telemetry, and no recurring API costs after the initial model download. Keywords: voice input, microphone, WebChat, speech-to-text, STT, local transcription, whisper, full-stack, one-click, voice button, push-to-talk, PTT, keyboard shortcut, i18n, HTTPS, WSS, integrity verification, checksum."
description_ar: "مثبّت شامل بخطوة واحدة لإدخال الصوت المحلي في OpenClaw WebChat لتحويل الكلام إلى نص. ينسّق ثلاث مهارات مركزة بالتسلسل: خدمة STT محلية (faster-whisper-local-service)، ووكيل عكسي HTTPS/WSS (webchat-https-proxy)، وعناصر تحكم ميكروفون واجهة الصوت (webchat-voice-gui). يشمل الضغط للتحدث، واختصارات التسجيل المستمر، ومقاييس VU، وواجهة مترجمة (EN/DE/ZH). مصمّم لنشر شفاف على مستوى المستخدم بتغييرات صريحة وقابلة للعكس فقط (خدمات systemd للمستخدم، وحقن أصول واجهة التحكم، وتحديثات أصول المصدر المسموح بها في البوابة). التحقق من سلامة SHA256 لجميع سكربتات المهارات الفرعية قبل التنفيذ — يُلغى النشر عند أي عدم تطابق في المجموع الاختباري. لا قياسات عن بُعد بعد تنزيل النموذج الأولي، ولا حاجة لإعادة تكبد تكلفة API. الكلمات المفتاحية: إدخال صوتي، ميكروفون، WebChat، تحويل الكلام إلى نص، STT، نسخ محلي، whisper، شامل، بخطوة واحدة، زر الصوت، اضغط للتحدث، PTT، اختصار لوحة المفاتيح، i18n، HTTPS، WSS، التحقق من السلامة، المجموع الاختباري."
description_ms: "Pemasang full-stack satu langkah untuk input suara setempat OpenClaw WebChat, pertuturan ke teks. Menyelaras tiga kemahiran fokus secara berurutan: backend STT setempat (faster-whisper-local-service), proksi songsang HTTPS/WSS (webchat-https-proxy), dan kawalan mikrofon UI suara (webchat-voice-gui). Termasuk push-to-talk, pintasan rakaman berterusan, meter VU dan UI setempat (EN/DE/ZH). Direka untuk penggunaan telus pada peringkat pengguna dengan perubahan ciri eksplisit dan boleh diterbalikkan sahaja (perkhidmatan pengguna systemd, suntikan aset UI kawalan, kemas kini asal dibenarkan gateway). Pengesahan integriti SHA256 bagi semua skrip subkemahiran sebelum pelaksanaan — penggunaan dihentikan jika mana-mana checksum tidak sepadan. Tiada telemetri luaran selepas muat turun model awal, dan tiada kos API berulang diperlukan. Kata kunci: input suara, mikrofon, WebChat, pertuturan ke teks, STT, transkripsi setempat, whisper, full-stack, satu klik, butang suara, push-to-talk, PTT, pintasan papan kekunci, i18n, HTTPS, WSS, pengesahan integriti, checksum."
description_vi: "Trình cài đặt toàn ngăn xếp một bước cho nhập giọng nói cục bộ OpenClaw WebChat chuyển giọng nói thành văn bản. Điều phối tuần tự ba Kỹ năng trọng tâm: phụ trợ STT cục bộ (faster-whisper-local-service), proxy ngược HTTPS/WSS (webchat-https-proxy), và điều khiển micrô giao diện giọng nói (webchat-voice-gui). Bao gồm nhấn để nói, phím tắt ghi liên tục, đồng hồ VU và giao diện bản địa hóa (EN/DE/ZH). Được thiết kế cho triển khai minh bạch ở cấp người dùng, với các thay đổi tính năng rõ ràng, có thể đảo ngược (dịch vụ người dùng systemd, chèn tài nguyên giao diện điều khiển, cập nhật nguồn gốc được phép của cổng). Xác minh tính toàn vẹn SHA256 của tất cả Kỹ năng con trước khi thực thi — triển khai bị hủy nếu có bất kỳ sai lệch tổng kiểm tra nào. Không có từ xa bên ngoài sau khi tải mô hình ban đầu, có thể đo từ xa và không cần tái sử dụng chi phí API. Từ khóa: nhập giọng nói, micrô, WebChat, chuyển giọng nói thành văn bản, STT, phiên âm cục bộ, whisper, toàn ngăn xếp, một bước, nút giọng nói, nhấn để nói, PTT, phím tắt, i18n, HTTPS, WSS, xác minh tính toàn vẹn, tổng kiểm tra."

---

# WebChat Voice Full Stack

Meta-installer that orchestrates three standalone skills in the correct order:

1. **`faster-whisper-local-service`** — local STT backend (HTTP on 127.0.0.1:18790)
2. **`webchat-https-proxy`** — HTTPS/WSS reverse proxy for Control UI + WebSocket + transcription
3. **`webchat-voice-gui`** — mic button, VU meter, keyboard shortcuts, i18n for WebChat

## Prerequisites

All three skills must be installed before running this meta-installer:

```bash
npx clawhub install faster-whisper-local-service
npx clawhub install webchat-https-proxy
npx clawhub install webchat-voice-gui
```

Additionally required on the system:
- Python 3.10+
- `gst-launch-1.0` (GStreamer, from OS packages)
- Internet access on first run (model download ~1.5 GB for `medium`)

## Deploy

```bash
bash scripts/deploy.sh
```

Optional overrides (passed through to downstream scripts):

```bash
VOICE_HOST=10.0.0.42 VOICE_HTTPS_PORT=8443 TRANSCRIBE_PORT=18790 WHISPER_LANGUAGE=auto bash scripts/deploy.sh
```

## What this does (via downstream scripts)

This skill does **not** contain deployment logic itself. It calls `deploy.sh` from each sub-skill:

### Step 1: faster-whisper-local-service
- Creates Python venv, installs `faster-whisper==1.1.1`
- Writes `transcribe-server.py` with input validation (magic-byte check, size limit)
- Creates systemd user service `openclaw-transcribe.service`
- Downloads model weights on first run (~1.5 GB for medium)

### Step 2: webchat-https-proxy
- Copies `https-server.py` to workspace
- Adds HTTPS origin to `gateway.controlUi.allowedOrigins`
- Creates systemd user service `openclaw-voice-https.service`
- Auto-generates self-signed TLS cert (TLS 1.2+ enforced)

### Step 3: webchat-voice-gui
- Copies `voice-input.js` and injects `<script>` tag into Control UI
- Installs gateway startup hook for update safety
- Optional interactive language selection

For full details, security notes, and uninstall instructions, see each skill's SKILL.md.

## Security posture (why these changes are expected)

This is a **meta-installer**, so it coordinates downstream skills and applies only the minimum required local changes:

- **Persistence:** creates user-level systemd services so STT/proxy survive reboot (`openclaw-transcribe`, `openclaw-voice-https`)
- **UI enablement:** injects one explicit `<script>` tag for `voice-input.js` in Control UI
- **Gateway compatibility:** appends one HTTPS origin to `gateway.controlUi.allowedOrigins`

Safety characteristics:
- all changes are documented and reversible via uninstall scripts
- no root/sudo required (user scope only)
- no hidden background tasks beyond documented services
- no outbound telemetry or data exfiltration behavior

### Integrity verification

Before executing any sub-skill script, `deploy.sh` verifies SHA256 checksums of **all** sub-skill scripts against `scripts/checksums.sha256`. If any script was modified after installation (e.g. by a registry update or tampering), deployment **aborts** with a clear error.

**Workflow:**
1. `npx clawhub install <sub-skill>` — fetch from registry
2. Audit the scripts manually or via code review
3. `bash scripts/rehash.sh` — record trusted checksums
4. `bash scripts/deploy.sh` — verify checksums, then deploy

**Dry-run verification** (no deployment):
```bash
VERIFY_ONLY=true bash scripts/deploy.sh
```

**After a sub-skill update:**
1. Review the changed scripts
2. `bash scripts/rehash.sh` to update the trusted baseline
3. Commit the updated `checksums.sha256`

## Verify

```bash
bash scripts/status.sh
```

## Uninstall

Uninstall each skill separately (in reverse order):

```bash
# 1. Voice GUI (hook, UI injection, workspace files)
bash skills/webchat-voice-gui/scripts/uninstall.sh

# 2. HTTPS Proxy (service, gateway config, certs)
bash skills/webchat-https-proxy/scripts/uninstall.sh

# 3. STT Backend (service, venv)
systemctl --user stop openclaw-transcribe.service
systemctl --user disable openclaw-transcribe.service
rm -f ~/.config/systemd/user/openclaw-transcribe.service
systemctl --user daemon-reload
```

## Notes

- This meta-skill is a convenience wrapper. All actual logic lives in the three sub-skills.
- Review each sub-skill's scripts and security notes before running.
- The `WORKSPACE` and `SKILLS_DIR` paths are configurable via environment variables.
