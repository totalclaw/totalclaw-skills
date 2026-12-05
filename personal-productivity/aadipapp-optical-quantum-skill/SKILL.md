---
name: optical-quantum-kernel
description: 使用光纤存储和线性光学模拟量子内核。
description_en: "Simulating quantum cores using fiber optic storage and linear optics."
description_ar: "محاكاة النوى الكمومية باستخدام تخزين الألياف الضوئية والبصريات الخطية."
description_ms: "Simulasikan kernel kuantum menggunakan storan gentian optik dan optik linear."
description_vi: "Mô phỏng hạt nhân lượng tử bằng lưu trữ quang sợi và quang học tuyến tính."
author: tempguest
version: 0.1.0
license: MIT
---

# Optical Quantum Kernel Skill

This skill simulates a photonic quantum computer that uses optical fibers for storage and linear optics for computation.
It calculates the quantum kernel (similarity) between two data vectors by encoding them into optical phases, passing them through simulated fibers (with loss), and interfering them.

## Security Features
- **Resource Bounding**: Capped at 8 modes to prevent resource exhaustion.
- **Input Validation**: Strict checks on input vector dimensions and limits.
- **Physics-Based Constraints**: Includes attenuation and phase noise for realism.

## Commands

- `simulate`: Run the quantum kernel simulation on two input vectors.
