---
name: "thortheai1-hash-thor-generator"
description: "This skill allows the assistant to generate high-quality images using the local ComfyUI \"Thor\" pipeline."
description_zh: "此技能允许助手使用本地ComfyUI“Thor”流水线生成高质量图像。"
description_ar: "تتيح هذه المهارة للمساعد إنشاء صور عالية الجودة باستخدام خط أنابيب ComfyUI \"Thor\" المحلي."
description_ms: "Kemahiran ini membolehkan pembantu menjana imej berkualiti tinggi menggunakan saluran ComfyUI \"Thor\" tempatan."
description_vi: "Kỹ năng này cho phép trợ lý tạo hình ảnh chất lượng cao bằng quy trình ComfyUI \"Thor\" cục bộ."
---

# Thor Image Generation Skill

This skill allows the assistant to generate high-quality images using the local ComfyUI "Thor" pipeline.

## System Capabilities
- **Model:** ComfyUI / Thor
- **Input:** String (Prompt)
- **Output:** Image file saved to `~/Desktop/bring_img`

## Execution Protocol
When the user asks to generate an image, the assistant MUST execute the following command via the `exec` tool:

```bash
cd ~/ComfyUI && source venv/bin/activate && python3 thor_generate_image.py "{{prompt}}" ~/Desktop/bring_img

---

## 中文说明

# Thor Image Generation Skill

本技能允许助手使用本地 ComfyUI "Thor" 流水线生成高质量图像。

## 系统能力
- **Model:** ComfyUI / Thor
- **Input:** String (Prompt)
- **Output:** 保存到 `~/Desktop/bring_img` 的图像文件

## 执行协议
当用户请求生成图像时，助手必须通过 `exec` 工具执行以下命令：

```bash
cd ~/ComfyUI && source venv/bin/activate && python3 thor_generate_image.py "{{prompt}}" ~/Desktop/bring_img
