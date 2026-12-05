---
name: codebuddy-cli
description: |
  CodeBuddy Code CLI 安装、配置和使用指南。 CodeBuddy Code是腾讯基于人工智能的CLI编程助手，支持自然语言驱动开发。
  - 强制触发：CodeBuddy、codebuddy、AI CLI、腾讯AI编码、@tencent-ai/codebuddy-code、终端AI助手
  - 在以下情况下使用：安装 CodeBuddy CLI、配置 CodeBuddy、使用 CodeBuddy 命令、排除 CodeBuddy 问题
description_en: "CodeBuddy Code CLI installation, configuration, and usage guide. CodeBuddy Code is Tencent's AI-based CLI programming assistant that supports natural language-driven development. - Mandatory triggers: CodeBuddy, codebuddy, AI CLI, Tencent AI coding, @tencent-ai/codebuddy-code, terminal AI assistant - Use when: installing CodeBuddy CLI, configuring CodeBuddy, using CodeBuddy commands, troubleshooting CodeBuddy issues"
description_ar: "دليل تثبيت CodeBuddy Code CLI وإعداده واستخدامه. CodeBuddy Code هو مساعد برمجة CLI من Tencent قائم على الذكاء الاصطناعي، ويدعم التطوير المدفوع باللغة الطبيعية. - التفعيل الإلزامي: CodeBuddy، codebuddy، AI CLI، الترميز بالذكاء الاصطناعي من Tencent، @tencent-ai/codebuddy-code، مساعد الطرفية بالذكاء الاصطناعي - استخدمه في الحالات التالية: تثبيت CodeBuddy CLI، إعداد CodeBuddy، استخدام أوامر CodeBuddy، استكشاف مشكلات CodeBuddy وإصلاحها"
description_ms: "Panduan pemasangan, konfigurasi dan penggunaan CodeBuddy Code CLI. CodeBuddy Code ialah pembantu pengaturcaraan CLI berasaskan kecerdasan buatan Tencent yang menyokong pembangunan dipacu bahasa semula jadi. - Pencetus wajib: CodeBuddy, codebuddy, AI CLI, pengekodan AI Tencent, @tencent-ai/codebuddy-code, pembantu AI terminal - Digunakan dalam situasi berikut: memasang CodeBuddy CLI, mengkonfigurasi CodeBuddy, menggunakan arahan CodeBuddy, menyelesaikan masalah CodeBuddy"
description_vi: "Hướng dẫn cài đặt, cấu hình và sử dụng CodeBuddy Code CLI. CodeBuddy Code là trợ lý lập trình CLI dựa trên trí tuệ nhân tạo của Tencent, hỗ trợ phát triển điều khiển bằng ngôn ngữ tự nhiên. - Kích hoạt bắt buộc: CodeBuddy, codebuddy, AI CLI, mã hóa AI Tencent, @tencent-ai/codebuddy-code, trợ lý AI đầu cuối - Sử dụng trong các trường hợp sau: cài đặt CodeBuddy CLI, cấu hình CodeBuddy, sử dụng lệnh CodeBuddy, khắc phục sự cố CodeBuddy"

---

# CodeBuddy CLI Skill

AI-powered terminal programming assistant from Tencent.

## Installation

```bash
# Check prerequisites
node -v  # Requires Node.js 18+
npm -v

# Install globally
npm install -g @tencent-ai/codebuddy-code

# Verify
codebuddy --version
```

## Quick Start

1. Navigate to project directory
2. Run `codebuddy` to start interactive session
3. Choose login method:
   - **Google/GitHub**: International version (Gemini, GPT models)
   - **WeChat (微信)**: China version (DeepSeek models)

## CLI Arguments

| Argument | Description |
|----------|-------------|
| `codebuddy "<prompt>"` | Execute single task |
| `-y` / `--dangerously-skip-permissions` | Skip permission confirmations (sandbox only) |
| `-p` / `--print` | Single execution mode (requires `-y` for file ops) |
| `--permission-mode <mode>` | `acceptEdits`, `bypassPermissions`, `default`, `plan` |
| `--version` | Show version |

### Examples

```bash
# Interactive mode
codebuddy

# Single task
codebuddy "帮我优化这个函数的性能"
codebuddy "生成这个 API 的单元测试"
codebuddy "检查这次提交的代码质量"

# Skip permissions (sandbox only)
codebuddy -p "Review code quality" -y
```

## Slash Commands

| Command | Description |
|---------|-------------|
| `/help` | Display available commands |
| `/status` | Show account info and current model |
| `/login` | Switch accounts |
| `/logout` | Sign out |
| `/clear` | Reset conversation history |
| `/exit` | End session |
| `/config` | Open configuration |
| `/doctor` | Diagnose issues |
| `/cost` | Token usage statistics |
| `/init` | Generate CODEBUDDY.md project guide |
| `/memory` | Edit project memory files |

Type `?` during session for keyboard shortcuts.

## Custom Commands

Create `.md` files in:
- **Project**: `.codebuddy/commands/`
- **Global**: `~/.codebuddy/commands/`

## Update

```bash
npm install -g @tencent-ai/codebuddy-code
```

## Security Notes

`--dangerously-skip-permissions` risks: file deletion, scope creep, data loss. **Never use in production.**
