---
name: near-tools
description: |
  NEAR 协议 CLI 安装和设置指南。在以下情况下使用：(1) 用户询问如何安装 NEAR CLI，(2) 用户需要帮助设置近 cli-rs，(3) 用户想要验证 NEAR CLI 安装，(4) 用户需要安装近 cli-rs，(5) 用户想要使用近 cli 在区块链上执行任何操作。代理在执行之前必须始终获取“附近”二进制文件的绝对路径。
description_en: >-
  NEAR Protocol CLI installation and setup guide. Use when: (1) the user asks how to install NEAR CLI, (2) the user needs help setting up near cli-rs, (3) the user wants to verify the NEAR CLI installation, (4) the user needs to install near cli-rs, (5) the user wants to use near cli to perform any operation on the blockchain. The agent must always obtain the absolute path of the "near" binary before execution.
description_ar: >-
  دليل تثبيت وإعداد بروتوكول NEAR CLI. استخدمه في الحالات التالية: (1) يسأل المستخدم عن كيفية تثبيت NEAR CLI، (2) يحتاج المستخدم إلى مساعدة في إعداد near cli-rs، (3) يريد المستخدم التحقق من تثبيت NEAR CLI، (4) يحتاج المستخدم إلى تثبيت near cli-rs، (5) يريد المستخدم استخدام near cli لتنفيذ أي عملية على سلسلة الكتل. يجب على الوكيل دائمًا الحصول على المسار المطلق لملف "near" الثنائي قبل التنفيذ.
description_ms: >-
  Panduan pemasangan dan Tetapan protokol NEAR CLI. Gunakan apabila: (1) pengguna bertanya cara memasang NEAR CLI, (2) pengguna memerlukan bantuan Tetapan near cli-rs, (3) pengguna ingin mengesahkan pemasangan NEAR CLI, (4) pengguna perlu memasang near cli-rs, (5) pengguna ingin menggunakan near cli untuk melakukan sebarang operasi pada rantaian blok. Ejen mesti sentiasa mendapatkan laluan mutlak binari "near" sebelum pelaksanaan.
description_vi: >-
  Hướng dẫn cài đặt và Cài đặt giao thức NEAR CLI. Sử dụng khi: (1) người dùng hỏi cách cài đặt NEAR CLI, (2) người dùng cần trợ giúp Cài đặt near cli-rs, (3) người dùng muốn xác minh cài đặt NEAR CLI, (4) người dùng cần cài đặt near cli-rs, (5) người dùng muốn thực hiện bất kỳ thao tác nào trên blockchain bằng near cli. Tác nhân phải luôn lấy đường dẫn tuyệt đối của tệp nhị phân "near" trước khi thực thi.

---

# NEAR Tools - NEAR CLI Installation & Setup

> **CRITICAL FOR AGENTS:** Before calling any `near` command, you **MUST** find the absolute path of the `near` binary (e.g., using `which near` or `whereis near`) and use that absolute path in your commands. This ensures consistency across different shell environments.

This skill provides comprehensive guidance for installing and setting up the NEAR Protocol CLI (near-cli-rs) on any platform.

## Installation Methods

Choose the installation method that works best for your system:

### Option 1: Shell Script (Linux, macOS, WSL)

**Best for:** Most Linux and macOS users

```bash
curl --proto '=https' --tlsv1.2 -LsSf https://github.com/near/near-cli-rs/releases/latest/download/near-cli-rs-installer.sh | sh
```

**if not add near to PATH:** 
find the near binary by `whereis near`

**Add to PATH:**

```bash
# Temporary (current session only)
export PATH="$HOME/.cargo/bin:$PATH"

# Permanent (add to your shell config)
echo 'export PATH="$HOME/.cargo/bin:$PATH"' >> ~/.bashrc  # For bash
echo 'export PATH="$HOME/.cargo/bin:$PATH"' >> ~/.zshrc   # For zsh
```

Reload your shell or run:
```bash
source ~/.bashrc   # or ~/.zshrc
```

### Option 2: npm/npx (Any Platform with Node.js)

**Best for:** JavaScript/TypeScript developers, Windows users

**Run directly without installation:**
```bash
npx near-cli-rs
```

**Install globally:**
```bash
npm install -g near-cli-rs
```

**Or add to package.json:**
```bash
npm install --save-dev near-cli-rs
```

Then use:
```bash
npx near-cli-rs
```

### Option 3: Windows Installer

**Best for:** Windows users without Node.js or Cargo

1. Visit: https://github.com/near/near-cli-rs/releases/latest
2. Download the Windows MSI installer (e.g., `near-cli-rs-installer-x64.msi`)
3. Double-click the installer and follow the wizard
4. The installer automatically adds NEAR CLI to your PATH

### Option 4: Cargo (Rust)

**Best for:** Rust developers, custom builds

**Prerequisites:** Install Rust first from https://rustup.rs/

**Install:**
```bash
cargo install near-cli-rs
```

**Or install latest from git:**
```bash
cargo install --git https://github.com/near/near-cli-rs
```

**Linux users may need:**
```bash
# Debian/Ubuntu
sudo apt install libudev-dev

# Fedora/Red Hat
sudo dnf install libudev-devel
```

## Verification

After installation, verify it's working:

```bash
near --version
```

Expected output:
```
near-cli-rs 0.23.6  # or newer version
```

**If the command is not found:**

1. Make sure the installation directory is in your PATH:
   ```bash
   echo $PATH | grep cargo  # Check if cargo/bin is in PATH
   ```

2. If not found, add it manually:
   ```bash
   export PATH="$HOME/.cargo/bin:$PATH"
   ```

3. Test again:
   ```bash
   near --version
   ```

## Configuration

### View Configuration Location

```bash
near --help
# Output will show where config is stored, typically:
# "near CLI configuration is stored in ~/.config/near-cli/config.toml"
```

### View Available Commands

```bash
near --help
```

Main command groups:
- **account** - Manage accounts (view, create, import, export)
- **tokens** - Manage token assets (NEAR, FT, NFT)
- **staking** - Manage staking (view, add, withdraw)
- **contract** - Manage smart contracts (deploy, call functions)
- **transaction** - Operate transactions
- **config** - Manage connections in config.toml

## First Steps

### View Your Account Summary

If you already have a NEAR account:

```bash
near account view-account-summary <your-account.near> network-config mainnet now
```

Example:
```bash
near account view-account-summary near network-config mainnet now
```

### Import an Existing Account

If you have a seed phrase or key:

```bash
near account import-account
```

Follow the interactive prompts to sign in.

### Create a New Account

If you don't have an account yet:

```bash
near account create-account
```

Follow the prompts to create a new account (requires existing account to fund it).

## Troubleshooting

### "near: command not found"

**Cause:** NEAR CLI is not in your PATH

**Solution:**
```bash
# For shell script installation
export PATH="$HOME/.cargo/bin:$PATH"

# For npm global installation
export PATH="$(npm config get prefix)/bin:$PATH"

# Make it permanent by adding to ~/.bashrc or ~/.zshrc
```

### "Permission denied" when running installer

**Cause:** Lack of execute permissions

**Solution:**
```bash
chmod +x near-cli-rs-installer.sh
./near-cli-rs-installer.sh
```

### "near-cli-rs-installer.sh: No such file"

**Cause:** Download didn't work or file name changed

**Solution:**
```bash
# Check the releases page manually
curl -s https://api.github.com/repos/near/near-cli-rs/releases/latest | grep "browser_download_url" | grep "installer.sh"
```

### Installation hangs or is slow

**Cause:** Network issues or slow connection

**Solution:**
```bash
# Use a longer timeout with curl
curl --proto '=https' --tlsv1.2 -LsSf --connect-timeout 30 --max-time 300 https://github.com/near/near-cli-rs/releases/latest/download/near-cli-rs-installer.sh | sh
```

## Version Information

- **Latest stable version:** 0.23.6 (as of documentation date)
- **Check for updates:** Visit https://github.com/near/near-cli-rs/releases
- **Update:** Re-run the installation command with the desired version

## Additional Resources

- **Official GitHub:** https://github.com/near/near-cli-rs
- **NEAR Protocol Docs:** https://docs.near.org/
- **NEAR Stack Overflow:** https://stackoverflow.com/questions/tagged/nearprotocol
- **NEAR Discord:** https://discord.gg/near

## Quick Reference

```bash
# Install (Shell script)
curl --proto '=https' --tlsv1.2 -LsSf https://github.com/near/near-cli-rs/releases/latest/download/near-cli-rs-installer.sh | sh

# Install (npx)
npx near-cli-rs

# Verify installation
near --version

# View account
near account view-account-summary <account-id> network-config mainnet now

# Import account
near account import-account

# Help
near --help
near account --help
near tokens --help
```
