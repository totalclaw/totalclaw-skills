---
name: songsee
description: 使用 Songsee CLI 从音频生成频谱图和功能面板可视化。
description_en: "Generate spectrogram and feature panel visualizations from audio using Songsee CLI."
description_ar: "قم بإنشاء تصورات طيفية ولوحة مميزة من الصوت باستخدام Songsee CLI."
description_ms: "Jana spektrogram dan visualisasi panel ciri daripada audio menggunakan Songsee CLI."
description_vi: "Tạo biểu đồ phổ và trực quan hóa bảng chức năng từ âm thanh bằng Songsee CLI."
homepage: https://github.com/steipete/songsee
metadata: {"clawdbot":{"emoji":"🌊","requires":{"bins":["songsee"]},"install":[{"id":"brew","kind":"brew","formula":"steipete/tap/songsee","bins":["songsee"],"label":"Install songsee (brew)"}]}}
---

# songsee

Generate spectrograms + feature panels from audio.

Quick start
- Spectrogram: `songsee track.mp3`
- Multi-panel: `songsee track.mp3 --viz spectrogram,mel,chroma,hpss,selfsim,loudness,tempogram,mfcc,flux`
- Time slice: `songsee track.mp3 --start 12.5 --duration 8 -o slice.jpg`
- Stdin: `cat track.mp3 | songsee - --format png -o out.png`

Common flags
- `--viz` list (repeatable or comma-separated)
- `--style` palette (classic, magma, inferno, viridis, gray)
- `--width` / `--height` output size
- `--window` / `--hop` FFT settings
- `--min-freq` / `--max-freq` frequency range
- `--start` / `--duration` time slice
- `--format` jpg|png

Notes
- WAV/MP3 decode native; other formats use ffmpeg if available.
- Multiple `--viz` renders a grid.
