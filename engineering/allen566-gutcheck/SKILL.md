---
name: gutcheck
description: GutCheck - 消化健康跟踪应用程序，具有个性化见解和数据驱动的建议。帮助用户了解食物敏感性并优化肠道健康。
description_en: "GutCheck - Digestive health tracking app with personalized insights and data-driven recommendations. Help users understand food sensitivities and optimize gut health."
description_ar: "GutCheck - تطبيق لتتبع صحة الجهاز الهضمي مع رؤى مخصصة وتوصيات تعتمد على البيانات. ساعد المستخدمين على فهم الحساسيات الغذائية وتحسين صحة الأمعاء."
description_ms: "GutCheck - Aplikasi penjejakan kesihatan pencernaan dengan pandangan peribadi dan cadangan berasaskan data. Membantu pengguna memahami sensitiviti makanan dan mengoptimumkan kesihatan usus."
description_vi: "GutCheck - Ứng dụng theo dõi sức khỏe tiêu hóa với thông tin chi tiết cá nhân hóa và đề xuất dựa trên dữ liệu. Giúp người dùng hiểu độ nhạy cảm với thực phẩm và tối ưu sức khỏe đường ruột."
metadata:
  {
    "openclaw":
      {
        "requires": { 
          "bins": ["node", "npm"], 
          "modules": ["express", "mongoose", "bcrypt", "jsonwebtoken", "cors", "dotenv"]
        },
        "install":
          [
            {
              "id": "gutcheck-app",
              "kind": "git",
              "url": "https://github.com/openclaw/gutcheck.git",
              "dest": "./gutcheck",
              "label": "Clone GutCheck repository",
            },
            {
              "id": "gutcheck-deps",
              "kind": "shell",
              "command": "cd gutcheck && npm install",
              "label": "Install GutCheck dependencies",
            },
            {
              "id": "gutcheck-client-deps",
              "kind": "shell",
              "command": "cd gutcheck/client && npm install",
              "label": "Install GutCheck client dependencies",
            }
          ],
      },
  }
---

# GutCheck Digestive Health Tracker

## Overview
GutCheck empowers individuals to understand and optimize their digestive health through personalized insights and data-driven recommendations. Unlike generic health apps, GutCheck focuses specifically on digestive health with scientifically-backed insights that help users identify food sensitivities and improve gut wellness.

## Features
- User authentication system with secure registration and login
- Personalized meal tracking with digestive impact assessment
- Food sensitivity identification through data analysis
- Gut health metrics and progress tracking
- Scientifically-backed dietary recommendations

## Installation
```bash
clawhub install gutcheck
```

## Setup
1. After installation, navigate to the gutcheck directory
2. Create a .env file with required environment variables:
   ```env
   MONGODB_URI=mongodb://localhost:27017/gutcheck
   JWT_SECRET=your-super-secret-jwt-key-here
   PORT=5000
   NODE_ENV=development
   ```
3. Run the application:
   ```bash
   cd gutcheck
   npm run dev
   ```

## Usage
- Access the application at http://localhost:3000
- Register a new account or log in to an existing one
- Track your meals and digestive responses
- View personalized insights and recommendations

## Target Users
- Health-conscious individuals experiencing digestive issues
- People seeking to identify food sensitivities
- Those interested in optimizing their gut health
- Users wanting data-driven dietary recommendations

## API Endpoints
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login and retrieve JWT token
- `GET /api/auth/me` - Get current user data (requires auth)
- `POST /api/diet/add-meal` - Add a new meal entry
- `GET /api/diet/my-meals` - Get all meals for current user
- `PUT/DELETE /api/diet/my-meals/:id` - Update/delete meal entries