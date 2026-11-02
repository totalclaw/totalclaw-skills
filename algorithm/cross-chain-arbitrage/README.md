# Cross-Chain Arbitrage

Find and execute cross-chain arbitrage: scan prices across chains, evaluate profitability after all costs, assess risk, and optionally execute. Supports scan-only mode.

→ **[SKILL.md](SKILL.md)** — Full skill specification and workflow.

## Installation

Install into Claude Code or Cursor with:

```bash
npx skills add https://github.com/wpank/Agentic-Uniswap/tree/main/.ai/skills/cross-chain-arbitrage
```

Or via Clawhub:

```bash
npx clawhub@latest install cross-chain-arbitrage
```

## When to use

Use this skill when:

- You want to **scan for price discrepancies** for a token across multiple Uniswap chains.
- You need to know whether **arbitrage is profitable after gas, bridge, and slippage costs**.
- You may want the agent to **execute profitable opportunities** or just report them (scan-only).

## Example prompts

- "Scan for cross-chain arbitrage opportunities for WETH across Ethereum, Arbitrum, and Base—do not execute, just report."
- "Identify and execute any clearly profitable cross-chain arbitrage for USDC with conservative assumptions."
- "Show me recent cross-chain arb opportunities for UNI and whether they’d have been profitable."

---

## 中文说明

# 跨链套利（Cross-Chain Arbitrage）

发现并执行跨链套利：扫描各条链上的价格、在计入全部成本后评估盈利能力、评估风险，并可选择性地执行。支持仅扫描模式。

→ **[SKILL.md](SKILL.md)** — 完整的技能规范与工作流程。

## 安装

通过以下命令安装到 Claude Code 或 Cursor：

```bash
npx skills add https://github.com/wpank/Agentic-Uniswap/tree/main/.ai/skills/cross-chain-arbitrage
```

或通过 Clawhub 安装：

```bash
npx clawhub@latest install cross-chain-arbitrage
```

## 何时使用

在以下场景使用本技能：

- 你想为某个代币**扫描多条 Uniswap 链之间的价格差异**。
- 你需要知道**在计入 gas、跨链桥和滑点成本后套利是否仍然有利可图**。
- 你可能希望代理**执行有利可图的机会**，或仅报告这些机会（仅扫描）。

## 示例提示词

- "Scan for cross-chain arbitrage opportunities for WETH across Ethereum, Arbitrum, and Base—do not execute, just report."
- "Identify and execute any clearly profitable cross-chain arbitrage for USDC with conservative assumptions."
- "Show me recent cross-chain arb opportunities for UNI and whether they’d have been profitable."
