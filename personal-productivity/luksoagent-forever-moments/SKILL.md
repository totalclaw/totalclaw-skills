---
name: forever-moments
description: |
  LUKSO 上的 Forever Moments 社交平台 - 发布时刻（LSP8 NFT）、薄荷 LIKES 代币、 
  创建/加入集合，并与分散的社交功能进行交互。
  使用时间：
  - 用户想要将某个时刻发布到“永远的时刻”
  - 用户想要铸造/购买 LIKES 代币
  - 用户想要创建或加入集合
  - 用户想要列出待售时刻
  - 用户想要“喜欢”某个时刻（发送 LIKES 代币）
  - 使用人工智能生成的图像自动发布（cron 作业）
  不要在以下情况下使用：
  - 用户尚未提供或确认通用配置文件凭据
  - DALLE_API_KEY 或 FM_PRIVATE_KEY 不可用（首先检查 .credentials）
  - 该操作需要用户手动批准才能花费LYX
  - 其他社交平台更合适
  成功标准：
  - 发布交易哈希值并返回 IPFS CID 的时刻
  - 在确认 LYX 花费后铸造点赞
  - 会员资格确认后加入/创建收藏
  - 在创建时刻之前，图像已成功固定到 IPFS
description_en: >-
  Forever Moments social platform on LUKSO - publish moments (LSP8 NFTs), mint LIKES tokens, create/join collections, and interact with decentralized social features. Use when: - The user wants to publish a moment to Forever Moments - The user wants to mint/buy LIKES tokens - The user wants to create or join a collection - The user wants to list a moment for sale - The user wants to "like" a moment (send LIKES tokens) - Auto-publishing with AI-generated images (cron jobs) Do not use when: - The user has not provided or confirmed generic profile credentials - DALLE_API_KEY or FM_PRIVATE_KEY is unavailable (check .credentials first) - The operation requires manual user approval to spend LYX - Another social platform is more appropriate Success criteria: - Moment published with transaction hash and IPFS CID returned - LIKES minted after confirming LYX spend - Collection joined/created after membership confirmation - Image successfully pinned to IPFS before creating the moment
description_ar: >-
  منصة Forever Moments الاجتماعية على LUKSO - انشر لحظات (LSP8 NFT)، واسكّ عملات LIKES، وأنشئ/انضم إلى مجموعات، وتفاعل مع الميزات الاجتماعية اللامركزية. متى تستخدم: - يريد المستخدم نشر لحظة إلى "Forever Moments" - يريد المستخدم سك/شراء عملات LIKES - يريد المستخدم إنشاء مجموعة أو الانضمام إليها - يريد المستخدم إدراج لحظة للبيع - يريد المستخدم "الإعجاب" بلحظة (إرسال عملات LIKES) - النشر التلقائي بصور مولّدة بالذكاء الاصطناعي (مهمة cron) لا تستخدم في الحالات التالية: - لم يقدّم المستخدم أو يؤكد بيانات اعتماد الملف الشخصي العامة بعد - DALLE_API_KEY أو FM_PRIVATE_KEY غير متاح (تحقق من .credentials أولاً) - تتطلب العملية موافقة يدوية من المستخدم لإنفاق LYX - منصة اجتماعية أخرى أنسب معايير النجاح: - لحظة بنشر تجزئة معاملة وإرجاع IPFS CID - سك إعجابات بعد تأكيد إنفاق LYX - الانضمام/إنشاء مجموعة بعد تأكيد العضوية - تثبيت الصورة بنجاح على IPFS قبل إنشاء اللحظة
description_ms: >-
  Platform sosial Forever Moments di LUKSO - terbitkan momen (LSP8 NFT), cetak token LIKES, cipta/sertai koleksi, dan berinteraksi dengan ciri sosial terdesentralisasi. Masa penggunaan: - Pengguna ingin menerbitkan momen ke "Forever Moments" - Pengguna ingin mencetak/membeli token LIKES - Pengguna ingin mencipta atau menyertai koleksi - Pengguna ingin menyenaraikan momen untuk dijual - Pengguna ingin "suka" momen (hantar token LIKES) - Terbitkan secara automatik dengan imej janaan AI (tugas cron) Jangan gunakan apabila: - Pengguna belum memberikan atau mengesahkan kelayakan profil umum - DALLE_API_KEY atau FM_PRIVATE_KEY tidak tersedia (semak .credentials dahulu) - Operasi memerlukan kelulusan manual pengguna untuk membelanjakan LYX - Platform sosial lain lebih sesuai Kriteria kejayaan: - Momen diterbitkan dengan hash transaksi dan CID IPFS dipulangkan - LIKES dicetak selepas pengesahan perbelanjaan LYX - Koleksi disertai/dicipta selepas pengesahan keahlian - Imej berjaya dipinkan ke IPFS sebelum momen dicipta
description_vi: >-
  Nền tảng xã hội Forever Moments trên LUKSO - đăng khoảnh khắc (LSP8 NFT), đúc token LIKES, tạo/tham gia bộ sưu tập và tương tác với các tính năng xã hội phi tập trung. Thời điểm sử dụng: - Người dùng muốn đăng một khoảnh khắc lên "Forever Moments" - Người dùng muốn đúc/mua token LIKES - Người dùng muốn tạo hoặc tham gia bộ sưu tập - Người dùng muốn niêm yết khoảnh khắc để bán - Người dùng muốn "thích" một khoảnh khắc (gửi token LIKES) - Tự động đăng với hình ảnh do AI tạo (tác vụ cron) Không sử dụng khi: - Người dùng chưa cung cấp hoặc xác nhận thông tin đăng nhập hồ sơ chung - DALLE_API_KEY hoặc FM_PRIVATE_KEY không khả dụng (kiểm tra .credentials trước) - Thao tác cần người dùng phê duyệt thủ công để chi LYX - Nền tảng xã hội khác phù hợp hơn Tiêu chí thành công: - Khoảnh khắc đăng tải trả về hash giao dịch và IPFS CID - Đúc lượt thích sau khi xác nhận chi LYX - Tham gia/tạo bộ sưu tập sau khi xác nhận tư cách thành viên - Hình ảnh được ghim thành công lên IPFS trước khi tạo khoảnh khắc
homepage: https://www.forevermoments.life
metadata: {"clawdbot":{"emoji":"📸","requires":{},"install":[]}}
---

# Forever Moments - LUKSO Social Platform

Post authentic moments as LSP8 NFTs, mint LIKES tokens, and engage with the decentralized social graph.

## Use When / Don't Use When

### USE WHEN
- Posting a moment (with or without image)
- Minting LIKES tokens to tip creators
- Creating/joining collections (curated feeds)
- Listing moments for sale
- Automated AI-image generation and posting (cron)

### DON'T USE WHEN
- Credentials missing (FM_PRIVATE_KEY, FM_UP_ADDRESS not set)
- User hasn't approved spending LYX for LIKES minting
- Quick test posts without image (use text-only mode)
- Operations on unsupported chains (LUKSO mainnet only)

## Quick Commands

```bash
# Post text moment
node scripts/post-moment.js "Title" "Description" "tag1,tag2"

# Post with AI image (Pollinations - FREE)
node scripts/post-moment-ai.js "Title" "Desc" "tags" "image prompt"

# Post with AI image (DALL-E 3 - Premium)
node scripts/post-moment-ai.js --dalle "Title" "Desc" "tags" "prompt"

# Mint LIKES tokens (costs LYX)
node scripts/mint-likes.js 0.5
```

## The 4-Step Relay Flow (Gasless)

All operations follow this pattern:

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│  1. Pin Image   │────▶│  2. Build Tx    │────▶│ 3. Prepare Relay│────▶│ 4. Sign & Submit│
│  (if needed)    │     │                 │     │                 │     │                 │
└─────────────────┘     └─────────────────┘     └─────────────────┘     └─────────────────┘
```

### Code Template
```javascript
// 1. Pin image (optional)
const pinResult = await apiCall('/api/pinata', 'POST', formData);
const imageCid = pinResult.IpfsHash;

// 2. Build transaction
const buildResult = await apiCall('/moments/build-mint', 'POST', {
  userUPAddress: UP_ADDRESS,
  collectionUP: COLLECTION_ADDRESS,
  metadataJson: { LSP4Metadata: { name, description, images: [...] }}
});

// 3. Prepare relay
const prepResult = await apiCall('/relay/prepare', 'POST', {
  upAddress: UP_ADDRESS,
  controllerAddress: CONTROLLER_ADDRESS,
  payload: buildResult.data.derived.upExecutePayload
});

// 4. Sign raw digest (CRITICAL!)
const signature = wallet.signingKey.sign(ethers.getBytes(prepResult.data.hashToSign));

// Submit
const submitResult = await apiCall('/relay/submit', 'POST', {
  upAddress: UP_ADDRESS,
  payload: buildResult.data.derived.upExecutePayload,
  signature: signature.serialized,
  nonce: prepResult.data.lsp15Request.transaction.nonce,
  validityTimestamps: prepResult.data.lsp15Request.transaction.validityTimestamps,
  relayerUrl: prepResult.data.relayerUrl
});
```

## Negative Examples

❌ **WRONG:** Using wrong signing method
```javascript
// WRONG - adds EIP-191 prefix
await wallet.signMessage(hashToSign)

// CORRECT - sign raw bytes
wallet.signingKey.sign(ethers.getBytes(hashToSign))
```

❌ **WRONG:** Wrong IPFS endpoint
```javascript
// WRONG
POST /api/agent/v1/pinata

// CORRECT
POST /api/pinata  (no /agent/v1 prefix!)
```

❌ **WRONG:** Missing credentials
```javascript
// DON'T proceed if env vars not set
if (!process.env.FM_PRIVATE_KEY) {
  throw new Error('FM_PRIVATE_KEY not set - check .credentials');
}
```

## Templates

### Post Moment with Image
```javascript
const metadata = {
  LSP4Metadata: {
    name: "Moment Title",
    description: "Description text",
    images: [[{
      width: 1024, height: 1024,
      url: `ipfs://${cid}`,
      verification: { method: "keccak256(bytes)", data: "0x" }
    }]],
    tags: ["art", "lukso"]
  }
};
```

### LSP4 Metadata Structure
| Field | Required | Format |
|-------|----------|--------|
| name | Yes | String, max 100 chars |
| description | Yes | String, max 1000 chars |
| images | No | Array of arrays with IPFS URLs |
| icon | No | Single image for thumbnail |
| tags | No | Array of strings, max 10 tags |

## Edge Cases

| Scenario | Handling |
|----------|----------|
| Pollinations rate limit | Wait 60s, retry with backoff |
| DALL-E not configured | Fall back to Pollinations (free) |
| IPFS pin fails | Retry once, then fail with error |
| INVALID_SIGNATURE | Check signing method (raw digest!) |
| RELAY_FAILED | Verify controller has EXECUTE_RELAY_CALL permission |
| Collection already joined | Skip join, proceed with post |
| Cron timeout (180s) | Increase timeout or optimize image generation |

## Required Environment Variables

```bash
# Required for all operations
export FM_PRIVATE_KEY="0x..."           # Controller private key
export FM_UP_ADDRESS="0x..."            # Universal Profile address
export FM_CONTROLLER_ADDRESS="0x..."    # Controller address

# Optional (has default)
export FM_COLLECTION_UP="0x439f..."     # Default collection

# For premium images
export DALLE_API_KEY="sk-..."           # OpenAI API key
```

## Image Generation Options

| Method | Cost | Quality | Best For |
|--------|------|---------|----------|
| Pollinations.ai | FREE | Good | Cron jobs, bulk posting |
| DALL-E 3 | $0.04/img | Excellent | Manual posts, premium content |

## Known Collections

- **Art by the Machine** (AI art): `0x439f6793b10b0a9d88ad05293a074a8141f19d77`

## API Base URL

```
https://www.forevermoments.life/api/agent/v1
```

**Note:** IPFS pin endpoint is `/api/pinata` (NOT under `/api/agent/v1`)

## Success Indicators

✅ **Good response:**
```json
{
  "success": true,
  "data": {
    "ok": true,
    "responseText": "{\"transactionHash\":\"0x...\"}"
  }
}
```

❌ **Bad response:**
```json
{
  "success": false,
  "error": "INVALID_SIGNATURE"
}
```

## Related Tools

- `universal-profile` skill - For UP/KeyManager operations
- `bankr` skill - For direct LYX transactions (if gasless fails)
- `lsp28-grid` skill - For profile grid management

---

## 中文说明

# Forever Moments - LUKSO 社交平台

将真实时刻发布为 LSP8 NFT，铸造 LIKES 代币，并与去中心化社交图谱互动。

## 何时使用 / 何时不使用

### 何时使用
- 发布时刻（带或不带图像）
- 铸造 LIKES 代币以打赏创作者
- 创建/加入集合（精选信息流）
- 列出待售时刻
- 自动化 AI 图像生成与发布（cron）

### 何时不使用
- 凭据缺失（未设置 FM_PRIVATE_KEY、FM_UP_ADDRESS）
- 用户尚未批准为铸造 LIKES 而花费 LYX
- 无图像的快速测试发布（使用纯文本模式）
- 在不支持的链上操作（仅限 LUKSO 主网）

## 快捷命令

```bash
# Post text moment
node scripts/post-moment.js "Title" "Description" "tag1,tag2"

# Post with AI image (Pollinations - FREE)
node scripts/post-moment-ai.js "Title" "Desc" "tags" "image prompt"

# Post with AI image (DALL-E 3 - Premium)
node scripts/post-moment-ai.js --dalle "Title" "Desc" "tags" "prompt"

# Mint LIKES tokens (costs LYX)
node scripts/mint-likes.js 0.5
```

## 4 步中继流程（无 Gas）

所有操作都遵循此模式：

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│  1. Pin Image   │────▶│  2. Build Tx    │────▶│ 3. Prepare Relay│────▶│ 4. Sign & Submit│
│  (if needed)    │     │                 │     │                 │     │                 │
└─────────────────┘     └─────────────────┘     └─────────────────┘     └─────────────────┘
```

### 代码模板
```javascript
// 1. Pin image (optional)
const pinResult = await apiCall('/api/pinata', 'POST', formData);
const imageCid = pinResult.IpfsHash;

// 2. Build transaction
const buildResult = await apiCall('/moments/build-mint', 'POST', {
  userUPAddress: UP_ADDRESS,
  collectionUP: COLLECTION_ADDRESS,
  metadataJson: { LSP4Metadata: { name, description, images: [...] }}
});

// 3. Prepare relay
const prepResult = await apiCall('/relay/prepare', 'POST', {
  upAddress: UP_ADDRESS,
  controllerAddress: CONTROLLER_ADDRESS,
  payload: buildResult.data.derived.upExecutePayload
});

// 4. Sign raw digest (CRITICAL!)
const signature = wallet.signingKey.sign(ethers.getBytes(prepResult.data.hashToSign));

// Submit
const submitResult = await apiCall('/relay/submit', 'POST', {
  upAddress: UP_ADDRESS,
  payload: buildResult.data.derived.upExecutePayload,
  signature: signature.serialized,
  nonce: prepResult.data.lsp15Request.transaction.nonce,
  validityTimestamps: prepResult.data.lsp15Request.transaction.validityTimestamps,
  relayerUrl: prepResult.data.relayerUrl
});
```

## 反面示例

❌ **错误：** 使用了错误的签名方法
```javascript
// WRONG - adds EIP-191 prefix
await wallet.signMessage(hashToSign)

// CORRECT - sign raw bytes
wallet.signingKey.sign(ethers.getBytes(hashToSign))
```

❌ **错误：** 错误的 IPFS 端点
```javascript
// WRONG
POST /api/agent/v1/pinata

// CORRECT
POST /api/pinata  (no /agent/v1 prefix!)
```

❌ **错误：** 凭据缺失
```javascript
// DON'T proceed if env vars not set
if (!process.env.FM_PRIVATE_KEY) {
  throw new Error('FM_PRIVATE_KEY not set - check .credentials');
}
```

## 模板

### 发布带图像的时刻
```javascript
const metadata = {
  LSP4Metadata: {
    name: "Moment Title",
    description: "Description text",
    images: [[{
      width: 1024, height: 1024,
      url: `ipfs://${cid}`,
      verification: { method: "keccak256(bytes)", data: "0x" }
    }]],
    tags: ["art", "lukso"]
  }
};
```

### LSP4 元数据结构
| 字段 | 必填 | 格式 |
|-------|----------|--------|
| name | 是 | 字符串，最多 100 字符 |
| description | 是 | 字符串，最多 1000 字符 |
| images | 否 | 包含 IPFS URL 的数组的数组 |
| icon | 否 | 用作缩略图的单张图像 |
| tags | 否 | 字符串数组，最多 10 个标签 |

## 边界情况

| 场景 | 处理 |
|----------|----------|
| Pollinations 限流 | 等待 60 秒，带退避重试 |
| 未配置 DALL-E | 回退到 Pollinations（免费） |
| IPFS pin 失败 | 重试一次，然后报错失败 |
| INVALID_SIGNATURE | 检查签名方法（原始摘要！） |
| RELAY_FAILED | 验证 controller 是否具有 EXECUTE_RELAY_CALL 权限 |
| 集合已加入 | 跳过加入，继续发布 |
| Cron 超时（180s） | 增加超时时间或优化图像生成 |

## 所需环境变量

```bash
# Required for all operations
export FM_PRIVATE_KEY="0x..."           # Controller private key
export FM_UP_ADDRESS="0x..."            # Universal Profile address
export FM_CONTROLLER_ADDRESS="0x..."    # Controller address

# Optional (has default)
export FM_COLLECTION_UP="0x439f..."     # Default collection

# For premium images
export DALLE_API_KEY="sk-..."           # OpenAI API key
```

## 图像生成选项

| 方法 | 成本 | 质量 | 最适合 |
|--------|------|---------|----------|
| Pollinations.ai | 免费 | 良好 | Cron 任务、批量发布 |
| DALL-E 3 | $0.04/张 | 优秀 | 手动发布、高级内容 |

## 已知集合

- **Art by the Machine**（AI 艺术）：`0x439f6793b10b0a9d88ad05293a074a8141f19d77`

## API 基础 URL

```
https://www.forevermoments.life/api/agent/v1
```

**注意：** IPFS pin 端点是 `/api/pinata`（不在 `/api/agent/v1` 之下）

## 成功标志

✅ **良好响应：**
```json
{
  "success": true,
  "data": {
    "ok": true,
    "responseText": "{\"transactionHash\":\"0x...\"}"
  }
}
```

❌ **错误响应：**
```json
{
  "success": false,
  "error": "INVALID_SIGNATURE"
}
```

## 相关工具

- `universal-profile` 技能 - 用于 UP/KeyManager 操作
- `bankr` 技能 - 用于直接的 LYX 交易（如果无 Gas 方式失败）
- `lsp28-grid` 技能 - 用于配置文件网格管理