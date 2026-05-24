---
name: mcd-cn
description: 通过 mcd-cn CLI 查询麦当劳中国 MCP 服务器的活动日历、优惠券和自动领取。用于人性化的优惠券查找或脚本的 JSON 输出。
homepage: https://github.com/ryanchen01/mcd-cn
metadata: {"clawdbot":{"emoji":"🍟","requires":{"bins":["mcd-cn"],"env":["MCDCN_MCP_TOKEN"]},"primaryEnv":"MCDCN_MCP_TOKEN","install":[{"id":"brew","kind":"brew","formula":"ryanchen01/tap/mcd-cn","bins":["mcd-cn"],"label":"Install mcd-cn (brew)"}]}}

---

# mcd-cn

McDonald's China MCP CLI. Human output by default, `--json` for scripts.

Install

- Homebrew: `brew install ryanchen01/tap/mcd-cn`

Config

- `MCDCN_MCP_TOKEN` required. Get it from the McDonald's China MCP console.
- Optional: `MCDCN_MCP_URL` for custom server URL.

Common commands

- Campaign calendar: `mcd-cn campaign-calender`
- Calendar for date: `mcd-cn campaign-calender --specifiedDate 2025-12-09`
- Available coupons: `mcd-cn available-coupons`
- Auto-claim coupons: `mcd-cn auto-bind-coupons`
- My coupons: `mcd-cn my-coupons`
- Current time: `mcd-cn now-time-info`
- JSON output: `mcd-cn available-coupons --json`

Notes

- Token can be set via `MCDCN_MCP_TOKEN` env var or `.env` file.
- Date format for `--specifiedDate` is `yyyy-MM-dd`.
- Rate limit: 600 requests per minute per token.
