---
name: chichi-speech
description: 使用 Qwen3 和专门的语音克隆提供高质量文本转语音的 RESTful 服务。针对重复使用特定语音提示进行了优化，以避免重新计算。
description_en: "Provides a high-quality text-to-speech RESTful service using Qwen3 and a specialized speech clone. Optimized for reusing specific voice prompts to avoid recalculation."
description_ar: "يوفر خدمة RESTful عالية الجودة لتحويل النص إلى كلام باستخدام Qwen3 واستنساخ الكلام المتخصص. مُحسّن لإعادة استخدام مطالبات صوتية محددة لتجنب إعادة الحساب."
description_ms: "Perkhidmatan RESTful yang menyediakan teks ke pertuturan berkualiti tinggi menggunakan Qwen3 dan pengklonan suara khusus. Dioptimumkan untuk penggunaan semula gesaan suara tertentu bagi mengelakkan pengiraan semula."
description_vi: "Dịch vụ RESTful cung cấp chuyển văn bản thành giọng nói chất lượng cao bằng Qwen3 và nhân bản giọng nói chuyên dụng. Được tối ưu cho việc tái sử dụng lời nhắc giọng nói cụ thể để tránh tính toán lại."

---

# Chichi Speech Service

This skill provides a FastAPI-based REST service for Qwen3 TTS, specifically configured for reusing a high-quality reference audio prompt for efficient and consistent voice cloning. This service is packaged as an installable CLI.

## Installation

Prerequisites: `python >= 3.10`.

```bash
pip install -e .
```

## Usage

### 1. Start the Service

The service runs on port **9090** by default.

```bash
# Start the server (runs in foreground, use & for background or a separate terminal)
# Optional: Uudate to your own reference audio and text for voice cloning
chichi-speech --port 9090 --host 127.0.0.1 --ref-audio "https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/clone_2.wav" --ref-text "Okay. Yeah. I resent you. I love you. I respect you. But you know what? You blew it! And thanks to you."
```

### 2. Verify Service is Running
Check the health/docs:
```bash
curl http://localhost:9090/docs
```

### 3. Generate Speech

Use cURL:
```bash
curl -X POST "http://localhost:9090/synthesize" \
     -H "Content-Type: application/json" \
     -d '{
           "text": "Nice to meet you",
           "language": "English"
         }' \
     --output output/nice_to_meet.wav
```

## Functionality

-   **Endpoint**: `POST /synthesize`
-   **Default Port**: 9090
-   **Voice Cloning**: Uses a pre-computed voice prompt from reference files to ensure the cloned voice is consistent and generation is fast.

## Requirements

-   Python 3.10+
-   `qwen-tts` (Qwen3 model library)
-   Access to a reference audio file for voice cloning.
    -   By default, it uses public sample audio from Qwen3.
    -   **CRITICAL**: You can provide your own reference audio using the `--ref-audio` and `--ref-text` flags.
