---
name: openrouter-free-responder
description: 零成本 OpenRouter 响应程序，自动发现当前最好的免费模型，重试失败，并快速返回干净的答案。当用户请求查询 OpenRouter、想要最低成本/免费模型路由或明确请求免费模型 OpenRouter 响应时，请使用此选项。
description_en: "A zero-cost OpenRouter responder that automatically discovers the best current free model, retries failures, and returns clean answers quickly. Use this option when a user requests a query for OpenRouter, wants lowest cost/free model routing, or explicitly requests a free model OpenRouter response."
description_ar: "مستجيب OpenRouter بدون تكلفة، يكتشف تلقائيًا أفضل نموذج مجاني حالي، ويعيد محاولة الفشل، ويعيد الإجابات الواضحة بسرعة. استخدم هذا الخيار عندما يطلب المستخدم استعلامًا لـ OpenRouter، أو يريد توجيه نموذج مجاني/أقل تكلفة، أو يطلب صراحةً استجابة نموذج مجاني لـ OpenRouter."
description_ms: "Penyelesai OpenRouter kos sifar yang menemui model percuma terbaik semasa secara automatik, mencuba semula kegagalan, dan memulangkan jawapan bersih dengan pantas. Gunakan pilihan ini apabila pengguna meminta pertanyaan OpenRouter, mahukan penghalaan model kos terendah/percuma, atau meminta secara jelas respons OpenRouter model percuma."
description_vi: "Trình phản hồi OpenRouter miễn phí, tự động phát hiện mô hình miễn phí tốt nhất hiện tại, thử lại khi thất bại và trả về câu trả lời sạch một cách nhanh chóng. Dùng tùy chọn này khi người dùng yêu cầu truy vấn OpenRouter, muốn định tuyến mô hình miễn phí/chi phí thấp nhất hoặc yêu cầu rõ ràng phản hồi OpenRouter mô hình miễn phí."
metadata: {"openclaw":{"emoji":"🆓","requires":{"bins":["python3"],"env":["OPENROUTER_API_KEY"]},"primaryEnv":"OPENROUTER_API_KEY","homepage":"https://openrouter.ai"}}
---

Use the bundled script to execute prompts against free OpenRouter models.

## Workflow

1. Ensure `OPENROUTER_API_KEY` is set.
2. Run:
   ```bash
   python3 {baseDir}/scripts/openrouter_free_chat.py --prompt "<user prompt>"
   ```
3. If the user provided system guidance, pass `--system "..."`.
4. Return the `response` text and mention which model was used.

## Command Options

- `--prompt` (required): User prompt text.
- `--system` (optional): System instruction.
- `--max-attempts` (optional, default `8`): Number of top free models to try.
- `--temperature` (optional, default `0.3`): Sampling temperature.
- `--debug` (optional): Print model ranking and fallback attempts to stderr.

## Output Contract

The script prints one JSON object to stdout with:

- `selected_model`: Model that produced the final response.
- `response`: Final assistant text.
- `attempted_models`: Ordered list of tried models.
- `free_model_candidates`: Number of free models discovered.

If no model succeeds, the script exits non-zero with an error message.
