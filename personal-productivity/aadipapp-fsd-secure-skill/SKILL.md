---
name: fsd-secure
description: 具有最高安全标准的全自动驾驶代理（仅摄像头、冗余检查）。
description_en: "Fully autonomous driving agent with highest safety standards (cameras only, redundant checks)."
description_ar: "وكيل قيادة مستقل بالكامل بأعلى معايير السلامة (الكاميرات فقط، الفحوصات الزائدة عن الحاجة)."
description_ms: "Ejen pemanduan penuh dengan piawaian keselamatan tertinggi (kamera sahaja, semakan berlebihan)."
description_vi: "Tác nhân tự lái hoàn toàn với tiêu chuẩn an toàn cao nhất (chỉ camera, kiểm tra dự phòng)."
author: tempguest
version: 0.1.0
license: MIT
---

# FSD Secure Skill

This skill implements a **Camera-Only Full Self-Driving** agent designed for maximum safety.
It runs in a simulated environment and uses **Dual-Pass Analysis** to verify clear paths.

## Safety Features
- **Dual-Pass Verification**: Two independent algorithms must agree the path is clear.
- **Temporal Consistency**: Requires 3 consecutive safe frames before acceleration.
- **Fail-Safe**: Any uncertainty triggers an immediate Emergency Stop.

## Commands

- `drive`: Start the autonomous driving simulation.
