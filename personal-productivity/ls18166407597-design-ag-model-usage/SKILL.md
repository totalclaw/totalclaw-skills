---
name: model-usage
description: |
  使用 CodexBar CLI 本地成本使用情况来汇总 Codex 或 Claude 每个模型的使用情况，包括当前（最新）模型或完整模型细分。当要求提供来自 codexbar 的模型级使用情况/成本数据时，或者当您需要来自 codexbar 成本 JSON 的可编写脚本的每个模型摘要时触发。
description_en: "Aggregate Codex or Claude per-model usage, including the current (latest) model or a full model breakdown, using CodexBar CLI local cost usage. Trigger when asked for model-level usage/cost data from codexbar, or when you need a scriptable per-model summary from codexbar cost JSON."
description_ar: "استخدم بيانات تكلفة الاستخدام المحلية لـ CodexBar CLI لتلخيص استخدام Codex أو Claude لكل طراز، بما في ذلك الطراز الحالي (الأحدث) أو التفصيل الكامل للطرازات. يُفعَّل عند طلب بيانات الاستخدام/التكلفة على مستوى الطراز من codexbar، أو عندما تحتاج إلى ملخص قابل للبرمجة لكل طراز من تكلفة codexbar JSON."
description_ms: "Gunakan CLI CodexBar penggunaan kos setempat untuk meringkaskan penggunaan Codex atau Claude setiap model, termasuk model semasa (terkini) atau pecahan model penuh. Dicetuskan apabila diminta data penggunaan/kos peringkat model daripada codexbar, atau apabila anda memerlukan ringkasan setiap model yang boleh diskrip daripada JSON kos codexbar."
description_vi: "Sử dụng CLI CodexBar về mức sử dụng chi phí cục bộ để tổng hợp mức sử dụng của Codex hoặc Claude theo từng mô hình, bao gồm mô hình hiện tại (mới nhất) hoặc phân tích chi tiết đầy đủ theo mô hình. Kích hoạt khi được yêu cầu cung cấp dữ liệu sử dụng/chi phí theo cấp độ mô hình từ codexbar, hoặc khi bạn cần bản tóm tắt theo từng mô hình có thể lập trình từ JSON chi phí codexbar."
metadata:
  {
    "openclaw": {
      "emoji": "📊",
      "requires": { "bins": ["python3"] }
    }
  }
---

# model-usage Skill

查询并显示 AI 模型的使用配额、剩余百分比及下一次额度刷新时间。

## 功能
- **实时同步**：直接从 Google 内部 API 获取最真实的账户配额数据。
- **状态监控**：支持 Gemini、Claude 等核心模型的剩余额度展示。
- **时间预估**：精准显示每个模型下次刷新的具体时间点（已转换为本地时区）。

## 使用方法
直接对 AI 说：
- "查看模型用量"
- "我还有多少额度"
- "model-usage"

## 内部原理
该技能通过读取 `auth-profiles.json` 中的 OAuth 令牌，模拟官方 IDE 客户端的行为向 Google 发起配额查询请求。

## 适用范围
仅适用于使用 Google Antigravity (Cloud Code Assist) OAuth 方式登录的账户。
