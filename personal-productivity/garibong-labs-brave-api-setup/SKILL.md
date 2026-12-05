---
name: brave-api-setup
description: 为 OpenClaw web_search 设置 Brave Search API。当用户需要配置 Brave API、获取 Brave API 密钥、启用网络搜索或修复“missing_brave_api_key”错误时使用。
description_en: >-
  Brave Search API for OpenClaw web_search Settings. Used when the user needs to configure Brave API, obtain the Brave API key, enable web search, or fix "missing_brave_api_key" errors.
description_ar: >-
  بحث شجاع API عن OpenClaw web_search الإعدادات. يُستخدم عندما يحتاج المستخدم إلى تكوين Brave API، أو الحصول على مفتاح Brave API، أو تمكين البحث على الويب، أو إصلاح أخطاء "missing_brave_api_key".
description_ms: >-
  OpenClaw web_search Tetapan Brave Search API. Gunakan apabila pengguna perlu mengkonfigurasi Brave API, mendapatkan kunci Brave API, mendayakan carian web atau membaiki ralat "missing_brave_api_key".
description_vi: >-
  Định cấu hình web_search OpenClaw Brave Search API. Sử dụng khi người dùng cần định cấu hình Brave API, lấy khóa Brave API, bật tìm kiếm web hoặc khắc phục lỗi "missing_brave_api_key".
metadata:
  openclaw:
    requires:
      bins: ["node"]
    triggers:
      - Brave Search
      - brave api
      - web_search
      - missing_brave_api_key
      - search API
---

# Brave API Setup

Automates Brave Search API key extraction and OpenClaw configuration.

## Included Files

| File | Description |
|------|-------------|
| `SKILL.md` | This document |
| `scripts/apply-api-key.js` | Applies API key to OpenClaw config (Node.js) |

## Dependencies
- Node.js (for apply-api-key.js)
- OpenClaw browser capability (`browser` tool)

## When to Use

- User wants to enable `web_search` in OpenClaw
- Error: `missing_brave_api_key`
- User asks to set up Brave Search API

## Prerequisites

- User must have a Brave Search API account
- User must be logged in (openclaw browser profile)
- API key must exist in dashboard

## Workflow

### Step 1: Navigate to API keys page

```
browser(action="navigate", profile="openclaw", 
        targetUrl="https://api-dashboard.search.brave.com/app/keys")
```

### Step 2: Click reveal button (eye icon)

Take snapshot, find the reveal button, click it:
```
browser(action="act", kind="click", ref="<eye-button-ref>")
```

### Step 3: Extract key via JavaScript (avoids LLM transcription error)

```
browser(action="act", kind="evaluate", 
        fn="(() => { const cells = document.querySelectorAll('td'); for (const cell of cells) { const text = cell.textContent?.trim(); if (text && text.startsWith('BSA') && !text.includes('•') && text.length > 20) return text; } return null; })()")
```

The result field contains the exact API key.

### Step 4: Apply to config (direct file write, no LLM involved)

Relative to skill directory:

```bash
node <skill_dir>/scripts/apply-api-key.js "<extracted-key>"
```

Or use gateway config.patch with the extracted key.

## Why This Approach

**Problem**: LLM can confuse similar characters when transcribing (O vs 0, l vs 1).

**Solution**: 
1. `evaluate` extracts key via JavaScript → returns exact string
2. `apply-api-key.js` writes directly to config → bit-perfect

The key never passes through LLM text generation.

## Manual Account Setup

If user doesn't have an account:
1. Go to https://api-dashboard.search.brave.com
2. Sign up with email
3. Subscribe to Free plan (requires credit card)
4. Create API key in dashboard
5. Then run this skill

## 문의 / Feedback

버그 리포트, 기능 요청, 피드백은 아래로 보내주세요.
- Email: contact@garibong.dev
- Developer: Garibong Labs (가리봉랩스)
