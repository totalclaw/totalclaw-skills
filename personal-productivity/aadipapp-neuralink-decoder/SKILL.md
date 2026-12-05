---
name: neuralink-decoder
description: 模拟神经尖峰活动并将其解码为光标移动 (BCI)。
description_en: "Simulate neural spike activity and decode it into cursor movements (BCI)."
description_ar: "محاكاة نشاط الارتفاع العصبي وفك تشفيره إلى حركات المؤشر (BCI)."
description_ms: "Simulasi aktiviti lonjakan neuron dan nyahkodnya kepada pergerakan kursor (BCI)."
description_vi: "Mô phỏng hoạt động gai thần kinh và giải mã thành chuyển động con trỏ (BCI)."
author: tempguest
version: 0.1.0
license: MIT
---

# Neuralink Decoder Skill

This skill simulates a Brain-Computer Interface (BCI).
It generates synthetic neural spiking data based on cosine tuning (motor cortex model) and uses a linear decoder to reconstruct cursor velocity.

## Features
- **Neural Simulator**: Generates realistic spike trains for 64 neurons.
- **Decoder**: Maps spike rates to 2D velocity ($v_x, v_y$).
- **Visualization**: Prints the decoded trajectory.

## Commands

- `decode`: Run the simulation and decoding loop.
