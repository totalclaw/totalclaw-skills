---
name: mlx-stt
description: 在本地使用 MLX (Apple Silicon) 和开源模型（默认 GLM-ASR-Nano-2512）进行语音转文本。
description_en: "Speech-to-text natively using MLX (Apple Silicon) and open source models (default GLM-ASR-Nano-2512)."
description_ar: "تحويل الكلام إلى نص محليًا باستخدام MLX (Apple Silicon) ونماذج مفتوحة المصدر (GLM-ASR-Nano-2512 الافتراضي)."
description_ms: "Gunakan penukaran suara ke teks secara setempat dengan MLX (Apple Silicon) dan model sumber terbuka (lalai GLM-ASR-Nano-2512)."
description_vi: "Chuyển giọng nói thành văn bản cục bộ bằng MLX (Apple Silicon) và mô hình mã nguồn mở (mặc định GLM-ASR-Nano-2512)."
version: 1.0.7
author: guoqiao
metadata: {"openclaw":{"always":true,"emoji":"🦞","homepage":"https://github.com/guoqiao/skills/blob/main/mlx-stt/mlx-stt/SKILL.md","os":["darwin"],"requires":{"bins":["brew"]}}}
triggers:
- "/mlx-stt <audio>"
- "STT ..."
- "ASR ..."
- "Transcribe ..."
- "Convert audio to text ..."
---

# MLX STT

Speech-To-Text/ASR/Transcribe with MLX (Apple Silicon) and opensource models (default GLM-ASR-Nano-2512) locally.

Free and Accurate. No api key required. No server required.

## Requirements

- `mlx`: macOS with Apple Silicon
- `brew`: used to install deps if not available

## Installation

```bash
bash ${baseDir}/install.sh
```
This script will use `brew` to install these cli tools if not available:
- `ffmpeg`: convert audio format when needed
- `uv`: install python package and run python script
- `mlx_audio`: do the real job

## Usage

To transcribe an audio file, run this script:

```bash
bash  ${baseDir}/mlx-stt.sh <audio_file_path>
```

- First run could be a little slow, since it will need to download model.
- The transcript result will be printed to stdout.
