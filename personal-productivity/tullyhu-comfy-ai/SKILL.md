---
name: "tullyhu-comfy-ai"
description: "Integrates with local ComfyUI instance at http://192.168.31.7:8000 to generate images from text (txt2img) and edit images using uploaded references (img2img). Uses the workflow: ~/clawd/skills/comfy-ai/image_flux2_klein_image_edit_4b_distilled.json."
description_zh: "与位于 http://192.168.31.7:8000 的本地 ComfyUI 实例集成，可根据文本生成图像（txt2img），并使用上传的参考图编辑图像（img2img）。使用的工作流为：~/clawd/skills/comfy-ai/image_flux2_klein_image_edit_4b_distilled.json。"
description_ar: "يتكامل مع نسخة ComfyUI المحلية على http://192.168.31.7:8000 لتوليد الصور من النص (txt2img) وتحرير الصور باستخدام مراجع مرفوعة (img2img). يستخدم سير العمل: ~/clawd/skills/comfy-ai/image_flux2_klein_image_edit_4b_distilled.json."
description_ms: "Berintegrasi dengan instans ComfyUI setempat di http://192.168.31.7:8000 untuk menjana imej daripada teks (txt2img) dan menyunting imej menggunakan rujukan yang dimuat naik (img2img). Menggunakan aliran kerja: ~/clawd/skills/comfy-ai/image_flux2_klein_image_edit_4b_distilled.json."
description_vi: "Tích hợp với phiên bản ComfyUI cục bộ tại http://192.168.31.7:8000 để tạo hình ảnh từ văn bản (txt2img) và chỉnh sửa hình ảnh bằng ảnh tham chiếu được tải lên (img2img). Sử dụng quy trình: ~/clawd/skills/comfy-ai/image_flux2_klein_image_edit_4b_distilled.json."
---

# ComfyAI Skill for Clawdbot

## Description
Integrates with local ComfyUI instance at http://192.168.31.7:8000 to generate images from text (txt2img) and edit images using uploaded references (img2img). Uses the workflow: `~/clawd/skills/comfy-ai/image_flux2_klein_image_edit_4b_distilled.json`.

## Capabilities
- ✅ Text-to-image: Generate images from text prompts only
- ✅ Image-to-image: Edit uploaded image using a text prompt and reference image
- ✅ Returns generated image as media attachment directly to chat

## Requirements
- ComfyUI running at `http://192.168.31.7:8000`
- Workflow file located at `~/clawd/skills/comfy-ai/image_flux2_klein_image_edit_4b_distilled.json`
- `curl`, `jq`, and `python3` installed (standard on macOS)

## Usage Examples

> "Generate a cyberpunk cat wearing sunglasses"

> "Edit this image: [upload handbag_white.png] with prompt 'add neon glow and logo from reference'

## How It Works
- For **text-only**: Uses the workflow’s empty latent + positive prompt
- For **image edit**: Automatically detects uploaded image → copies it to `~/clawd/skills/comfy-ai/input/` → triggers img2img
- Generated images are saved to `~/clawd/skills/comfy-ai/output/` and returned as media attachment
- Uses Flux2-Klein-4B model with VAE and CLIP from your workflow

## Security Note
All processing happens locally. No data leaves your machine.