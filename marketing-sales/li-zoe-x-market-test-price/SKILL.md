---
name: okx-dex-market-price
description: |
  从 OKX DEX 市场价格 API (v6) 获取代币价格。当用户想要执行以下操作时，请使用此技能：
  1. 获取支持的 EVM/Solana 链上一种或多种代币的最新价格
  2.投资组合或UI批量查询代币价格（每次请求最多100个代币）
  3. 构建需要实时DEX市场价格数据的应用
  核心价值：使用 JSON 正文正确验证 POST 请求、HMAC-SHA256 签名
  包括预哈希中的主体，以及批量请求/响应的正确处理。
description_en: "Get token prices from the OKX DEX market price API (v6). Use this skill when the user wants to: 1. Get the latest prices for one or more tokens on supported EVM/Solana chains 2. Batch query token prices for a portfolio or UI (up to 100 tokens per request) 3. Build apps that need real-time DEX market price data Core value: correctly authenticate POST requests using the JSON body, HMAC-SHA256 signing including the body in the pre-hash, and correct handling of batch requests/responses."
description_ar: "الحصول على أسعار الرموز من أسعار سوق OKX DEX API (v6). استخدم هذه المهارة عندما يريد المستخدم: 1. الحصول على أحدث أسعار لرمز واحد أو أكثر على سلاسل EVM/Solana المدعومة 2. استعلام جماعي عن أسعار الرموز للمحفظة أو واجهة المستخدم (حتى 100 رمز لكل طلب) 3. بناء تطبيقات تحتاج إلى بيانات أسعار سوق DEX الفورية. القيمة الأساسية: التحقق الصحيح من طلبات POST باستخدام نص JSON، توقيع HMAC-SHA256 بما في ذلك النص في التجزئة المسبقة، والمعالجة الصحيحة للطلبات/الاستجابات الجماعية."
description_ms: "Dapatkan harga token daripada harga pasaran OKX DEX API (v6). Gunakan Kemahiran ini apabila pengguna ingin: 1. Mendapatkan harga terkini satu atau lebih token pada rantaian EVM/Solana yang disokong 2. Pertanyaan pukal harga token untuk portfolio atau UI (maksimum 100 token setiap permintaan) 3. Membina aplikasi yang memerlukan data harga pasaran DEX masa nyata. Nilai teras: pengesahan betul permintaan POST menggunakan badan JSON, tandatangan HMAC-SHA256 termasuk badan dalam pra-hash, serta pengendalian betul permintaan/respons pukal."
description_vi: "Lấy giá token từ giá thị trường OKX DEX API (v6). Sử dụng Kỹ năng này khi người dùng muốn: 1. Lấy giá mới nhất của một hoặc nhiều token trên chuỗi EVM/Solana được hỗ trợ 2. Truy vấn hàng loạt giá token cho danh mục đầu tư hoặc UI (tối đa 100 token mỗi yêu cầu) 3. Xây dựng ứng dụng cần dữ liệu giá thị trường DEX thời gian thực. Giá trị cốt lõi: xác thực đúng yêu cầu POST bằng nội dung JSON, chữ ký HMAC-SHA256 bao gồm phần thân trong quá trình băm trước, và xử lý đúng yêu cầu/phản hồi hàng loạt."
version: 1.0.0
allowed_tools: [bash_tool, create_file, str_replace, view]
required_context: [api_key, secret_key, passphrase]
license: MIT
author: Claude Assistant
tags: [defi, dex, okx, market, price, web3, token, evm, solana, batch]
---

# OKX DEX Market Price API Skill

## Overview

This skill generates production-ready code for fetching **token prices** from the **OKX DEX Market Price API v6**. The API returns the latest price for one or more tokens on a given chain. It is a **batch endpoint**: you send a list of `(chainIndex, tokenContractAddress)` and receive a list of price results.

**Key capabilities:**
- Authenticated **POST** API requests with HMAC-SHA256 signing (prehash includes request body)
- **Batch support**: 1–100 tokens per request
- Multi-chain support (Ethereum, BSC, Polygon, Arbitrum, Base, Solana, etc.)
- Response includes `time` (price timestamp in ms) and `price` (string for precision)

## Prerequisites

### Required Credentials
- `OKX_ACCESS_KEY` — API key
- `OKX_SECRET_KEY` — Secret key for HMAC signing
- `OKX_PASSPHRASE` — Account passphrase

### Environment
- **Python**: `requests`, `hmac`, `hashlib`, `base64`, `datetime`, `json` (stdlib except `requests`)
- **Node.js**: `axios` or `node-fetch`, built-in `crypto`
- No blockchain dependencies (read-only HTTP API)

### API Endpoint
```
POST https://web3.okx.com/api/v6/dex/market/price
```

## Workflow

### Step 1: Validate User Input

1. **Request body** — Must be a **JSON array** of 1–100 objects. Each object:
   - `chainIndex` (String, required): Supported chain ID, e.g. `"1"` = Ethereum, `"56"` = BSC.
   - `tokenContractAddress` (String, required): Token contract address.
     - **EVM**: 42-character hex, **all lowercase** (e.g. `0x382bb369d343125bfb2117af9c149795c6c65c50`).
     - **Native token** (ETH, BNB, etc.): use `0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee`.
     - Solana: base58 address.

2. **Batch size** — Between 1 and 100 (inclusive). Empty array or >100 items will result in API error.

### Step 2: Construct Authentication Headers (POST)

OKX API requires HMAC-SHA256 signed requests. For **POST**, the **body is part of the prehash**.

**Headers:**
```
Content-Type: application/json
OK-ACCESS-KEY: <api_key>
OK-ACCESS-SIGN: <hmac_signature>
OK-ACCESS-PASSPHRASE: <passphrase>
OK-ACCESS-TIMESTAMP: <iso8601_timestamp>
```

**Signing algorithm (POST):**
```
timestamp = ISO 8601 UTC (e.g. "2025-01-15T12:00:00.000Z")
request_path = "/api/v6/dex/market/price"   // no query string for this endpoint
body = exact JSON string that will be sent (e.g. '[{"chainIndex":"1","tokenContractAddress":"0x..."}]'
prehash = timestamp + "POST" + request_path + body
signature = Base64(HMAC-SHA256(secret_key, prehash))
```

**CRITICAL for POST:**
- The **body** must be the **exact** JSON string (same as sent). No extra spaces; use canonical JSON (e.g. no extra whitespace).
- Method is uppercase `"POST"`.
- Request path is **without** query string (this endpoint has no query params).

### Step 3: Send Request and Parse Response

**Request body example:**
```json
[
  { "chainIndex": "1", "tokenContractAddress": "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48" },
  { "chainIndex": "56", "tokenContractAddress": "0x382bb369d343125bfb2117af9c149795c6c65c50" }
]
```

**Success response structure:**
```json
{
  "code": "0",
  "data": [
    {
      "chainIndex": "1",
      "tokenContractAddress": "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48",
      "time": "1716892020000",
      "price": "1.00012345"
    }
  ],
  "msg": ""
}
```

**Fields:**
- `code`: `"0"` = success; non-zero = error (see `msg`).
- `data`: Array of price objects, one per requested token (order may match request).
- `chainIndex`, `tokenContractAddress`: Echo of request.
- `time`: Price timestamp in **Unix milliseconds** (string).
- `price`: Latest token price (string to preserve precision).

### Step 4: Format Output for User

- Convert `price` (string) to number only when needed for display/math to avoid precision loss.
- Use `time` for “price as of” display (e.g. convert ms to local time).
- If `code !== "0"`, surface `msg` and do not treat as success.

## Best Practices

### Security
- **Never hardcode** API credentials; use environment variables or secure config.
- **Never log** secret key or raw signature.
- Validate `tokenContractAddress` format (EVM hex length/case, Solana base58) before sending.

### POST body and signing
- Use **identical** JSON string for both signing and request body (no re-pretty-print between sign and send).
- In Python: `json.dumps(payload, separators=(',', ':'))` for deterministic output.
- In JavaScript: `JSON.stringify(payload)` — ensure no trailing spaces.

### Error handling
- Check `response["code"] == "0"` before using `data`.
- Empty or invalid `tokenParamList` (e.g. empty list or >100 items) returns param error.
- HTTP 401 = auth failure (check prehash: timestamp + "POST" + path + body).
- HTTP 429 = rate limit; implement backoff.

### Rate limits
- Respect OKX rate limits; cache prices when polling frequently.

## Examples

### Example 1: Python — Batch get token prices

```python
import os
import json
import hmac
import hashlib
import base64
import requests
from datetime import datetime, timezone

API_KEY = os.environ["OKX_ACCESS_KEY"]
SECRET_KEY = os.environ["OKX_SECRET_KEY"]
PASSPHRASE = os.environ["OKX_PASSPHRASE"]
BASE_URL = "https://web3.okx.com"
PRICE_PATH = "/api/v6/dex/market/price"

def get_prices(token_param_list):
    # 1–100 items
    if not token_param_list or len(token_param_list) > 100:
        raise ValueError("token_param_list must have 1–100 items")

    body = json.dumps(token_param_list, separators=(',', ':'))
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
    prehash = timestamp + "POST" + PRICE_PATH + body
    signature = base64.b64encode(
        hmac.new(SECRET_KEY.encode(), prehash.encode(), hashlib.sha256).digest()
    ).decode()

    headers = {
        "Content-Type": "application/json",
        "OK-ACCESS-KEY": API_KEY,
        "OK-ACCESS-SIGN": signature,
        "OK-ACCESS-PASSPHRASE": PASSPHRASE,
        "OK-ACCESS-TIMESTAMP": timestamp,
    }
    resp = requests.post(BASE_URL + PRICE_PATH, headers=headers, data=body, timeout=30)
    resp.raise_for_status()
    data = resp.json()

    if data.get("code") != "0":
        raise Exception(f"OKX API error: {data.get('msg', 'Unknown')}")
    return data.get("data", [])

# One token on Ethereum (USDC)
payload = [{"chainIndex": "1", "tokenContractAddress": "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48"}]
prices = get_prices(payload)
for p in prices:
    print(f"{p['tokenContractAddress']} @ {p['time']}: {p['price']}")
```

### Example 2: Node.js — POST with body in prehash

```javascript
const crypto = require("crypto");
const https = require("https");

const API_KEY = process.env.OKX_ACCESS_KEY;
const SECRET_KEY = process.env.OKX_SECRET_KEY;
const PASSPHRASE = process.env.OKX_PASSPHRASE;
const BASE = "https://web3.okx.com";
const PATH = "/api/v6/dex/market/price";

function getPrices(tokenParamList) {
  const body = JSON.stringify(tokenParamList);
  const timestamp = new Date().toISOString();
  const prehash = timestamp + "POST" + PATH + body;
  const signature = crypto.createHmac("sha256", SECRET_KEY).update(prehash).digest("base64");

  const options = {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "OK-ACCESS-KEY": API_KEY,
      "OK-ACCESS-SIGN": signature,
      "OK-ACCESS-PASSPHRASE": PASSPHRASE,
      "OK-ACCESS-TIMESTAMP": timestamp,
    },
  };

  return new Promise((resolve, reject) => {
    const req = https.request(BASE + PATH, options, (res) => {
      let data = "";
      res.on("data", (chunk) => (data += chunk));
      res.on("end", () => {
        const json = JSON.parse(data);
        if (json.code !== "0") reject(new Error(json.msg || "API error"));
        else resolve(json.data || []);
      });
    });
    req.on("error", reject);
    req.write(body);
    req.end();
  });
}
```

## Troubleshooting

| Problem | Cause | Solution |
|--------|-------|----------|
| 401 Unauthorized | Signature mismatch | Ensure prehash = timestamp + "POST" + path + **exact body**; same body for sign and request. |
| tokenParamList param error | Empty or >100 items | Send array with 1–100 elements. |
| Invalid token address | Wrong format or chain | EVM: 42-char hex lowercase; use native token placeholder for ETH/BNB. |
| code non-zero | API / param error | Read `msg`; check chain support and address validity. |
| Missing price for a token | Token not supported or no liquidity | API may omit or fail for that pair; check supported chains/tokens. |

## Reference: Common Chain IDs

| Chain     | chainIndex |
|----------|------------|
| Ethereum | 1          |
| BSC      | 56         |
| Polygon  | 137        |
| Arbitrum | 42161      |
| Optimism | 10         |
| Base     | 8453       |
| Solana   | 501        |
| Unichain | 130        |

## Reference: Request/Response Summary

| Item | Description |
|------|-------------|
| Method | POST |
| URL | `https://web3.okx.com/api/v6/dex/market/price` |
| Body | JSON array of `{ "chainIndex": string, "tokenContractAddress": string }`, length 1–100 |
| Success code | `"0"` |
| data[] | `chainIndex`, `tokenContractAddress`, `time` (ms string), `price` (string) |

---

## 中文说明

# OKX DEX 市场价格 API 技能

## 概述

本技能生成可用于生产环境的代码，用于从 **OKX DEX 市场价格 API v6** 获取**代币价格**。该 API 返回指定链上一种或多种代币的最新价格。它是一个**批量端点**：你发送一个 `(chainIndex, tokenContractAddress)` 列表，并接收一个价格结果列表。

**核心能力：**
- 使用 HMAC-SHA256 签名的已认证 **POST** API 请求（预哈希包含请求正文）
- **批量支持**：每次请求 1–100 个代币
- 多链支持（Ethereum、BSC、Polygon、Arbitrum、Base、Solana 等）
- 响应包含 `time`（价格时间戳，单位为毫秒）和 `price`（为保证精度使用字符串）

## 前提条件

### 所需凭证
- `OKX_ACCESS_KEY` — API 密钥
- `OKX_SECRET_KEY` — 用于 HMAC 签名的密钥
- `OKX_PASSPHRASE` — 账户口令

### 环境
- **Python**：`requests`、`hmac`、`hashlib`、`base64`、`datetime`、`json`（除 `requests` 外均为标准库）
- **Node.js**：`axios` 或 `node-fetch`、内置 `crypto`
- 无区块链依赖（只读 HTTP API）

### API 端点
```
POST https://web3.okx.com/api/v6/dex/market/price
```

## 工作流

### 第 1 步：验证用户输入

1. **请求正文** — 必须是包含 1–100 个对象的 **JSON 数组**。每个对象：
   - `chainIndex`（String，必需）：支持的链 ID，例如 `"1"` = Ethereum，`"56"` = BSC。
   - `tokenContractAddress`（String，必需）：代币合约地址。
     - **EVM**：42 个字符的十六进制，**全小写**（例如 `0x382bb369d343125bfb2117af9c149795c6c65c50`）。
     - **原生代币**（ETH、BNB 等）：使用 `0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee`。
     - Solana：base58 地址。

2. **批量大小** — 介于 1 和 100 之间（含）。空数组或超过 100 项将导致 API 错误。

### 第 2 步：构造身份验证请求头（POST）

OKX API 要求使用 HMAC-SHA256 签名的请求。对于 **POST**，**正文是预哈希的一部分**。

**请求头：**
```
Content-Type: application/json
OK-ACCESS-KEY: <api_key>
OK-ACCESS-SIGN: <hmac_signature>
OK-ACCESS-PASSPHRASE: <passphrase>
OK-ACCESS-TIMESTAMP: <iso8601_timestamp>
```

**签名算法（POST）：**
```
timestamp = ISO 8601 UTC (e.g. "2025-01-15T12:00:00.000Z")
request_path = "/api/v6/dex/market/price"   // no query string for this endpoint
body = exact JSON string that will be sent (e.g. '[{"chainIndex":"1","tokenContractAddress":"0x..."}]'
prehash = timestamp + "POST" + request_path + body
signature = Base64(HMAC-SHA256(secret_key, prehash))
```

**POST 关键要点：**
- **正文**必须是**完全一致**的 JSON 字符串（与发送的相同）。不要有多余空格；使用规范的 JSON（例如无多余空白字符）。
- 方法为大写的 `"POST"`。
- 请求路径**不含**查询字符串（此端点没有查询参数）。

### 第 3 步：发送请求并解析响应

**请求正文示例：**
```json
[
  { "chainIndex": "1", "tokenContractAddress": "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48" },
  { "chainIndex": "56", "tokenContractAddress": "0x382bb369d343125bfb2117af9c149795c6c65c50" }
]
```

**成功响应结构：**
```json
{
  "code": "0",
  "data": [
    {
      "chainIndex": "1",
      "tokenContractAddress": "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48",
      "time": "1716892020000",
      "price": "1.00012345"
    }
  ],
  "msg": ""
}
```

**字段：**
- `code`：`"0"` = 成功；非零 = 错误（参见 `msg`）。
- `data`：价格对象数组，每个请求的代币对应一个（顺序可能与请求一致）。
- `chainIndex`、`tokenContractAddress`：请求内容的回显。
- `time`：价格时间戳，单位为 **Unix 毫秒**（字符串）。
- `price`：代币最新价格（字符串，以保留精度）。

### 第 4 步：为用户格式化输出

- 仅在需要用于显示/计算时才将 `price`（字符串）转换为数字，以避免精度损失。
- 使用 `time` 进行"价格截至时间"的显示（例如将毫秒转换为本地时间）。
- 如果 `code !== "0"`，则呈现 `msg` 且不要视为成功。

## 最佳实践

### 安全
- **切勿硬编码** API 凭证；使用环境变量或安全配置。
- **切勿记录**密钥或原始签名。
- 在发送前验证 `tokenContractAddress` 格式（EVM 十六进制长度/大小写、Solana base58）。

### POST 正文与签名
- 对签名和请求正文使用**完全相同**的 JSON 字符串（签名和发送之间不要重新美化格式）。
- 在 Python 中：`json.dumps(payload, separators=(',', ':'))` 以获得确定性输出。
- 在 JavaScript 中：`JSON.stringify(payload)`——确保没有尾随空格。

### 错误处理
- 在使用 `data` 之前检查 `response["code"] == "0"`。
- 空的或无效的 `tokenParamList`（例如空列表或超过 100 项）会返回参数错误。
- HTTP 401 = 认证失败（检查预哈希：timestamp + "POST" + path + body）。
- HTTP 429 = 速率限制；实现退避重试。

### 速率限制
- 遵守 OKX 的速率限制；频繁轮询时缓存价格。

## 示例

### 示例 1：Python — 批量获取代币价格

```python
import os
import json
import hmac
import hashlib
import base64
import requests
from datetime import datetime, timezone

API_KEY = os.environ["OKX_ACCESS_KEY"]
SECRET_KEY = os.environ["OKX_SECRET_KEY"]
PASSPHRASE = os.environ["OKX_PASSPHRASE"]
BASE_URL = "https://web3.okx.com"
PRICE_PATH = "/api/v6/dex/market/price"

def get_prices(token_param_list):
    # 1–100 items
    if not token_param_list or len(token_param_list) > 100:
        raise ValueError("token_param_list must have 1–100 items")

    body = json.dumps(token_param_list, separators=(',', ':'))
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
    prehash = timestamp + "POST" + PRICE_PATH + body
    signature = base64.b64encode(
        hmac.new(SECRET_KEY.encode(), prehash.encode(), hashlib.sha256).digest()
    ).decode()

    headers = {
        "Content-Type": "application/json",
        "OK-ACCESS-KEY": API_KEY,
        "OK-ACCESS-SIGN": signature,
        "OK-ACCESS-PASSPHRASE": PASSPHRASE,
        "OK-ACCESS-TIMESTAMP": timestamp,
    }
    resp = requests.post(BASE_URL + PRICE_PATH, headers=headers, data=body, timeout=30)
    resp.raise_for_status()
    data = resp.json()

    if data.get("code") != "0":
        raise Exception(f"OKX API error: {data.get('msg', 'Unknown')}")
    return data.get("data", [])

# One token on Ethereum (USDC)
payload = [{"chainIndex": "1", "tokenContractAddress": "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48"}]
prices = get_prices(payload)
for p in prices:
    print(f"{p['tokenContractAddress']} @ {p['time']}: {p['price']}")
```

### 示例 2：Node.js — 预哈希中包含正文的 POST

```javascript
const crypto = require("crypto");
const https = require("https");

const API_KEY = process.env.OKX_ACCESS_KEY;
const SECRET_KEY = process.env.OKX_SECRET_KEY;
const PASSPHRASE = process.env.OKX_PASSPHRASE;
const BASE = "https://web3.okx.com";
const PATH = "/api/v6/dex/market/price";

function getPrices(tokenParamList) {
  const body = JSON.stringify(tokenParamList);
  const timestamp = new Date().toISOString();
  const prehash = timestamp + "POST" + PATH + body;
  const signature = crypto.createHmac("sha256", SECRET_KEY).update(prehash).digest("base64");

  const options = {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "OK-ACCESS-KEY": API_KEY,
      "OK-ACCESS-SIGN": signature,
      "OK-ACCESS-PASSPHRASE": PASSPHRASE,
      "OK-ACCESS-TIMESTAMP": timestamp,
    },
  };

  return new Promise((resolve, reject) => {
    const req = https.request(BASE + PATH, options, (res) => {
      let data = "";
      res.on("data", (chunk) => (data += chunk));
      res.on("end", () => {
        const json = JSON.parse(data);
        if (json.code !== "0") reject(new Error(json.msg || "API error"));
        else resolve(json.data || []);
      });
    });
    req.on("error", reject);
    req.write(body);
    req.end();
  });
}
```

## 故障排查

| 问题 | 原因 | 解决方案 |
|--------|-------|----------|
| 401 Unauthorized | 签名不匹配 | 确保 prehash = timestamp + "POST" + path + **exact body**；签名和请求使用相同正文。 |
| tokenParamList 参数错误 | 空或超过 100 项 | 发送包含 1–100 个元素的数组。 |
| 无效的代币地址 | 格式或链错误 | EVM：42 字符十六进制小写；ETH/BNB 使用原生代币占位符。 |
| code 非零 | API / 参数错误 | 读取 `msg`；检查链支持情况和地址有效性。 |
| 某个代币缺少价格 | 代币不受支持或无流动性 | API 可能会针对该交易对省略或失败；检查支持的链/代币。 |

## 参考：常见链 ID

| 链     | chainIndex |
|----------|------------|
| Ethereum | 1          |
| BSC      | 56         |
| Polygon  | 137        |
| Arbitrum | 42161      |
| Optimism | 10         |
| Base     | 8453       |
| Solana   | 501        |
| Unichain | 130        |

## 参考：请求/响应摘要

| 项目 | 描述 |
|------|-------------|
| 方法 | POST |
| URL | `https://web3.okx.com/api/v6/dex/market/price` |
| 正文 | `{ "chainIndex": string, "tokenContractAddress": string }` 的 JSON 数组，长度 1–100 |
| 成功代码 | `"0"` |
| data[] | `chainIndex`、`tokenContractAddress`、`time`（毫秒字符串）、`price`（字符串） |
