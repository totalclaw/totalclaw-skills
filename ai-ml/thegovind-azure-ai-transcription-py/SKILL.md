---
name: azure-ai-transcription-py
description: |
  适用于 Python 的 Azure AI 转录 SDK。用于带有时间戳和分类的实时和批量语音到文本转录。
  触发器：“转录”、“语音转文本”、“Azure AI 转录”、“TranscriptionClient”。
description_en: >-
  Azure AI Transcription SDK for Python. Used for real-time and batch speech-to-text transcription with timestamps and classification. Triggers: "transcription", "speech-to-text", "Azure AI Transcription", "TranscriptionClient".
description_ar: >-
  SDK Azure AI للنسخ الصوتي لـ Python. يُستخدم للنسخ الصوتي إلى نص الفوري والمجمع مع الطوابع الزمنية والتصنيف. المحفزات: "النسخ الصوتي"، "تحويل الكلام إلى نص"، "Azure AI Transcription"، "TranscriptionClient".
description_ms: >-
  SDK Transkripsi Azure AI untuk Python. Untuk transkripsi pertuturan ke teks masa nyata dan kelompok dengan cap masa dan pengelasan. Pencetus: "transkripsi", "pertuturan ke teks", "Azure AI Transkripsi", "TranscriptionClient".
description_vi: >-
  SDK phiên âm Azure AI cho Python. Dùng để phiên âm giọng nói thành văn bản theo thời gian thực và hàng loạt với dấu thời gian và phân loại. Từ kích hoạt: "phiên âm", "giọng nói thành văn bản", "Azure AI Transcription", "TranscriptionClient".
package: azure-ai-transcription
---

# Azure AI Transcription SDK for Python

Client library for Azure AI Transcription (speech-to-text) with real-time and batch transcription.

## Installation

```bash
pip install azure-ai-transcription
```

## Environment Variables

```bash
TRANSCRIPTION_ENDPOINT=https://<resource>.cognitiveservices.azure.com
TRANSCRIPTION_KEY=<your-key>
```

## Authentication

Use subscription key authentication (DefaultAzureCredential is not supported for this client):

```python
import os
from azure.ai.transcription import TranscriptionClient

client = TranscriptionClient(
    endpoint=os.environ["TRANSCRIPTION_ENDPOINT"],
    credential=os.environ["TRANSCRIPTION_KEY"]
)
```

## Transcription (Batch)

```python
job = client.begin_transcription(
    name="meeting-transcription",
    locale="en-US",
    content_urls=["https://<storage>/audio.wav"],
    diarization_enabled=True
)
result = job.result()
print(result.status)
```

## Transcription (Real-time)

```python
stream = client.begin_stream_transcription(locale="en-US")
stream.send_audio_file("audio.wav")
for event in stream:
    print(event.text)
```

## Best Practices

1. **Enable diarization** when multiple speakers are present
2. **Use batch transcription** for long files stored in blob storage
3. **Capture timestamps** for subtitle generation
4. **Specify language** to improve recognition accuracy
5. **Handle streaming backpressure** for real-time transcription
6. **Close transcription sessions** when complete
