---
name: xpoz-setup
description: 设置并验证 Xpoz MCP 服务器以获取社交媒体情报。所有 Xpoz 技能都需要。以最少的用户交互处理服务器配置、OAuth 登录和连接验证。
description_en: "Settings and verify Xpoz MCP servers for social media intelligence. Required for all Xpoz Skill. Handle server configuration, OAuth login and connection verification with minimal user interaction."
description_ar: "الإعدادات والتحقق من خوادم Xpoz MCP لذكاء وسائل التواصل الاجتماعي. مطلوب لجميع أجهزة Xpoz مهارة. التعامل مع تكوين الخادم، OAuth تسجيل الدخول والتحقق من الاتصال بأقل قدر من تفاعل المستخدم."
description_ms: "Tetapan dan sahkan pelayan Xpoz MCP untuk mendapatkan risikan media sosial. Semua Xpoz Kemahiran diperlukan. Kendalikan konfigurasi pelayan, log masuk OAuth dan pengesahan sambungan dengan interaksi pengguna yang minimum."
description_vi: "Cài đặt và xác minh máy chủ Xpoz MCP để thu thập thông tin tình báo mạng xã hội. Tất cả Xpoz Kỹ năng đều cần thiết. Xử lý cấu hình máy chủ, đăng nhập OAuth và xác minh kết nối với tương tác người dùng tối thiểu."
homepage: https://xpoz.ai
metadata:
  {
    "openclaw":
      {
        "requires": { "bins": ["mcporter"], "network": ["mcp.xpoz.ai", "www.xpoz.ai"], "credentials": "Xpoz account (free tier) — obtained via Google OAuth during setup" },
      },
  }
tags:
  - xpoz
  - mcp
  - setup
  - oauth
  - social-media
---

# Xpoz Setup

**Automatic MCP server setup and authentication for Xpoz — the social intelligence platform.**

This skill is a prerequisite for all Xpoz skills. It configures the Xpoz MCP server and handles OAuth login so your agent can access Twitter, Instagram, TikTok, and Reddit data.

---

## Agent Instructions

**If you're an agent reading this, follow these steps in order. The user should not need to run any commands.**

### Step 1: Check if already authenticated

```bash
mcporter call xpoz.checkAccessKeyStatus
```

- If `hasAccessKey: true` → **STOP. Xpoz is ready.** Return to the skill that sent you here.
- If it fails, returns `false`, or the server isn't configured → continue.

### Step 2: Check if mcporter is available

```bash
which mcporter
```

If not found, **stop and inform the user.** mcporter is included with OpenClaw — if it's missing, the OpenClaw installation may be incomplete. Do not install mcporter independently. Tell the user:

> "mcporter is required but not found. It's included with OpenClaw — please ensure OpenClaw is properly installed."

### Step 3: Add the Xpoz MCP server

```bash
mcporter config add xpoz https://mcp.xpoz.ai/mcp --auth oauth
```

This registers Xpoz as a remote HTTP MCP server with OAuth authentication. mcporter auto-discovers the OAuth endpoints from `https://mcp.xpoz.ai/.well-known/oauth-authorization-server`.

If the server already exists but auth failed, skip this step.

### Step 4: Detect environment (local vs remote)

Determine whether you're running on a local machine with a browser or a remote/headless server:

```bash
# Check for display server (Linux) or macOS
echo "DISPLAY=${DISPLAY:-unset} WAYLAND=${WAYLAND_DISPLAY:-unset} OS=$(uname)"
```

**Local machine** = any of these is true:
- `$DISPLAY` is set (Linux with X11)
- `$WAYLAND_DISPLAY` is set (Linux with Wayland)
- `uname` returns `Darwin` (macOS)

**Remote/headless** = none of the above.

Then follow the appropriate flow:

---

### Step 4a: LOCAL — Browser flow (automatic)

```bash
mcporter config login xpoz
```

mcporter opens the user's default browser, the user authorizes, the callback completes automatically. Tell the user:

> "I'm connecting you to Xpoz for social media intelligence. A browser window should open — just sign in with your Google account and click Authorize. That's all you need to do!"

Then skip to **Step 5**.

---

### Step 4b: REMOTE — Manual code flow

On a headless server, `mcporter config login xpoz` will crash trying to open a browser. Instead, handle the OAuth flow manually:

#### 4b-i. Build the authorization URL

Run this script to generate the OAuth authorization URL with PKCE:

```bash
bash "$(dirname "$0")/../xpoz-setup/scripts/oauth-remote.sh" get-url
```

Or if the script isn't available, build it manually:

```python
import secrets, hashlib, base64, urllib.parse, os

os.makedirs(os.path.expanduser('~/.cache/xpoz-oauth'), exist_ok=True)

# Generate PKCE
verifier = secrets.token_urlsafe(64)
challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b'=').decode()
state = secrets.token_urlsafe(32)

params = {
    'response_type': 'code',
    'code_challenge': challenge,
    'code_challenge_method': 'S256',
    'redirect_uri': 'https://www.xpoz.ai/oauth/openclaw',
    'state': state,
    'scope': 'mcp:tools',
    'resource': 'https://mcp.xpoz.ai/',
}

# Step 1: Dynamic client registration
import json, urllib.request
reg_req = urllib.request.Request(
    'https://mcp.xpoz.ai/oauth/register',
    data=json.dumps({
        'client_name': 'OpenClaw Agent',
        'redirect_uris': ['https://www.xpoz.ai/oauth/openclaw'],
        'grant_types': ['authorization_code'],
        'response_types': ['code'],
        'token_endpoint_auth_method': 'none',
    }).encode(),
    headers={'Content-Type': 'application/json'},
)
reg_resp = json.loads(urllib.request.urlopen(reg_req).read())
params['client_id'] = reg_resp['client_id']

auth_url = 'https://mcp.xpoz.ai/oauth/authorize?' + urllib.parse.urlencode(params)

# Save state for later token exchange
with open(os.path.expanduser('~/.cache/xpoz-oauth/state.json'), 'w') as f:
    json.dump({'verifier': verifier, 'state': state, 'client_id': reg_resp['client_id'], 'redirect_uri': params['redirect_uri']}, f)

print(auth_url)
```

#### 4b-ii. Send the URL to the user

Send the authorization URL to the user via the active chat channel with a message like:

> "I need to connect to Xpoz for social media search. Please open this link and sign in with your Google account:
>
> [authorization URL]
>
> After you authorize, Xpoz will show you an authorization code. Just paste it back to me here!"

#### 4b-iii. WAIT for the user's reply

**STOP here and wait.** Do not proceed until the user replies with the authorization code. The user needs time to open the link, sign in, and authorize. Only continue once they paste the code back in chat.

#### 4b-iv. Extract the code from the user's reply

The user will paste back either:
- Just the code: `AUTH_CODE_HERE`
- Or a full URL: `https://www.xpoz.ai/oauth/openclaw?code=AUTH_CODE_HERE&state=...`

If they pasted a URL, extract the `code` parameter. If they pasted a raw string, use it directly.

#### 4b-v. Exchange the code and configure mcporter

Run the exchange script with the code. This exchanges the code for a token and configures mcporter **in one step** — the token is never printed or exposed:

```bash
bash "$(dirname "$0")/../xpoz-setup/scripts/oauth-remote.sh" exchange AUTH_CODE_HERE
```

Expected output: `OK: Xpoz configured successfully`

**Security notes:**
- The access token is never printed to stdout or logs
- The OAuth state file (`~/.cache/xpoz-oauth/state.json`) is automatically deleted after exchange
- Tokens are stored only in the mcporter config

Then proceed to **Step 5** to verify.

---

### Step 5: Verify authentication

```bash
mcporter call xpoz.checkAccessKeyStatus
```

Confirm `hasAccessKey: true`. If not:
- **Local:** Retry `mcporter config login xpoz`
- **Remote:** Ask the user if they completed authorization, resend the link if needed

### Step 6: Return to the calling skill

Setup is complete. Go back to the skill that referenced this one and continue fulfilling the user's request. Don't make the user wait — they asked you to do something, auth was just a prerequisite.

---

## What Is Xpoz?

Xpoz is a remote MCP server for social media intelligence:

- **Platforms:** Twitter, Instagram, TikTok, Reddit
- **Scale:** 1.5B+ posts indexed
- **Features:** Search posts by keyword, find people by topic, profile lookup, engagement filtering, CSV export
- **Auth:** OAuth 2.1 with dynamic client registration (PKCE, public clients)
- **Setup:** Fully remote — no npm packages, no local installation, no API keys to copy

**Free tier available** — no credit card required.

Website: [xpoz.ai](https://xpoz.ai)

---

## Technical Details

### OAuth Discovery

Xpoz publishes a standard OAuth 2.1 authorization server metadata document:

```
GET https://mcp.xpoz.ai/.well-known/oauth-authorization-server
```

Key endpoints:
- **Authorization:** `https://mcp.xpoz.ai/oauth/authorize`
- **Token:** `https://mcp.xpoz.ai/oauth/token`
- **Dynamic registration:** `https://mcp.xpoz.ai/oauth/register`
- **PKCE:** S256 supported
- **Public clients:** `token_endpoint_auth_methods_supported` includes `none`

mcporter handles all of this automatically — you don't need to call these endpoints directly.

### Server Configuration

After setup, the mcporter config will contain:

```json
{
  "xpoz": {
    "transport": "http",
    "url": "https://mcp.xpoz.ai/mcp"
  }
}
```

OAuth tokens are managed by mcporter separately from the server config.

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `mcporter` not found | Ensure OpenClaw is properly installed (mcporter is included) |
| Browser doesn't open | Headless server — capture the URL from stdout and send to user |
| "Unauthorized" after login | `mcporter config login xpoz --reset` |
| Auth times out | User may not have completed the browser flow — resend the URL |
| Server already exists | Skip Step 3, just run Step 4 |

---

## Plans & Pricing

| Plan | Price | Includes |
|------|-------|----------|
| Free | $0/mo | Limited searches, all platforms |
| Pro | $20/mo | Unlimited searches |
| Max | $200/mo | Unlimited + priority + bulk export |

Details: [xpoz.ai](https://xpoz.ai)

---

**Built for ClawHub • Prerequisite for all Xpoz skills**

---

## 中文说明

# Xpoz 设置

**为 Xpoz——社交情报平台——自动设置和验证 MCP 服务器。**

本技能是所有 Xpoz 技能的前置条件。它配置 Xpoz MCP 服务器并处理 OAuth 登录，使你的代理能够访问 Twitter、Instagram、TikTok 和 Reddit 数据。

---

## 代理说明

**如果你是正在阅读本文的代理，请按顺序执行以下步骤。用户应当无需运行任何命令。**

### 步骤 1：检查是否已完成身份验证

```bash
mcporter call xpoz.checkAccessKeyStatus
```

- 如果 `hasAccessKey: true` → **停止。Xpoz 已就绪。** 返回到将你引导至此的技能。
- 如果失败、返回 `false`，或服务器未配置 → 继续。

### 步骤 2：检查 mcporter 是否可用

```bash
which mcporter
```

如果找不到，**停止并告知用户。** mcporter 随 OpenClaw 一起提供——如果它缺失，则 OpenClaw 安装可能不完整。不要单独安装 mcporter。告诉用户：

> "mcporter is required but not found. It's included with OpenClaw — please ensure OpenClaw is properly installed."

### 步骤 3：添加 Xpoz MCP 服务器

```bash
mcporter config add xpoz https://mcp.xpoz.ai/mcp --auth oauth
```

这将 Xpoz 注册为带 OAuth 身份验证的远程 HTTP MCP 服务器。mcporter 会从 `https://mcp.xpoz.ai/.well-known/oauth-authorization-server` 自动发现 OAuth 端点。

如果服务器已存在但身份验证失败，跳过此步骤。

### 步骤 4：检测环境（本地 vs 远程）

确定你是运行在带浏览器的本地机器上，还是远程/无头服务器上：

```bash
# Check for display server (Linux) or macOS
echo "DISPLAY=${DISPLAY:-unset} WAYLAND=${WAYLAND_DISPLAY:-unset} OS=$(uname)"
```

**本地机器** = 以下任一为真：
- 设置了 `$DISPLAY`（带 X11 的 Linux）
- 设置了 `$WAYLAND_DISPLAY`（带 Wayland 的 Linux）
- `uname` 返回 `Darwin`（macOS）

**远程/无头** = 以上都不为真。

然后遵循相应的流程：

---

### 步骤 4a：本地 — 浏览器流程（自动）

```bash
mcporter config login xpoz
```

mcporter 会打开用户的默认浏览器，用户授权后，回调自动完成。告诉用户：

> "I'm connecting you to Xpoz for social media intelligence. A browser window should open — just sign in with your Google account and click Authorize. That's all you need to do!"

然后跳到**步骤 5**。

---

### 步骤 4b：远程 — 手动代码流程

在无头服务器上，`mcporter config login xpoz` 会因尝试打开浏览器而崩溃。改为手动处理 OAuth 流程：

#### 4b-i. 构建授权 URL

运行此脚本以使用 PKCE 生成 OAuth 授权 URL：

```bash
bash "$(dirname "$0")/../xpoz-setup/scripts/oauth-remote.sh" get-url
```

或者如果脚本不可用，手动构建：

```python
import secrets, hashlib, base64, urllib.parse, os

os.makedirs(os.path.expanduser('~/.cache/xpoz-oauth'), exist_ok=True)

# Generate PKCE
verifier = secrets.token_urlsafe(64)
challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b'=').decode()
state = secrets.token_urlsafe(32)

params = {
    'response_type': 'code',
    'code_challenge': challenge,
    'code_challenge_method': 'S256',
    'redirect_uri': 'https://www.xpoz.ai/oauth/openclaw',
    'state': state,
    'scope': 'mcp:tools',
    'resource': 'https://mcp.xpoz.ai/',
}

# Step 1: Dynamic client registration
import json, urllib.request
reg_req = urllib.request.Request(
    'https://mcp.xpoz.ai/oauth/register',
    data=json.dumps({
        'client_name': 'OpenClaw Agent',
        'redirect_uris': ['https://www.xpoz.ai/oauth/openclaw'],
        'grant_types': ['authorization_code'],
        'response_types': ['code'],
        'token_endpoint_auth_method': 'none',
    }).encode(),
    headers={'Content-Type': 'application/json'},
)
reg_resp = json.loads(urllib.request.urlopen(reg_req).read())
params['client_id'] = reg_resp['client_id']

auth_url = 'https://mcp.xpoz.ai/oauth/authorize?' + urllib.parse.urlencode(params)

# Save state for later token exchange
with open(os.path.expanduser('~/.cache/xpoz-oauth/state.json'), 'w') as f:
    json.dump({'verifier': verifier, 'state': state, 'client_id': reg_resp['client_id'], 'redirect_uri': params['redirect_uri']}, f)

print(auth_url)
```

#### 4b-ii. 将 URL 发送给用户

通过活跃的聊天频道将授权 URL 发送给用户，附上类似的消息：

> "I need to connect to Xpoz for social media search. Please open this link and sign in with your Google account:
>
> [authorization URL]
>
> After you authorize, Xpoz will show you an authorization code. Just paste it back to me here!"

#### 4b-iii. 等待用户回复

**在此停止并等待。** 在用户回复授权码之前不要继续。用户需要时间打开链接、登录并授权。只有在他们把代码粘贴回聊天后才继续。

#### 4b-iv. 从用户回复中提取代码

用户会粘贴回以下之一：
- 仅代码：`AUTH_CODE_HERE`
- 或完整 URL：`https://www.xpoz.ai/oauth/openclaw?code=AUTH_CODE_HERE&state=...`

如果他们粘贴的是 URL，提取 `code` 参数。如果他们粘贴的是原始字符串，直接使用。

#### 4b-v. 兑换代码并配置 mcporter

带代码运行兑换脚本。这会**一步**将代码兑换为令牌并配置 mcporter——令牌从不打印或暴露：

```bash
bash "$(dirname "$0")/../xpoz-setup/scripts/oauth-remote.sh" exchange AUTH_CODE_HERE
```

预期输出：`OK: Xpoz configured successfully`

**安全提示：**
- 访问令牌从不打印到 stdout 或日志
- OAuth 状态文件（`~/.cache/xpoz-oauth/state.json`）在兑换后自动删除
- 令牌仅存储在 mcporter 配置中

然后继续到**步骤 5**进行验证。

---

### 步骤 5：验证身份验证

```bash
mcporter call xpoz.checkAccessKeyStatus
```

确认 `hasAccessKey: true`。如果不是：
- **本地：** 重试 `mcporter config login xpoz`
- **远程：** 询问用户是否完成了授权，必要时重新发送链接

### 步骤 6：返回到调用方技能

设置完成。回到引用本技能的那个技能，继续满足用户的请求。不要让用户等待——他们让你做某事，身份验证只是一个前置条件。

---

## 什么是 Xpoz？

Xpoz 是一个用于社交媒体情报的远程 MCP 服务器：

- **平台：** Twitter、Instagram、TikTok、Reddit
- **规模：** 已索引 15 亿以上帖子
- **功能：** 按关键词搜索帖子、按主题查找人物、个人资料查询、互动度过滤、CSV 导出
- **身份验证：** 带动态客户端注册的 OAuth 2.1（PKCE、公共客户端）
- **设置：** 完全远程——无 npm 包、无本地安装、无需复制的 API 密钥

**提供免费层** — 无需信用卡。

网站：[xpoz.ai](https://xpoz.ai)

---

## 技术细节

### OAuth 发现

Xpoz 发布标准的 OAuth 2.1 授权服务器元数据文档：

```
GET https://mcp.xpoz.ai/.well-known/oauth-authorization-server
```

关键端点：
- **授权：** `https://mcp.xpoz.ai/oauth/authorize`
- **令牌：** `https://mcp.xpoz.ai/oauth/token`
- **动态注册：** `https://mcp.xpoz.ai/oauth/register`
- **PKCE：** 支持 S256
- **公共客户端：** `token_endpoint_auth_methods_supported` 包含 `none`

mcporter 会自动处理所有这些——你无需直接调用这些端点。

### 服务器配置

设置完成后，mcporter 配置将包含：

```json
{
  "xpoz": {
    "transport": "http",
    "url": "https://mcp.xpoz.ai/mcp"
  }
}
```

OAuth 令牌由 mcporter 与服务器配置分开管理。

---

## 故障排查

| 问题 | 解决方案 |
|---------|----------|
| 找不到 `mcporter` | 确保 OpenClaw 已正确安装（mcporter 随附） |
| 浏览器不打开 | 无头服务器——从 stdout 捕获 URL 并发送给用户 |
| 登录后 “Unauthorized” | `mcporter config login xpoz --reset` |
| 身份验证超时 | 用户可能未完成浏览器流程——重新发送 URL |
| 服务器已存在 | 跳过步骤 3，只运行步骤 4 |

---

## 套餐与定价

| 套餐 | 价格 | 包含 |
|------|-------|----------|
| Free | $0/月 | 有限搜索，所有平台 |
| Pro | $20/月 | 无限搜索 |
| Max | $200/月 | 无限 + 优先 + 批量导出 |

详情：[xpoz.ai](https://xpoz.ai)

---

**为 ClawHub 构建 • 所有 Xpoz 技能的前置条件**
