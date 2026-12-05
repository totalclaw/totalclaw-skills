---
name: critpt-solver
description: 验证并执行 CritPt 基准问题的 Python 解决方案。当用户要求检查生成的解决方案或运行测试用例时使用。
description_en: "Verify and implement the Python solution to the CritPt benchmark problem Solution. Used when the user asks to inspect the generated solution Solution or run a test case."
description_ar: "تحقق من الحل Python وقم بتنفيذه لمشكلة قياس CritPt حل. يتم استخدامه عندما يطلب المستخدم فحص الحل الذي تم إنشاؤه حل أو تشغيل حالة اختبار."
description_ms: "Sahkan dan laksanakan penyelesaian Python bagi soalan penanda aras CritPt. Digunakan apabila pengguna meminta untuk menyemak penyelesaian yang dijana atau menjalankan kes ujian."
description_vi: "Xác minh và thực thi Python giải pháp Giải pháp cho bài toán chuẩn CritPt. Dùng khi người dùng yêu cầu kiểm tra giải pháp Giải pháp đã tạo hoặc chạy ca kiểm thử."

---

# CritPt Solver

Wraps Python execution for CritPt problems.

## Usage

```javascript
const solver = require('./index');
const code = "..."; // Python code implementing answer(p)
const result = await solver.runPythonCode(code);
console.log(result);
```

## How it works

1.  **Format Prompt**: Creates a structured prompt for the LLM to generate Python code.
2.  **Generate Code**: (Optionally calls LLM, or expects LLM to call it).
3.  **Validate**: Checks syntax and executes `answer(p)` with test values if possible.
