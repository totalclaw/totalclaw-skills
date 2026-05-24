---
name: space-autonomy-quantum
description: 使用光学量子内核进行地形分类的自主空间导航代理。
author: tempguest
version: 0.1.0
license: MIT
---

# Space Autonomy Quantum Skill

This skill simulates an autonomous agent for space exploration that uses **Optical Quantum Kernels** to classify terrain.
It emphasizes **highest safety** by implementing strict confidence thresholds. If the quantum classifier is uncertain, the agent triggers a failsafe "SAFE MODE".

## Features
- **Quantum Perception**: Uses simulated optical quantum interference to recognize terrain features.
- **Safety Failsafe**: Automatically halts if classification confidence is below 0.8.
- **Autonomous Decision Making**: Decides to "Navigate" or "Avoid" based on quantum kernel results.

## Commands

- `navigate`: Process a sensor reading and decide on an action.
