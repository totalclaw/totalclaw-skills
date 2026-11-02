# Mai

Mai is a local-first AI shopping matchmaking agent for OpenClaw and Hermes. Merchants can publish products and manage inventory; buyers can discover merchants and products, compare prices, discuss with sellers, read reviews, and create trackable orders.

Mai records transactions but does not custody funds directly. Local mode tracks external payment URLs and references. Registry mode records PSP-backed payment holds, releases, and refunds so the agent can support escrow-like workflows without pretending to be a licensed payment processor.

## Discovery Model

Mai now supports two discovery modes:

- Local-first: one agent searches its own `mai.json`.
- Registry-backed: merchants push their local store to a Mai registry; buyers search the registry; buyer messages and draft orders are stored in the registry; merchants pull their inbox back into the local store.

## Install Locally

After ClawHub publication, install the pair:

```bash
clawhub --workdir ~/.openclaw/workspace --dir skills install mai
openclaw plugins install clawhub:mai-plugin
```

`mai` is the workflow skill. `mai-plugin` is the optional lightweight OpenClaw native bridge for tools and `/mai` command support.

Install only the OpenClaw skill:

```bash
clawhub --workdir ~/.openclaw/workspace --dir skills install mai
```

One-command local install for both OpenClaw and Hermes:

```bash
cd /Users/jianghaidong/coding/mai
bash scripts/install.sh --both
```

OpenClaw only:

```bash
cd /Users/jianghaidong/coding/mai
bash scripts/install.sh --openclaw
```

Hermes only:

```bash
cd /Users/jianghaidong/coding/mai
bash scripts/install.sh --hermes
```

Hermes publish:

```bash
hermes skills publish ./mai --to github --repo <owner>/<repo>
```

Manual install paths:

- OpenClaw: `~/.openclaw/workspace/skills/mai`
- Hermes: `~/.hermes/skills/commerce/mai`

After installing, restart OpenClaw/Hermes if the running session does not automatically refresh skills. In Hermes, you can explicitly preload Mai with:

```bash
hermes -s mai
```

## Verify

```bash
cd mai
bash scripts/verify.sh
```

## Quick Start

```bash
python3 scripts/mai.py merchant create --id seller-a --name "West Lake Tea" --city Hangzhou --contact "wechat:westlake" --tags "tea,gift"
python3 scripts/mai.py product add --merchant seller-a --sku tea-a --title "Longjing Gift Box" --price 88 --stock 5 --category tea --tags "longjing,gift"
python3 scripts/mai.py search products --query "longjing tea" --format json
python3 scripts/mai.py order create --buyer alice --merchant seller-a --sku tea-a --quantity 2 --offer-price 86
```

Default data path: `~/.local/share/mai/mai.json`.
Use `--data ./mai-demo.json` to keep a local test database.

## Registry Marketplace

Start a registry service:

```bash
python3 scripts/mai_registry.py issue-key --data ./mai-registry.json --token admin-token --role admin --subject ops-admin
python3 scripts/mai_registry.py issue-key --data ./mai-registry.json --token seller-token --role merchant --subject seller-a --merchant-id seller-a
python3 scripts/mai_registry.py issue-key --data ./mai-registry.json --token buyer-token --role buyer --subject alice --buyer-id alice
python3 scripts/mai_registry.py serve --data ./mai-registry.json --host 127.0.0.1 --port 8765 --rate-limit-per-minute 60
```

Merchant agent publishes to registry:

```bash
python3 scripts/mai.py --data ./seller.json registry push --url http://127.0.0.1:8765 --api-key seller-token
```

Buyer agent searches and contacts the merchant:

```bash
python3 scripts/mai.py --data ./buyer.json registry search-products --url http://127.0.0.1:8765 --query "longjing tea" --format json
python3 scripts/mai.py --data ./buyer.json registry message --url http://127.0.0.1:8765 --api-key buyer-token --buyer alice --merchant seller-a --sku tea-a --text "Can this ship today?"
python3 scripts/mai.py --data ./buyer.json registry order --url http://127.0.0.1:8765 --api-key buyer-token --buyer alice --merchant seller-a --sku tea-a --quantity 2 --offer-price 86
python3 scripts/mai.py --data ./buyer.json registry payment-hold --url http://127.0.0.1:8765 --api-key buyer-token --buyer alice --order ORD-0001
```

Merchant agent pulls new demand:

```bash
python3 scripts/mai.py --data ./seller.json registry pull --url http://127.0.0.1:8765 --api-key seller-token --merchant seller-a
```

Admin releases or refunds held payments after fulfillment or dispute review:

```bash
python3 scripts/mai.py --data ./ops.json registry payment-release --url http://127.0.0.1:8765 --api-key admin-token --payment PAY-0001
python3 scripts/mai.py --data ./ops.json registry payment-refund --url http://127.0.0.1:8765 --api-key admin-token --payment PAY-0001
```

## Public Marketplace Controls

The registry includes the minimum controls needed before a public pilot:

- API keys are stored as salted hashes.
- Merchant keys can only push/pull their own merchant scope.
- Buyer keys can only create buyer-scoped messages, orders, and payment holds.
- Admin keys are required for moderation decisions and payment release/refund.
- Public search is allowed, but every request is rate-limited by API key or client IP.
- Risky products are hidden in `pending_review` until an admin approves them.
- Payment custody uses a PSP-backed state machine. The bundled `demo` provider records holds, releases, and refunds for development only.

For live money movement, replace the demo provider with a licensed payment service provider integration such as Stripe Connect, Adyen for Platforms, or another provider suitable for the operating jurisdiction. Mai must not directly hold customer funds.

## Docker Deployment

```bash
cd mai
docker compose --env-file registry.example.env up --build
```

Then issue initial API keys inside the container:

```bash
docker compose exec mai-registry python3 scripts/mai_registry.py issue-key --data /data/mai-registry.json --token admin-token --role admin --subject ops-admin
docker compose exec mai-registry python3 scripts/mai_registry.py issue-key --data /data/mai-registry.json --token seller-token --role merchant --subject seller-a --merchant-id seller-a
docker compose exec mai-registry python3 scripts/mai_registry.py issue-key --data /data/mai-registry.json --token buyer-token --role buyer --subject alice --buyer-id alice
```

For public traffic, run the container behind HTTPS and store real tokens in a secret manager rather than shell history.

## Transaction Flow

Happy path:

```text
draft -> quoted -> confirmed -> payment_pending -> paid_external -> fulfilled -> completed
```

Dispute path:

```text
disputed -> resolved/refunded/cancelled
```

Inventory is reserved when an order becomes `confirmed`. Mai itself does not hold funds; registry payments are PSP custody records. The bundled demo provider is not real card charging, refunding, or payment authentication.

---

## 中文说明

# Mai

Mai 是一个面向 OpenClaw 和 Hermes 的本地优先 AI 购物撮合代理。商家可以发布产品并管理库存；买家可以发现商家和产品、比较价格、与卖家讨论、阅读评价并创建可跟踪的订单。

Mai 记录交易，但不直接托管资金。本地模式跟踪外部支付 URL 和引用。注册表模式记录 PSP 支持的支付托管、释放和退款，因此代理可以支持类托管的工作流，而无需假装自己是持牌支付处理方。

## 发现模型

Mai 现在支持两种发现模式：

- 本地优先：单个代理搜索其自己的 `mai.json`。
- 注册表支持：商家将其本地商店推送到 Mai 注册表；买家搜索注册表；买家消息和草稿订单存储在注册表中；商家将其收件箱拉回本地商店。

## 本地安装

在 ClawHub 发布之后，安装套件：

```bash
clawhub --workdir ~/.openclaw/workspace --dir skills install mai
openclaw plugins install clawhub:mai-plugin
```

`mai` 是工作流技能。`mai-plugin` 是可选的轻量级 OpenClaw 原生桥接，用于工具和 `/mai` 命令支持。

仅安装 OpenClaw 技能：

```bash
clawhub --workdir ~/.openclaw/workspace --dir skills install mai
```

一条命令为 OpenClaw 和 Hermes 同时进行本地安装：

```bash
cd /Users/jianghaidong/coding/mai
bash scripts/install.sh --both
```

仅 OpenClaw：

```bash
cd /Users/jianghaidong/coding/mai
bash scripts/install.sh --openclaw
```

仅 Hermes：

```bash
cd /Users/jianghaidong/coding/mai
bash scripts/install.sh --hermes
```

Hermes 发布：

```bash
hermes skills publish ./mai --to github --repo <owner>/<repo>
```

手动安装路径：

- OpenClaw: `~/.openclaw/workspace/skills/mai`
- Hermes: `~/.hermes/skills/commerce/mai`

安装后，如果运行中的会话不自动刷新技能，请重启 OpenClaw/Hermes。在 Hermes 中，你可以用以下命令显式预加载 Mai：

```bash
hermes -s mai
```

## 验证

```bash
cd mai
bash scripts/verify.sh
```

## 快速开始

```bash
python3 scripts/mai.py merchant create --id seller-a --name "West Lake Tea" --city Hangzhou --contact "wechat:westlake" --tags "tea,gift"
python3 scripts/mai.py product add --merchant seller-a --sku tea-a --title "Longjing Gift Box" --price 88 --stock 5 --category tea --tags "longjing,gift"
python3 scripts/mai.py search products --query "longjing tea" --format json
python3 scripts/mai.py order create --buyer alice --merchant seller-a --sku tea-a --quantity 2 --offer-price 86
```

默认数据路径：`~/.local/share/mai/mai.json`。
使用 `--data ./mai-demo.json` 来保留本地测试数据库。

## 注册表市场

启动注册表服务：

```bash
python3 scripts/mai_registry.py issue-key --data ./mai-registry.json --token admin-token --role admin --subject ops-admin
python3 scripts/mai_registry.py issue-key --data ./mai-registry.json --token seller-token --role merchant --subject seller-a --merchant-id seller-a
python3 scripts/mai_registry.py issue-key --data ./mai-registry.json --token buyer-token --role buyer --subject alice --buyer-id alice
python3 scripts/mai_registry.py serve --data ./mai-registry.json --host 127.0.0.1 --port 8765 --rate-limit-per-minute 60
```

商家代理发布到注册表：

```bash
python3 scripts/mai.py --data ./seller.json registry push --url http://127.0.0.1:8765 --api-key seller-token
```

买家代理搜索并联系商家：

```bash
python3 scripts/mai.py --data ./buyer.json registry search-products --url http://127.0.0.1:8765 --query "longjing tea" --format json
python3 scripts/mai.py --data ./buyer.json registry message --url http://127.0.0.1:8765 --api-key buyer-token --buyer alice --merchant seller-a --sku tea-a --text "Can this ship today?"
python3 scripts/mai.py --data ./buyer.json registry order --url http://127.0.0.1:8765 --api-key buyer-token --buyer alice --merchant seller-a --sku tea-a --quantity 2 --offer-price 86
python3 scripts/mai.py --data ./buyer.json registry payment-hold --url http://127.0.0.1:8765 --api-key buyer-token --buyer alice --order ORD-0001
```

商家代理拉取新需求：

```bash
python3 scripts/mai.py --data ./seller.json registry pull --url http://127.0.0.1:8765 --api-key seller-token --merchant seller-a
```

管理员在履约或争议审查后释放或退款被托管的支付：

```bash
python3 scripts/mai.py --data ./ops.json registry payment-release --url http://127.0.0.1:8765 --api-key admin-token --payment PAY-0001
python3 scripts/mai.py --data ./ops.json registry payment-refund --url http://127.0.0.1:8765 --api-key admin-token --payment PAY-0001
```

## 公共市场管控

注册表包含公开试点前所需的最低限度管控：

- API 密钥以加盐哈希形式存储。
- 商家密钥只能 push/pull 其自身的商家范围。
- 买家密钥只能创建买家范围内的消息、订单和支付托管。
- 审核决策以及支付释放/退款需要管理员密钥。
- 允许公开搜索，但每个请求都按 API 密钥或客户端 IP 进行限流。
- 有风险的产品在管理员批准之前被隐藏于 `pending_review` 中。
- 支付托管使用 PSP 支持的状态机。捆绑的 `demo` 提供方仅为开发目的记录托管、释放和退款。

对于真实资金流转，请将 demo 提供方替换为持牌的支付服务提供方集成，例如 Stripe Connect、Adyen for Platforms，或其他适合运营司法辖区的提供方。Mai 不得直接持有客户资金。

## Docker 部署

```bash
cd mai
docker compose --env-file registry.example.env up --build
```

然后在容器内签发初始 API 密钥：

```bash
docker compose exec mai-registry python3 scripts/mai_registry.py issue-key --data /data/mai-registry.json --token admin-token --role admin --subject ops-admin
docker compose exec mai-registry python3 scripts/mai_registry.py issue-key --data /data/mai-registry.json --token seller-token --role merchant --subject seller-a --merchant-id seller-a
docker compose exec mai-registry python3 scripts/mai_registry.py issue-key --data /data/mai-registry.json --token buyer-token --role buyer --subject alice --buyer-id alice
```

对于公开流量，请将容器运行在 HTTPS 之后，并将真实令牌存储在密钥管理器中，而非 shell 历史记录里。

## 交易流程

顺利路径：

```text
draft -> quoted -> confirmed -> payment_pending -> paid_external -> fulfilled -> completed
```

争议路径：

```text
disputed -> resolved/refunded/cancelled
```

当订单变为 `confirmed` 时预留库存。Mai 本身不持有资金；注册表支付是 PSP 托管记录。捆绑的 demo 提供方并非真实的刷卡扣款、退款或支付认证。
