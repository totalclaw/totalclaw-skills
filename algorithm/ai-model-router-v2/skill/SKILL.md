---
name: ai-model-router
description: "Intelligent AI model router that automatically switches between two configured models (local for simple tasks, cloud for complex ones). Detects local models (Ollama, LM Studio) automatically, routes based on task complexity and privacy. Use when users ask to \"switch model\", \"use local/cloud model\", or mention API keys/passwords (triggers privacy mode). Trigger on: sensitive data detection (forces local), complex tasks like \"design architecture\" (uses cloud), or configuration requests."
description_zh: "智能 AI 模型路由器，可在两个已配置的模型之间自动切换（简单任务用本地模型，复杂任务用云端模型）。自动检测本地模型（Ollama、LM Studio），根据任务复杂度和隐私进行路由。当用户要求“切换模型”、“使用本地/云端模型”，或提及 API 密钥/密码（触发隐私模式）时使用。触发条件：检测到敏感数据（强制使用本地）、复杂任务如“设计架构”（使用云端），或配置请求。"
description_ar: >-
  موجّه ذكي لنماذج الذكاء الاصطناعي يبدّل تلقائيًا بين نموذجين مُهيّأين (محلي للمهام البسيطة وسحابي للمعقدة). يكتشف النماذج المحلية (Ollama وLM Studio) تلقائيًا ويوجّه حسب تعقيد المهمة والخصوصية. استخدمه عندما يطلب المستخدمون "تبديل النموذج" أو "استخدام نموذج محلي/سحابي" أو عند ذكر مفاتيح API/كلمات المرور (يفعّل وضع الخصوصية). يُفعّل عند: اكتشاف بيانات حساسة (يفرض المحلي) أو المهام المعقدة مثل "تصميم البنية" (يستخدم السحابي) أو طلبات التهيئة.
description_ms: >-
  Penghala model AI pintar yang menukar secara automatik antara dua model yang dikonfigurasikan (tempatan untuk tugasan mudah, awan untuk tugasan kompleks). Mengesan model tempatan (Ollama, LM Studio) secara automatik, menghalakan berdasarkan kerumitan tugasan dan privasi. Gunakan apabila pengguna meminta "tukar model", "guna model tempatan/awan", atau menyebut kunci API/kata laluan (mencetuskan mod privasi). Cetusan pada: pengesanan data sensitif (memaksa tempatan), tugasan kompleks seperti "reka seni bina" (menggunakan awan), atau permintaan konfigurasi.
description_vi: >-
  Bộ định tuyến mô hình AI thông minh tự động chuyển đổi giữa hai mô hình đã cấu hình (cục bộ cho tác vụ đơn giản, đám mây cho tác vụ phức tạp). Tự động phát hiện mô hình cục bộ (Ollama, LM Studio), định tuyến dựa trên độ phức tạp của tác vụ và quyền riêng tư. Sử dụng khi người dùng yêu cầu "chuyển đổi mô hình", "dùng mô hình cục bộ/đám mây" hoặc đề cập đến khóa API/mật khẩu (kích hoạt chế độ riêng tư). Kích hoạt khi: phát hiện dữ liệu nhạy cảm (buộc dùng cục bộ), tác vụ phức tạp như "thiết kế kiến trúc" (dùng đám mây) hoặc yêu cầu cấu hình.
version: 1.0.0
---

# AI Model Router

Compact, intelligent model routing that just works.

## Quick Start

```bash
# Install
npx clawhub@latest install ai-model-router

# First run - auto-detects your models
python3 skill/core/router.py "What is Python?"

# List available models
python3 skill/core/router.py --list
```

## How It Works

```
Your Request → Analyze → Select Model
                          ↓
                    Simple? → Primary (fast/cheap)
                    Complex? → Secondary (capable)
                    Private? → Primary (forced)
```

## Scoring (from model-router-premium)

| Pattern | Points |
|---------|--------|
| Microservices, architecture | +10 |
| Design, implement, optimize | +5 |
| Explain, analyze, compare | +3 |
| **Syntax, example, "what is"** | **-3** |

**Threshold: 5** (simple vs complex)

## Features

| Feature | Status |
|---------|--------|
| Auto-detect local models | ✓ (Ollama, LM Studio) |
| Cloud model registry | ✓ (7 built-in) |
| Privacy detection | ✓ (API keys, passwords) |
| Context tracking | ✓ (conversations) |
| JSON config | ✓ (optional) |
| CLI interface | ✓ |
| **Core code size** | **~200 lines** |

## CLI

```bash
# Route a task
python3 skill/core/router.py "Design a system"
python3 skill/core/router.py "What is a for loop?"

# Options
--json                    # JSON output
--force primary           # Force primary model
--list                    # List all models
--status                  # Show status
```

## Python API

```python
from skill.core.router import RouterCore

router = RouterCore()
result = router.route("Design microservices")

print(result.model_name)   # "Claude Opus 4"
print(result.reason)        # "complex_task(score=15)"
print(result.confidence)    # 0.75
```

## Configuration (Optional)

Create `~/.model-router/models.json`:

```json
{
  "primary_model": {"id": "ollama:llama3:8b"},
  "secondary_model": {"id": "anthropic:claude-opus-4"},
  "models": [...]
}
```

**Without config**: Auto-detects local + uses cloud registry.

## Privacy Protection

Automatically forces primary (local) when sensitive data detected:
- API keys (`sk-...`, `api_key`)
- Passwords (`password`, `passwd`)
- Tokens (`bearer`, `secret`)
- Emails, SSN, credit cards

## Files

- `core/router.py` - Core routing engine (~200 lines)
- `modules/detector.py` - Auto-detection (optional)
- `modules/context.py` - Context tracking (optional)

## Inspired By

- **model-router-premium**: Simple scoring logic, cost-aware routing
- **Model Router v1**: Full feature set, documentation

This version combines:
- The **simplicity** of model-router-premium (~200 lines)
- The **features** of ai-model-router (privacy, auto-detect, context)
