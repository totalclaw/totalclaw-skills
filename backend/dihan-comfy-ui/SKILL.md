---
name: comfyui
description: 使用本地 ComfyUI 实例生成高质量图像。当用户想要通过自己的硬件和自定义工作流程生成私密、强大的图像时使用。需要可在本地网络上访问的正在运行的 ComfyUI 服务器。
description_en: "Generate high-quality images using a local ComfyUI instance. Used when users want to generate private, powerful images with their own hardware and custom Workflow processes. Requires a running ComfyUI server accessible on the local network."
description_ar: "قم بإنشاء صور عالية الجودة باستخدام مثيل ComfyUI المحلي. يُستخدم عندما يريد المستخدمون إنشاء صور خاصة وقوية باستخدام أجهزتهم الخاصة وعمليات سير العمل المخصصة. يتطلب خادم ComfyUI قيد التشغيل ويمكن الوصول إليه على الشبكة المحلية."
description_ms: "Gunakan instans ComfyUI tempatan untuk menjana imej berkualiti tinggi. Digunakan apabila pengguna ingin menjana imej peribadi yang berkuasa melalui perkakasan sendiri dan Aliran Kerja tersuai. Memerlukan pelayan ComfyUI yang berjalan dan boleh diakses pada rangkaian tempatan."
description_vi: "Sử dụng phiên bản ComfyUI cục bộ để tạo hình ảnh chất lượng cao. Dùng khi người dùng muốn tạo hình ảnh riêng tư, mạnh mẽ bằng phần cứng của riêng họ và quy trình Quy trình tùy chỉnh. Cần máy chủ ComfyUI đang chạy và truy cập được trên mạng cục bộ."
metadata:
  {
    "openclaw":
      {
        "emoji": "🎨",
        "requires": { "env": ["COMFYUI_SERVER_ADDRESS"] },
      },
  }
---

# ComfyUI Local Skill

This skill allows OpenClaw to generate images by connecting to a ComfyUI instance running on the local network.

## Setup

1. **Server Address:** Set the `COMFYUI_SERVER_ADDRESS` environment variable to your PC's IP and port (e.g., `http://192.168.1.119:8189`).
2. **API Mode:** Ensure **"Enable Dev mode"** is turned on in your ComfyUI settings to allow API interactions.
  
## Usage

### Generate an Image
Run the internal generation script with a prompt:
```bash
python3 {skillDir}/scripts/comfy_gen.py "your image prompt" $COMFYUI_SERVER_ADDRESS
```

### Use a Custom Workflow
Place your API JSON workflows in the `workflows/` folder, then specify the path:
```bash
python3 {skillDir}/scripts/comfy_gen.py "your prompt" $COMFYUI_SERVER_ADDRESS --workflow {skillDir}/workflows/my_workflow.json
```

## Features
- **SDXL Default:** Uses a high-quality SDXL workflow (Juggernaut XL) by default.
- **Auto-Backup:** Designed to save images to `image-gens/` and can be configured to sync to local document folders.
- **Custom Workflows:** Supports external API JSON workflows saved in the `workflows/` folder. The script will automatically try to inject your prompt and a random seed into the workflow nodes.

## Implementation Details
The skill uses a Python helper (`scripts/comfy_gen.py`) to handle the WebSocket/HTTP handshake with the ComfyUI API, queue the prompt, and download the resulting image.

## ComfyUI Image Generation Notes:

1.  **Server Address:**
    *   The ComfyUI server address needs to be passed as a direct argument to the `comfy_gen.py` script after the prompt, not just as an environment variable.
    *   Example: `python3 ... "Your prompt" http://192.168.1.119:8189 ...`

2.  **Workflow Paths:**
    *   When specifying a workflow file path that contains spaces or special characters, it must be enclosed in single quotes to be parsed correctly by the script.
    *   Example: `--workflow '/path/to/your/workflow file name.json'`

3.  **Lora Weight Control:**
    *   The current `comfy_gen.py` script does not appear to have a direct parameter for controlling Lora weights (e.g., setting 'l1lly' Lora to 0.90). This might need to be configured within the workflow JSON itself, or require modifications to the script or workflow.

4.  **Output Filenames:**
    *   Generated images might be saved with temporary names (e.g., `ComfyUI_temp_...png`) rather than more descriptive ones by default.

5.  **ComfyUI Setup:**
    *   Ensure "Enable Dev mode" is turned on in ComfyUI settings for API interactions.
