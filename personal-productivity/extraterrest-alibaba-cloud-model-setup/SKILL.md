---
name: alibaba-cloud-model-setup
description: 通过严格的交互流程配置OpenClaw使用阿里云白联提供商（即用即付或编码计划）。支持5个站点选项和旗舰车型系列。当用户要求在 OpenClaw 中添加、切换或修复阿里云/Qwen 提供商配置时，请使用此技能。
description_en: "Configure OpenClaw using Alibaba Cloud Bailian provider (pay-as-you-go or coded plan) through a strict interactive process. Supports 5 site options and flagship model series. Please use this Skill when users ask to add, switch or fix Alibaba Cloud/Qwen provider configuration in OpenClaw."
description_ar: "قم بتكوين OpenClaw باستخدام موفر Alibaba Cloud Bailian (خطة الدفع الفوري أو المشفرة) من خلال عملية تفاعلية صارمة. يدعم 5 خيارات للموقع وسلسلة النماذج الرئيسية. الرجاء استخدام مهارة عندما يطلب المستخدمون إضافة تكوين موفر Alibaba Cloud/Qwen أو تبديله أو إصلاحه في OpenClaw."
description_ms: "Konfigurasikan OpenClaw menggunakan pembekal Alibaba Cloud Bailian (bayar semasa guna atau pelan pengekodan) melalui aliran interaktif yang ketat. Menyokong 5 pilihan tapak dan siri model perdana. Gunakan Kemahiran ini apabila pengguna meminta untuk menambah, menukar atau membaiki konfigurasi pembekal Alibaba Cloud/Qwen dalam OpenClaw."
description_vi: "Cấu hình OpenClaw sử dụng nhà cung cấp Alibaba Cloud Bailian (trả theo mức dùng hoặc gói lập trình) thông qua quy trình tương tác nghiêm ngặt. Hỗ trợ 5 tùy chọn trang và dòng mô hình hàng đầu. Sử dụng Kỹ năng này khi người dùng yêu cầu thêm, chuyển đổi hoặc sửa cấu hình nhà cung cấp Alibaba Cloud/Qwen trong OpenClaw."

---

# Alibaba Cloud Model Setup (Bailian)

## Overview

Use this skill to configure Alibaba Cloud Bailian as an OpenClaw model provider with minimal manual editing. Supports both **Pay-As-You-Go** (按量付费) and **Coding Plan** (订阅制) subscription types.

## Key Features

### 1️⃣ Fixed Provider Name
- **Provider**: `bailian` (not "balian" - typo fixed!)

### 2️⃣ 5 Site Options

| Plan Type | Site | Base URL |
|-----------|------|----------|
| **Pay-As-You-Go** | China (CN) | `https://dashscope.aliyuncs.com/compatible-mode/v1` |
| **Pay-As-You-Go** | International (INTL) | `https://dashscope-intl.aliyuncs.com/compatible-mode/v1` |
| **Pay-As-You-Go** | US (US) | `https://dashscope-us.aliyuncs.com/compatible-mode/v1` |
| **Coding Plan** | China (CN) | `https://coding.dashscope.aliyuncs.com/v1` |
| **Coding Plan** | International (INTL) | `https://coding-intl.dashscope.aliyuncs.com/v1` |

### 3️⃣ Flagship Model Series (4 series, 2-3 generations each)

**Qwen-Max** (Best Performance):
- `qwen-max`
- `qwen-max-2025-01-25`

**Qwen-Plus** (Balanced):
- `qwen-plus`
- `qwen-plus-2025-01-15`

**Qwen-Flash** (Fast & Cost-Effective):
- `qwen-flash`
- `qwen-flash-2025-01-15`

**Qwen-Coder** (Code Specialist):
- `qwen3-coder-plus`
- `qwen3-coder-next`
- `qwen2.5-coder-32b-instruct`

### 4️⃣ Latest Qwen Models (Available for All Users)

- `qwen3.5-plus`
- `qwen3-max-2026-01-23`

### 5️⃣ Coding Plan Exclusive Models (Third-Party)

- `MiniMax-M2.5` (MiniMax)
- `glm-5` / `glm-4.7` (智谱 AI)
- `kimi-k2.5` (月之暗面)

**Total**: 
- **Pay-As-You-Go**: 11 models (4 flagship series + 2 latest Qwen)
- **Coding Plan**: 15 models (Pay-As-You-Go + 4 third-party exclusive)

## Workflow

1. **Confirm plan type**: Pay-As-You-Go or Coding Plan
2. **Select site**: Based on plan type (3 options for Pay-As-You-Go, 2 for Coding Plan)
3. **Run interactive script** to collect:
   - API key (with validation)
   - API key storage mode (env-var recommended or inline)
   - Primary model selection
   - Whether to set as default model
4. **Validate API key** against selected site before config write
5. **Backup existing config** before modification
6. **Update config** with provider, models, and defaults
7. **Validate JSON** and report final status

## Run Script

Execute:

```bash
python3 scripts/alibaba_cloud_model_setup.py
```

Optional flags for non-interactive use:

```bash
python3 scripts/alibaba_cloud_model_setup.py \
  --plan-type coding \
  --site cn \
  --api-key-source env \
  --env-var DASHSCOPE_API_KEY \
  --models qwen3.5-plus,qwen3-max-2026-01-23,qwen3-coder-plus \
  --model qwen3.5-plus \
  --set-default
```

List available models (no config write):

```bash
python3 scripts/alibaba_cloud_model_setup.py \
  --plan-type coding \
  --site cn \
  --list-models \
  --non-interactive
```

## Safety Rules (Mandatory)

1. Always run `python3 scripts/alibaba_cloud_model_setup.py` for configuration changes.
2. Never edit `~/.openclaw/openclaw.json` manually when this skill is used.
3. Always validate API key before writing config.
4. Always create backup before overwriting existing config.
5. In environment-variable mode, never proceed to config write unless env detection succeeds.

## Default Behavior

- Detect config path in this order:
  - `~/.openclaw/openclaw.json`
  - `~/.moltbot/moltbot.json`
  - `~/.clawdbot/clawdbot.json`
- If none exists, create `~/.openclaw/openclaw.json`
- Write provider `bailian` with OpenAI-compatible API mode
- Create a timestamped backup before overwriting an existing file
- Preserve unrelated config sections
- Set `models.mode` to `merge` to preserve other providers

## Validation Checklist

After configuration:

1. Confirm JSON is valid by running `python3 -m json.tool <config-path>`.
2. Ensure `models.providers.bailian.baseUrl` matches site selection.
3. Ensure `models.providers.bailian.models` contains expected model IDs.
4. Ensure `agents.defaults.model.primary` is `bailian/<model-id>` when default is enabled.
5. Start dashboard (`openclaw dashboard`) or TUI (`openclaw tui`) and verify model call succeeds.

## Example Config Output

### Coding Plan China Site

```json
{
  "models": {
    "mode": "merge",
    "providers": {
      "bailian": {
        "baseUrl": "https://coding.dashscope.aliyuncs.com/v1",
        "apiKey": "YOUR_API_KEY",
        "api": "openai-completions",
        "models": [
          {
            "id": "qwen3.5-plus",
            "name": "Qwen3.5 Plus",
            "reasoning": false,
            "input": ["text", "image"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 1000000,
            "maxTokens": 65536
          },
          {
            "id": "qwen3-max-2026-01-23",
            "name": "Qwen3 Max 2026-01-23",
            "reasoning": false,
            "input": ["text"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 262144,
            "maxTokens": 65536
          },
          {
            "id": "qwen3-coder-next",
            "name": "Qwen3 Coder Next",
            "reasoning": false,
            "input": ["text"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 262144,
            "maxTokens": 65536
          },
          {
            "id": "qwen3-coder-plus",
            "name": "Qwen3 Coder Plus",
            "reasoning": false,
            "input": ["text"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 1000000,
            "maxTokens": 65536
          },
          {
            "id": "MiniMax-M2.5",
            "name": "MiniMax M2.5",
            "reasoning": false,
            "input": ["text"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 204800,
            "maxTokens": 131072
          },
          {
            "id": "glm-5",
            "name": "GLM-5",
            "reasoning": false,
            "input": ["text"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 202752,
            "maxTokens": 16384
          },
          {
            "id": "glm-4.7",
            "name": "GLM-4.7",
            "reasoning": false,
            "input": ["text"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 202752,
            "maxTokens": 16384
          },
          {
            "id": "kimi-k2.5",
            "name": "Kimi K2.5",
            "reasoning": false,
            "input": ["text", "image"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 262144,
            "maxTokens": 32768
          }
        ]
      }
    }
  },
  "agents": {
    "defaults": {
      "model": {
        "primary": "bailian/qwen3.5-plus"
      },
      "models": {
        "bailian/qwen3.5-plus": {},
        "bailian/qwen3-max-2026-01-23": {},
        "bailian/qwen3-coder-next": {},
        "bailian/qwen3-coder-plus": {},
        "bailian/MiniMax-M2.5": {},
        "bailian/glm-5": {},
        "bailian/glm-4.7": {},
        "bailian/kimi-k2.5": {}
      }
    }
  }
}
```

## References

- Endpoint and field conventions: `references/openclaw_alibaba_cloud.md`

---

*Version: 0.1.4*  
*Updated: 2026-03-02*  
*Changes: Fixed provider name typo (balian → bailian), added Coding Plan support, 5 site options, 11 models for Pay-As-You-Go (flagship + latest Qwen), 15 models for Coding Plan (+4 third-party exclusive)*

---

## 中文说明

# 阿里云模型配置（百炼）

## 概述

使用此技能可将阿里云百炼配置为 OpenClaw 模型提供商，且无需过多手动编辑。同时支持 **Pay-As-You-Go**（按量付费）和 **Coding Plan**（订阅制）两种订阅类型。

## 主要特性

### 1️⃣ 固定的提供商名称
- **Provider**: `bailian`（不是 "balian" —— 拼写错误已修正！）

### 2️⃣ 5 个站点选项

| 计划类型 | 站点 | 基础 URL |
|-----------|------|----------|
| **Pay-As-You-Go** | 中国 (CN) | `https://dashscope.aliyuncs.com/compatible-mode/v1` |
| **Pay-As-You-Go** | 国际 (INTL) | `https://dashscope-intl.aliyuncs.com/compatible-mode/v1` |
| **Pay-As-You-Go** | 美国 (US) | `https://dashscope-us.aliyuncs.com/compatible-mode/v1` |
| **Coding Plan** | 中国 (CN) | `https://coding.dashscope.aliyuncs.com/v1` |
| **Coding Plan** | 国际 (INTL) | `https://coding-intl.dashscope.aliyuncs.com/v1` |

### 3️⃣ 旗舰模型系列（4 个系列，每个 2-3 代）

**Qwen-Max**（最佳性能）：
- `qwen-max`
- `qwen-max-2025-01-25`

**Qwen-Plus**（均衡）：
- `qwen-plus`
- `qwen-plus-2025-01-15`

**Qwen-Flash**（快速且经济）：
- `qwen-flash`
- `qwen-flash-2025-01-15`

**Qwen-Coder**（代码专家）：
- `qwen3-coder-plus`
- `qwen3-coder-next`
- `qwen2.5-coder-32b-instruct`

### 4️⃣ 最新 Qwen 模型（所有用户可用）

- `qwen3.5-plus`
- `qwen3-max-2026-01-23`

### 5️⃣ Coding Plan 专属模型（第三方）

- `MiniMax-M2.5` (MiniMax)
- `glm-5` / `glm-4.7`（智谱 AI）
- `kimi-k2.5`（月之暗面）

**总计**：
- **Pay-As-You-Go**：11 个模型（4 个旗舰系列 + 2 个最新 Qwen）
- **Coding Plan**：15 个模型（Pay-As-You-Go + 4 个第三方专属）

## 工作流

1. **确认计划类型**：Pay-As-You-Go 或 Coding Plan
2. **选择站点**：基于计划类型（Pay-As-You-Go 有 3 个选项，Coding Plan 有 2 个）
3. **运行交互式脚本**以收集：
   - API 密钥（带校验）
   - API 密钥存储模式（推荐环境变量或内联）
   - 主模型选择
   - 是否设为默认模型
4. **校验 API 密钥**：在写入配置前对照所选站点进行校验
5. **备份现有配置**：在修改前备份
6. **更新配置**：写入提供商、模型和默认值
7. **校验 JSON** 并报告最终状态

## 运行脚本

执行：

```bash
python3 scripts/alibaba_cloud_model_setup.py
```

用于非交互式使用的可选标志：

```bash
python3 scripts/alibaba_cloud_model_setup.py \
  --plan-type coding \
  --site cn \
  --api-key-source env \
  --env-var DASHSCOPE_API_KEY \
  --models qwen3.5-plus,qwen3-max-2026-01-23,qwen3-coder-plus \
  --model qwen3.5-plus \
  --set-default
```

列出可用模型（不写入配置）：

```bash
python3 scripts/alibaba_cloud_model_setup.py \
  --plan-type coding \
  --site cn \
  --list-models \
  --non-interactive
```

## 安全规则（强制）

1. 配置变更时始终运行 `python3 scripts/alibaba_cloud_model_setup.py`。
2. 使用此技能时，绝不手动编辑 `~/.openclaw/openclaw.json`。
3. 在写入配置前始终校验 API 密钥。
4. 在覆盖现有配置前始终创建备份。
5. 在环境变量模式下，除非环境检测成功，否则绝不继续写入配置。

## 默认行为

- 按以下顺序检测配置路径：
  - `~/.openclaw/openclaw.json`
  - `~/.moltbot/moltbot.json`
  - `~/.clawdbot/clawdbot.json`
- 若均不存在，则创建 `~/.openclaw/openclaw.json`
- 以 OpenAI 兼容 API 模式写入提供商 `bailian`
- 在覆盖现有文件前创建带时间戳的备份
- 保留无关的配置节
- 将 `models.mode` 设为 `merge` 以保留其他提供商

## 校验清单

配置完成后：

1. 运行 `python3 -m json.tool <config-path>` 确认 JSON 有效。
2. 确保 `models.providers.bailian.baseUrl` 与站点选择一致。
3. 确保 `models.providers.bailian.models` 包含预期的模型 ID。
4. 当启用默认值时，确保 `agents.defaults.model.primary` 为 `bailian/<model-id>`。
5. 启动仪表盘（`openclaw dashboard`）或 TUI（`openclaw tui`），并验证模型调用成功。

## 示例配置输出

### Coding Plan 中国站点

```json
{
  "models": {
    "mode": "merge",
    "providers": {
      "bailian": {
        "baseUrl": "https://coding.dashscope.aliyuncs.com/v1",
        "apiKey": "YOUR_API_KEY",
        "api": "openai-completions",
        "models": [
          {
            "id": "qwen3.5-plus",
            "name": "Qwen3.5 Plus",
            "reasoning": false,
            "input": ["text", "image"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 1000000,
            "maxTokens": 65536
          },
          {
            "id": "qwen3-max-2026-01-23",
            "name": "Qwen3 Max 2026-01-23",
            "reasoning": false,
            "input": ["text"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 262144,
            "maxTokens": 65536
          },
          {
            "id": "qwen3-coder-next",
            "name": "Qwen3 Coder Next",
            "reasoning": false,
            "input": ["text"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 262144,
            "maxTokens": 65536
          },
          {
            "id": "qwen3-coder-plus",
            "name": "Qwen3 Coder Plus",
            "reasoning": false,
            "input": ["text"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 1000000,
            "maxTokens": 65536
          },
          {
            "id": "MiniMax-M2.5",
            "name": "MiniMax M2.5",
            "reasoning": false,
            "input": ["text"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 204800,
            "maxTokens": 131072
          },
          {
            "id": "glm-5",
            "name": "GLM-5",
            "reasoning": false,
            "input": ["text"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 202752,
            "maxTokens": 16384
          },
          {
            "id": "glm-4.7",
            "name": "GLM-4.7",
            "reasoning": false,
            "input": ["text"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 202752,
            "maxTokens": 16384
          },
          {
            "id": "kimi-k2.5",
            "name": "Kimi K2.5",
            "reasoning": false,
            "input": ["text", "image"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 262144,
            "maxTokens": 32768
          }
        ]
      }
    }
  },
  "agents": {
    "defaults": {
      "model": {
        "primary": "bailian/qwen3.5-plus"
      },
      "models": {
        "bailian/qwen3.5-plus": {},
        "bailian/qwen3-max-2026-01-23": {},
        "bailian/qwen3-coder-next": {},
        "bailian/qwen3-coder-plus": {},
        "bailian/MiniMax-M2.5": {},
        "bailian/glm-5": {},
        "bailian/glm-4.7": {},
        "bailian/kimi-k2.5": {}
      }
    }
  }
}
```

## 参考

- 端点与字段约定：`references/openclaw_alibaba_cloud.md`

---

*版本：0.1.4*  
*更新：2026-03-02*  
*变更：修正提供商名称拼写错误（balian → bailian），新增 Coding Plan 支持、5 个站点选项、Pay-As-You-Go 的 11 个模型（旗舰 + 最新 Qwen）、Coding Plan 的 15 个模型（+4 个第三方专属）*
