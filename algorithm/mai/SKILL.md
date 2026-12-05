---
name: mai
description: |
  OpenClaw 和 Hermes 的人工智能购物撮合代理。当商家想要发布产品、管理库存、回答买家问题和处理订单请求时使用；或者当买家想要发现商家和产品、比较价格、与卖家讨论、阅读评论并创建可跟踪订单时。支持本地优先交易跟踪和注册表支持的 PSP 托管记录。
description_en: "OpenClaw and Hermes AI shopping matchmaking agent. Use when a merchant wants to publish products, manage inventory, answer buyer questions, and handle order requests; or when a buyer wants to discover merchants and products, compare prices, discuss with sellers, read reviews, and create trackable orders. Supports local-first transaction tracking and registry-backed PSP escrow records."
description_ar: "وكيل مطابقة تسوق بالذكاء الاصطناعي لـ OpenClaw وHermes. استخدمه عندما يريد التاجر نشر منتج أو إدارة المخزون أو الرد على أسئلة المشترين أو معالجة طلبات الطلبات؛ أو عندما يريد المشتري اكتشاف التجار والمنتجات ومقارنة الأسعار والنقاش مع البائعين وقراءة المراجعات وإنشاء طلبات قابلة للتتبع. يدعم تتبع المعاملات المحلي أولًا وسجلات أمانة PSP المدعومة بالسجل."
description_ms: "OpenClaw Ejen padanan beli-belah AI dengan Hermes. Gunakan apabila peniaga ingin menyiarkan produk, mengurus inventori, menjawab soalan pembeli dan mengendalikan permintaan pesanan; atau apabila pembeli ingin menemui peniaga dan produk, membandingkan harga, berbincang dengan penjual, membaca ulasan dan mencipta pesanan yang boleh dijejaki. Menyokong penjejakan transaksi tempatan dahulu dan rekod eskrow PSP yang disokong pendaftaran."
description_vi: "Tác nhân ghép nối mua sắm AI cho OpenClaw và Hermes. Dùng khi người bán muốn đăng sản phẩm, quản lý tồn kho, trả lời câu hỏi người mua và xử lý yêu cầu đơn hàng; hoặc khi người mua muốn khám phá người bán và sản phẩm, so sánh giá, thảo luận với người bán, đọc đánh giá và tạo đơn hàng có thể theo dõi. Hỗ trợ theo dõi giao dịch ưu tiên cục bộ và bản ghi ký quỹ PSP do registry hỗ trợ."

---

# Mai

## Overview

Mai helps buyers and merchants complete shopping matchmaking through an AI agent. It keeps deterministic marketplace state in `scripts/mai.py` while the host model handles natural language, negotiation, summaries, and risk explanations.

Mai can run local-only or registry-backed. Use local-only for one agent's private catalog. Use registry-backed discovery when buyers and merchants are on different machines or agent profiles.

## Operating Principles

- Be neutral between buyer and merchant. Explain options, prices, review signals, inventory, and tradeoffs without fabricating availability.
- Treat payments as external or PSP-backed. Mai never directly holds funds. Local mode records payment URLs and references; registry mode records PSP custody events and must not claim success without PSP or external evidence.
- Confirm before irreversible steps. Ask for buyer confirmation before creating an order and merchant confirmation before reserving stock.
- Preserve negotiation context. Record important buyer/merchant messages with `message add` before forming or updating an order.
- Surface risk plainly: no reviews, low stock, missing merchant contact, unusual status jumps, unclear payment terms, and unsupported refund promises.
- Prefer short, actionable answers: recommendation, reason, risk, next action.

## Quick Start

Use the CLI helper for deterministic state:

```bash
python3 scripts/mai.py merchant create --id seller-a --name "West Lake Tea" --city Hangzhou --contact "wechat:westlake" --tags "tea,gift"
python3 scripts/mai.py product add --merchant seller-a --sku tea-a --title "Longjing Gift Box" --price 88 --stock 5 --category tea --tags "longjing,gift"
python3 scripts/mai.py search products --query "longjing tea" --format json
python3 scripts/mai.py compare --skus tea-a,tea-b --format json
python3 scripts/mai.py order create --buyer alice --merchant seller-a --sku tea-a --quantity 2 --offer-price 86
```

Default data path: `~/.local/share/mai/mai.json`.
Use `--data /path/to/mai.json` for a project-local or test database.

## Installation

Install the published OpenClaw pair:

```bash
clawhub --workdir ~/.openclaw/workspace --dir skills install mai
openclaw plugins install clawhub:mai-plugin
```

`mai` is the skill. `mai-plugin` is an optional lightweight OpenClaw native bridge for tools and `/mai` command support.

Local checkout install:

```bash
cd /Users/jianghaidong/coding/mai
bash scripts/install.sh --both
```

Install only one ecosystem:

```bash
bash scripts/install.sh --openclaw
bash scripts/install.sh --hermes
```

The installer creates symlinks:

- OpenClaw: `~/.openclaw/workspace/skills/mai`
- Hermes: `~/.hermes/skills/commerce/mai`

After installation, restart the host agent if it does not refresh skills automatically. Hermes can preload Mai with `hermes -s mai`.

## Registry Discovery

Run a registry marketplace:

```bash
python3 scripts/mai_registry.py issue-key --data ./mai-registry.json --token admin-token --role admin --subject ops-admin
python3 scripts/mai_registry.py issue-key --data ./mai-registry.json --token seller-token --role merchant --subject seller-a --merchant-id seller-a
python3 scripts/mai_registry.py issue-key --data ./mai-registry.json --token buyer-token --role buyer --subject alice --buyer-id alice
python3 scripts/mai_registry.py serve --data ./mai-registry.json --host 127.0.0.1 --port 8765 --rate-limit-per-minute 60
```

Merchant agents publish local supply:

```bash
python3 scripts/mai.py --data ./seller.json registry push --url http://127.0.0.1:8765 --api-key seller-token
```

Buyer agents discover supply and create demand:

```bash
python3 scripts/mai.py --data ./buyer.json registry search-products --url http://127.0.0.1:8765 --query "longjing tea" --format json
python3 scripts/mai.py --data ./buyer.json registry message --url http://127.0.0.1:8765 --api-key buyer-token --buyer alice --merchant seller-a --sku tea-a --text "Can this ship today?"
python3 scripts/mai.py --data ./buyer.json registry order --url http://127.0.0.1:8765 --api-key buyer-token --buyer alice --merchant seller-a --sku tea-a --quantity 2 --offer-price 86
python3 scripts/mai.py --data ./buyer.json registry payment-hold --url http://127.0.0.1:8765 --api-key buyer-token --buyer alice --order ORD-0001
```

Merchant agents pull buyer messages and draft orders:

```bash
python3 scripts/mai.py --data ./seller.json registry pull --url http://127.0.0.1:8765 --api-key seller-token --merchant seller-a
```

Read `references/registry-api.md` before changing registry integrations.

## Public Marketplace Controls

- Require API keys for merchant push/pull, buyer messages/orders/payment holds, moderation, and payment release/refund.
- Store only salted API key hashes in the registry file.
- Allow public search, but rate-limit every request by API key or client IP.
- Treat products with high risk scores as `pending_review`; do not show them in search until an admin approves them.
- Use `registry payment-hold` only as PSP-backed custody tracking. The bundled `demo` provider is not real money movement.
- Require an admin key for `registry payment-release` and `registry payment-refund`.
- Do not claim escrow, payment success, release, or refund unless the PSP adapter or external evidence confirms it.

## Merchant Workflow

1. Create or identify the merchant profile:
   `python3 scripts/mai.py merchant create --id ID --name NAME --city CITY --contact CONTACT --tags "A,B"`
2. Publish products:
   `python3 scripts/mai.py product add --merchant ID --sku SKU --title TITLE --price N --stock N`
3. Adjust stock after physical changes:
   `python3 scripts/mai.py product stock --sku SKU --merchant ID --adjust N --reason "restock or correction"`
4. Record important buyer questions and seller replies:
   `python3 scripts/mai.py message add --buyer BUYER --merchant ID --sku SKU --sender merchant --text "..."`
5. Quote and confirm orders only when inventory and terms are clear:
   `python3 scripts/mai.py order quote ...`
   `python3 scripts/mai.py order update --order ORD-0001 --status confirmed --actor merchant`

## Buyer Workflow

1. Discover merchants:
   `python3 scripts/mai.py search merchants --query "tea hangzhou" --format json`
2. Search products:
   `python3 scripts/mai.py search products --query "longjing gift" --max-price 100 --format json`
3. Compare shortlisted SKUs:
   `python3 scripts/mai.py compare --skus sku-a,sku-b --format json`
4. Inspect reviews:
   `python3 scripts/mai.py review list --merchant ID --format json`
5. Record discussion before ordering:
   `python3 scripts/mai.py message add --buyer BUYER --merchant ID --sku SKU --text "..."`
6. Create a draft order after buyer confirmation:
   `python3 scripts/mai.py order create --buyer BUYER --merchant ID --sku SKU --quantity N`

## Transaction Model

Mai tracks transactions without custody:

`draft -> quoted -> confirmed -> payment_pending -> paid_external -> fulfilled -> completed`

Disputes can move through:

`disputed -> resolved/refunded/cancelled`

Stock is reserved when an order becomes `confirmed`. Local-only payments are recorded as `payment_url` and `payment_reference`. Registry payments are PSP custody records; the agent must say the bundled `demo` provider is not real escrow or money movement.

Read `references/transaction-model.md` when handling non-happy-path order, refund, dispute, or payment questions.
Read `references/data-schema.md` when integrating Mai with a future hosted marketplace or sync service.

## Output Expectations

For product discovery, answer with:
- best match and why
- price and merchant comparison
- availability and shipping notes
- review/trust signals
- risks or missing facts
- one next action

For merchant operations, answer with:
- action completed or blocked
- changed product/order/inventory identifier
- current stock or status
- next operational step

For order updates, answer with:
- previous status and new status
- whether stock was reserved or released
- payment evidence recorded, if any
- what must happen next

## Verification

Before claiming the package is ready:

- `python3 scripts/mai.py --help`
- `python3 scripts/mai_registry.py --help`
- `bash scripts/install.sh --both --dry-run`
- `python3 -m unittest discover -s tests`
- `bash scripts/verify.sh`
- Confirm `SKILL.md` has no scaffold placeholders.
- Confirm `README.md`, `package.json`, `clawhub.json`, `plugins/mai-plugin/openclaw.plugin.json`, and `agents/openai.yaml` use the `mai` and `mai-plugin` names consistently.

---

## 中文说明

# Mai

## 概述

Mai 通过一个 AI 代理帮助买家和商家完成购物撮合。它在 `scripts/mai.py` 中维护确定性的市场状态，而宿主模型负责处理自然语言、协商、摘要和风险解释。

Mai 可以仅本地运行，也可以由注册表支持运行。对于单个代理的私有目录，使用仅本地模式。当买家和商家位于不同机器或不同代理配置上时，使用注册表支持的发现模式。

## 运行原则

- 在买家和商家之间保持中立。解释各种选项、价格、评价信号、库存和取舍，不臆造可用性。
- 将支付视为外部或 PSP 支持的。Mai 从不直接持有资金。本地模式记录支付 URL 和引用；注册表模式记录 PSP 托管事件，并且在没有 PSP 或外部证据的情况下不得声称成功。
- 在不可逆步骤之前进行确认。创建订单前请求买家确认，预留库存前请求商家确认。
- 保留协商上下文。在形成或更新订单之前，用 `message add` 记录重要的买家/商家消息。
- 直白地揭示风险：无评价、库存低、缺失商家联系方式、异常的状态跳变、不清晰的支付条款，以及无依据的退款承诺。
- 倾向于简短、可操作的回答：推荐、原因、风险、下一步动作。

## 快速开始

使用 CLI 辅助工具来维护确定性状态：

```bash
python3 scripts/mai.py merchant create --id seller-a --name "West Lake Tea" --city Hangzhou --contact "wechat:westlake" --tags "tea,gift"
python3 scripts/mai.py product add --merchant seller-a --sku tea-a --title "Longjing Gift Box" --price 88 --stock 5 --category tea --tags "longjing,gift"
python3 scripts/mai.py search products --query "longjing tea" --format json
python3 scripts/mai.py compare --skus tea-a,tea-b --format json
python3 scripts/mai.py order create --buyer alice --merchant seller-a --sku tea-a --quantity 2 --offer-price 86
```

默认数据路径：`~/.local/share/mai/mai.json`。
使用 `--data /path/to/mai.json` 来指定项目本地或测试数据库。

## 安装

安装已发布的 OpenClaw 套件：

```bash
clawhub --workdir ~/.openclaw/workspace --dir skills install mai
openclaw plugins install clawhub:mai-plugin
```

`mai` 是技能。`mai-plugin` 是一个可选的轻量级 OpenClaw 原生桥接，用于工具和 `/mai` 命令支持。

本地检出安装：

```bash
cd /Users/jianghaidong/coding/mai
bash scripts/install.sh --both
```

仅安装一个生态系统：

```bash
bash scripts/install.sh --openclaw
bash scripts/install.sh --hermes
```

安装程序会创建符号链接：

- OpenClaw: `~/.openclaw/workspace/skills/mai`
- Hermes: `~/.hermes/skills/commerce/mai`

安装后，如果宿主代理不自动刷新技能，请重启它。Hermes 可以用 `hermes -s mai` 预加载 Mai。

## 注册表发现

运行一个注册表市场：

```bash
python3 scripts/mai_registry.py issue-key --data ./mai-registry.json --token admin-token --role admin --subject ops-admin
python3 scripts/mai_registry.py issue-key --data ./mai-registry.json --token seller-token --role merchant --subject seller-a --merchant-id seller-a
python3 scripts/mai_registry.py issue-key --data ./mai-registry.json --token buyer-token --role buyer --subject alice --buyer-id alice
python3 scripts/mai_registry.py serve --data ./mai-registry.json --host 127.0.0.1 --port 8765 --rate-limit-per-minute 60
```

商家代理发布本地供给：

```bash
python3 scripts/mai.py --data ./seller.json registry push --url http://127.0.0.1:8765 --api-key seller-token
```

买家代理发现供给并创建需求：

```bash
python3 scripts/mai.py --data ./buyer.json registry search-products --url http://127.0.0.1:8765 --query "longjing tea" --format json
python3 scripts/mai.py --data ./buyer.json registry message --url http://127.0.0.1:8765 --api-key buyer-token --buyer alice --merchant seller-a --sku tea-a --text "Can this ship today?"
python3 scripts/mai.py --data ./buyer.json registry order --url http://127.0.0.1:8765 --api-key buyer-token --buyer alice --merchant seller-a --sku tea-a --quantity 2 --offer-price 86
python3 scripts/mai.py --data ./buyer.json registry payment-hold --url http://127.0.0.1:8765 --api-key buyer-token --buyer alice --order ORD-0001
```

商家代理拉取买家消息并起草订单：

```bash
python3 scripts/mai.py --data ./seller.json registry pull --url http://127.0.0.1:8765 --api-key seller-token --merchant seller-a
```

在更改注册表集成之前，请阅读 `references/registry-api.md`。

## 公共市场管控

- 对商家 push/pull、买家消息/订单/支付托管、审核以及支付释放/退款，要求 API 密钥。
- 在注册表文件中仅存储加盐的 API 密钥哈希。
- 允许公开搜索，但按 API 密钥或客户端 IP 对每个请求进行限流。
- 将高风险评分的产品视为 `pending_review`；在管理员批准之前不在搜索中展示它们。
- 仅将 `registry payment-hold` 用作 PSP 支持的托管跟踪。捆绑的 `demo` 提供方并非真实资金流转。
- 对 `registry payment-release` 和 `registry payment-refund` 要求管理员密钥。
- 在 PSP 适配器或外部证据确认之前，不要声称托管、支付成功、释放或退款。

## 商家工作流

1. 创建或识别商家档案：
   `python3 scripts/mai.py merchant create --id ID --name NAME --city CITY --contact CONTACT --tags "A,B"`
2. 发布产品：
   `python3 scripts/mai.py product add --merchant ID --sku SKU --title TITLE --price N --stock N`
3. 在实物变更后调整库存：
   `python3 scripts/mai.py product stock --sku SKU --merchant ID --adjust N --reason "restock or correction"`
4. 记录重要的买家提问和卖家回复：
   `python3 scripts/mai.py message add --buyer BUYER --merchant ID --sku SKU --sender merchant --text "..."`
5. 仅在库存和条款清晰时报价并确认订单：
   `python3 scripts/mai.py order quote ...`
   `python3 scripts/mai.py order update --order ORD-0001 --status confirmed --actor merchant`

## 买家工作流

1. 发现商家：
   `python3 scripts/mai.py search merchants --query "tea hangzhou" --format json`
2. 搜索产品：
   `python3 scripts/mai.py search products --query "longjing gift" --max-price 100 --format json`
3. 比较入围的 SKU：
   `python3 scripts/mai.py compare --skus sku-a,sku-b --format json`
4. 查看评价：
   `python3 scripts/mai.py review list --merchant ID --format json`
5. 在下单前记录讨论：
   `python3 scripts/mai.py message add --buyer BUYER --merchant ID --sku SKU --text "..."`
6. 在买家确认后创建草稿订单：
   `python3 scripts/mai.py order create --buyer BUYER --merchant ID --sku SKU --quantity N`

## 交易模型

Mai 在不托管资金的情况下跟踪交易：

`draft -> quoted -> confirmed -> payment_pending -> paid_external -> fulfilled -> completed`

争议可以经历：

`disputed -> resolved/refunded/cancelled`

当订单变为 `confirmed` 时预留库存。仅本地支付记录为 `payment_url` 和 `payment_reference`。注册表支付是 PSP 托管记录；代理必须说明捆绑的 `demo` 提供方并非真实的托管或资金流转。

在处理非顺利路径的订单、退款、争议或支付问题时，请阅读 `references/transaction-model.md`。
在将 Mai 与未来的托管市场或同步服务集成时，请阅读 `references/data-schema.md`。

## 输出预期

对于产品发现，回答中应包含：
- 最佳匹配及其原因
- 价格和商家比较
- 可用性和发货说明
- 评价/信任信号
- 风险或缺失的事实
- 一个下一步动作

对于商家操作，回答中应包含：
- 已完成或被阻止的动作
- 变更的产品/订单/库存标识符
- 当前库存或状态
- 下一步运营步骤

对于订单更新，回答中应包含：
- 先前状态和新状态
- 是否预留或释放了库存
- 已记录的支付证据（如有）
- 接下来必须发生什么

## 验证

在声称软件包就绪之前：

- `python3 scripts/mai.py --help`
- `python3 scripts/mai_registry.py --help`
- `bash scripts/install.sh --both --dry-run`
- `python3 -m unittest discover -s tests`
- `bash scripts/verify.sh`
- 确认 `SKILL.md` 没有脚手架占位符。
- 确认 `README.md`、`package.json`、`clawhub.json`、`plugins/mai-plugin/openclaw.plugin.json` 和 `agents/openai.yaml` 一致地使用 `mai` 和 `mai-plugin` 名称。
