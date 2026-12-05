---
name: sglang-diffusion-video
description: "Generate videos using a local SGLang-Diffusion server (Wan2.2, Hunyuan, FastWan, etc.). Use when: user asks to generate, create, or render a video with a locally running SGLang-Diffusion instance. NOT for: cloud-hosted video APIs or image generation (use sglang-diffusion for images). Requires a running SGLang-Diffusion server with a video model loaded."
description_zh: "使用本地 SGLang-Diffusion 服务器（Wan2.2、Hunyuan、FastWan 等）生成视频。适用场景：用户要求使用本地运行的 SGLang-Diffusion 实例生成、创建或渲染视频。不适用于：云端托管的视频 API 或图像生成（图像请使用 sglang-diffusion）。需要已加载视频模型的运行中 SGLang-Diffusion 服务器。"
description_ar: "ولّد فيديوهات باستخدام خادم SGLang-Diffusion محلي (Wan2.2، Hunyuan، FastWan، إلخ). استخدمها عندما: يطلب المستخدم توليد فيديو أو إنشاءه أو عرضه باستخدام نسخة SGLang-Diffusion تعمل محليًا. ليست لـ: واجهات الفيديو السحابية أو توليد الصور (استخدم sglang-diffusion للصور). تتطلب خادم SGLang-Diffusion يعمل مع نموذج فيديو محمّل."
description_ms: "Jana video menggunakan pelayan SGLang-Diffusion setempat (Wan2.2, Hunyuan, FastWan, dll.). Gunakan apabila: pengguna meminta untuk menjana, mencipta, atau merender video dengan instans SGLang-Diffusion yang berjalan setempat. BUKAN untuk: API video yang dihoskan awan atau penjanaan imej (gunakan sglang-diffusion untuk imej). Memerlukan pelayan SGLang-Diffusion yang berjalan dengan model video dimuatkan."
description_vi: "Tạo video bằng máy chủ SGLang-Diffusion cục bộ (Wan2.2, Hunyuan, FastWan, v.v.). Dùng khi: người dùng yêu cầu tạo, sinh hoặc render video với phiên bản SGLang-Diffusion chạy cục bộ. KHÔNG dùng cho: API video trên đám mây hoặc tạo hình ảnh (dùng sglang-diffusion cho hình ảnh). Yêu cầu máy chủ SGLang-Diffusion đang chạy với mô hình video đã tải."
homepage: https://github.com/sgl-project/sglang
metadata:
 {
   "openclaw":
     {
       "emoji": "🎬",
       "requires": { "bins": ["python3"] },
     },
 }
---

# SGLang-Diffusion Video Generation

Generate videos via a local SGLang-Diffusion server's OpenAI-compatible API.


Video generation is asynchronous and takes several minutes. The script handles
submission, polling, and download automatically.

## Prerequisites

- SGLang-Diffusion server running a video model (default: `http://127.0.0.1:30000`)
- Supported models: Wan2.2-T2V, Wan2.2-I2V, FastWan, Hunyuan
- If the server was started with `--api-key`, set `SGLANG_DIFFUSION_API_KEY` env var

## Generate a video

```bash
python3 {baseDir}/scripts/generate_video.py --prompt "a curious raccoon exploring a garden"
```

## Useful flags

```bash
python3 {baseDir}/scripts/generate_video.py --prompt "ocean waves at sunset" --size 1280x720
python3 {baseDir}/scripts/generate_video.py --prompt "city timelapse" --negative-prompt "blurry, low quality"
python3 {baseDir}/scripts/generate_video.py --prompt "dancing robot" --steps 50 --guidance-scale 7.5 --seed 42
python3 {baseDir}/scripts/generate_video.py --prompt "flying through clouds" --seconds 8 --fps 24 --out ./my-video.mp4
python3 {baseDir}/scripts/generate_video.py --prompt "flying through clouds" --server http://192.168.1.100:30000 --out ./my-video.mp4
python3 {baseDir}/scripts/generate_video.py --prompt "cat playing" --poll-interval 15 --timeout 1800
python3 {baseDir}/scripts/generate_video.py --prompt "animate this scene" --input-image /tmp/scene.png
```

## API key (optional)

Only needed if the SGLang-Diffusion server was started with `--api-key`.
Set `SGLANG_DIFFUSION_API_KEY`, or pass `--api-key` directly:

```bash
python3 {baseDir}/scripts/generate_video.py --prompt "hello" --api-key sk-my-key
```

Or configure in `~/.openclaw/openclaw.json`:


```json5
{
 skills: {
   "sglang-diffusion-video": {
     env: { SGLANG_DIFFUSION_API_KEY: "sk-my-key" },
   },
 },
}
```

## Notes

- The script prints a `MEDIA:` line for OpenClaw to auto-attach on supported chat providers.
- Output defaults to timestamped MP4 in `/tmp/`.
- Video generation typically takes 5-15 minutes depending on GPU and model size.
- Do not read the video back; report the saved path only.