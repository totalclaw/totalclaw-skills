---
name: nvidia-kimi-vision
description: 通过 NVIDIA NIM API 使用 NVIDIA Kimi K2.5 视觉模型分析图像。非常适合为 MiniMax M2.5、GLM-5 等非视觉模型或任何没有本机图像支持的模型添加视觉。支持 png、jpg、jpeg、webp。
description_en: "Analyze images using the NVIDIA Kimi K2.5 vision model via NVIDIA NIM API. Ideal for adding visuals to non-visual models like the MiniMax M2.5, GLM-5, or any model without native image support. Support png, jpg, jpeg, webp."
description_ar: "قم بتحليل الصور باستخدام نموذج الرؤية NVIDIA Kimi K2.5 عبر NVIDIA NIM API. مثالية لإضافة مرئيات إلى نماذج غير مرئية مثل MiniMax M2.5، أو GLM-5، أو أي طراز بدون دعم الصورة الأصلية. دعم png، jpg، jpeg، ويب."
description_ms: "Analisis imej melalui NVIDIA NIM API menggunakan model visual NVIDIA Kimi K2.5. Sesuai untuk menambah keupayaan visual kepada model bukan visual seperti MiniMax M2.5, GLM-5 atau mana-mana model tanpa sokongan imej asli. Menyokong png, jpg, jpeg, webp."
description_vi: "Phân tích hình ảnh bằng mô hình thị giác NVIDIA Kimi K2.5 thông qua NVIDIA NIM API. Lý tưởng để thêm khả năng thị giác cho các mô hình không có thị giác như MiniMax M2.5, GLM-5 hoặc bất kỳ mô hình nào không hỗ trợ hình ảnh gốc. Hỗ trợ png, jpg, jpeg, webp."
metadata:
  {
    "openclaw":
      {
        "requires": { "bins": ["python3"] },
        "install":
          [
            {
              "id": "python",
              "kind": "system",
              "label": "Install Python dependencies (requests)",
            },
          ],
      },
  }
---

# NVIDIA Kimi Vision

Fast image analysis using Kimi K2.5 multimodal model from NVIDIA NIM.

## Why This Skill?

- **Fast** - NVIDIA NIM inference 
- **Quality** - Kimi K2.5 is a solid vision model
- **Simple** - Just pass an image and prompt
- **Free tier** - Available through NVIDIA build.nvidia.com

## API Setup (IMPORTANT)

When using this skill, if no API key is found, it will automatically guide the user through setup:

### Step 1: Get a Free API Key
1. Go to **https://build.nvidia.com**
2. Sign up / Log in with GitHub or Google
3. Search for "Kimi K2.5" 
4. Click on the model and get your free API key

### Step 2: Save the Key
```bash
# Option A: Save to file (recommended)
mkdir -p ~/.config
echo 'your-api-key-here' > ~/.config/nvidia-kimi-api-key

# Option B: Pass directly when running
python3 scripts/analyze_image.py photo.jpg "What's this?" sk-your-key-here
```

### First Time Setup (for agents)
When a user tries to use this skill without an API key, the script will output clear setup instructions. Guide them through:
1. Visiting https://build.nvidia.com
2. Getting their free API key
3. Saving it to ~/.config/nvidia-kimi-api-key

## Usage

```bash
python3 scripts/analyze_image.py <image_path> "<prompt>" [api_key]
```

### Examples

```bash
# What's in this image?
python3 scripts/analyze_image.py "/path/to/image.jpg" "Describe what's in this image"

# Extract text from screenshot
python3 scripts/analyze_image.py "/path/screenshot.png" "Extract all text"

# Analyze a meme
python3 scripts/analyze_image.py "/path/meme.jpg" "Explain this meme"

# With API key inline
python3 scripts/analyze_image.py photo.jpg "What's this?" sk-xxxxx
```

## Image Formats

Supports: png, jpg, jpeg, webp

## Rate Limits

The free tier through NVIDIA NIM has some limits, but they're not clearly documented on the site. Check https://build.nvidia.com for the latest info on your specific key's limits.
