---
name: parakeet-local-asr
description: |
  在 Ubuntu/Linux 和 macOS（Intel/Apple Silicon）上使用兼容 OpenAI 的转录 API 安装和操作适用于 OpenClaw 的本地 NVIDIA Parakeet ASR。当用户需要私人/本地语音转文本、语音转录设置、ASR 故障排除或使用 Parakeet（以及可选的 Whisper 回退）进行 OpenClaw 语音堆栈配置时使用。
description_en: "Install and operate local NVIDIA Parakeet ASR for OpenClaw on Ubuntu/Linux and macOS (Intel/Apple Silicon) using a OpenAI-compatible transcription API. Use when the user needs private/local speech-to-text, voice transcription setup, ASR troubleshooting, or OpenClaw voice stack configuration using Parakeet (and optionally Whisper fallback)."
description_ar: "ثبّت وشغّل NVIDIA Parakeet ASR المحلي لنظام OpenClaw على Ubuntu/Linux و macOS (Intel/Apple Silicon) باستخدام نسخ API متوافق مع OpenAI. استخدمه عندما يحتاج المستخدم إلى تحويل كلام إلى نص خاص/محلي، أو إعداد نسخ صوتي، أو استكشاف أخطاء ASR، أو تكوين حزمة صوت OpenClaw باستخدام Parakeet (واختياريًا Whisper كبديل)."
description_ms: "Pasang dan kendalikan NVIDIA Parakeet ASR tempatan untuk OpenClaw menggunakan API transkripsi serasi OpenAI pada Ubuntu/Linux dan macOS (Intel/Apple Silicon). Gunakan apabila pengguna memerlukan pertuturan-ke-teks peribadi/tempatan, Tetapan transkripsi pertuturan, penyelesaian masalah ASR atau konfigurasi tindanan pertuturan OpenClaw menggunakan Parakeet (dan pilihan sandaran Whisper)."
description_vi: "Cài đặt và vận hành NVIDIA Parakeet ASR cục bộ cho OpenClaw trên Ubuntu/Linux và macOS (Intel/Apple Silicon) bằng API phiên âm tương thích OpenAI. Dùng khi người dùng cần chuyển giọng nói thành văn bản riêng tư/cục bộ, Cài đặt phiên âm giọng nói, khắc phục sự cố ASR hoặc cấu hình ngăn xếp giọng nói OpenClaw với Parakeet (và tùy chọn dự phòng Whisper)."

---

# Parakeet Local ASR

Run local Parakeet ASR in a deterministic way.

## Standard workflow

1. Install/update runtime:
   ```bash
   bash scripts/bootstrap.sh
   ```
2. Start service:
   ```bash
   bash scripts/start.sh
   ```
3. Validate service health:
   ```bash
   bash scripts/healthcheck.sh
   ```
4. (Optional) Run a smoke transcription test with a local audio file:
   ```bash
   bash scripts/smoke-test.sh /path/to/audio.mp3
   ```

## Repo location

Default install/update path used by scripts:
- `~/parakeet-asr`

Override with env var before running scripts:
```bash
PARAKEET_DIR=/custom/path bash scripts/bootstrap.sh
```

## OpenClaw integration notes

After healthcheck passes, use:
- URL: `http://localhost:9001`
- Endpoint: `/v1/audio/transcriptions`

If a user requests reliability over purity, keep Whisper as fallback provider.

## Safety rules

- Ask before elevated/package-manager operations.
- Do not kill unrelated processes.
- Keep changes scoped to ASR setup unless explicitly asked.

---

## 中文说明

# Parakeet 本地 ASR

以确定性的方式运行本地 Parakeet ASR。

## 标准工作流程

1. 安装/更新运行时：
   ```bash
   bash scripts/bootstrap.sh
   ```
2. 启动服务：
   ```bash
   bash scripts/start.sh
   ```
3. 验证服务健康状况：
   ```bash
   bash scripts/healthcheck.sh
   ```
4. （可选）使用本地音频文件运行一次冒烟转录测试：
   ```bash
   bash scripts/smoke-test.sh /path/to/audio.mp3
   ```

## 仓库位置

脚本使用的默认安装/更新路径：
- `~/parakeet-asr`

在运行脚本前可通过环境变量覆盖：
```bash
PARAKEET_DIR=/custom/path bash scripts/bootstrap.sh
```

## OpenClaw 集成说明

健康检查通过后，使用：
- URL：`http://localhost:9001`
- 端点：`/v1/audio/transcriptions`

如果用户要求可靠性优先于纯粹性，可保留 Whisper 作为回退提供方。

## 安全规则

- 在执行提权/包管理器操作前先询问。
- 不要终止无关进程。
- 除非明确要求，否则将改动范围限定在 ASR 设置内。
