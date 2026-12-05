---
name: full-lp-workflow
description: |
  从机会扫描到职位输入的完整 LP 工作流程。自主地
  寻找最佳的有限合伙人机会，设计策略，评估风险，执行
  任何需要的掉期、进入头寸并报告投资组合影响。使用时
  用户有资金，想要端到端的LP管理。最复杂的多智能体
  系统中的编排。
description_en: "Complete LP workflow from opportunity scanning to position entry. Autonomously find the best LP opportunities, design strategies, assess risk, execute any needed swaps, enter positions, and report portfolio impact. Use when the user has capital and wants end-to-end LP management. The most complex multi-agent orchestration in the system."
description_ar: "سير عمل LP كامل من مسح الفرص إلى إدخال المركز. البحث بشكل مستقل عن أفضل فرص LP، تصميم الاستراتيجية، تقييم المخاطر، تنفيذ أي مقايضات مطلوبة، الدخول في المراكز والإبلاغ عن تأثير المحفظة. يُستخدم عندما يكون لدى المستخدم أموال ويريد إدارة LP من البداية إلى النهاية. الأكثر تعقيدًا في تنسيق الأنظمة متعددة الوكلاء."
description_ms: "Aliran LP lengkap daripada imbasan peluang hingga kemasukan jawatan. Cari peluang LP terbaik secara autonomi, reka strategi, nilai risiko, laksanakan sebarang swap yang diperlukan, masuk posisi dan laporkan kesan portfolio. Gunakan apabila pengguna mempunyai dana dan mahukan pengurusan LP hujung ke hujung. Orkestrasi dalam sistem berbilang ejen paling kompleks."
description_vi: "Quy trình LP hoàn chỉnh từ quét cơ hội đến nhập vị thế. Tự chủ tìm cơ hội LP tốt nhất, thiết kế chiến lược, đánh giá rủi ro, thực hiện mọi giao dịch hoán đổi cần thiết, mở vị thế và báo cáo tác động danh mục. Dùng khi người dùng có vốn và muốn quản lý LP đầu cuối. Điều phối trong hệ thống đa tác nhân phức tạp nhất."
model: opus
allowed-tools:
  - Task(subagent_type:opportunity-scanner)
  - Task(subagent_type:lp-strategist)
  - Task(subagent_type:risk-assessor)
  - Task(subagent_type:trade-executor)
  - Task(subagent_type:liquidity-manager)
  - Task(subagent_type:portfolio-analyst)
  - mcp__uniswap__check_safety_status
  - mcp__uniswap__get_agent_balance
---

# Full LP Workflow

## Overview

This is the most complex multi-agent orchestration in the system. It turns a single intent -- "I have $20K, find me the best yield" -- into a fully researched, risk-assessed, optimally-structured LP position through a 6-agent pipeline.

**Why this is 10x better than calling agents individually:**

1. **End-to-end automation**: Manually, you'd need to scan opportunities, research pools, design a strategy, assess risk, potentially swap tokens, add liquidity, and verify -- each requiring different tools and expertise. This does it all in one command.
2. **Intelligent pipeline with compound context**: Each agent builds on all prior agents' findings. The lp-strategist doesn't just get a token pair -- it gets the opportunity-scanner's full analysis of why this pool is optimal. The risk-assessor evaluates the actual strategy designed by the lp-strategist, not a generic assessment.
3. **Two user confirmation points**: Before spending any money (swap) and before committing capital (LP entry), the skill pauses for explicit user approval. You stay in control.
4. **Conditional swap step**: If you don't hold the right tokens for the LP position, the skill automatically handles the token swap -- but only after showing you exactly what it plans to do.
5. **Portfolio impact reporting**: After entering the position, the portfolio-analyst shows you exactly how your portfolio changed, with ongoing monitoring instructions.
6. **Failure recovery at every stage**: If any agent fails mid-pipeline, you see what was accomplished and get recovery suggestions.

## When to Use

Activate when the user says anything like:

- "I have $20K, find the best LP opportunity and enter"
- "Autonomous LP: find yield and enter position"
- "Full LP workflow with $10,000"
- "Find me the best yield and set up a position"
- "I want to LP but don't know where -- find the best option"
- "Put $5K to work in Uniswap -- find the best opportunity"
- "End-to-end LP: scan, strategize, and enter"
- "What's the best LP opportunity right now? Set it up for me"

**Do NOT use** when the user already knows which pool they want (use `manage-liquidity` instead), just wants strategy comparison without execution (use `lp-strategy`), or just wants to scan without entering (use `scan-opportunities`).

## Parameters

| Parameter       | Required | Default    | How to Extract                                                     |
| --------------- | -------- | ---------- | ------------------------------------------------------------------ |
| capital         | Yes      | --         | Total capital to deploy: "$20,000", "10 ETH", "$5K"               |
| chain           | No       | all        | Target chain or "all" for cross-chain scan                         |
| riskTolerance   | No       | moderate   | "conservative", "moderate", "aggressive"                           |
| pairPreference  | No       | --         | Optional token pair preference: "ETH/USDC", "stablecoin pairs"    |
| excludeTokens   | No       | --         | Tokens to exclude: "PEPE, SHIB" (avoid memecoins, etc.)           |
| capitalToken    | No       | auto-detect| What token the capital is in: "USDC", "ETH", auto-detect from wallet |

If the user doesn't provide capital amount, **ask for it** -- never guess how much to deploy.

## Workflow

```
                          FULL LP WORKFLOW PIPELINE
  ┌─────────────────────────────────────────────────────────────────────┐
  │                                                                     │
  │  Step 1: SCAN (opportunity-scanner)                                 │
  │  ├── Scan LP opportunities across chains                            │
  │  ├── Filter by risk tolerance and capital size                      │
  │  ├── Rank top 3-5 by risk-adjusted yield                           │
  │  └── Output: Ranked Opportunity List                                │
  │          │                                                          │
  │          ▼ USER CHOICE POINT                                        │
  │  ┌───────────────────────────────────────────────────┐              │
  │  │  Present top opportunities to user.               │              │
  │  │  User picks one OR accepts recommendation (#1).   │              │
  │  └───────────────────────────────────────────────────┘              │
  │          │                                                          │
  │          ▼                                                          │
  │                                                                     │
  │  Step 2: STRATEGIZE (lp-strategist)                                 │
  │  ├── Design optimal strategy for chosen opportunity                 │
  │  ├── Version, fee tier, range width, rebalance plan                 │
  │  ├── Conservative/moderate/optimistic APY estimates                 │
  │  └── Output: LP Strategy Recommendation                             │
  │          │                                                          │
  │          ▼                                                          │
  │                                                                     │
  │  Step 3: RISK CHECK (risk-assessor)                                 │
  │  ├── Receives: opportunity data + strategy details                  │
  │  ├── Evaluates: IL, slippage, liquidity, smart contract             │
  │  ├── Decision: APPROVE / CONDITIONAL / VETO / HARD_VETO            │
  │  └── Output: Risk Assessment Report                                 │
  │          │                                                          │
  │          ▼ CONDITIONAL GATE                                         │
  │  ┌───────────────────────────────────────────────────┐              │
  │  │  APPROVE / COND. APPROVE → Continue               │              │
  │  │  VETO / HARD_VETO → STOP with full report         │              │
  │  └───────────────────────────────────────────────────┘              │
  │          │                                                          │
  │          ▼                                                          │
  │                                                                     │
  │  Step 4: SWAP IF NEEDED (trade-executor) -- CONDITIONAL             │
  │  ├── Check wallet balances vs required tokens                       │
  │  ├── If tokens needed: calculate swap amounts                       │
  │  ├── USER CONFIRMATION #1: "Swap X for Y to prepare for LP?"       │
  │  ├── Execute swap(s) if confirmed                                   │
  │  └── Output: Swap result OR "tokens already held"                   │
  │          │                                                          │
  │          ▼                                                          │
  │                                                                     │
  │  Step 5: ENTER POSITION (liquidity-manager)                         │
  │  ├── USER CONFIRMATION #2: "Add liquidity with these params?"      │
  │  ├── Handle approvals (Permit2)                                     │
  │  ├── Add liquidity at recommended range                             │
  │  ├── Wait for transaction confirmation                              │
  │  └── Output: Position ID, amounts deposited, tick range             │
  │          │                                                          │
  │          ▼                                                          │
  │                                                                     │
  │  Step 6: CONFIRM & REPORT (portfolio-analyst)                       │
  │  ├── Verify position was created successfully                       │
  │  ├── Show portfolio impact (before vs after)                        │
  │  ├── Monitoring instructions                                        │
  │  └── Output: Portfolio Report + Next Steps                          │
  │                                                                     │
  └─────────────────────────────────────────────────────────────────────┘
```

### Step 0: Pre-Flight

Before starting the pipeline:

1. Check safety status via `mcp__uniswap__check_safety_status` -- verify spending limits can accommodate the capital amount.
2. Check wallet balance via `mcp__uniswap__get_agent_balance` on the target chain(s) -- verify the wallet has the stated capital.
3. If either check fails, stop and inform the user before wasting agent compute.

### Step 1: Scan Opportunities (opportunity-scanner)

Delegate to `Task(subagent_type:opportunity-scanner)` with:

```
Scan for LP opportunities with these parameters:
- Available capital: {capital}
- Chains: {chain or "all supported chains"}
- Risk tolerance: {riskTolerance}
- Type: "lp" (LP opportunities only)
- Minimum TVL: $50,000
- Top N: 5

Additional filters:
- Pair preference: {pairPreference or "none"}
- Exclude tokens: {excludeTokens or "none"}

Return the top 5 LP opportunities ranked by risk-adjusted yield.
Each opportunity must include fee APY, estimated IL, risk-adjusted yield,
TVL, volume, and risk rating.
```

**Present to user with a choice:**

```text
Step 1/6: Opportunity Scan Complete

  Found 5 LP opportunities (filtered from 200+ pools):

  #  Pool                Chain    Fee APY  Est. IL  Net APY  Risk    TVL
  1  WETH/USDC 0.05%     ETH      21%      -6%      15%     MEDIUM  $332M
  2  WETH/USDC 0.05%     Base     18%      -5%      13%     MEDIUM  $45M
  3  ARB/WETH 0.30%      Arb      35%      -12%     23%     HIGH    $12M
  4  USDC/USDT 0.01%     ETH      8%       -0.1%    7.9%    LOW     $200M
  5  cbETH/WETH 0.05%    Base     12%      -3%      9%      LOW     $28M

  Recommended: #1 (WETH/USDC 0.05% on Ethereum) — best balance of yield and risk

  Which opportunity would you like to pursue? (1-5, or "1" to accept recommendation)
```

**Wait for user selection before proceeding.**

### Step 2: Design Strategy (lp-strategist)

Delegate to `Task(subagent_type:lp-strategist)` with the chosen opportunity:

```
Design an optimal LP strategy for this opportunity:

Opportunity details (from opportunity-scanner):
{Full opportunity data from Step 1 for chosen pool}

LP parameters:
- Capital: {capital}
- Risk tolerance: {riskTolerance}
- Chain: {chain of chosen opportunity}

Provide:
1. Recommended version and fee tier (with rationale)
2. Optimal tick range (lower/upper prices, width %)
3. Conservative/moderate/optimistic APY and IL estimates
4. Rebalance strategy (trigger, frequency, estimated cost)
5. Comparison to the next-best alternative
```

**Present to user:**

```text
Step 2/6: Strategy Designed

  Pool:     WETH/USDC 0.05% (V3, Ethereum)
  Range:    $1,700 - $2,300 (±15%, medium width)
  Expected: 15% net APY (moderate estimate)

  Strategy Details:
    Fee APY (moderate): 21%
    Estimated IL: -6%
    Net APY: 15%
    Rebalance: every 2-3 weeks (trigger: price within 10% of boundary)
    Rebalance cost: ~$15/rebalance on Ethereum

  Proceeding to risk assessment...
```

### Step 3: Risk Assessment (risk-assessor)

Delegate to `Task(subagent_type:risk-assessor)` with compound context:

```
Evaluate risk for this LP strategy:

Operation: add liquidity
Token pair: {token0}/{token1}
Pool: {pool address}
Chain: {chain}
Capital: {capital}
Risk tolerance: {riskTolerance}

Strategy context (from lp-strategist):
{Full strategy recommendation from Step 2}

Opportunity context (from opportunity-scanner):
{Key metrics from Step 1: TVL, volume trend, risk rating}

Evaluate: impermanent loss risk, slippage risk (entry/exit), liquidity risk,
smart contract risk. Provide APPROVE/CONDITIONAL_APPROVE/VETO/HARD_VETO.
```

**Conditional gate (same logic as research-and-trade):**

| Decision             | Action                                                                  |
| -------------------- | ----------------------------------------------------------------------- |
| **APPROVE**          | Present risk summary, proceed to Step 4                                 |
| **CONDITIONAL_APPROVE** | Show conditions, ask user if they accept                             |
| **VETO**             | **STOP.** Show opportunity + strategy + veto reason. Suggest fallbacks. |
| **HARD_VETO**        | **STOP.** Show reason. Non-negotiable.                                  |

**Present to user (APPROVE case):**

```text
Step 3/6: Risk Assessment Passed

  Decision: APPROVE
  Composite Risk: MEDIUM
  IL Risk: MEDIUM (8.2% annual estimate for volatile pair)
  Slippage: LOW (deep pool, entry < 0.1% impact)
  Liquidity: LOW (TVL 6,640x your position)
  Smart Contract: LOW (V3, established pool)

  Proceeding to prepare tokens...
```

### Step 4: Swap If Needed (trade-executor) -- Conditional

Check wallet balances against required token amounts for the LP position:

1. The strategy specifies how much of each token is needed (e.g., 50/50 split for a centered range).
2. Check current wallet holdings via `mcp__uniswap__get_agent_balance`.
3. Calculate what swaps are needed (if any).

**If no swaps needed:**

```text
Step 4/6: Token Preparation — Skipped

  You already hold sufficient WETH and USDC for this position.
  No swaps required.
```

**If swaps needed, present and ask USER CONFIRMATION #1:**

```text
Step 4/6: Token Preparation Required

  Your position needs:
    0.5 WETH  (~$980)
    980 USDC  (~$980)

  You currently hold:
    2.0 WETH  ($3,920)
    0 USDC    ($0)

  Proposed swap:
    Sell 0.5 WETH → Buy ~980 USDC
    Estimated slippage: 0.05%
    Gas: ~$8

  Approve this swap to prepare tokens for LP? (yes/no)
```

**Only execute the swap if the user explicitly confirms.** If the user declines, stop the pipeline and present what was accomplished (scan + strategy + risk assessment).

### Step 5: Enter Position (liquidity-manager)

Present the full LP entry details and ask USER CONFIRMATION #2:

```text
Step 5/6: Ready to Add Liquidity

  Pool:     WETH/USDC 0.05% (V3, Ethereum)
  Deposit:
    0.5 WETH  (~$980)
    980 USDC  (~$980)
    Total:    ~$1,960

  Range:
    Lower: $1,700 (tick -204714)
    Upper: $2,300 (tick -199514)
    Current: $1,963 — IN RANGE
    Width: ±15% (medium)

  Expected Fee APY: ~15-21% (based on 7d pool data)

  Add liquidity with these parameters? (yes/no)
```

**Only proceed if the user confirms.** Then delegate to `Task(subagent_type:liquidity-manager)`:

```
Add liquidity to this pool:

Pool: {pool address}
Chain: {chain}
Version: {version}
Token0: {token0 address} — Amount: {amount0}
Token1: {token1 address} — Amount: {amount1}
Tick lower: {tick_lower}
Tick upper: {tick_upper}

Strategy context:
- Range strategy: {medium/narrow/wide}
- From lp-strategist recommendation

Execute: handle approvals, simulate, route through safety-guardian, add liquidity,
wait for confirmation. Return position ID and actual amounts deposited.
```

### Step 6: Confirm & Report (portfolio-analyst)

Delegate to `Task(subagent_type:portfolio-analyst)` with the new position:

```
Report on the portfolio impact of this new LP position:

New position:
- Position ID: {position_id from Step 5}
- Pool: {pool_address}
- Chain: {chain}
- Tokens deposited: {amounts}
- Tick range: {lower} to {upper}
- Transaction: {tx_hash}

Wallet address: {wallet_address}

Provide:
1. New position details and current status (in-range confirmation)
2. Portfolio impact (if other positions exist, show before/after composition)
3. Total portfolio value across all chains
4. Monitoring recommendations
```

**Present final result:**

```text
Step 6/6: Position Confirmed & Portfolio Updated

  New Position: #456789
  Pool:     WETH/USDC 0.05% (V3, Ethereum)
  Status:   IN RANGE
  Value:    $1,960

  Deposited:
    0.5 WETH  ($980)
    980 USDC  ($980)

  Range:
    $1,700 — $2,300 (current: $1,963)

  Expected Returns:
    Fee APY: 15-21% (moderate-optimistic)
    Est. IL: -5 to -8% annualized
    Net: 9-15% annualized

  Portfolio Impact:
    Total LP Value:  $1,960 (new) + $45,000 (existing) = $46,960
    LP Allocation:   42% WETH, 35% USDC, 23% other
    Chain Split:     85% Ethereum, 15% Base

  ──────────────────────────────────────
  Pipeline Summary
  ──────────────────────────────────────
  Scan:      5 opportunities found, #1 selected
  Strategy:  V3 0.05%, ±15% range, bi-weekly rebalance
  Risk:      APPROVED (MEDIUM composite)
  Swap:      0.5 WETH → 980 USDC (preparation)
  Position:  #456789 — IN RANGE
  Cost:      $15.20 total gas (swap + LP entry)

  Next Steps:
  - Monitor: "How are my positions doing?"
  - Rebalance when needed: "Rebalance position #456789"
  - Collect fees: "Collect fees from position #456789"
```

## Critical Decision Points

These are the moments where the skill must **stop and ask** rather than assume:

| Situation                             | Action                                                           |
| ------------------------------------- | ---------------------------------------------------------------- |
| Capital amount not specified          | Ask: "How much capital would you like to deploy?"                |
| Multiple good opportunities           | Present top 3-5, let user choose                                 |
| Risk-assessor VETO                    | Stop. Show research + strategy + veto reason.                    |
| Swap needed for token preparation     | USER CONFIRMATION #1: show swap details, ask to proceed          |
| Ready to add liquidity                | USER CONFIRMATION #2: show position details, ask to proceed      |
| Capital exceeds safety spending limit | Stop. Show limit. Suggest reducing amount or adjusting limits.   |
| Wallet doesn't have stated capital    | Stop. Show actual balance. Ask to adjust amount.                 |
| Best opportunity is on a different chain than wallet funds | Explain cross-chain situation, suggest bridge or chain choice |

## Partial Completion Recovery

If the pipeline fails mid-way, report what was accomplished and what remains:

```text
LP Workflow — Partial Completion

  Completed:
    [done] Step 1: Scan — 5 opportunities found, #1 selected
    [done] Step 2: Strategy — V3 0.05%, ±15% range designed
    [done] Step 3: Risk — APPROVED (MEDIUM)
    [FAIL] Step 4: Swap — Transaction reverted (insufficient gas)

  Remaining:
    [ ] Step 5: Add liquidity
    [ ] Step 6: Portfolio report

  Recovery Options:
    - Ensure sufficient ETH for gas and retry: "Continue LP workflow"
    - Add liquidity manually with the strategy above: "Add liquidity to WETH/USDC 0.05%"
    - Start over: "Full LP workflow with $X"
```

## Output Format

### Successful Pipeline (all 6 steps)

```text
Full LP Workflow Complete

  Opportunity: {pool_pair} {fee}% on {chain}
  Strategy:    {version}, {range_width} range, {rebalance_frequency} rebalance
  Risk:        {decision} ({composite_risk})
  Position:    #{position_id} — {status}
  Value:       ${total_value}

  Returns (moderate estimate):
    Fee APY: {fee_apy}%
    Est. IL: {il}%
    Net APY: {net_apy}%

  Cost: ${total_gas} gas across {n} transactions

  Pipeline: Scan -> Strategy -> Risk -> Swap -> Enter -> Confirm (all passed)
```

## Important Notes

- **This is the most complex skill.** It orchestrates 6 agents with 2 user confirmation points and a conditional swap step. Each agent receives compound context from all predecessors.
- **Two explicit confirmations**: Before any swap and before adding liquidity. The user must say "yes" at both gates.
- **Conditional swap**: Step 4 only executes if the user doesn't already hold the right tokens. If they do, it's skipped entirely.
- **Chain considerations**: If scanning "all" chains, the best opportunity might be on a chain where the user's funds aren't located. The skill should flag this and suggest bridging or narrowing the chain filter.
- **Gas budget**: On Ethereum, the full pipeline (swap + LP) costs $15-50 in gas. For small positions (< $1K), warn that gas costs significantly eat into returns.
- **Never auto-execute**: Despite being an "autonomous" workflow, every spend of user capital requires explicit confirmation.

## Error Handling

| Error                              | User-Facing Message                                                        | Suggested Action                        |
| ---------------------------------- | -------------------------------------------------------------------------- | --------------------------------------- |
| No opportunities found             | "No LP opportunities match your criteria on {chain}."                      | Broaden chain filter or lower minTVL    |
| Opportunity-scanner fails          | "Opportunity scan failed. Cannot identify LP targets."                     | Try scan-opportunities directly         |
| LP-strategist fails                | "Strategy design failed for {pool}. Scan results preserved."               | Try lp-strategy or optimize-lp directly |
| Risk-assessor VETO                 | "Risk assessment vetoed: {reason}. Strategy: {summary}."                   | Pick a different opportunity or reduce size |
| Risk-assessor HARD_VETO            | "Strategy blocked: {reason}. This cannot be overridden."                   | Choose a lower-risk opportunity         |
| Insufficient balance for swap      | "Not enough {token} to prepare for LP. Have {X}, need {Y}."               | Reduce capital or acquire tokens        |
| Swap execution fails               | "Token swap failed: {reason}. Strategy and risk data preserved."           | Retry or swap manually                  |
| Liquidity add fails                | "Failed to add liquidity: {reason}. Tokens are still in your wallet."      | Retry or use manage-liquidity directly  |
| Position not confirmed             | "Position created but not yet confirmed on-chain. Check back in a moment." | Wait and check with track-performance   |
| Safety spending limit exceeded     | "Capital of ${X} exceeds spending limit of ${Y}."                          | Reduce amount or adjust safety config   |
| Wallet not configured              | "No wallet configured. Cannot execute transactions."                       | Set up wallet with setup-agent-wallet   |
| User declines swap confirmation    | "Token swap cancelled. Strategy preserved — you can proceed manually."     | Use manage-liquidity with manual prep   |
| User declines LP confirmation      | "LP entry cancelled. All prior research is shown above."                   | Adjust parameters and retry             |

---

## 中文说明

# 完整 LP 工作流

## 概述

这是系统中最复杂的多智能体编排。它把单一意图——"我有 2 万美元，帮我找到最佳收益"——通过一条 6 智能体流水线，转化为一个经过充分研究、风险评估、结构最优的 LP 头寸。

**为什么这比单独调用各个智能体好 10 倍：**

1. **端到端自动化**：手动操作时，你需要扫描机会、研究资金池、设计策略、评估风险、可能还要兑换代币、添加流动性并验证——每一步都需要不同的工具和专业知识。本工作流用一条命令完成所有这些。
2. **带复合上下文的智能流水线**：每个智能体都建立在所有前序智能体的发现之上。lp-strategist 拿到的不只是一个代币对——它拿到的是 opportunity-scanner 关于该资金池为何最优的完整分析。risk-assessor 评估的是 lp-strategist 设计的实际策略，而非通用评估。
3. **两个用户确认点**：在花任何钱（兑换）之前以及在投入资金（进入 LP）之前，技能会暂停，等待用户的明确批准。你始终掌控全局。
4. **条件性兑换步骤**：如果你没有持有该 LP 头寸所需的正确代币，技能会自动处理代币兑换——但只在向你确切展示它计划做什么之后。
5. **投资组合影响报告**：进入头寸后，portfolio-analyst 会向你确切展示投资组合如何变化，并给出持续监控的指引。
6. **每个阶段的故障恢复**：如果任何智能体在流水线中途失败，你会看到已完成的内容，并获得恢复建议。

## 何时使用

当用户说出类似下面的话时激活：

- "我有 2 万美元，找到最佳 LP 机会并进入"
- "自主 LP：找到收益并进入头寸"
- "用 1 万美元跑完整 LP 工作流"
- "帮我找到最佳收益并设置一个头寸"
- "我想做 LP 但不知道在哪——帮我找到最佳选项"
- "把 5 千美元投到 Uniswap——找到最佳机会"
- "端到端 LP：扫描、设计策略并进入"
- "现在最好的 LP 机会是什么？帮我设置好"

**不要使用** 于以下情况：用户已经知道想要哪个资金池（改用 `manage-liquidity`），只想做策略比较而不执行（用 `lp-strategy`），或只想扫描而不进入（用 `scan-opportunities`）。

## 参数

| 参数       | 是否必需 | 默认值    | 如何提取                                                     |
| --------------- | -------- | ---------- | ------------------------------------------------------------------ |
| capital         | 是      | --         | 要部署的总资金："$20,000"、"10 ETH"、"$5K"               |
| chain           | 否       | all        | 目标链或 "all" 进行跨链扫描                         |
| riskTolerance   | 否       | moderate   | "conservative"、"moderate"、"aggressive"                           |
| pairPreference  | 否       | --         | 可选的代币对偏好："ETH/USDC"、"stablecoin pairs"    |
| excludeTokens   | 否       | --         | 要排除的代币："PEPE, SHIB"（避免 memecoin 等）           |
| capitalToken    | 否       | 自动检测| 资金所在的代币："USDC"、"ETH"，从钱包自动检测 |

如果用户未提供资金金额，**主动询问**——绝不要猜测要部署多少。

## 工作流

```
                          FULL LP WORKFLOW PIPELINE
  ┌─────────────────────────────────────────────────────────────────────┐
  │                                                                     │
  │  Step 1: SCAN (opportunity-scanner)                                 │
  │  ├── Scan LP opportunities across chains                            │
  │  ├── Filter by risk tolerance and capital size                      │
  │  ├── Rank top 3-5 by risk-adjusted yield                           │
  │  └── Output: Ranked Opportunity List                                │
  │          │                                                          │
  │          ▼ USER CHOICE POINT                                        │
  │  ┌───────────────────────────────────────────────────┐              │
  │  │  Present top opportunities to user.               │              │
  │  │  User picks one OR accepts recommendation (#1).   │              │
  │  └───────────────────────────────────────────────────┘              │
  │          │                                                          │
  │          ▼                                                          │
  │                                                                     │
  │  Step 2: STRATEGIZE (lp-strategist)                                 │
  │  ├── Design optimal strategy for chosen opportunity                 │
  │  ├── Version, fee tier, range width, rebalance plan                 │
  │  ├── Conservative/moderate/optimistic APY estimates                 │
  │  └── Output: LP Strategy Recommendation                             │
  │          │                                                          │
  │          ▼                                                          │
  │                                                                     │
  │  Step 3: RISK CHECK (risk-assessor)                                 │
  │  ├── Receives: opportunity data + strategy details                  │
  │  ├── Evaluates: IL, slippage, liquidity, smart contract             │
  │  ├── Decision: APPROVE / CONDITIONAL / VETO / HARD_VETO            │
  │  └── Output: Risk Assessment Report                                 │
  │          │                                                          │
  │          ▼ CONDITIONAL GATE                                         │
  │  ┌───────────────────────────────────────────────────┐              │
  │  │  APPROVE / COND. APPROVE → Continue               │              │
  │  │  VETO / HARD_VETO → STOP with full report         │              │
  │  └───────────────────────────────────────────────────┘              │
  │          │                                                          │
  │          ▼                                                          │
  │                                                                     │
  │  Step 4: SWAP IF NEEDED (trade-executor) -- CONDITIONAL             │
  │  ├── Check wallet balances vs required tokens                       │
  │  ├── If tokens needed: calculate swap amounts                       │
  │  ├── USER CONFIRMATION #1: "Swap X for Y to prepare for LP?"       │
  │  ├── Execute swap(s) if confirmed                                   │
  │  └── Output: Swap result OR "tokens already held"                   │
  │          │                                                          │
  │          ▼                                                          │
  │                                                                     │
  │  Step 5: ENTER POSITION (liquidity-manager)                         │
  │  ├── USER CONFIRMATION #2: "Add liquidity with these params?"      │
  │  ├── Handle approvals (Permit2)                                     │
  │  ├── Add liquidity at recommended range                             │
  │  ├── Wait for transaction confirmation                              │
  │  └── Output: Position ID, amounts deposited, tick range             │
  │          │                                                          │
  │          ▼                                                          │
  │                                                                     │
  │  Step 6: CONFIRM & REPORT (portfolio-analyst)                       │
  │  ├── Verify position was created successfully                       │
  │  ├── Show portfolio impact (before vs after)                        │
  │  ├── Monitoring instructions                                        │
  │  └── Output: Portfolio Report + Next Steps                          │
  │                                                                     │
  └─────────────────────────────────────────────────────────────────────┘
```

### 步骤 0：飞行前检查

启动流水线之前：

1. 通过 `mcp__uniswap__check_safety_status` 检查安全状态——确认花费限额能容纳该资金金额。
2. 通过 `mcp__uniswap__get_agent_balance` 在目标链上检查钱包余额——确认钱包持有所述资金。
3. 如果任一检查失败，停止并告知用户，以免浪费智能体算力。

### 步骤 1：扫描机会（opportunity-scanner）

委派给 `Task(subagent_type:opportunity-scanner)`，传入：

```
Scan for LP opportunities with these parameters:
- Available capital: {capital}
- Chains: {chain or "all supported chains"}
- Risk tolerance: {riskTolerance}
- Type: "lp" (LP opportunities only)
- Minimum TVL: $50,000
- Top N: 5

Additional filters:
- Pair preference: {pairPreference or "none"}
- Exclude tokens: {excludeTokens or "none"}

Return the top 5 LP opportunities ranked by risk-adjusted yield.
Each opportunity must include fee APY, estimated IL, risk-adjusted yield,
TVL, volume, and risk rating.
```

**向用户呈现一个选择：**

```text
Step 1/6: Opportunity Scan Complete

  Found 5 LP opportunities (filtered from 200+ pools):

  #  Pool                Chain    Fee APY  Est. IL  Net APY  Risk    TVL
  1  WETH/USDC 0.05%     ETH      21%      -6%      15%     MEDIUM  $332M
  2  WETH/USDC 0.05%     Base     18%      -5%      13%     MEDIUM  $45M
  3  ARB/WETH 0.30%      Arb      35%      -12%     23%     HIGH    $12M
  4  USDC/USDT 0.01%     ETH      8%       -0.1%    7.9%    LOW     $200M
  5  cbETH/WETH 0.05%    Base     12%      -3%      9%      LOW     $28M

  Recommended: #1 (WETH/USDC 0.05% on Ethereum) — best balance of yield and risk

  Which opportunity would you like to pursue? (1-5, or "1" to accept recommendation)
```

**在用户选择之前等待，再继续。**

### 步骤 2：设计策略（lp-strategist）

将所选机会委派给 `Task(subagent_type:lp-strategist)`：

```
Design an optimal LP strategy for this opportunity:

Opportunity details (from opportunity-scanner):
{Full opportunity data from Step 1 for chosen pool}

LP parameters:
- Capital: {capital}
- Risk tolerance: {riskTolerance}
- Chain: {chain of chosen opportunity}

Provide:
1. Recommended version and fee tier (with rationale)
2. Optimal tick range (lower/upper prices, width %)
3. Conservative/moderate/optimistic APY and IL estimates
4. Rebalance strategy (trigger, frequency, estimated cost)
5. Comparison to the next-best alternative
```

**向用户呈现：**

```text
Step 2/6: Strategy Designed

  Pool:     WETH/USDC 0.05% (V3, Ethereum)
  Range:    $1,700 - $2,300 (±15%, medium width)
  Expected: 15% net APY (moderate estimate)

  Strategy Details:
    Fee APY (moderate): 21%
    Estimated IL: -6%
    Net APY: 15%
    Rebalance: every 2-3 weeks (trigger: price within 10% of boundary)
    Rebalance cost: ~$15/rebalance on Ethereum

  Proceeding to risk assessment...
```

### 步骤 3：风险评估（risk-assessor）

将带有复合上下文的内容委派给 `Task(subagent_type:risk-assessor)`：

```
Evaluate risk for this LP strategy:

Operation: add liquidity
Token pair: {token0}/{token1}
Pool: {pool address}
Chain: {chain}
Capital: {capital}
Risk tolerance: {riskTolerance}

Strategy context (from lp-strategist):
{Full strategy recommendation from Step 2}

Opportunity context (from opportunity-scanner):
{Key metrics from Step 1: TVL, volume trend, risk rating}

Evaluate: impermanent loss risk, slippage risk (entry/exit), liquidity risk,
smart contract risk. Provide APPROVE/CONDITIONAL_APPROVE/VETO/HARD_VETO.
```

**条件门（与 research-and-trade 相同的逻辑）：**

| 决策             | 行动                                                                  |
| -------------------- | ----------------------------------------------------------------------- |
| **APPROVE**          | 呈现风险摘要，继续到步骤 4                                 |
| **CONDITIONAL_APPROVE** | 展示条件，询问用户是否接受                             |
| **VETO**             | **停止。** 展示机会 + 策略 + 否决原因。建议后备方案。 |
| **HARD_VETO**        | **停止。** 展示原因。不可协商。                                  |

**向用户呈现（APPROVE 情形）：**

```text
Step 3/6: Risk Assessment Passed

  Decision: APPROVE
  Composite Risk: MEDIUM
  IL Risk: MEDIUM (8.2% annual estimate for volatile pair)
  Slippage: LOW (deep pool, entry < 0.1% impact)
  Liquidity: LOW (TVL 6,640x your position)
  Smart Contract: LOW (V3, established pool)

  Proceeding to prepare tokens...
```

### 步骤 4：按需兑换（trade-executor）—— 条件性

根据该 LP 头寸所需的代币数量检查钱包余额：

1. 策略会指定每种代币需要多少（例如，中心化区间需要 50/50 拆分）。
2. 通过 `mcp__uniswap__get_agent_balance` 检查当前钱包持仓。
3. 计算需要哪些兑换（如有）。

**如果无需兑换：**

```text
Step 4/6: Token Preparation — Skipped

  You already hold sufficient WETH and USDC for this position.
  No swaps required.
```

**如果需要兑换，呈现并请求用户确认 #1：**

```text
Step 4/6: Token Preparation Required

  Your position needs:
    0.5 WETH  (~$980)
    980 USDC  (~$980)

  You currently hold:
    2.0 WETH  ($3,920)
    0 USDC    ($0)

  Proposed swap:
    Sell 0.5 WETH → Buy ~980 USDC
    Estimated slippage: 0.05%
    Gas: ~$8

  Approve this swap to prepare tokens for LP? (yes/no)
```

**仅在用户明确确认时执行兑换。** 如果用户拒绝，停止流水线并呈现已完成的内容（扫描 + 策略 + 风险评估）。

### 步骤 5：进入头寸（liquidity-manager）

呈现完整的 LP 进入细节并请求用户确认 #2：

```text
Step 5/6: Ready to Add Liquidity

  Pool:     WETH/USDC 0.05% (V3, Ethereum)
  Deposit:
    0.5 WETH  (~$980)
    980 USDC  (~$980)
    Total:    ~$1,960

  Range:
    Lower: $1,700 (tick -204714)
    Upper: $2,300 (tick -199514)
    Current: $1,963 — IN RANGE
    Width: ±15% (medium)

  Expected Fee APY: ~15-21% (based on 7d pool data)

  Add liquidity with these parameters? (yes/no)
```

**仅在用户确认时继续。** 然后委派给 `Task(subagent_type:liquidity-manager)`：

```
Add liquidity to this pool:

Pool: {pool address}
Chain: {chain}
Version: {version}
Token0: {token0 address} — Amount: {amount0}
Token1: {token1 address} — Amount: {amount1}
Tick lower: {tick_lower}
Tick upper: {tick_upper}

Strategy context:
- Range strategy: {medium/narrow/wide}
- From lp-strategist recommendation

Execute: handle approvals, simulate, route through safety-guardian, add liquidity,
wait for confirmation. Return position ID and actual amounts deposited.
```

### 步骤 6：确认与报告（portfolio-analyst）

将新头寸委派给 `Task(subagent_type:portfolio-analyst)`：

```
Report on the portfolio impact of this new LP position:

New position:
- Position ID: {position_id from Step 5}
- Pool: {pool_address}
- Chain: {chain}
- Tokens deposited: {amounts}
- Tick range: {lower} to {upper}
- Transaction: {tx_hash}

Wallet address: {wallet_address}

Provide:
1. New position details and current status (in-range confirmation)
2. Portfolio impact (if other positions exist, show before/after composition)
3. Total portfolio value across all chains
4. Monitoring recommendations
```

**呈现最终结果：**

```text
Step 6/6: Position Confirmed & Portfolio Updated

  New Position: #456789
  Pool:     WETH/USDC 0.05% (V3, Ethereum)
  Status:   IN RANGE
  Value:    $1,960

  Deposited:
    0.5 WETH  ($980)
    980 USDC  ($980)

  Range:
    $1,700 — $2,300 (current: $1,963)

  Expected Returns:
    Fee APY: 15-21% (moderate-optimistic)
    Est. IL: -5 to -8% annualized
    Net: 9-15% annualized

  Portfolio Impact:
    Total LP Value:  $1,960 (new) + $45,000 (existing) = $46,960
    LP Allocation:   42% WETH, 35% USDC, 23% other
    Chain Split:     85% Ethereum, 15% Base

  ──────────────────────────────────────
  Pipeline Summary
  ──────────────────────────────────────
  Scan:      5 opportunities found, #1 selected
  Strategy:  V3 0.05%, ±15% range, bi-weekly rebalance
  Risk:      APPROVED (MEDIUM composite)
  Swap:      0.5 WETH → 980 USDC (preparation)
  Position:  #456789 — IN RANGE
  Cost:      $15.20 total gas (swap + LP entry)

  Next Steps:
  - Monitor: "How are my positions doing?"
  - Rebalance when needed: "Rebalance position #456789"
  - Collect fees: "Collect fees from position #456789"
```

## 关键决策点

以下是技能必须**停下并询问**而非擅自假设的时刻：

| 情况                             | 行动                                                           |
| ------------------------------------- | ---------------------------------------------------------------- |
| 未指定资金金额          | 询问："How much capital would you like to deploy?"                |
| 多个良好机会           | 呈现前 3-5 个，让用户选择                                 |
| risk-assessor 否决（VETO）                    | 停止。展示研究 + 策略 + 否决原因。                    |
| 需要兑换以准备代币     | 用户确认 #1：展示兑换细节，询问是否继续          |
| 准备添加流动性                | 用户确认 #2：展示头寸细节，询问是否继续      |
| 资金超出安全花费限额 | 停止。展示限额。建议减少金额或调整限额。   |
| 钱包没有所述资金    | 停止。展示实际余额。询问调整金额。                 |
| 最佳机会在与钱包资金不同的链上 | 解释跨链情形，建议桥接或选择链 |

## 部分完成恢复

如果流水线中途失败，报告已完成的内容和剩余的内容：

```text
LP Workflow — Partial Completion

  Completed:
    [done] Step 1: Scan — 5 opportunities found, #1 selected
    [done] Step 2: Strategy — V3 0.05%, ±15% range designed
    [done] Step 3: Risk — APPROVED (MEDIUM)
    [FAIL] Step 4: Swap — Transaction reverted (insufficient gas)

  Remaining:
    [ ] Step 5: Add liquidity
    [ ] Step 6: Portfolio report

  Recovery Options:
    - Ensure sufficient ETH for gas and retry: "Continue LP workflow"
    - Add liquidity manually with the strategy above: "Add liquidity to WETH/USDC 0.05%"
    - Start over: "Full LP workflow with $X"
```

## 输出格式

### 成功的流水线（全部 6 步）

```text
Full LP Workflow Complete

  Opportunity: {pool_pair} {fee}% on {chain}
  Strategy:    {version}, {range_width} range, {rebalance_frequency} rebalance
  Risk:        {decision} ({composite_risk})
  Position:    #{position_id} — {status}
  Value:       ${total_value}

  Returns (moderate estimate):
    Fee APY: {fee_apy}%
    Est. IL: {il}%
    Net APY: {net_apy}%

  Cost: ${total_gas} gas across {n} transactions

  Pipeline: Scan -> Strategy -> Risk -> Swap -> Enter -> Confirm (all passed)
```

## 重要说明

- **这是最复杂的技能。** 它编排 6 个智能体，带 2 个用户确认点和一个条件性兑换步骤。每个智能体都从所有前序节点接收复合上下文。
- **两次明确确认**：在任何兑换之前以及在添加流动性之前。用户必须在两个门处都说 "yes"。
- **条件性兑换**：步骤 4 仅在用户尚未持有正确代币时执行。如果他们已持有，则完全跳过。
- **链上考量**：如果扫描 "all" 链，最佳机会可能在用户资金不在的链上。技能应标记此情况并建议桥接或缩小链过滤范围。
- **Gas 预算**：在 Ethereum 上，完整流水线（兑换 + LP）的 gas 成本为 15-50 美元。对于小额头寸（< 1 千美元），警告 gas 成本会显著侵蚀收益。
- **绝不自动执行**：尽管这是一个 "自主" 工作流，但用户资金的每一笔花费都需要明确确认。

## 错误处理

| 错误                              | 面向用户的消息                                                        | 建议行动                        |
| ---------------------------------- | -------------------------------------------------------------------------- | --------------------------------------- |
| 未找到机会             | "No LP opportunities match your criteria on {chain}."                      | 放宽链过滤或降低 minTVL    |
| opportunity-scanner 失败          | "Opportunity scan failed. Cannot identify LP targets."                     | 直接尝试 scan-opportunities         |
| lp-strategist 失败                | "Strategy design failed for {pool}. Scan results preserved."               | 直接尝试 lp-strategy 或 optimize-lp |
| risk-assessor 否决（VETO）                 | "Risk assessment vetoed: {reason}. Strategy: {summary}."                   | 选择不同机会或减小规模 |
| risk-assessor HARD_VETO            | "Strategy blocked: {reason}. This cannot be overridden."                   | 选择风险更低的机会         |
| 兑换余额不足      | "Not enough {token} to prepare for LP. Have {X}, need {Y}."               | 减少资金或获取代币        |
| 兑换执行失败               | "Token swap failed: {reason}. Strategy and risk data preserved."           | 重试或手动兑换                  |
| 添加流动性失败                | "Failed to add liquidity: {reason}. Tokens are still in your wallet."      | 重试或直接使用 manage-liquidity  |
| 头寸未确认             | "Position created but not yet confirmed on-chain. Check back in a moment." | 等待并用 track-performance 检查   |
| 超出安全花费限额     | "Capital of ${X} exceeds spending limit of ${Y}."                          | 减少金额或调整安全配置   |
| 钱包未配置              | "No wallet configured. Cannot execute transactions."                       | 用 setup-agent-wallet 设置钱包   |
| 用户拒绝兑换确认    | "Token swap cancelled. Strategy preserved — you can proceed manually."     | 用 manage-liquidity 配合手动准备   |
| 用户拒绝 LP 确认      | "LP entry cancelled. All prior research is shown above."                   | 调整参数并重试             |
