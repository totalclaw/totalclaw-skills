# auto_edit plan.json 字段定义

模式 C（现成视频自动剪辑）用。`auto_edit.py analyze` 产出 analysis.json + 抽帧，agent（或 auto-plan）据此写 plan.json，`auto_edit.py build` 据此出片。

```json
{
  "segments": [
    {"start": 1.2, "end": 4.5}
  ],
  "narration": [
    {"start": 0.0, "text": "新旁白文字"}
  ],
  "captions": [
    {"start": 0.0, "end": 2.5, "text": "字幕"}
  ],
  "bgm_mood": "upbeat",
  "platform_size": [720, 1280],
  "title": "",
  "content": "",
  "tags": []
}
```

| 字段 | 必填 | 说明 |
|---|---|---|
| `segments` | ✅ | 保留的片段，**原视频时间轴**上的 in/out 秒 |
| `narration` | ✗ | 新旁白，**最终视频时间轴**；每段会 TTS 生成 mp3 后混入 |
| `captions` | ✗ | 字幕，**最终视频时间轴**，`{start,end,text}` |
| `bgm_mood` | ✗ | energetic/chill/upbeat/emotional/dramatic/corporate/lofi（默认 chill） |
| `platform_size` | ✗ | `[720,1280]` 小红书 / `[1080,1920]` 抖音视频号（默认 720×1280） |
| `title`/`content`/`tags` | ✗ | 上传用，build 后写进 post_meta.json |

## analysis.json（analyze 产出，给 agent 决策）
```json
{
  "input": "/abs/video.mp4",
  "duration": 24.97,
  "transcript": {"language":"zh","text":"...","segments":[{"start","end","text"}]},
  "keyframes": [{"time": 1.2, "path": "/abs/keyframes/xxx.jpg", "context_text": "±2秒转写"}],
  "scene_timestamps": [0.0, 5.4, ...]
}
```
每个 keyframe 自带 `context_text`（附近 ±2 秒转写）→ **无视觉模型的 agent 也能据此选段**。

## auto-plan（零 LLM 启发式）
`auto_edit.py auto-plan --max-duration 45` 用转写句子做自然剪辑边界，自动生成 plan.json。
