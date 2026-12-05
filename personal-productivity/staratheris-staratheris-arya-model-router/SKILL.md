---
name: arya-model-router
description: 令牌节省路由器：选择模型（廉价/默认/专业）并使用子代理来执行繁重的任务。包括可选的压缩/简报。
description_en: "Token Saving Router: Choose a model (Cheap/Default/Pro) and use subagents to perform the heavy lifting. Includes optional compression/briefing."
description_ar: "جهاز توجيه حفظ الرمز المميز: اختر نموذجًا (رخيص/افتراضي/احترافي) واستخدم الوكلاء الفرعيين لتنفيذ المهام الثقيلة. يشتمل على ضغط/إحاطة اختيارية."
description_ms: "Penjimat token penghala: pilih model (murah/lalai/profesional) dan guna sub-ejen untuk melaksanakan tugas berat. Termasuk pemampatan/ringkasan pilihan."
description_vi: "Bộ định tuyến tiết kiệm token: chọn mô hình (rẻ/mặc định/chuyên nghiệp) và dùng tác nhân con để thực hiện tác vụ nặng. Bao gồm nén/tóm tắt tùy chọn."
metadata:
  openclaw:
    emoji: "🧭"
    requires:
      bins: ["bash", "python3"]
---

# Arya Model Router (Token Saver)

Router de modelos para OpenClaw: decide cuándo usar un modelo barato vs uno más fuerte, reduciendo costo y tokens.

## Objetivos

- Mantener el chat diario barato.
- Escalar a un modelo superior solo cuando la tarea lo amerite.
- Evitar pasar contexto enorme al modelo caro: primero crear un **brief**.

## Enfoque

- El agente principal (main) se mantiene en un modelo económico.
- Para tareas pesadas, el router recomienda (o ejecuta) **sub-agentes** con un modelo superior.

## Niveles (por defecto)

- cheap: `openai/gpt-4o-mini`
- default: `openai/gpt-4.1-mini`
- pro: `openai/gpt-4.1`

## Uso (conceptual)

- "Router: responde esto en modo cheap" (forzado)
- "Router: analiza esto" (auto)

## Archivos

- `router.py`: clasificador + reglas
- `rules.json`: reglas editables
- `README.md`: documentación completa
