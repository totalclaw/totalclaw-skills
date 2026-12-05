---
name: baml-codegen
description: |
  在为类型安全的 LLM 提取、分类、RAG 或代理工作流程生成 BAML 代码时使用 - 根据自然语言需求创建包含类型、函数、客户端、测试和框架集成的完整 .baml 文件。通过 MCP 查询官方 BoundaryML 存储库以获取实时模式。支持多模式输入（图像、音频）、Python/TypeScript/Ruby/Go、10+框架、50-70% 令牌优化、95%+ 编译成功。
description_en: "Use when generating BAML code for type-safe LLM extraction, classification, RAG, or agent workflows — create complete .baml files with types, functions, clients, tests, and framework integrations from natural language requirements. Query the official BoundaryML repository via MCP for live schemas. Supports multi-modal inputs (image, audio), Python/TypeScript/Ruby/Go, 10+ frameworks, 50-70% token optimization, 95%+ compile success."
description_ar: "استخدمه عند إنشاء كود BAML لاستخراج وتصنيف وRAG وسير عمل الوكلاء الآمن النوع لـ LLM — أنشئ ملفات .baml كاملة تحتوي على الأنواع والدوال والعملاء والاختبارات وتكامل الأطر بناءً على متطلبات اللغة الطبيعية. استعلم من مستودع BoundaryML الرسمي عبر MCP للحصول على المخطط المباشر. يدعم المدخلات متعددة الوسائط (صور، صوت)، و Python/TypeScript/Ruby/Go، وأكثر من 10 أطر، وتحسين الرموز بنسبة 50-70%، ونجاح ترجمة يزيد عن 95%."
description_ms: "Gunakan semasa menjana kod BAML untuk pengekstrakan LLM jenis selamat, pengelasan, RAG atau aliran ejen - cipta fail .baml lengkap yang mengandungi jenis, fungsi, klien, ujian dan integrasi rangka kerja berdasarkan keperluan bahasa semula jadi. Kuiri repositori rasmi BoundaryML melalui MCP untuk skema masa nyata. Menyokong input berbilang mod (imej, audio), Python/TypeScript/Ruby/Go, 10+ rangka kerja, pengoptimuman token 50-70%, kejayaan kompilasi 95%+."
description_vi: "Dùng khi tạo mã BAML cho trích xuất, phân loại, RAG hoặc quy trình tác nhân LLM an toàn kiểu - tạo tệp .baml hoàn chỉnh gồm kiểu, hàm, client, kiểm thử và tích hợp framework từ yêu cầu ngôn ngữ tự nhiên. Truy vấn kho chính thức BoundaryML qua MCP để lấy schema trực tiếp. Hỗ trợ đầu vào đa phương thức (hình ảnh, âm thanh), Python/TypeScript/Ruby/Go, hơn 10 framework, tối ưu token 50-70%, biên dịch thành công trên 95%."
license: "Apache-2.0"
compatibility: "Requires MCP servers: baml_Docs (required), baml_Examples (optional). Works offline with 80% functionality using cached patterns."
---

# BAML Code Generation

Generate type-safe LLM extraction code. Use when creating structured outputs, classification, RAG, or agent workflows.

## Golden Rules

- **NEVER edit `baml_client/`** - 100% generated, overwritten on every `baml-cli generate`; check `baml_src/generators.baml` for `output_type` (python, typescript, ruby, go)
- **ALWAYS edit `baml_src/`** - Source of truth for all BAML code
- **Run `baml-cli generate` after changes** - Regenerates typed client code for target language

## Philosophy (TL;DR)

- **Schema Is The Prompt** - Define data models first, compiler injects types
- **Types Over Strings** - Use enums/classes/unions, not string parsing
- **Fuzzy Parsing Is BAML's Job** - BAML extracts valid JSON from messy LLM output
- **Transpiler Not Library** - Write `.baml` → generate native code (Python/TypeScript/Ruby/Go), no runtime dependency
- **Test-Driven Prompting** - Use VS Code playground or `baml-cli test` to iterate

## Workflow

```
Analyze → Pattern Match (MCP) → Validate → Generate → Test → Deliver
         ↓ [IF ERRORS] Error Recovery (MCP) → Retry
```

## BAML Syntax

| Element | Example |
|---------|---------|
| Class | `class Invoice { total float @description("Amount") @assert(this > 0) @alias("amt") }` |
| Enum | `enum Category { Tech @alias("technology") @description("Tech sector"), Finance, Other }` |
| Function | `function Extract(text: string, img: image?) -> Invoice { client GPT5 prompt #"{{ text }} {{ img }} {{ ctx.output_format }}"# }` |
| Client | `client<llm> GPT5 { provider openai options { model gpt-5 } retry_policy Exponential }` |
| Fallback | `client<llm> Resilient { provider fallback options { strategy [FastModel, SlowModel] } }` |

## Types

- **Primitives**: `string`, `int`, `float`, `bool` | **Multimodal**: `image`, `audio`
- **Containers**: `Type[]` (array), `Type?` (optional), `map<string, Type>` (key-value)
- **Composite**: `Type1 | Type2` (union), nested classes
- **Annotations**: `@description("...")`, `@assert(condition)`, `@alias("json_name")`, `@check(name, condition)`

## Providers

`openai`, `anthropic`, `gemini`, `vertex`, `bedrock`, `ollama` + any OpenAI-compatible via `openai-generic`

## Pattern Categories

| Pattern | Use Case | Model | Framework Markers |
|---------|----------|-------|-------------------|
| Extraction | Unstructured → structured | GPT-5 | fastapi, next.js |
| Classification | Categorization | GPT-5-mini | any |
| RAG | Answers with citations | GPT-5 | langgraph |
| Agents | Multi-step reasoning | GPT-5 | langgraph |
| Vision | Image/audio data extraction | GPT-5-Vision | multimodal |

## Resilience

- **retry_policy**: `retry_policy Exp { max_retries 3 strategy { type exponential_backoff } }`
- **fallback client**: Chain models `[FastCheap, SlowReliable]` for cost/reliability tradeoff

## MCP Indicators

- Found patterns from baml-examples | Validated against BoundaryML/baml | Fixed errors using docs | MCP unavailable, using fallback

## Output Artifacts

1. **BAML Code** - Complete `.baml` files (types, functions, clients, retry_policy)
2. **Tests** - pytest/Jest with 100% function coverage
3. **Integration** - Framework-specific client code (LangGraph nodes, FastAPI endpoints, Next.js API routes)
4. **Metadata** - Pattern used, token count, cost estimate

## References

- [providers.md](references/providers.md) - OpenAI, Anthropic, Google, Ollama, Azure, Bedrock, openai-generic
- [types-and-schemas.md](references/types-and-schemas.md) - Full type system, classes, enums, unions, map, image, audio
- [validation.md](references/validation.md) - @assert, @check, @alias, block-level @@assert
- [patterns.md](references/patterns.md) - Pattern library with code examples
- [philosophy.md](references/philosophy.md) - BAML principles, golden rules
- [mcp-interface.md](references/mcp-interface.md) - Query workflow, caching
- [languages-python.md](references/languages-python.md) - Python/Pydantic, async
- [languages-typescript.md](references/languages-typescript.md) - TypeScript, React/Next.js
- [frameworks-langgraph.md](references/frameworks-langgraph.md) - LangGraph integration
