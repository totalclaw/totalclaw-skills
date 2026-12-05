---
name: typescript-lsp
description: |
  TypeScript 语言服务器为 .ts、.tsx、.js、.jsx、.mts、.cts、.mjs、.cjs 文件提供类型检查、代码智能和 LSP 诊断。在处理需要类型检查、自动完成、错误检测、重构支持或代码导航的 TypeScript 或 JavaScript 代码时使用。
description_en: "TypeScript language server providing type checking, code intelligence, and LSP diagnostics for .ts, .tsx, .js, .jsx, .mts, .cts, .mjs, .cjs files. Use when working with TypeScript or JavaScript code that needs type checking, autocompletion, error detection, refactoring support, or code navigation."
description_ar: "خادم لغة TypeScript يوفّر فحص الأنواع والذكاء البرمجي وتشخيصات LSP لملفات .ts و.tsx و.js و.jsx و.mts و.cts و.mjs و.cjs. يُستخدم عند التعامل مع شيفرة TypeScript أو JavaScript تحتاج إلى فحص الأنواع أو الإكمال التلقائي أو اكتشاف الأخطاء أو دعم إعادة الهيكلة أو التنقل في الشيفرة."
description_ms: "Pelayan bahasa TypeScript menyediakan pemeriksaan jenis, kecerdasan kod dan diagnostik LSP untuk fail .ts, .tsx, .js, .jsx, .mts, .cts, .mjs, .cjs. Gunakan apabila bekerja dengan kod TypeScript atau JavaScript yang memerlukan pemeriksaan jenis, autolengkap, pengesanan ralat, sokongan pemfaktoran semula atau navigasi kod."
description_vi: "Máy chủ ngôn ngữ TypeScript cung cấp kiểm tra kiểu, trí tuệ mã và chẩn đoán LSP cho các tệp .ts, .tsx, .js, .jsx, .mts, .cts, .mjs, .cjs. Dùng khi làm việc với mã TypeScript hoặc JavaScript cần kiểm tra kiểu, tự động hoàn thành, phát hiện lỗi, hỗ trợ tái cấu trúc hoặc điều hướng mã."

---

# TypeScript LSP

TypeScript/JavaScript language server integration providing comprehensive code intelligence through typescript-language-server.

## Capabilities

- **Type checking**: Static analysis of TypeScript and JavaScript types
- **Code intelligence**: Autocomplete, go-to-definition, find references, rename symbols
- **Error detection**: Real-time diagnostics for type errors, syntax issues, and semantic problems
- **Refactoring**: Extract function/variable, organize imports, quick fixes
- **Supported extensions**: `.ts`, `.tsx`, `.js`, `.jsx`, `.mts`, `.cts`, `.mjs`, `.cjs`

## Installation

Install TypeScript language server and TypeScript compiler:

```bash
npm install -g typescript-language-server typescript
```

Or with yarn:
```bash
yarn global add typescript-language-server typescript
```

Verify installation:
```bash
typescript-language-server --version
tsc --version
```

## Usage

The language server runs automatically in LSP-compatible editors. For manual type checking:

```bash
tsc --noEmit  # Type check without generating output files
```

Compile TypeScript files:

```bash
tsc src/index.ts
```

Watch mode for continuous type checking:

```bash
tsc --watch --noEmit
```

## Configuration

Create `tsconfig.json` in project root:

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "ESNext",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "moduleResolution": "node"
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

## Integration Pattern

When editing TypeScript/JavaScript code:
1. Run `tsc --noEmit` after significant changes
2. Address type errors before committing
3. Use `tsc --watch` during active development
4. Leverage quick fixes for common issues

## Common Flags

- `--noEmit`: Type check only, no output files
- `--strict`: Enable all strict type checking options
- `--watch`: Watch mode for continuous compilation
- `--project <path>`: Specify tsconfig.json location
- `--pretty`: Stylize errors and messages

## More Information

- [typescript-language-server on npm](https://www.npmjs.com/package/typescript-language-server)
- [GitHub Repository](https://github.com/typescript-language-server/typescript-language-server)
- [TypeScript Official Documentation](https://www.typescriptlang.org/docs/)
- [TypeScript Compiler Options](https://www.typescriptlang.org/tsconfig)
