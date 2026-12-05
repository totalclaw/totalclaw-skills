---
name: rust-analyzer-lsp
description: Rust 语言服务器（rust-analyzer）为 .rs 文件提供代码智能和分析。在处理需要自动完成、转到定义、查找引用、错误检测或重构支持的 Rust 代码时使用。
description_en: "The Rust language server (rust-analyzer) provides code intelligence and analysis for .rs files. Use when working with Rust code that needs autocomplete, go to definition, find references, error detection, or refactoring support."
description_ar: "يوفر خادم لغة Rust (محلل الصدأ) معلومات حول الكود وتحليله لملفات .rs. يُستخدم عند العمل باستخدام كود Rust الذي يحتاج إلى الإكمال التلقائي، أو الانتقال إلى التعريف، أو البحث عن المراجع، أو اكتشاف الأخطاء، أو دعم إعادة البناء."
description_ms: "Pelayan bahasa Rust (rust-analyzer) menyediakan kecerdasan kod dan analisis untuk fail .rs. Gunakan apabila bekerja dengan kod Rust yang memerlukan autolengkap, pergi ke definisi, cari rujukan, pengesanan ralat atau sokongan pemfaktoran semula."
description_vi: "Máy chủ ngôn ngữ Rust (rust-analyzer) cung cấp trí tuệ mã và phân tích cho tệp .rs. Sử dụng khi xử lý mã Rust cần tự động hoàn thành, chuyển đến định nghĩa, tìm tham chiếu, phát hiện lỗi hoặc hỗ trợ tái cấu trúc."

---

# rust-analyzer LSP

Rust language server integration providing comprehensive code intelligence through rust-analyzer.

## Capabilities

- **Code intelligence**: Autocomplete, go-to-definition, find references
- **Error detection**: Real-time diagnostics for compilation errors
- **Refactoring**: Rename symbols, extract function/variable
- **Analysis**: Macro expansion, type hints, inlay hints
- **Supported extensions**: `.rs`

## Installation

### Via rustup (recommended)
```bash
rustup component add rust-analyzer
```

### Via Homebrew (macOS)
```bash
brew install rust-analyzer
```

### Via package manager (Linux)
```bash
# Ubuntu/Debian
sudo apt install rust-analyzer

# Arch Linux
sudo pacman -S rust-analyzer
```

### Manual download
Download pre-built binaries from the [releases page](https://github.com/rust-lang/rust-analyzer/releases).

Verify installation:
```bash
rust-analyzer --version
```

## Usage

The language server runs automatically in LSP-compatible editors. For manual operations:

### Format code
```bash
cargo fmt
```

### Run linter
```bash
cargo clippy
```

### Build and test
```bash
cargo build
cargo test
```

### Check without building
```bash
cargo check
```

## Configuration

Create `.rust-analyzer.json` in project root:

```json
{
  "checkOnSave": {
    "command": "clippy"
  },
  "inlayHints": {
    "typeHints": true,
    "parameterHints": true
  }
}
```

## Integration Pattern

When editing Rust code:
1. rust-analyzer provides real-time diagnostics
2. Run `cargo fmt` to format code
3. Use `cargo clippy` for linting
4. Run `cargo test` before committing

## Common Cargo Commands

- `cargo new <name>` - Create new project
- `cargo build` - Compile project
- `cargo run` - Build and run
- `cargo test` - Run tests
- `cargo check` - Fast compile check
- `cargo clippy` - Run linter
- `cargo fmt` - Format code
- `cargo doc --open` - Generate and open docs

## More Information

- [rust-analyzer Website](https://rust-analyzer.github.io/)
- [GitHub Repository](https://github.com/rust-lang/rust-analyzer)
- [Rust Official Documentation](https://doc.rust-lang.org/)
