---
name: lightning-security-module
description: 设置一个 lnd 远程签名者容器，该容器与代理分开保存私钥。为仅监视的 litd 节点导出凭证包（帐户 JSON、TLS 证书、管理杏仁饼）。 Docker 容器优先，本机后备。在对来自 AI 代理的私钥材料进行防火墙处理时使用。
description_en: "Set up an lnd remote signer container that holds private keys separate from the agent. Export the credentials package (account JSON, TLS certificate, admin macaroons) for monitoring-only litd nodes. Docker containers take priority, local fallback. Used when firewalling private key material from the AI ​​agent."
description_ar: "الإعدادات حاوية الموقع عن بعد التي تحتوي على مفاتيح خاصة منفصلة عن الوكيل. قم بتصدير حزمة بيانات الاعتماد (الحساب JSON، شهادة TLS، معكرونات المسؤول) للعقد المضاءة للمراقبة فقط. تأخذ حاويات Docker الأولوية، والنسخ الاحتياطي المحلي. يُستخدم عند عمل جدار الحماية لمواد المفتاح الخاص من وكيل الذكاء الاصطناعي."
description_ms: "Tetapan bekas penandatangan jauh lnd yang menyimpan kunci peribadi secara berasingan daripada ejen. Eksport pakej kelayakan untuk nod litd pemantauan sahaja (akaun JSON, sijil TLS, makarun admin). Bekas Docker diutamakan, sandaran asli. Gunakan semasa menyekat bahan kunci peribadi daripada ejen AI."
description_vi: "Cài đặt một vùng chứa trình ký từ xa lnd, vùng chứa này lưu khóa riêng tách biệt với tác nhân. Xuất gói thông tin xác thực (tài khoản JSON, chứng chỉ TLS, macaroon quản trị) cho nút litd chỉ giám sát. Ưu tiên vùng chứa Docker, dự phòng cục bộ. Dùng khi tường lửa bảo vệ tài liệu khóa riêng khỏi tác nhân AI."

---

# Lightning Security Module (Remote Signer)

Set up an lnd remote signer container that holds private keys on a separate,
secured machine. The signer never routes payments or opens channels — it only
holds keys and signs when asked by a watch-only litd node.

## Architecture

```
Agent Machine                     Signer Machine (secure)
┌─────────────────┐              ┌─────────────────────┐
│  litd (watch-only)│◄──gRPC───►│  lnd (signer)        │
│  - neutrino      │             │  - holds seed         │
│  - manages chans │             │  - signs commitments  │
│  - routes pmts   │             │  - signs on-chain txs │
│  - NO key material│            │  - no p2p networking   │
└─────────────────┘              └─────────────────────┘
```

The watch-only node handles all networking and channel management. The signer
node holds the seed and performs cryptographic signing. Even if the agent machine
is fully compromised, the attacker cannot extract private keys.

See [references/architecture.md](references/architecture.md) for the full
architecture explainer.

## Quick Start (Container — Recommended)

### On the Signer Machine

```bash
# 1. Install lnd signer image
skills/lightning-security-module/scripts/install.sh

# 2. Start signer container
skills/lightning-security-module/scripts/start-signer.sh

# 3. Set up signer wallet and export credentials
skills/lightning-security-module/scripts/setup-signer.sh

# 4. Copy the credentials bundle to the agent machine
#    The setup script prints the bundle path and base64 string.
```

### On the Agent Machine

```bash
# 5. Import credentials bundle
skills/lnd/scripts/import-credentials.sh --bundle <credentials-bundle>

# 6. Start litd in watch-only mode
skills/lnd/scripts/start-lnd.sh --watchonly

# 7. Create watch-only wallet
skills/lnd/scripts/create-wallet.sh

# 8. Check status
skills/lnd/scripts/lncli.sh getinfo
```

### Two-Container Local Setup

For testing both on the same machine:

```bash
# Start litd + signer together
skills/lnd/scripts/start-lnd.sh --watchonly

# Set up signer wallet
skills/lightning-security-module/scripts/setup-signer.sh --container litd-signer

# Import credentials and create watch-only wallet
skills/lnd/scripts/import-credentials.sh --bundle ~/.lnget/signer/credentials-bundle
skills/lnd/scripts/create-wallet.sh --container litd
```

## Installation

Default: pulls the lnd Docker image for the signer.

```bash
skills/lightning-security-module/scripts/install.sh
```

This pulls `lightninglabs/lnd:v0.20.0-beta` from Docker Hub. The signer only
needs plain lnd (not litd) since it only holds keys and signs.

### Build from Source (Fallback)

```bash
skills/lightning-security-module/scripts/install.sh --source
```

## Native Mode

For running the signer without Docker:

```bash
# Set up signer natively
skills/lightning-security-module/scripts/setup-signer.sh --native

# Start signer natively
skills/lightning-security-module/scripts/start-signer.sh --native

# Stop signer natively
skills/lightning-security-module/scripts/stop-signer.sh --native
```

## Remote Nodes

Export credentials from a remote signer:

```bash
skills/lightning-security-module/scripts/export-credentials.sh \
    --rpcserver signer-host:10012 \
    --tlscertpath ~/signer-tls.cert \
    --macaroonpath ~/signer-admin.macaroon
```

## Credential Bundle Format

The exported bundle (`~/.lnget/signer/credentials-bundle/`) contains:

| File | Purpose |
|------|---------|
| `accounts.json` | Account xpubs for watch-only wallet import |
| `tls.cert` | Signer's TLS certificate for authenticated gRPC |
| `admin.macaroon` | Signer's admin macaroon for RPC authentication |

The bundle is also available as a single base64-encoded tar.gz file
(`credentials-bundle.tar.gz.b64`) for easy copy-paste transfer between machines.

## Scripts

| Script | Purpose |
|--------|---------|
| `install.sh` | Pull lnd signer image (or build from source) |
| `docker-start.sh` | Start signer container |
| `docker-stop.sh` | Stop signer container |
| `setup-signer.sh` | Create signer wallet and export credentials |
| `start-signer.sh` | Start signer (delegates to Docker by default) |
| `stop-signer.sh` | Stop signer (delegates to Docker by default) |
| `export-credentials.sh` | Re-export credentials from running signer |

## Managing the Signer

### Start

```bash
# Docker (default)
skills/lightning-security-module/scripts/start-signer.sh

# With network override
skills/lightning-security-module/scripts/start-signer.sh --network mainnet
```

### Stop

```bash
# Docker stop (preserve data)
skills/lightning-security-module/scripts/stop-signer.sh

# Docker stop + remove volumes
skills/lightning-security-module/scripts/stop-signer.sh --clean
```

### Re-export Credentials

If TLS certificates or macaroons have been regenerated:

```bash
skills/lightning-security-module/scripts/export-credentials.sh
```

## Configuration

### Container Config

The signer compose template is at
`skills/lightning-security-module/templates/docker-compose-signer.yml`. Config
is passed via command-line arguments.

### Native Config

The native signer config template is at
`skills/lightning-security-module/templates/signer-lnd.conf.template`. Key
differences from a standard lnd node:

- **No P2P listening** (`--listen=`) — signer doesn't route
- **RPC on 0.0.0.0:10012** — accepts connections from watch-only node
- **REST on localhost:10013** — local only, for wallet creation
- **TLS extra IP 0.0.0.0** — watch-only on a different machine can connect
- **No autopilot, no routing fees** — signer is signing-only

## Security Model

**What stays on the signer:**
- 24-word seed mnemonic
- All private keys (funding, revocation, HTLC)
- Wallet database with key material

**What gets exported:**
- Account xpubs (public keys only — cannot spend)
- TLS certificate (for authenticated connection)
- Admin macaroon (for RPC auth — scope down for production)

**Threat model:**
- Compromised agent machine cannot sign transactions or extract keys
- Attacker with agent access can see balances and channel state but not spend
- Signer machine should have minimal attack surface

**Production hardening:**
- Replace admin macaroon with a signer-only macaroon (see `macaroon-bakery`)
- Restrict signer RPC to specific IP addresses via firewall
- Run signer on dedicated hardware or a hardened VM
- Use Lightning Node Connect (LNC) via `lightning-mcp-server` for read-only agent access

## Macaroon Bakery for Signer

For production, bake a signing-only macaroon:

```bash
skills/macaroon-bakery/scripts/bake.sh --role signer-only \
    --container litd-signer --rpc-port 10012
```

Then re-export the credentials bundle with the scoped macaroon.

## Container & Ports

| Container | Purpose | Ports |
|-----------|---------|-------|
| `litd-signer` | Remote signer (lnd) | 10012, 10013 |

| Port  | Service | Interface | Description |
|-------|---------|-----------|-------------|
| 10012 | gRPC | 0.0.0.0 | Signer RPC (watch-only connects here) |
| 10013 | REST | 0.0.0.0 | REST for wallet creation |

## File Locations

| Path | Purpose |
|------|---------|
| `~/.lnget/signer/wallet-password.txt` | Signer wallet passphrase (0600) |
| `~/.lnget/signer/seed.txt` | Signer seed mnemonic (0600) |
| `~/.lnget/signer/credentials-bundle/` | Exported credentials |
| `~/.lnget/signer/signer-lnd.conf` | Signer config (native mode) |
| `versions.env` | Pinned container image versions |

---

## 中文说明

# Lightning 安全模块（远程签名者）

搭建一个 lnd 远程签名者容器，将私钥保存在一台独立、受保护的机器上。签名者从不路由支付或开通通道——它只持有密钥，并在仅监视（watch-only）的 litd 节点请求时进行签名。

## 架构

```
Agent Machine                     Signer Machine (secure)
┌─────────────────┐              ┌─────────────────────┐
│  litd (watch-only)│◄──gRPC───►│  lnd (signer)        │
│  - neutrino      │             │  - holds seed         │
│  - manages chans │             │  - signs commitments  │
│  - routes pmts   │             │  - signs on-chain txs │
│  - NO key material│            │  - no p2p networking   │
└─────────────────┘              └─────────────────────┘
```

仅监视节点负责所有网络通信和通道管理。签名者节点持有种子并执行加密签名。即使代理机器被完全攻陷，攻击者也无法提取私钥。

完整的架构说明参见 [references/architecture.md](references/architecture.md)。

## 快速开始（容器方式——推荐）

### 在签名者机器上

```bash
# 1. Install lnd signer image
skills/lightning-security-module/scripts/install.sh

# 2. Start signer container
skills/lightning-security-module/scripts/start-signer.sh

# 3. Set up signer wallet and export credentials
skills/lightning-security-module/scripts/setup-signer.sh

# 4. Copy the credentials bundle to the agent machine
#    The setup script prints the bundle path and base64 string.
```

### 在代理机器上

```bash
# 5. Import credentials bundle
skills/lnd/scripts/import-credentials.sh --bundle <credentials-bundle>

# 6. Start litd in watch-only mode
skills/lnd/scripts/start-lnd.sh --watchonly

# 7. Create watch-only wallet
skills/lnd/scripts/create-wallet.sh

# 8. Check status
skills/lnd/scripts/lncli.sh getinfo
```

### 双容器本地搭建

用于在同一台机器上同时测试两者：

```bash
# Start litd + signer together
skills/lnd/scripts/start-lnd.sh --watchonly

# Set up signer wallet
skills/lightning-security-module/scripts/setup-signer.sh --container litd-signer

# Import credentials and create watch-only wallet
skills/lnd/scripts/import-credentials.sh --bundle ~/.lnget/signer/credentials-bundle
skills/lnd/scripts/create-wallet.sh --container litd
```

## 安装

默认：为签名者拉取 lnd Docker 镜像。

```bash
skills/lightning-security-module/scripts/install.sh
```

这会从 Docker Hub 拉取 `lightninglabs/lnd:v0.20.0-beta`。签名者只需要纯 lnd（而非 litd），因为它只持有密钥并进行签名。

### 从源码构建（后备方案）

```bash
skills/lightning-security-module/scripts/install.sh --source
```

## 原生模式

不使用 Docker 运行签名者：

```bash
# Set up signer natively
skills/lightning-security-module/scripts/setup-signer.sh --native

# Start signer natively
skills/lightning-security-module/scripts/start-signer.sh --native

# Stop signer natively
skills/lightning-security-module/scripts/stop-signer.sh --native
```

## 远程节点

从远程签名者导出凭证：

```bash
skills/lightning-security-module/scripts/export-credentials.sh \
    --rpcserver signer-host:10012 \
    --tlscertpath ~/signer-tls.cert \
    --macaroonpath ~/signer-admin.macaroon
```

## 凭证包格式

导出的凭证包（`~/.lnget/signer/credentials-bundle/`）包含：

| File | Purpose |
|------|---------|
| `accounts.json` | 用于仅监视钱包导入的账户 xpub |
| `tls.cert` | 签名者用于已认证 gRPC 的 TLS 证书 |
| `admin.macaroon` | 签名者用于 RPC 认证的管理 macaroon |

该凭证包同时也以单个 base64 编码的 tar.gz 文件形式提供（`credentials-bundle.tar.gz.b64`），便于在机器之间复制粘贴传输。

## 脚本

| Script | Purpose |
|--------|---------|
| `install.sh` | 拉取 lnd 签名者镜像（或从源码构建） |
| `docker-start.sh` | 启动签名者容器 |
| `docker-stop.sh` | 停止签名者容器 |
| `setup-signer.sh` | 创建签名者钱包并导出凭证 |
| `start-signer.sh` | 启动签名者（默认委托给 Docker） |
| `stop-signer.sh` | 停止签名者（默认委托给 Docker） |
| `export-credentials.sh` | 从运行中的签名者重新导出凭证 |

## 管理签名者

### 启动

```bash
# Docker (default)
skills/lightning-security-module/scripts/start-signer.sh

# With network override
skills/lightning-security-module/scripts/start-signer.sh --network mainnet
```

### 停止

```bash
# Docker stop (preserve data)
skills/lightning-security-module/scripts/stop-signer.sh

# Docker stop + remove volumes
skills/lightning-security-module/scripts/stop-signer.sh --clean
```

### 重新导出凭证

如果 TLS 证书或 macaroon 已被重新生成：

```bash
skills/lightning-security-module/scripts/export-credentials.sh
```

## 配置

### 容器配置

签名者的 compose 模板位于 `skills/lightning-security-module/templates/docker-compose-signer.yml`。配置通过命令行参数传入。

### 原生配置

原生签名者配置模板位于 `skills/lightning-security-module/templates/signer-lnd.conf.template`。与标准 lnd 节点的关键区别：

- **无 P2P 监听**（`--listen=`）——签名者不路由
- **RPC 监听 0.0.0.0:10012**——接受来自仅监视节点的连接
- **REST 监听 localhost:10013**——仅本地，用于创建钱包
- **TLS 额外 IP 0.0.0.0**——位于不同机器上的仅监视节点可以连接
- **无 autopilot、无路由费用**——签名者仅做签名

## 安全模型

**保留在签名者上的内容：**
- 24 词种子助记词
- 所有私钥（资金、撤销、HTLC）
- 含密钥材料的钱包数据库

**被导出的内容：**
- 账户 xpub（仅公钥——无法花费）
- TLS 证书（用于已认证连接）
- 管理 macaroon（用于 RPC 认证——生产环境应缩小其权限范围）

**威胁模型：**
- 被攻陷的代理机器无法签名交易或提取密钥
- 拥有代理访问权限的攻击者可以查看余额和通道状态，但无法花费
- 签名者机器应具有最小化的攻击面

**生产环境加固：**
- 用仅签名的 macaroon 替换管理 macaroon（参见 `macaroon-bakery`）
- 通过防火墙将签名者 RPC 限制到特定 IP 地址
- 在专用硬件或加固的虚拟机上运行签名者
- 通过 `lightning-mcp-server` 使用 Lightning Node Connect（LNC）实现代理的只读访问

## 为签名者烘焙 Macaroon

在生产环境中，烘焙一个仅签名的 macaroon：

```bash
skills/macaroon-bakery/scripts/bake.sh --role signer-only \
    --container litd-signer --rpc-port 10012
```

然后用这个限定权限的 macaroon 重新导出凭证包。

## 容器与端口

| Container | Purpose | Ports |
|-----------|---------|-------|
| `litd-signer` | 远程签名者（lnd） | 10012, 10013 |

| Port  | Service | Interface | Description |
|-------|---------|-----------|-------------|
| 10012 | gRPC | 0.0.0.0 | 签名者 RPC（仅监视节点连接此处） |
| 10013 | REST | 0.0.0.0 | 用于创建钱包的 REST |

## 文件位置

| Path | Purpose |
|------|---------|
| `~/.lnget/signer/wallet-password.txt` | 签名者钱包口令（0600） |
| `~/.lnget/signer/seed.txt` | 签名者种子助记词（0600） |
| `~/.lnget/signer/credentials-bundle/` | 导出的凭证 |
| `~/.lnget/signer/signer-lnd.conf` | 签名者配置（原生模式） |
| `versions.env` | 固定的容器镜像版本 |
