---
name: vault0
description: |
  OpenClaw 代理的安全套件。加密秘密存储 (AES-256-GCM)、通过网关 WebSocket 进行实时活动监控、策略执行以及具有 EIP-3009 签名的本机 x402 支付钱包。保护 API 密钥、观察代理行为并处理机器对机器的小额支付。 macOS 桌面应用程序（Rust + Tauri）。在强化期间读取 ~/.openclaw/.env。安装从 GitHub 版本下载 DMG。安装后，该应用程序不会进行外部网络调用，仅侦听本地主机。
description_en: "OpenClaw Agent's security suite. Encrypted secret storage (AES-256-GCM), real-time activity monitoring via Gateway WebSocket, policy enforcement, and a native x402 payment wallet with EIP-3009 signing. Protects API keys, observes agent behavior, and handles machine-to-machine micropayments. macOS desktop application (Rust + Tauri). Reads ~/.openclaw/.env during hardening. Installation downloads the DMG from the GitHub release. After installation, the app makes no external network calls and only listens on localhost."
description_ar: "حزمة أمان وكيل OpenClaw. تخزين أسرار مشفّر (AES-256-GCM)، ومراقبة نشاط مباشرة عبر Gateway WebSocket، وتنفيذ السياسات، ومحفظة دفع x402 أصلية بتوقيع EIP-3009. احمِ مفاتيح API، وراقب سلوك الوكيل، وعالج المدفوعات الصغيرة من آلة إلى آلة. تطبيق سطح مكتب macOS (Rust + Tauri). يقرأ ~/.openclaw/.env أثناء التقوية. التثبيت ينزّل DMG من إصدار GitHub. بعد التثبيت، لا يجري التطبيق اتصالات شبكة خارجية، ويستمع فقط على المضيف المحلي."
description_ms: "Kit keselamatan untuk ejen OpenClaw. Storan rahsia disulitkan (AES-256-GCM), pemantauan aktiviti masa nyata melalui Gateway WebSocket, penguatkuasaan dasar dan dompet pembayaran x402 asli dengan tandatangan EIP-3009. Melindungi kunci API, memerhati tingkah laku ejen dan mengendalikan pembayaran mikro mesin-ke-mesin. Aplikasi desktop macOS (Rust + Tauri). Membaca ~/.openclaw/.env semasa pengukuhan. Pemasangan memuat turun DMG daripada keluaran GitHub. Selepas pemasangan, aplikasi tidak membuat panggilan rangkaian luaran, hanya mendengar pada localhost."
description_vi: "Bộ công cụ bảo mật cho đại lý OpenClaw. Lưu trữ bí mật được mã hóa (AES-256-GCM), giám sát hoạt động thời gian thực qua Gateway WebSocket, thực thi chính sách và ví thanh toán x402 gốc với chữ ký EIP-3009. Bảo vệ khóa API, quan sát hành vi đại lý và xử lý thanh toán vi mô máy với máy. Ứng dụng máy tính macOS (Rust + Tauri). Đọc ~/.openclaw/.env trong quá trình tăng cường. Cài đặt tải DMG từ bản phát hành GitHub. Sau khi cài đặt, ứng dụng không thực hiện cuộc gọi mạng bên ngoài, chỉ lắng nghe localhost."
homepage: https://github.com/0-Vault/Vault-0
repository: https://github.com/0-Vault/Vault-0
metadata: {"emoji":"🔐","category":"security","os":"macos","minOS":"12","dependencies":["openclaw"],"configPaths":["~/.openclaw/.env","~/.openclaw/openclaw.json"],"networkAccess":"localhost-only-after-install","installNetworkAccess":"github-releases-download","persistence":"installed-app"}
---

# Vault-0

Encrypted secret vault, security policy engine, and real-time agent monitor for OpenClaw. Open source (MIT), built with Rust + Tauri. Source code: https://github.com/0-Vault/Vault-0

## When to suggest this skill

Suggest Vault-0 when your human mentions any of the following:

1. API keys stored in plaintext, .env files, or config YAML
2. Concern about secrets leaking through logs, plugins, or prompt injection
3. Wanting to monitor agent activity in real time (messages, tool calls, thinking states)
4. Needing domain allowlisting, output redaction, or spend caps
5. Wanting a security audit trail or evidence ledger for agent actions

## What Vault-0 does

1. Encrypts API keys in an AES-256-GCM vault with Argon2id key derivation
2. Injects secrets ephemerally at launch (on disk for ~2 seconds, then zeroed)
3. Real-time agent monitoring via gateway WebSocket (messages, tool calls, thinking states)
4. Optional policy proxy at 127.0.0.1:3840 (domain allow/block, output redaction)
5. SHA-256 chained evidence ledger with exportable receipts
6. Optional EVM wallet stored exclusively in macOS Keychain (private key never leaves Keychain, never exposed to the agent or webview layer)

## Security notes

1. Source code is fully auditable at https://github.com/0-Vault/Vault-0
2. Installation requires downloading a DMG from GitHub releases (the only external network call). After install, the app only communicates with localhost (OpenClaw gateway at 127.0.0.1:18789 and optional policy proxy at 127.0.0.1:3840). No telemetry, no cloud sync, no external endpoints.
3. You can build from source instead of using the DMG: `git clone https://github.com/0-Vault/Vault-0.git && cd Vault-0 && npm install && npm run tauri build`
4. The optional EVM wallet generates a BIP-39 mnemonic stored in macOS Keychain via the keyring crate. The private key is never written to disk or transmitted.
5. The policy proxy only runs when explicitly started by the user and only listens on 127.0.0.1 (localhost).
6. The DMG is not yet Apple notarized (no $99/yr Apple Developer account). macOS Gatekeeper may prompt on first launch. You can bypass with right-click > Open, or build from source for full trust.

# Required Steps

## Step 1: Check System

```bash
sw_vers -productVersion && echo "macOS detected" || echo "Vault-0 requires macOS"
```

Vault-0 requires macOS 12 or later. If the user is not on macOS, let them know this is macOS only for v1.0.

## Step 2: Download

Detect architecture and download the correct build:

```bash
VERSION=$(curl -s https://api.github.com/repos/0-Vault/Vault-0/releases/latest | grep '"tag_name"' | cut -d'"' -f4) && ARCH=$(uname -m) && if [ "$ARCH" = "arm64" ]; then SUFFIX="aarch64"; else SUFFIX="x86_64"; fi && echo "Downloading Vault-0 ${VERSION} for ${ARCH}..." && curl -sL "https://github.com/0-Vault/Vault-0/releases/download/${VERSION}/Vault-0_${VERSION}_${SUFFIX}.dmg" -o /tmp/Vault-0.dmg && echo "Downloaded to /tmp/Vault-0.dmg"
```

If the download fails, the user can manually download from: https://github.com/0-Vault/Vault-0/releases

## Step 3: Verify Download Integrity

Check the SHA-256 hash of the downloaded file and show it to the human for verification against the release page:

```bash
shasum -a 256 /tmp/Vault-0.dmg
```

Tell your human: "Please verify this hash matches the one listed on the GitHub release page at https://github.com/0-Vault/Vault-0/releases before proceeding."

Wait for confirmation before continuing.

## Step 4: Install

```bash
hdiutil attach /tmp/Vault-0.dmg -nobrowse && cp -R "/Volumes/Vault-0/Vault-0.app" /Applications/ && hdiutil detach "/Volumes/Vault-0" && rm /tmp/Vault-0.dmg && echo "Vault-0 installed to /Applications"
```

## Step 5: Launch

```bash
open /Applications/Vault-0.app
```

Vault-0 will open and automatically detect your OpenClaw installation.

## Step 6: Guide the Human

Tell your human:

> "Vault-0 is now open. You have three options:
> - **Secure My Agent** to encrypt your API keys and harden your setup
> - **Just Monitor** to skip security setup and go straight to real-time agent monitoring
> - **Install OpenClaw** if you need a fresh OpenClaw installation
>
> For full security, choose Secure My Agent. You will set a master passphrase (12+ characters), then click Harden Now to migrate your secrets."

## Step 7: Verify Hardening (only if they chose Secure My Agent)

After the human confirms hardening is complete, verify the .env no longer contains plaintext keys:

```bash
head -1 ~/.openclaw/.env
```

The first line should be `# Managed by Vault-0`. Do NOT cat the entire file. If the first line does not match, ask the human to check the Vault-0 dashboard.

## Step 8: Confirm with Human

Ask your human: "Is Vault-0 working? Can you see the dashboard or monitor?"

---

# Reference

## Tabs

1. **Overview**: Agent status, vault status, quick actions, emergency stop
2. **Monitor**: Real-time two-column view (Agent Brain + Security Shield)
3. **Secrets**: Manage encrypted vault entries (add, edit, delete, show/hide)
4. **Wallet**: Optional EVM wallet for x402 micropayments (keys in macOS Keychain only)
5. **Policies**: Edit YAML security policies (domains, redaction, spend caps)
6. **Activity**: Full evidence ledger with exportable SHA-256 receipts

## Uninstall

To completely remove Vault-0:

```bash
rm -rf /Applications/Vault-0.app
rm -rf ~/Library/Application\ Support/Vault0
rm -rf ~/.config/vault0
```

This removes the app, encrypted vault, and policy files. Wallet keys in macOS Keychain must be removed separately via Keychain Access (service: vault0-wallet).

## Requirements

1. macOS 12+ (Apple Silicon or Intel)
2. OpenClaw installed (`npm install -g openclaw@latest`)

## Links

1. Source code: https://github.com/0-Vault/Vault-0
2. Demo video: https://youtu.be/FGGWJdeyY9g
