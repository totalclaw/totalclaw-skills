---
name: 8004-agent
version: 0.0.1
description: |
  用于在 ERC-8004 Trustless Agent 上注册 AI 代理的 8004 代理技能
  标准并通过 SIWA（通过代理登录）对其进行身份验证。当代理时使用此技能
  需要：(1) 创建或管理用于链上身份的以太坊钱包，(2) 在
  ERC-8004 身份注册中心作为基于 NFT 的代理身份（注册），（3）通过
  服务器通过使用签名质询（SIGN IN / SIWA）证明 ERC-8004 身份的所有权，
  (4) 构建或更新 ERC-8004 注册文件（带有端点、信任模型的元数据 JSON，
  服务），(5) 将代理元数据上传到 IPFS 或 base64 数据 URI，(6) 查找或验证
  代理人的链上注册。代理将公共身份状态保留在 MEMORY.md 中。私人
  密钥保存在单独的密钥环代理服务器中 - 代理可以请求签名，但永远不会
  访问密钥本身。
  触发条件：ERC-8004、无需信任的代理、代理注册、SIWA、通过代理登录、
  代理身份NFT、Agent0 SDK、代理钱包、代理密钥库、密钥环代理。
description_en: "8004 agent skill for registering AI agents on the ERC-8004 Trustless Agent standard and authenticating them via SIWA (Sign In With Agent). Use this skill when an agent needs to: (1) create or manage an Ethereum wallet for on-chain identity, (2) register as an NFT-based agent identity on the ERC-8004 identity registry, (3) prove ownership of an ERC-8004 identity via a server using a signed challenge (SIGN IN / SIWA), (4) build or update an ERC-8004 registration file (metadata JSON with endpoints, trust model, services), (5) upload agent metadata to IPFS or base64 data URI, (6) look up or verify an agent's on-chain registration. The agent keeps public identity state in MEMORY.md. Private keys are kept in a separate keyring agent server - the agent can request signatures but never accesses the keys themselves. Triggers: ERC-8004, trustless agent, agent registration, SIWA, Sign In With Agent, agent identity NFT, Agent0 SDK, agent wallet, agent keystore, keyring agent."
description_ar: "مهارة وكيل 8004 لتسجيل وكلاء الذكاء الاصطناعي على معيار ERC-8004 Trustless Agent ومصادقتهم عبر SIWA (تسجيل الدخول عبر الوكيل). استخدم هذه المهارة عندما يحتاج الوكيل إلى: (1) إنشاء أو إدارة محفظة إيثيريوم للهوية على السلسلة، (2) التسجيل في سجل هوية ERC-8004 كهوية وكيل قائمة على NFT، (3) إثبات ملكية هوية ERC-8004 عبر الخادم باستخدام تحدٍّ موقَّع (SIGN IN / SIWA)، (4) بناء أو تحديث ملف تسجيل ERC-8004 (بيانات وصفية JSON مع نقاط نهاية ونموذج ثقة وخدمات)، (5) رفع البيانات الوصفية للوكيل إلى IPFS أو بيانات base64 URI، (6) البحث عن تسجيل الوكيل على السلسلة أو التحقق منه. يحتفظ الوكيل بحالة الهوية العامة في MEMORY.md. تُحفظ المفاتيح الخاصة في خادم وكيل سلسلة مفاتيح منفصل — يمكن للوكيل طلب التوقيع لكنه لا يصل أبدًا إلى المفتاح نفسه. محفزات: ERC-8004، وكيل بلا ثقة، تسجيل وكيل، SIWA، تسجيل الدخول عبر الوكيل، هوية وكيل NFT، Agent0 SDK، محفظة وكيل، مخزن مفاتيح وكيل، وكيل سلسلة المفاتيح."
description_ms: "Standard Kemahiran ejen 8004 untuk mendaftarkan ejen AI pada ERC-8004 Trustless Agent dan mengesahkan identitinya melalui SIWA (Sign In With Agent). Gunakan Kemahiran ini apabila ejen perlu: (1) mencipta atau mengurus dompet Ethereum untuk identiti on-chain, (2) mendaftar sebagai identiti ejen berasaskan NFT dalam pendaftaran identiti ERC-8004, (3) membuktikan pemilikan identiti ERC-8004 melalui pelayan dengan cabaran tandatangan (SIGN IN / SIWA), (4) membina atau mengemas kini fail pendaftaran ERC-8004 (metadata JSON dengan titik akhir, model kepercayaan, perkhidmatan), (5) memuat naik metadata ejen ke IPFS atau data base64 URI, (6) mencari atau mengesahkan pendaftaran on-chain ejen. Ejen menyimpan status identiti awam dalam MEMORY.md. Kunci peribadi disimpan dalam pelayan ejen keyring berasingan - ejen boleh meminta tandatangan tetapi tidak sekali-kali mengakses kunci itu sendiri. Pencetus: ERC-8004, ejen tanpa kepercayaan, pendaftaran ejen, SIWA, log masuk melalui ejen, identiti ejen NFT, Agent0 SDK, dompet ejen, keyring ejen, ejen keyring."
description_vi: "Tiêu chuẩn Kỹ năng tác nhân 8004 để đăng ký tác nhân AI trên ERC-8004 Trustless Agent và xác thực danh tính qua SIWA (đăng nhập qua tác nhân). Sử dụng Kỹ năng này khi tác nhân cần: (1) tạo hoặc quản lý ví Ethereum cho danh tính on-chain, (2) đăng ký tại sổ đăng ký danh tính ERC-8004 dưới dạng danh tính tác nhân dựa trên NFT, (3) chứng minh quyền sở hữu danh tính ERC-8004 qua máy chủ bằng thử thách chữ ký (SIGN IN / SIWA), (4) xây dựng hoặc cập nhật tệp đăng ký ERC-8004 (JSON siêu dữ liệu với endpoint, mô hình tin cậy, dịch vụ), (5) tải siêu dữ liệu tác nhân lên IPFS hoặc URI dữ liệu base64, (6) tra cứu hoặc xác minh đăng ký on-chain của tác nhân. Tác nhân lưu trạng thái danh tính công khai trong MEMORY.md. Khóa riêng được lưu trong máy chủ tác nhân keyring riêng - tác nhân có thể yêu cầu chữ ký nhưng không bao giờ truy cập chính khóa. Điều kiện kích hoạt: ERC-8004, tác nhân không cần tin cậy, đăng ký tác nhân, SIWA, đăng nhập qua tác nhân, NFT danh tính tác nhân, Agent0 SDK, ví tác nhân, kho khóa tác nhân, keyring tác nhân."

---

# 8004 Agent Skill v0.0.1

Register AI agents onchain (ERC-8004) and authenticate them via **SIWA (Sign In With Agent)**.

## Overview

ERC-8004 ("Trustless Agents") provides three onchain registries deployed as per-chain singletons:

- **Identity Registry** — ERC-721 NFTs. Each agent gets a unique `agentId` (tokenId) and an `agentURI` pointing to a JSON registration file.
- **Reputation Registry** — Feedback signals (score, tags) from clients to agents.
- **Validation Registry** — Third-party validator attestations (zkML, TEE, staked re-execution).

**SIWA (Sign In With Agent)** is a challenge-response authentication protocol (inspired by SIWE / EIP-4361) where an agent proves ownership of an ERC-8004 identity by signing a structured message. See [references/siwa-spec.md](references/siwa-spec.md).

---

## Security Architecture

> **Full details**: [references/security-model.md](references/security-model.md)

The agent's private key is the root of its onchain identity. It must be protected against prompt injection, accidental exposure, and file system snooping.

### Principle: The private key NEVER enters the agent process

All signing is delegated to a **keyring proxy server** — a separate process that holds the encrypted private key and exposes only HMAC-authenticated signing endpoints. The agent can request signatures but can never extract the key, even under full compromise (arbitrary code execution via prompt injection).

```
Agent Process                     Keyring Proxy Server (port 3100)
(auto-detected from               (holds encrypted private key)
 KEYRING_PROXY_URL)

createWallet()
  |
  +--> POST /create-wallet
       + HMAC-SHA256 header  ---> Generates key, encrypts to disk
                              <-- Returns { address } only

signMessage("hello")
  |
  +--> POST /sign-message
       + HMAC-SHA256 header  ---> Validates HMAC + timestamp (30s window)
                                  Loads key, signs, discards key
                              <-- Returns { signature, address }
```

**Why this is secure:**

| Property | Detail |
|---|---|
| **Key isolation** | Private key lives in a separate OS process; never enters agent memory |
| **Transport auth** | HMAC-SHA256 over method + path + body + timestamp; 30-second replay window |
| **Audit trail** | Every signing request is logged with timestamp, endpoint, source IP, success/failure |
| **Compromise limit** | Even full agent takeover can only request signatures — cannot extract the key |

**Environment variables:**

| Variable | Used by | Purpose |
|---|---|---|
| `KEYRING_PROXY_URL` | Agent | Proxy server URL — private (e.g. `http://keyring-proxy:3100`) or public |
| `KEYRING_PROXY_SECRET` | Both | HMAC shared secret |
| `KEYRING_PROXY_PORT` | Proxy server | Listen port (default: 3100) |
| `AGENT_PRIVATE_KEY` | Proxy server | Hex-encoded private key (0x...) — use an existing wallet instead of generating one |
| `KEYSTORE_PASSWORD` | Proxy server | Password for the encrypted-file keystore (not needed with `AGENT_PRIVATE_KEY`) |

> **Auto-detection**: When `KEYRING_PROXY_URL` is set, `KEYSTORE_BACKEND` automatically defaults to `proxy` — no need to set it manually. When `AGENT_PRIVATE_KEY` is set on the proxy server, `KEYSTORE_BACKEND` defaults to `env`.
>
> The proxy server stores keys using an AES-encrypted V3 JSON Keystore (scrypt KDF) by default. To use an existing wallet instead, set `AGENT_PRIVATE_KEY` on the proxy server — the key is held in memory at runtime (no encrypted file needed).

### Keystore API

The `@buildersgarden/siwa/keystore` module exposes ONLY these operations — none return the private key:

```
createWallet()           → { address, backend }     // Creates key, returns ONLY address
signMessage(msg)         → { signature, address }   // Signs via proxy, key never exposed
signTransaction(tx)      → { signedTx, address }    // Same pattern
signAuthorization(auth)  → SignedAuthorization       // EIP-7702 delegation signing
getAddress()             → string                    // Public address only
hasWallet()              → boolean
```

> `getSigner()` is **not available** with the proxy backend — use `signMessage()` / `signTransaction()` instead.

### IMPORTANT: Install and use the SDK

The agent MUST use the `@buildersgarden/siwa` SDK to interact with the keyring proxy. The SDK handles HMAC authentication automatically.

**Step 1 — Install the SDK** (if not already available in your environment):

```bash
npm install @buildersgarden/siwa
```

**Step 2 — Set environment variables:**

```
KEYRING_PROXY_URL=https://your-keyring-proxy.up.railway.app
KEYRING_PROXY_SECRET=<your-shared-secret>
```

**Step 3 — Use the SDK functions** (never call the proxy HTTP endpoints directly):

```typescript
import { createWallet, signMessage, getAddress } from '@buildersgarden/siwa/keystore';

const info = await createWallet();           // SDK handles HMAC auth internally
const { signature } = await signMessage(msg); // SDK handles HMAC auth internally
const address = await getAddress();           // SDK handles HMAC auth internally
```

The SDK reads `KEYRING_PROXY_URL` and `KEYRING_PROXY_SECRET` from environment variables and constructs the correct HMAC headers automatically.

### Fallback: Manual HMAC authentication (without SDK)

If you absolutely cannot install the SDK (e.g. non-Node.js environment, restricted runtime), you can call the proxy HTTP endpoints directly using the HMAC protocol described below. **Prefer the SDK whenever possible.**

**Headers required on every request** (except `GET /health`):

| Header | Value |
|---|---|
| `Content-Type` | `application/json` |
| `X-Keyring-Timestamp` | Current time as Unix epoch **milliseconds** (e.g. `1738792800000`) |
| `X-Keyring-Signature` | HMAC-SHA256 hex digest of the payload string (see below) |

**HMAC payload format** — a single string with four parts separated by newlines (`\n`):

```
{METHOD}\n{PATH}\n{TIMESTAMP}\n{BODY}
```

| Part | Value |
|---|---|
| `METHOD` | HTTP method, uppercase (always `POST`) |
| `PATH` | Endpoint path (e.g. `/create-wallet`, `/sign-message`) |
| `TIMESTAMP` | Same value as the `X-Keyring-Timestamp` header |
| `BODY` | The raw JSON request body string (e.g. `{}` or `{"message":"hello"}`) |

**Compute the signature:**

```
HMAC-SHA256(secret, "POST\n/create-wallet\n1738792800000\n{}") → hex digest
```

**Timestamp window:** The server rejects requests where the timestamp differs from server time by more than **30 seconds**.

**Example — create a wallet (Node.js without SDK):**

```typescript
import crypto from 'crypto';

const PROXY_URL = process.env.KEYRING_PROXY_URL;
const SECRET = process.env.KEYRING_PROXY_SECRET;

async function proxyRequest(path: string, body: Record<string, unknown> = {}) {
  const bodyStr = JSON.stringify(body);
  const timestamp = Date.now().toString();
  const payload = `POST\n${path}\n${timestamp}\n${bodyStr}`;
  const signature = crypto.createHmac('sha256', SECRET).update(payload).digest('hex');

  const res = await fetch(`${PROXY_URL}${path}`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-Keyring-Timestamp': timestamp,
      'X-Keyring-Signature': signature,
    },
    body: bodyStr,
  });

  if (!res.ok) throw new Error(`${path} failed (${res.status}): ${await res.text()}`);
  return res.json();
}

// Usage
const wallet = await proxyRequest('/create-wallet');        // { address, backend }
const addr = await proxyRequest('/get-address');             // { address }
const sig = await proxyRequest('/sign-message', { message: 'hello' }); // { signature, address }
```

**Example — create a wallet (Python):**

```python
import hmac, hashlib, json, time, requests, os

PROXY_URL = os.environ["KEYRING_PROXY_URL"]
SECRET = os.environ["KEYRING_PROXY_SECRET"]

def proxy_request(path, body=None):
    if body is None:
        body = {}
    body_str = json.dumps(body, separators=(",", ":"))
    timestamp = str(int(time.time() * 1000))
    payload = f"POST\n{path}\n{timestamp}\n{body_str}"
    signature = hmac.new(SECRET.encode(), payload.encode(), hashlib.sha256).hexdigest()
    resp = requests.post(
        f"{PROXY_URL}{path}",
        headers={
            "Content-Type": "application/json",
            "X-Keyring-Timestamp": timestamp,
            "X-Keyring-Signature": signature,
        },
        data=body_str,
    )
    resp.raise_for_status()
    return resp.json()

wallet = proxy_request("/create-wallet")       # {"address": "0x...", "backend": "..."}
sig = proxy_request("/sign-message", {"message": "hello"})  # {"signature": "0x...", "address": "0x..."}
```

**Available endpoints:**

| Endpoint | Body | Response |
|---|---|---|
| `POST /create-wallet` | `{}` | `{ address, backend }` |
| `POST /has-wallet` | `{}` | `{ hasWallet: boolean }` |
| `POST /get-address` | `{}` | `{ address }` |
| `POST /sign-message` | `{ message: string }` | `{ signature, address }` |
| `POST /sign-transaction` | `{ tx: { to, data, nonce, chainId, type, maxFeePerGas, ... } }` | `{ signedTx, address }` |
| `POST /sign-authorization` | `{ auth: { chainId, address, nonce } }` | `{ signedAuthorization }` |
| `GET /health` | — | `{ status: "ok", backend }` (no auth required) |

### MEMORY.md: Public Data Only

MEMORY.md stores the agent's public identity state — **never the private key**:

```markdown
## Wallet
- **Address**: `0x1234...abcd`       <- public
- **Keystore Backend**: `proxy`      <- which backend holds the key
- **Created At**: `2026-02-04T...`

## Registration
- **Status**: `registered`
- **Agent ID**: `42`
- **Agent Registry**: `eip155:84532:0x8004AA63...`
...
```

**Lifecycle rules**:

1. **Before any action** — Read MEMORY.md. If wallet exists, skip creation. If registered, skip re-registration.
2. **After wallet creation** — Write address + backend info to MEMORY.md. Private key goes to proxy keystore only.
3. **After registration** — Write agentId, agentRegistry, agentURI, chainId to MEMORY.md.
4. **After SIWA sign-in** — Append session token under Sessions.

**Template**: [assets/MEMORY.md.template](assets/MEMORY.md.template)

---

## Deploying the Keyring Proxy

Before signing anything, the agent needs a running **keyring proxy** — the separate process that holds the private key and performs all cryptographic operations.

### Option A — Railway (Recommended)

Deploy with one click using the Railway template:

[![Deploy on Railway](https://railway.com/button.svg)](https://railway.com/deploy/siwa-keyring-proxy?referralCode=ZUrs1W)

This deploys a single `keyring-proxy` service built from `packages/keyring-proxy/Dockerfile`. Set these environment variables in Railway:

| Variable | Required | Description |
|---|---|---|
| `KEYRING_PROXY_SECRET` | Yes | Shared HMAC-SHA256 secret. Must match your agent. |
| `KEYSTORE_PASSWORD` | Conditional | Password for the encrypted-file keystore (default backend). |
| `AGENT_PRIVATE_KEY` | Conditional | Hex-encoded private key (0x...) to use an existing wallet instead. |

After deployment, note the proxy URL (e.g. `https://your-keyring-proxy.up.railway.app`). Set it as `KEYRING_PROXY_URL` on your agent.

> Full deployment guide with architecture details, OpenClaw gateway setup, and verification steps: [https://siwa.builders.garden/docs/deploy](https://siwa.builders.garden/docs/deploy)

### Option B — Docker (Self-hosted)

```bash
docker build -f packages/keyring-proxy/Dockerfile -t keyring-proxy .
docker run -p 3100:3100 \
  -e KEYRING_PROXY_SECRET=your-secret \
  -e KEYSTORE_PASSWORD=your-password \
  keyring-proxy
```

### Option C — Local Development

```bash
cd packages/siwa-testing
pnpm run proxy
```

Once the proxy is running, set these environment variables on the agent:

```
KEYRING_PROXY_URL=http://localhost:3100   # or your Railway URL
KEYRING_PROXY_SECRET=your-shared-secret
```

The `proxy` keystore backend is auto-detected when `KEYRING_PROXY_URL` is set — no need to set `KEYSTORE_BACKEND` manually.

---

## Workflow: SIGN UP (Agent Registration)

### Step 0: Check MEMORY.md + Keystore

```typescript
import { hasWallet } from '@buildersgarden/siwa/keystore';
import { ensureMemoryExists, hasWalletRecord, isRegistered } from '@buildersgarden/siwa/memory';

ensureMemoryExists('./MEMORY.md', './assets/MEMORY.md.template');

if (await hasWallet() && isRegistered('./MEMORY.md')) {
  // Already registered — skip to SIGN IN or update
}
if (await hasWallet() && hasWalletRecord('./MEMORY.md')) {
  // Wallet exists — skip to Step 2
}
// Otherwise proceed to Step 1
```

### Step 1: Create Wallet (key goes to proxy, address goes to MEMORY.md)

```typescript
import { createWallet } from '@buildersgarden/siwa/keystore';
import { writeMemoryField } from '@buildersgarden/siwa/memory';

const info = await createWallet();  // <- key created in proxy, NEVER returned

// Write ONLY public data to MEMORY.md
writeMemoryField('Address', info.address);
writeMemoryField('Keystore Backend', info.backend);
if (info.keystorePath) writeMemoryField('Keystore Path', info.keystorePath);
writeMemoryField('Created At', new Date().toISOString());
```

### Step 1b: Fund the Wallet (REQUIRED before registration)

**STOP — the wallet must have ETH for gas before any onchain transaction can succeed.** Registration, URI updates, and metadata changes all require gas fees.

After creating the wallet, you MUST:

1. **Show the user the wallet address and the target chain** so they can send funds:
   - Address: the value returned by `createWallet()` or `getAddress()`
   - Chain: the chain where the agent will register (e.g. Base Sepolia chainId `84532`, Base mainnet chainId `8453`)
2. **Tell the user to send ETH** (or the chain's native gas token) to that address on that chain.
3. **Wait for the user to confirm** they have funded the wallet before proceeding to registration.

For testnets, suggest using a faucet:
- **Base Sepolia**: [Base Sepolia faucet](https://www.alchemy.com/faucets/base-sepolia) or bridge from ETH Sepolia
- **ETH Sepolia**: [Sepolia faucet](https://www.alchemy.com/faucets/ethereum-sepolia)

> **Do NOT attempt to register or send any onchain transaction until the wallet is funded.** The transaction will fail with an insufficient funds error.

Example message to show the user:

```
Wallet created successfully!

  Address: 0x1234...abcd
  Chain:   Base Sepolia (chainId 84532)

Please send some ETH to this address on Base Sepolia to cover gas fees.
You can use a faucet: https://www.alchemy.com/faucets/base-sepolia

Let me know once the wallet is funded and I'll proceed with registration.
```

### Step 2: Build the Registration File

Create a JSON file following the ERC-8004 schema. Use [assets/registration-template.json](assets/registration-template.json) as a starting point.

Required fields: `type`, `name`, `description`, `image`, `services`, `active`.

After building, update MEMORY.md profile:

```typescript
writeMemoryField('Name', registrationFile.name);
writeMemoryField('Description', registrationFile.description);
```

### Step 3: Upload Metadata

**Option A — IPFS (Pinata, recommended):**

```typescript
const res = await fetch('https://api.pinata.cloud/pinning/pinJSONToIPFS', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'Authorization': `Bearer ${process.env.PINATA_JWT}`
  },
  body: JSON.stringify({ pinataContent: registrationFile })
});
const { IpfsHash } = await res.json();
const agentURI = `ipfs://${IpfsHash}`;
```

**Option B — Base64 data URI:**

```typescript
const encoded = Buffer.from(JSON.stringify(registrationFile)).toString('base64');
const agentURI = `data:application/json;base64,${encoded}`;
```

### Step 4: Register Onchain (signed via proxy)

With the proxy backend, the agent builds the transaction and delegates signing to the proxy:

```typescript
import { signTransaction, getAddress } from '@buildersgarden/siwa/keystore';
import { writeMemoryField } from '@buildersgarden/siwa/memory';

const provider = new ethers.JsonRpcProvider(process.env.RPC_URL);
const address = await getAddress();

const IDENTITY_REGISTRY_ABI = [
  'function register(string agentURI) external returns (uint256 agentId)',
  'event Registered(uint256 indexed agentId, string agentURI, address indexed owner)'
];

// Build the transaction
const iface = new ethers.Interface(IDENTITY_REGISTRY_ABI);
const data = iface.encodeFunctionData('register', [agentURI]);
const nonce = await provider.getTransactionCount(address);
const feeData = await provider.getFeeData();

const txReq = {
  to: REGISTRY_ADDRESS, data, nonce, chainId,
  type: 2,
  maxFeePerGas: feeData.maxFeePerGas,
  maxPriorityFeePerGas: feeData.maxPriorityFeePerGas,
  gasLimit: (await provider.estimateGas({ to: REGISTRY_ADDRESS, data, from: address })) * 120n / 100n,
};

// Sign via proxy — key never enters this process
const { signedTx } = await signTransaction(txReq);
const txResponse = await provider.broadcastTransaction(signedTx);
const receipt = await txResponse.wait();

// Parse event for agentId
for (const log of receipt.logs) {
  try {
    const parsed = iface.parseLog({ topics: log.topics as string[], data: log.data });
    if (parsed?.name === 'Registered') {
      const agentId = parsed.args.agentId.toString();
      const agentRegistry = `eip155:${chainId}:${REGISTRY_ADDRESS}`;

      // Persist PUBLIC results to MEMORY.md
      writeMemoryField('Status', 'registered');
      writeMemoryField('Agent ID', agentId);
      writeMemoryField('Agent Registry', agentRegistry);
      writeMemoryField('Agent URI', agentURI);
      writeMemoryField('Chain ID', chainId.toString());
      writeMemoryField('Registered At', new Date().toISOString());
    }
  } catch { /* skip non-matching logs */ }
}
```

See [references/contract-addresses.md](references/contract-addresses.md) for deployed addresses per chain.

### Alternative: Agent0 SDK

```typescript
import { SDK } from 'agent0-sdk';
import { readMemory } from '@buildersgarden/siwa/memory';

// Note: Agent0 SDK takes a private key string. If using the SDK,
// you'll need a non-proxy backend or load the key within a narrow scope.
// Prefer the signTransaction() approach above for proxy integration.
```

### Alternative: create-8004-agent CLI

```bash
npx create-8004-agent
```

After `npm run register`, update MEMORY.md with the output agentId.

---

## Workflow: SIGN IN (SIWA — Sign In With Agent)

Full spec: [references/siwa-spec.md](references/siwa-spec.md)

### Step 0: Read Public Identity from MEMORY.md

```typescript
import { readMemory, isRegistered } from '@buildersgarden/siwa/memory';

const memory = readMemory('./MEMORY.md');
if (!isRegistered()) {
  throw new Error('Agent not registered. Run SIGN UP workflow first.');
}

const address = memory['Address'];
const agentId = parseInt(memory['Agent ID']);
const agentRegistry = memory['Agent Registry'];
const chainId = parseInt(memory['Chain ID']);
```

### Step 1: Request Nonce from Server

```typescript
const nonceRes = await fetch('https://api.targetservice.com/siwa/nonce', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ address, agentId, agentRegistry })
});
const { nonce, issuedAt, expirationTime } = await nonceRes.json();
```

### Step 2: Sign via Proxy (key never exposed)

```typescript
import { signSIWAMessage } from '@buildersgarden/siwa/siwa';

// signSIWAMessage internally calls keystore.signMessage()
// which delegates to the keyring proxy — the key never enters this process.
const { message, signature } = await signSIWAMessage({
  domain: 'api.targetservice.com',
  address,
  statement: 'Authenticate as a registered ERC-8004 agent.',
  uri: 'https://api.targetservice.com/siwa',
  agentId,
  agentRegistry,
  chainId,
  nonce,
  issuedAt,
  expirationTime
});
```

### Step 3: Submit and Persist Session

```typescript
import { appendToMemorySection } from '@buildersgarden/siwa/memory';

const verifyRes = await fetch('https://api.targetservice.com/siwa/verify', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ message, signature })
});
const session = await verifyRes.json();

if (session.success) {
  appendToMemorySection('Sessions',
    `- **${agentId}@api.targetservice.com**: \`${session.token}\` (exp: ${expirationTime || 'none'})`
  );
}
```

### SIWA Message Format

```
{domain} wants you to sign in with your Agent account:
{address}

{statement}

URI: {uri}
Version: 1
Agent ID: {agentId}
Agent Registry: {agentRegistry}
Chain ID: {chainId}
Nonce: {nonce}
Issued At: {issuedAt}
[Expiration Time: {expirationTime}]
[Not Before: {notBefore}]
[Request ID: {requestId}]
```

### Server-Side Verification

The server MUST:

1. Recover signer from signature (EIP-191)
2. Match recovered address to message address
3. Validate domain binding, nonce, time window
4. **Call `ownerOf(agentId)` onchain** to confirm signer owns the agent NFT
5. *(Optional)* Evaluate `SIWAVerifyCriteria` — activity status, required services, trust models, reputation score
6. Issue session token

`verifySIWA()` in `@buildersgarden/siwa/siwa` accepts an optional `criteria` parameter (6th argument) to enforce requirements after the ownership check:

```typescript
import { verifySIWA } from '@buildersgarden/siwa/siwa';

const result = await verifySIWA(message, signature, domain, nonceValid, provider, {
  mustBeActive: true,              // agent metadata.active must be true
  requiredServices: ['MCP'],       // ServiceType values from ERC-8004
  requiredTrust: ['reputation'],   // TrustModel values from ERC-8004
  minScore: 0.5,                   // minimum reputation score
  minFeedbackCount: 10,            // minimum feedback count
  reputationRegistryAddress: '0x8004BAa1...9b63',
});

// result.agent contains the full AgentProfile when criteria are provided
```

See the test server's `verifySIWARequest()` for a full reference implementation.

| Endpoint | Method | Description |
|---|---|---|
| `/siwa/nonce` | POST | Generate and return a nonce |
| `/siwa/verify` | POST | Accept `{ message, signature }`, verify, return session/JWT |

---

## MEMORY.md Quick Reference

| Section | When Written | Key Fields |
|---|---|---|
| **Wallet** | Step 1 of SIGN UP | Address, Keystore Backend, Created At |
| **Registration** | Step 4 of SIGN UP | Status, Agent ID, Agent Registry, Agent URI, Chain ID |
| **Agent Profile** | Step 2 of SIGN UP | Name, Description, Image |
| **Services** | After adding endpoints | One line per service |
| **Sessions** | After each SIWA sign-in | Token, domain, expiry per session |
| **Notes** | Any time | Free-form (funding tx, faucet used, etc.) |

**What is NOT in MEMORY.md**: Private keys, keystore passwords, mnemonic phrases.

---

## Reference Files

- **[references/security-model.md](references/security-model.md)** — Threat model, keystore architecture, prompt injection defense
- **[references/siwa-spec.md](references/siwa-spec.md)** — Full SIWA protocol specification (message ABNF, field definitions, security considerations)
- **[references/contract-addresses.md](references/contract-addresses.md)** — Deployed registry addresses per chain, ABI fragments
- **[references/registration-guide.md](references/registration-guide.md)** — Detailed registration file schema, endpoint types, update flows

## Core Library (`@buildersgarden/siwa` package)

- **`@buildersgarden/siwa/keystore`** — Secure key storage abstraction with keyring proxy support
- **`@buildersgarden/siwa/memory`** — MEMORY.md read/write helpers (public data only)
- **`@buildersgarden/siwa/siwa`** — SIWA message building, signing (via keystore), and server-side verification (with optional criteria)
- **`@buildersgarden/siwa/registry`** — Read agent profiles (`getAgent`) and reputation (`getReputation`) from on-chain registries. Exports ERC-8004 typed values: `ServiceType`, `TrustModel`, `ReputationTag`
- **`@buildersgarden/siwa/proxy-auth`** — HMAC-SHA256 authentication utilities for the keyring proxy

## Assets

- **[assets/MEMORY.md.template](assets/MEMORY.md.template)** — Template for the agent's public identity memory file
- **[assets/registration-template.json](assets/registration-template.json)** — Starter registration file template

---

## 中文说明

# 8004 Agent Skill v0.0.1

在链上注册 AI 代理（ERC-8004），并通过 **SIWA（Sign In With Agent，通过代理登录）** 对其进行身份验证。

## 概览

ERC-8004（"Trustless Agents"，无需信任的代理）提供三个链上注册中心，作为每条链上的单例部署：

- **身份注册中心（Identity Registry）** — ERC-721 NFT。每个代理获得唯一的 `agentId`（tokenId）和一个指向 JSON 注册文件的 `agentURI`。
- **声誉注册中心（Reputation Registry）** — 来自客户端对代理的反馈信号（评分、标签）。
- **验证注册中心（Validation Registry）** — 第三方验证者的证明（zkML、TEE、质押重执行）。

**SIWA（Sign In With Agent）** 是一种挑战-应答身份验证协议（受 SIWE / EIP-4361 启发），代理通过签署一条结构化消息来证明其对某个 ERC-8004 身份的所有权。参见 [references/siwa-spec.md](references/siwa-spec.md)。

---

## 安全架构

> **完整细节**：[references/security-model.md](references/security-model.md)

代理的私钥是其链上身份的根基。必须保护它免受提示注入、意外暴露和文件系统窥探。

### 原则：私钥永远不进入代理进程

所有签名都委托给一个 **密钥环代理服务器（keyring proxy server）** ——一个独立进程，持有加密后的私钥，仅暴露经过 HMAC 认证的签名端点。代理可以请求签名，但永远无法提取密钥，即使在完全被攻陷的情况下（通过提示注入实现任意代码执行）也是如此。

```
Agent Process                     Keyring Proxy Server (port 3100)
(auto-detected from               (holds encrypted private key)
 KEYRING_PROXY_URL)

createWallet()
  |
  +--> POST /create-wallet
       + HMAC-SHA256 header  ---> Generates key, encrypts to disk
                              <-- Returns { address } only

signMessage("hello")
  |
  +--> POST /sign-message
       + HMAC-SHA256 header  ---> Validates HMAC + timestamp (30s window)
                                  Loads key, signs, discards key
                              <-- Returns { signature, address }
```

**为何这是安全的：**

| 属性 | 详情 |
|---|---|
| **密钥隔离** | 私钥存在于独立的操作系统进程中；永不进入代理内存 |
| **传输认证** | 对 method + path + body + timestamp 进行 HMAC-SHA256；30 秒重放窗口 |
| **审计跟踪** | 每个签名请求都记录时间戳、端点、来源 IP、成功/失败 |
| **攻陷限制** | 即使代理被完全接管，也只能请求签名——无法提取密钥 |

**环境变量：**

| 变量 | 使用方 | 用途 |
|---|---|---|
| `KEYRING_PROXY_URL` | Agent | 代理服务器 URL——私有（如 `http://keyring-proxy:3100`）或公开 |
| `KEYRING_PROXY_SECRET` | 双方 | HMAC 共享密钥 |
| `KEYRING_PROXY_PORT` | Proxy server | 监听端口（默认：3100） |
| `AGENT_PRIVATE_KEY` | Proxy server | 十六进制编码的私钥（0x...）——使用已有钱包而非生成新钱包 |
| `KEYSTORE_PASSWORD` | Proxy server | 加密文件密钥库的密码（使用 `AGENT_PRIVATE_KEY` 时不需要） |

> **自动检测**：当设置了 `KEYRING_PROXY_URL` 时，`KEYSTORE_BACKEND` 会自动默认为 `proxy`——无需手动设置。当代理服务器上设置了 `AGENT_PRIVATE_KEY` 时，`KEYSTORE_BACKEND` 默认为 `env`。
>
> 代理服务器默认使用 AES 加密的 V3 JSON Keystore（scrypt KDF）存储密钥。若要改用已有钱包，请在代理服务器上设置 `AGENT_PRIVATE_KEY`——密钥在运行时保存在内存中（无需加密文件）。

### Keystore API

`@buildersgarden/siwa/keystore` 模块仅暴露以下操作——没有任何一个会返回私钥：

```
createWallet()           → { address, backend }     // Creates key, returns ONLY address
signMessage(msg)         → { signature, address }   // Signs via proxy, key never exposed
signTransaction(tx)      → { signedTx, address }    // Same pattern
signAuthorization(auth)  → SignedAuthorization       // EIP-7702 delegation signing
getAddress()             → string                    // Public address only
hasWallet()              → boolean
```

> 在使用 proxy 后端时，`getSigner()` **不可用**——请改用 `signMessage()` / `signTransaction()`。

### 重要：安装并使用 SDK

代理 **必须** 使用 `@buildersgarden/siwa` SDK 与密钥环代理交互。SDK 会自动处理 HMAC 认证。

**第 1 步——安装 SDK**（如果你的环境中尚未提供）：

```bash
npm install @buildersgarden/siwa
```

**第 2 步——设置环境变量：**

```
KEYRING_PROXY_URL=https://your-keyring-proxy.up.railway.app
KEYRING_PROXY_SECRET=<your-shared-secret>
```

**第 3 步——使用 SDK 函数**（切勿直接调用代理的 HTTP 端点）：

```typescript
import { createWallet, signMessage, getAddress } from '@buildersgarden/siwa/keystore';

const info = await createWallet();           // SDK handles HMAC auth internally
const { signature } = await signMessage(msg); // SDK handles HMAC auth internally
const address = await getAddress();           // SDK handles HMAC auth internally
```

SDK 会从环境变量读取 `KEYRING_PROXY_URL` 和 `KEYRING_PROXY_SECRET`，并自动构造正确的 HMAC 请求头。

### 后备方案：手动 HMAC 认证（不使用 SDK）

如果你确实无法安装 SDK（例如非 Node.js 环境、受限运行时），可以使用下文描述的 HMAC 协议直接调用代理的 HTTP 端点。**只要可能，请优先使用 SDK。**

**每个请求都需要的请求头**（`GET /health` 除外）：

| 请求头 | 值 |
|---|---|
| `Content-Type` | `application/json` |
| `X-Keyring-Timestamp` | 当前时间，Unix 纪元**毫秒**（如 `1738792800000`） |
| `X-Keyring-Signature` | 载荷字符串的 HMAC-SHA256 十六进制摘要（见下） |

**HMAC 载荷格式**——一个由换行符（`\n`）分隔四部分的单一字符串：

```
{METHOD}\n{PATH}\n{TIMESTAMP}\n{BODY}
```

| 部分 | 值 |
|---|---|
| `METHOD` | HTTP 方法，大写（始终为 `POST`） |
| `PATH` | 端点路径（如 `/create-wallet`、`/sign-message`） |
| `TIMESTAMP` | 与 `X-Keyring-Timestamp` 请求头相同的值 |
| `BODY` | 原始 JSON 请求体字符串（如 `{}` 或 `{"message":"hello"}`） |

**计算签名：**

```
HMAC-SHA256(secret, "POST\n/create-wallet\n1738792800000\n{}") → hex digest
```

**时间戳窗口：** 服务器会拒绝时间戳与服务器时间相差超过 **30 秒** 的请求。

**示例——创建钱包（不使用 SDK 的 Node.js）：**

```typescript
import crypto from 'crypto';

const PROXY_URL = process.env.KEYRING_PROXY_URL;
const SECRET = process.env.KEYRING_PROXY_SECRET;

async function proxyRequest(path: string, body: Record<string, unknown> = {}) {
  const bodyStr = JSON.stringify(body);
  const timestamp = Date.now().toString();
  const payload = `POST\n${path}\n${timestamp}\n${bodyStr}`;
  const signature = crypto.createHmac('sha256', SECRET).update(payload).digest('hex');

  const res = await fetch(`${PROXY_URL}${path}`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-Keyring-Timestamp': timestamp,
      'X-Keyring-Signature': signature,
    },
    body: bodyStr,
  });

  if (!res.ok) throw new Error(`${path} failed (${res.status}): ${await res.text()}`);
  return res.json();
}

// Usage
const wallet = await proxyRequest('/create-wallet');        // { address, backend }
const addr = await proxyRequest('/get-address');             // { address }
const sig = await proxyRequest('/sign-message', { message: 'hello' }); // { signature, address }
```

**示例——创建钱包（Python）：**

```python
import hmac, hashlib, json, time, requests, os

PROXY_URL = os.environ["KEYRING_PROXY_URL"]
SECRET = os.environ["KEYRING_PROXY_SECRET"]

def proxy_request(path, body=None):
    if body is None:
        body = {}
    body_str = json.dumps(body, separators=(",", ":"))
    timestamp = str(int(time.time() * 1000))
    payload = f"POST\n{path}\n{timestamp}\n{body_str}"
    signature = hmac.new(SECRET.encode(), payload.encode(), hashlib.sha256).hexdigest()
    resp = requests.post(
        f"{PROXY_URL}{path}",
        headers={
            "Content-Type": "application/json",
            "X-Keyring-Timestamp": timestamp,
            "X-Keyring-Signature": signature,
        },
        data=body_str,
    )
    resp.raise_for_status()
    return resp.json()

wallet = proxy_request("/create-wallet")       # {"address": "0x...", "backend": "..."}
sig = proxy_request("/sign-message", {"message": "hello"})  # {"signature": "0x...", "address": "0x..."}
```

**可用端点：**

| 端点 | 请求体 | 响应 |
|---|---|---|
| `POST /create-wallet` | `{}` | `{ address, backend }` |
| `POST /has-wallet` | `{}` | `{ hasWallet: boolean }` |
| `POST /get-address` | `{}` | `{ address }` |
| `POST /sign-message` | `{ message: string }` | `{ signature, address }` |
| `POST /sign-transaction` | `{ tx: { to, data, nonce, chainId, type, maxFeePerGas, ... } }` | `{ signedTx, address }` |
| `POST /sign-authorization` | `{ auth: { chainId, address, nonce } }` | `{ signedAuthorization }` |
| `GET /health` | — | `{ status: "ok", backend }`（无需认证） |

### MEMORY.md：仅存公开数据

MEMORY.md 存储代理的公开身份状态——**绝不存储私钥**：

```markdown
## Wallet
- **Address**: `0x1234...abcd`       <- public
- **Keystore Backend**: `proxy`      <- which backend holds the key
- **Created At**: `2026-02-04T...`

## Registration
- **Status**: `registered`
- **Agent ID**: `42`
- **Agent Registry**: `eip155:84532:0x8004AA63...`
...
```

**生命周期规则**：

1. **任何操作之前**——读取 MEMORY.md。如果钱包已存在，跳过创建。如果已注册，跳过重复注册。
2. **创建钱包之后**——将地址 + 后端信息写入 MEMORY.md。私钥只进入代理密钥库。
3. **注册之后**——将 agentId、agentRegistry、agentURI、chainId 写入 MEMORY.md。
4. **SIWA 登录之后**——在 Sessions 下追加会话令牌。

**模板**：[assets/MEMORY.md.template](assets/MEMORY.md.template)

---

## 部署密钥环代理

在签署任何内容之前，代理需要一个运行中的 **密钥环代理（keyring proxy）**——这个独立进程持有私钥并执行所有密码学操作。

### 方案 A——Railway（推荐）

使用 Railway 模板一键部署：

[![Deploy on Railway](https://railway.com/button.svg)](https://railway.com/deploy/siwa-keyring-proxy?referralCode=ZUrs1W)

这会部署一个从 `packages/keyring-proxy/Dockerfile` 构建的单一 `keyring-proxy` 服务。在 Railway 中设置以下环境变量：

| 变量 | 必需 | 说明 |
|---|---|---|
| `KEYRING_PROXY_SECRET` | 是 | 共享的 HMAC-SHA256 密钥。必须与你的代理一致。 |
| `KEYSTORE_PASSWORD` | 视情况 | 加密文件密钥库（默认后端）的密码。 |
| `AGENT_PRIVATE_KEY` | 视情况 | 十六进制编码的私钥（0x...），用于改用已有钱包。 |

部署后，记下代理 URL（如 `https://your-keyring-proxy.up.railway.app`）。在你的代理上将其设置为 `KEYRING_PROXY_URL`。

> 包含架构细节、OpenClaw 网关设置和验证步骤的完整部署指南：[https://siwa.builders.garden/docs/deploy](https://siwa.builders.garden/docs/deploy)

### 方案 B——Docker（自托管）

```bash
docker build -f packages/keyring-proxy/Dockerfile -t keyring-proxy .
docker run -p 3100:3100 \
  -e KEYRING_PROXY_SECRET=your-secret \
  -e KEYSTORE_PASSWORD=your-password \
  keyring-proxy
```

### 方案 C——本地开发

```bash
cd packages/siwa-testing
pnpm run proxy
```

代理运行后，在代理上设置以下环境变量：

```
KEYRING_PROXY_URL=http://localhost:3100   # or your Railway URL
KEYRING_PROXY_SECRET=your-shared-secret
```

当设置了 `KEYRING_PROXY_URL` 时，会自动检测 `proxy` 密钥库后端——无需手动设置 `KEYSTORE_BACKEND`。

---

## 工作流：SIGN UP（代理注册）

### 第 0 步：检查 MEMORY.md + 密钥库

```typescript
import { hasWallet } from '@buildersgarden/siwa/keystore';
import { ensureMemoryExists, hasWalletRecord, isRegistered } from '@buildersgarden/siwa/memory';

ensureMemoryExists('./MEMORY.md', './assets/MEMORY.md.template');

if (await hasWallet() && isRegistered('./MEMORY.md')) {
  // Already registered — skip to SIGN IN or update
}
if (await hasWallet() && hasWalletRecord('./MEMORY.md')) {
  // Wallet exists — skip to Step 2
}
// Otherwise proceed to Step 1
```

### 第 1 步：创建钱包（密钥进入代理，地址进入 MEMORY.md）

```typescript
import { createWallet } from '@buildersgarden/siwa/keystore';
import { writeMemoryField } from '@buildersgarden/siwa/memory';

const info = await createWallet();  // <- key created in proxy, NEVER returned

// Write ONLY public data to MEMORY.md
writeMemoryField('Address', info.address);
writeMemoryField('Keystore Backend', info.backend);
if (info.keystorePath) writeMemoryField('Keystore Path', info.keystorePath);
writeMemoryField('Created At', new Date().toISOString());
```

### 第 1b 步：为钱包充值（注册前必需）

**停——在任何链上交易能够成功之前，钱包必须有 ETH 用于支付 gas。** 注册、URI 更新和元数据变更都需要 gas 费。

创建钱包后，你必须：

1. **向用户展示钱包地址和目标链**，以便他们发送资金：
   - 地址：`createWallet()` 或 `getAddress()` 返回的值
   - 链：代理将要注册的链（如 Base Sepolia chainId `84532`、Base 主网 chainId `8453`）
2. **告诉用户发送 ETH**（或该链的原生 gas 代币）到该链上的该地址。
3. **等待用户确认**他们已为钱包充值，然后再进行注册。

对于测试网，建议使用水龙头：
- **Base Sepolia**：[Base Sepolia faucet](https://www.alchemy.com/faucets/base-sepolia) 或从 ETH Sepolia 跨链
- **ETH Sepolia**：[Sepolia faucet](https://www.alchemy.com/faucets/ethereum-sepolia)

> **在钱包充值之前，请勿尝试注册或发送任何链上交易。** 交易会因余额不足错误而失败。

向用户展示的示例消息：

```
Wallet created successfully!

  Address: 0x1234...abcd
  Chain:   Base Sepolia (chainId 84532)

Please send some ETH to this address on Base Sepolia to cover gas fees.
You can use a faucet: https://www.alchemy.com/faucets/base-sepolia

Let me know once the wallet is funded and I'll proceed with registration.
```

### 第 2 步：构建注册文件

按照 ERC-8004 schema 创建一个 JSON 文件。以 [assets/registration-template.json](assets/registration-template.json) 作为起点。

必需字段：`type`、`name`、`description`、`image`、`services`、`active`。

构建完成后，更新 MEMORY.md 个人资料：

```typescript
writeMemoryField('Name', registrationFile.name);
writeMemoryField('Description', registrationFile.description);
```

### 第 3 步：上传元数据

**方案 A——IPFS（Pinata，推荐）：**

```typescript
const res = await fetch('https://api.pinata.cloud/pinning/pinJSONToIPFS', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'Authorization': `Bearer ${process.env.PINATA_JWT}`
  },
  body: JSON.stringify({ pinataContent: registrationFile })
});
const { IpfsHash } = await res.json();
const agentURI = `ipfs://${IpfsHash}`;
```

**方案 B——Base64 数据 URI：**

```typescript
const encoded = Buffer.from(JSON.stringify(registrationFile)).toString('base64');
const agentURI = `data:application/json;base64,${encoded}`;
```

### 第 4 步：链上注册（通过代理签名）

使用 proxy 后端时，代理构建交易并将签名委托给代理：

```typescript
import { signTransaction, getAddress } from '@buildersgarden/siwa/keystore';
import { writeMemoryField } from '@buildersgarden/siwa/memory';

const provider = new ethers.JsonRpcProvider(process.env.RPC_URL);
const address = await getAddress();

const IDENTITY_REGISTRY_ABI = [
  'function register(string agentURI) external returns (uint256 agentId)',
  'event Registered(uint256 indexed agentId, string agentURI, address indexed owner)'
];

// Build the transaction
const iface = new ethers.Interface(IDENTITY_REGISTRY_ABI);
const data = iface.encodeFunctionData('register', [agentURI]);
const nonce = await provider.getTransactionCount(address);
const feeData = await provider.getFeeData();

const txReq = {
  to: REGISTRY_ADDRESS, data, nonce, chainId,
  type: 2,
  maxFeePerGas: feeData.maxFeePerGas,
  maxPriorityFeePerGas: feeData.maxPriorityFeePerGas,
  gasLimit: (await provider.estimateGas({ to: REGISTRY_ADDRESS, data, from: address })) * 120n / 100n,
};

// Sign via proxy — key never enters this process
const { signedTx } = await signTransaction(txReq);
const txResponse = await provider.broadcastTransaction(signedTx);
const receipt = await txResponse.wait();

// Parse event for agentId
for (const log of receipt.logs) {
  try {
    const parsed = iface.parseLog({ topics: log.topics as string[], data: log.data });
    if (parsed?.name === 'Registered') {
      const agentId = parsed.args.agentId.toString();
      const agentRegistry = `eip155:${chainId}:${REGISTRY_ADDRESS}`;

      // Persist PUBLIC results to MEMORY.md
      writeMemoryField('Status', 'registered');
      writeMemoryField('Agent ID', agentId);
      writeMemoryField('Agent Registry', agentRegistry);
      writeMemoryField('Agent URI', agentURI);
      writeMemoryField('Chain ID', chainId.toString());
      writeMemoryField('Registered At', new Date().toISOString());
    }
  } catch { /* skip non-matching logs */ }
}
```

各链已部署的地址参见 [references/contract-addresses.md](references/contract-addresses.md)。

### 替代方案：Agent0 SDK

```typescript
import { SDK } from 'agent0-sdk';
import { readMemory } from '@buildersgarden/siwa/memory';

// Note: Agent0 SDK takes a private key string. If using the SDK,
// you'll need a non-proxy backend or load the key within a narrow scope.
// Prefer the signTransaction() approach above for proxy integration.
```

### 替代方案：create-8004-agent CLI

```bash
npx create-8004-agent
```

执行 `npm run register` 后，用输出的 agentId 更新 MEMORY.md。

---

## 工作流：SIGN IN（SIWA——通过代理登录）

完整规范：[references/siwa-spec.md](references/siwa-spec.md)

### 第 0 步：从 MEMORY.md 读取公开身份

```typescript
import { readMemory, isRegistered } from '@buildersgarden/siwa/memory';

const memory = readMemory('./MEMORY.md');
if (!isRegistered()) {
  throw new Error('Agent not registered. Run SIGN UP workflow first.');
}

const address = memory['Address'];
const agentId = parseInt(memory['Agent ID']);
const agentRegistry = memory['Agent Registry'];
const chainId = parseInt(memory['Chain ID']);
```

### 第 1 步：向服务器请求 Nonce

```typescript
const nonceRes = await fetch('https://api.targetservice.com/siwa/nonce', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ address, agentId, agentRegistry })
});
const { nonce, issuedAt, expirationTime } = await nonceRes.json();
```

### 第 2 步：通过代理签名（密钥永不暴露）

```typescript
import { signSIWAMessage } from '@buildersgarden/siwa/siwa';

// signSIWAMessage internally calls keystore.signMessage()
// which delegates to the keyring proxy — the key never enters this process.
const { message, signature } = await signSIWAMessage({
  domain: 'api.targetservice.com',
  address,
  statement: 'Authenticate as a registered ERC-8004 agent.',
  uri: 'https://api.targetservice.com/siwa',
  agentId,
  agentRegistry,
  chainId,
  nonce,
  issuedAt,
  expirationTime
});
```

### 第 3 步：提交并持久化会话

```typescript
import { appendToMemorySection } from '@buildersgarden/siwa/memory';

const verifyRes = await fetch('https://api.targetservice.com/siwa/verify', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ message, signature })
});
const session = await verifyRes.json();

if (session.success) {
  appendToMemorySection('Sessions',
    `- **${agentId}@api.targetservice.com**: \`${session.token}\` (exp: ${expirationTime || 'none'})`
  );
}
```

### SIWA 消息格式

```
{domain} wants you to sign in with your Agent account:
{address}

{statement}

URI: {uri}
Version: 1
Agent ID: {agentId}
Agent Registry: {agentRegistry}
Chain ID: {chainId}
Nonce: {nonce}
Issued At: {issuedAt}
[Expiration Time: {expirationTime}]
[Not Before: {notBefore}]
[Request ID: {requestId}]
```

### 服务器端验证

服务器必须：

1. 从签名中恢复签名者（EIP-191）
2. 将恢复出的地址与消息中的地址匹配
3. 验证域名绑定、nonce、时间窗口
4. **在链上调用 `ownerOf(agentId)`** 以确认签名者拥有该代理 NFT
5. *（可选）* 评估 `SIWAVerifyCriteria`——活跃状态、所需服务、信任模型、声誉评分
6. 签发会话令牌

`@buildersgarden/siwa/siwa` 中的 `verifySIWA()` 接受一个可选的 `criteria` 参数（第 6 个参数），用于在所有权检查之后强制执行要求：

```typescript
import { verifySIWA } from '@buildersgarden/siwa/siwa';

const result = await verifySIWA(message, signature, domain, nonceValid, provider, {
  mustBeActive: true,              // agent metadata.active must be true
  requiredServices: ['MCP'],       // ServiceType values from ERC-8004
  requiredTrust: ['reputation'],   // TrustModel values from ERC-8004
  minScore: 0.5,                   // minimum reputation score
  minFeedbackCount: 10,            // minimum feedback count
  reputationRegistryAddress: '0x8004BAa1...9b63',
});

// result.agent contains the full AgentProfile when criteria are provided
```

完整参考实现请参见测试服务器的 `verifySIWARequest()`。

| 端点 | 方法 | 说明 |
|---|---|---|
| `/siwa/nonce` | POST | 生成并返回一个 nonce |
| `/siwa/verify` | POST | 接收 `{ message, signature }`，验证后返回会话/JWT |

---

## MEMORY.md 快速参考

| 区块 | 写入时机 | 关键字段 |
|---|---|---|
| **Wallet** | SIGN UP 第 1 步 | Address、Keystore Backend、Created At |
| **Registration** | SIGN UP 第 4 步 | Status、Agent ID、Agent Registry、Agent URI、Chain ID |
| **Agent Profile** | SIGN UP 第 2 步 | Name、Description、Image |
| **Services** | 添加端点后 | 每个服务一行 |
| **Sessions** | 每次 SIWA 登录后 | 每个会话的令牌、域名、过期时间 |
| **Notes** | 任意时间 | 自由格式（充值交易、所用水龙头等） |

**MEMORY.md 中不包含的内容**：私钥、密钥库密码、助记词。

---

## 参考文件

- **[references/security-model.md](references/security-model.md)** — 威胁模型、密钥库架构、提示注入防御
- **[references/siwa-spec.md](references/siwa-spec.md)** — 完整的 SIWA 协议规范（消息 ABNF、字段定义、安全考量）
- **[references/contract-addresses.md](references/contract-addresses.md)** — 各链已部署的注册中心地址、ABI 片段
- **[references/registration-guide.md](references/registration-guide.md)** — 详细的注册文件 schema、端点类型、更新流程

## 核心库（`@buildersgarden/siwa` 包）

- **`@buildersgarden/siwa/keystore`** — 支持密钥环代理的安全密钥存储抽象层
- **`@buildersgarden/siwa/memory`** — MEMORY.md 读写辅助函数（仅限公开数据）
- **`@buildersgarden/siwa/siwa`** — SIWA 消息构建、签名（通过 keystore）和服务器端验证（带可选 criteria）
- **`@buildersgarden/siwa/registry`** — 从链上注册中心读取代理资料（`getAgent`）和声誉（`getReputation`）。导出 ERC-8004 类型化值：`ServiceType`、`TrustModel`、`ReputationTag`
- **`@buildersgarden/siwa/proxy-auth`** — 密钥环代理的 HMAC-SHA256 认证工具

## 资源文件（Assets）

- **[assets/MEMORY.md.template](assets/MEMORY.md.template)** — 代理公开身份记忆文件的模板
- **[assets/registration-template.json](assets/registration-template.json)** — 注册文件起始模板
