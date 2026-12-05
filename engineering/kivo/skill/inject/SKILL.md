---
name: context-inject
description: "系统级 Skill：系统自动触发，非用户直接调用。为当前任务自动注入相关知识上下文。根据请求语义检索知识库，按注入策略格式化后注入 Agent 上下文窗口。"
description_en: "System-level Skill: Automatically triggered by the system and not directly called by the user. Automatically inject relevant knowledge context into the current task. The knowledge base is retrieved according to the request semantics, formatted according to the injection strategy and injected into the Agent context window."
description_ar: "المهارة على مستوى النظام: يتم تشغيلها تلقائيًا بواسطة النظام ولا يتم استدعاؤها مباشرة من قبل المستخدم. قم بإدخال سياق المعرفة ذي الصلة تلقائيًا في المهمة الحالية. يتم استرداد قاعدة المعرفة وفقًا لدلالات الطلب، ويتم تنسيقها وفقًا لاستراتيجية الحقن وإدخالها في نافذة سياق الوكيل."
description_ms: "Skill peringkat sistem: dicetuskan secara automatik oleh sistem, bukan dipanggil terus oleh pengguna. Menyuntik konteks pengetahuan berkaitan secara automatik untuk tugas semasa. Mendapatkan semula pangkalan pengetahuan berdasarkan semantik permintaan, memformat mengikut strategi suntikan dan menyuntik ke tetingkap konteks Ejen."
description_vi: "Skill cấp hệ thống: hệ thống tự động kích hoạt, không do người dùng gọi trực tiếp. Tự động chèn ngữ cảnh kiến thức liên quan cho tác vụ hiện tại. Truy xuất cơ sở kiến thức theo ngữ nghĩa yêu cầu, định dạng theo chiến lược chèn rồi chèn vào cửa sổ ngữ cảnh của Agent."
trigger-mode: system
---

# ContextInjectSkill — 上下文注入

为 Agent 当前任务自动注入相关知识上下文，提升回答质量。

## 触发词

system:context-inject

## 使用方式

```bash
# 为查询注入相关上下文
tsx scripts/inject.ts --query "当前用户请求" [--budget <tokens>]

# 指定注入格式
tsx scripts/inject.ts --query "设计决策" --format markdown --budget 3000
```

## 核心路径

`src/injection/context-injector.ts` → `src/injection/injection-policy.ts`
