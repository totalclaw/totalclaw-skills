---
name: clangd-lsp
description: C/C++ 语言服务器 (clangd) 为 .c、.h、.cpp、.cc、.cxx、.hpp、.hxx 文件提供代码智能、诊断和格式化。在处理需要自动完成、转到定义、查找引用、错误检测或重构支持的 C 或 C++ 代码时使用。
description_en: "The C/C++ language server (clangd) provides code intelligence, diagnostics, and formatting for .c, .h, .cpp, .cc, .cxx, .hpp, .hxx files. Use when working with C or C++ code that requires autocomplete, go to definition, find references, error detection, or refactoring support."
description_ar: "يوفر خادم لغة C/C++ (clangd) معلومات حول التعليمات البرمجية والتشخيصات والتنسيق لملفات .c و.h و.cpp و.cc و.cxx و.hpp و.hxx. يُستخدم عند العمل باستخدام كود C أو C++ الذي يتطلب الإكمال التلقائي، أو الانتقال إلى التعريف، أو البحث عن المراجع، أو اكتشاف الأخطاء، أو دعم إعادة البناء."
description_ms: "Pelayan bahasa C/C++ (clangd) menyediakan kecerdasan kod, diagnostik dan pemformatan untuk fail .c, .h, .cpp, .cc, .cxx, .hpp, .hxx. Gunakan apabila mengendalikan kod C atau C++ yang memerlukan autolengkap, pergi ke definisi, cari rujukan, pengesanan ralat atau sokongan pemfaktoran semula."
description_vi: "Máy chủ ngôn ngữ C/C++ (clangd) cung cấp trí tuệ mã, chẩn đoán và định dạng cho các tệp .c, .h, .cpp, .cc, .cxx, .hpp, .hxx. Sử dụng khi xử lý mã C hoặc C++ cần hỗ trợ tự động hoàn thành, chuyển đến định nghĩa, tìm tham chiếu, phát hiện lỗi hoặc tái cấu trúc."

---

# clangd LSP

C/C++ language server integration providing comprehensive code intelligence through clangd (part of LLVM).

## Capabilities

- **Code intelligence**: Autocomplete, go-to-definition, find references
- **Error detection**: Real-time diagnostics for compilation errors
- **Formatting**: Code formatting with clang-format
- **Refactoring**: Rename symbols, extract function
- **Supported extensions**: `.c`, `.h`, `.cpp`, `.cc`, `.cxx`, `.hpp`, `.hxx`, `.C`, `.H`

## Installation

### Via Homebrew (macOS)
```bash
brew install llvm
# Add to PATH
export PATH="/opt/homebrew/opt/llvm/bin:$PATH"
```

### Via package manager (Linux)
```bash
# Ubuntu/Debian
sudo apt install clangd

# Fedora
sudo dnf install clang-tools-extra

# Arch Linux
sudo pacman -S clang
```

### Windows
```bash
winget install LLVM.LLVM
```

Or download from [LLVM releases](https://github.com/llvm/llvm-project/releases).

Verify installation:
```bash
clangd --version
```

## Usage

The language server runs automatically in LSP-compatible editors. For manual operations:

### Compile
```bash
gcc file.c -o output      # C
g++ file.cpp -o output    # C++
clang file.c -o output    # with clang
```

### Format code
```bash
clang-format -i file.cpp
```

### Static analysis
```bash
clang-tidy file.cpp -- -std=c++17
```

## Configuration

Create `.clangd` in project root:

```yaml
CompileFlags:
  Add: [-std=c++17, -Wall, -Wextra]
  Remove: [-W*]
Diagnostics:
  UnusedIncludes: Strict
  MissingIncludes: Strict
```

Or `compile_commands.json` for complex projects:
```bash
cmake -DCMAKE_EXPORT_COMPILE_COMMANDS=ON .
# or
bear -- make
```

## Integration Pattern

When editing C/C++ code:
1. clangd uses `compile_commands.json` for project understanding
2. Run `clang-format` to format code
3. Use `clang-tidy` for static analysis
4. Compile with warnings enabled (`-Wall -Wextra`)

## Common Flags

**Compile flags:**
- `-std=c++17` - C++17 standard
- `-Wall -Wextra` - Enable warnings
- `-O2` - Optimization level
- `-g` - Debug symbols
- `-I<path>` - Include path
- `-L<path>` - Library path

**clang-tidy checks:**
```bash
clang-tidy file.cpp --checks='*' --
clang-tidy file.cpp --fix --  # Auto-fix
```

## More Information

- [clangd Website](https://clangd.llvm.org/)
- [Getting Started Guide](https://clangd.llvm.org/installation)
- [LLVM Project](https://llvm.org/)
