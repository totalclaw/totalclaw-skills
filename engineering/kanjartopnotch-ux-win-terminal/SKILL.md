---
name: win-terminal
description: |
  控制 Windows 终端在 Windows 上运行命令、脚本和管理进程。使 AI 代理能够执行 git、npm、pip、node 和任何 CLI 命令。当您需要运行终端命令、管理开发服务器、检查 git 状态、安装依赖项或自动化 Windows 命令行工作流程时使用。
description_en: "Control the Windows terminal to run commands, scripts, and manage processes on Windows. Enables AI agents to execute git, npm, pip, node, and any CLI command. Use when you need to run terminal commands, manage dev servers, check git status, install dependencies, or automate Windows command-line workflows."
description_ar: "التحكم في طرفية Windows لتشغيل الأوامر والنصوص البرمجية وإدارة العمليات على Windows. يمكّن وكيل الذكاء الاصطناعي من تنفيذ git وnpm وpip وnode وأي أمر CLI. يُستخدم عندما تحتاج إلى تشغيل أوامر الطرفية أو إدارة خوادم التطوير أو فحص حالة git أو تثبيت التبعيات أو أتمتة سير عمل سطر أوامر Windows."
description_ms: "Kawal terminal Windows untuk menjalankan arahan, skrip dan mengurus proses pada Windows. Membolehkan ejen AI melaksanakan git, npm, pip, node dan sebarang arahan CLI. Gunakan apabila anda perlu menjalankan arahan terminal, mengurus pelayan pembangunan, menyemak status git, memasang kebergantungan atau mengautomasikan Aliran Kerja baris arahan Windows."
description_vi: "Điều khiển terminal Windows để chạy lệnh, kịch bản và quản lý tiến trình trên Windows. Cho phép tác nhân AI thực thi git, npm, pip, node và bất kỳ lệnh CLI nào. Dùng khi bạn cần chạy lệnh terminal, quản lý máy chủ phát triển, kiểm tra trạng thái git, cài đặt phụ thuộc hoặc tự động hóa quy trình dòng lệnh Windows."

---

# Windows Terminal Control

A skill that enables AI agents to execute shell commands on Windows machines through PowerShell or Windows Terminal. Perfect for automating development workflows without context switching.

## Core Capabilities

- **Run Commands:** Execute any command-line tool or script (`git`, `npm`, `pip`, `node`, `python`, etc.)
- **Capture Output:** Read stdout and stderr from commands with proper encoding support
- **Timeout Protection:** Commands automatically timeout after 30 seconds (configurable) to prevent hangs
- **Working Directory Control:** Execute commands in specific project folders
- **Fallback Support:** Falls back to PowerShell if Windows Terminal is not installed

## Usage

### Basic Command Execution
```powershell
# Check git status
run-command.ps1 -Command "git status" -WorkingDirectory "C:\Users\kanja\projects\my-app"

# Install dependencies
run-command.ps1 -Command "npm install" -WorkingDirectory "C:\Users\kanja\projects\my-app" -TimeoutSeconds 60

# Run a dev server (non-blocking)
run-command.ps1 -Command "npm run dev" -WorkingDirectory "C:\Users\kanja\projects\my-app"
```

### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `Command` | string | required | The command to execute |
| `WorkingDirectory` | string | current directory | Directory to execute command in |
| `TimeoutSeconds` | int | 30 | Maximum time to wait for command |
| `NoGui` | switch | false | Force PowerShell instead of Windows Terminal |

## Security & Limitations

### What This Skill CAN Do
✅ Run standard CLI tools (git, npm, pip, python, node, etc.)  
✅ Execute PowerShell commands  
✅ Read command output and errors  
✅ Operate in any directory you have access to  
✅ Start background processes  
✅ Handle output up to 100KB  

### What This Skill CANNOT Do
❌ Run interactive commands (vim, nano, ssh, etc.)  
❌ Run commands requiring Administrator privileges without approval  
❌ Access other users' files or system directories outside your workspace  
❌ Run indefinitely (30-second default timeout)  
❌ Execute commands with dangerous patterns (sanitization blocks known attack vectors)  

### Security Safeguards
- **Input Sanitization:** Blocks known dangerous patterns (command injection attempts)
- **Timeout Protection:** Prevents hanging commands
- **No Interactive Mode:** Interactive tools are blocked to prevent hangs
- **User Permissions Only:** Operates with your standard Windows user permissions
- **Output Limits:** Large outputs (>100KB) are truncated to prevent memory issues

### Important Notes
- **Not a Sandbox:** Commands run with your actual user permissions. The skill trusts command input.
- **GUI Commands:** Commands that spawn GUI windows may behave unexpectedly
- **Network Commands:** Commands requiring network access may timeout if the network is slow
- **Windows Terminal vs PowerShell:** Prefers Windows Terminal if installed, falls back to PowerShell

## Prerequisites
- Windows 10/11
- PowerShell 5.1 or later
- Windows Terminal (optional, but recommended)
- PowerShell Execution Policy set to `RemoteSigned` (for script execution)

## Troubleshooting

### "Command timed out"
Increase the timeout: `run-command.ps1 -Command "slow-command" -TimeoutSeconds 120`

### "Interactive command detected"
Use non-interactive alternatives:
- Instead of `vim file.txt`, use `Get-Content file.txt`
- Instead of `ssh user@host`, use `ssh user@host "command"`

### "Access denied"
The command may require elevated privileges. OpenClaw will ask for approval if needed.

### "Windows Terminal not found"
The skill automatically falls back to PowerShell. Install Windows Terminal for better experience.

## Examples

```powershell
# Git workflow
run-command.ps1 -Command "git add ." -WorkingDirectory "C:\projects\my-app"
run-command.ps1 -Command "git commit -m 'Update'" -WorkingDirectory "C:\projects\my-app"

# Python development
run-command.ps1 -Command "pip install -r requirements.txt" -WorkingDirectory "C:\projects\my-app" -TimeoutSeconds 120
run-command.ps1 -Command "python manage.py migrate" -WorkingDirectory "C:\projects\my-app"

# Node.js development
run-command.ps1 -Command "npm run build" -WorkingDirectory "C:\projects\my-app" -TimeoutSeconds 60
run-command.ps1 -Command "npm test" -WorkingDirectory "C:\projects\my-app"

# File operations
run-command.ps1 -Command "Get-ChildItem -Recurse -Filter '*.py' | Select-Object Name" -WorkingDirectory "C:\projects\my-app"
```
