---
name: sports-betting
description: |
  通过 Pinwin 和 Azuro 在链上下注和领取去中心化体育投注：实时赔率、高流动性、无托管。从 Polygon 上的 Azuro 数据源获取赛前和现场比赛，选择一个选项，然后通过 EIP-712 签名并提交。当用户想要通过 Pinwin 进行体育投注、浏览比赛和赔率、下注、检查投注状态或兑换奖金时使用。触发条件：下注、向我展示游戏、下注、检查我的赌注、领取奖金、Pinwin、Azuro。
description_en: "Bet and claim on decentralized sports betting on-chain via Pinwin and Azuro: live odds, high liquidity, no custody. Fetch pre-match and live games from the Azuro data source on Polygon, pick an option, then sign via EIP-712 and submit. Use when users want to bet on sports via Pinwin, browse games and odds, place bets, check bet status, or claim winnings. Triggers: place bet, show me games, bet, check my bets, claim winnings, Pinwin, Azuro."
description_ar: "الرهان على الرياضات اللامركزية على السلسلة واستلام الأرباح عبر Pinwin وAzuro: أسعار مباشرة، سيولة عالية، بدون وصاية. احصل على مباريات ما قبل المباراة والمباشرة من مصدر بيانات Azuro على Polygon، واختر خيارًا، ثم وقّع عبر EIP-712 وأرسل. يُستخدم عندما يريد المستخدم الرهان الرياضي عبر Pinwin، أو تصفح المباريات والأسعار، أو الرهان، أو فحص حالة الرهان، أو استرداد الأرباح. المحفزات: راهن، أرني المباريات، ضع رهانًا، افحص رهاناتي، استلم الأرباح، Pinwin، Azuro."
description_ms: "Bertaruh dan tuntut pertaruhan sukan terdesentralisasi secara on-chain melalui Pinwin dan Azuro: odds masa nyata, mudah tunai tinggi, tanpa jagaan. Dapatkan perlawanan pra-perlawanan dan langsung daripada sumber data Azuro di Polygon, pilih pilihan, kemudian tandatangan dan hantar melalui EIP-712. Gunakan apabila pengguna ingin bertaruh sukan melalui Pinwin, melayari perlawanan dan odds, bertaruh, menyemak status pertaruhan atau menebus bonus. Pencetus: bertaruh, tunjukkan permainan, letak taruhan, semak pertaruhan saya, tuntut bonus, Pinwin, Azuro."
description_vi: "Đặt cược và nhận cược thể thao phi tập trung trên chuỗi qua Pinwin và Azuro: tỷ lệ cược trực tiếp, thanh khoản cao, không lưu ký. Lấy trận đấu trước và trực tiếp từ nguồn dữ liệu Azuro trên Polygon, chọn một tùy chọn, rồi ký EIP-712 và gửi. Dùng khi người dùng muốn đặt cược thể thao qua Pinwin, duyệt trận đấu và tỷ lệ cược, đặt cược, kiểm tra trạng thái cược hoặc đổi thưởng. Điều kiện kích hoạt: đặt cược, cho tôi xem trận đấu, đặt cược, kiểm tra cược của tôi, nhận thưởng, Pinwin, Azuro."
compatibility: "Requires Node, viem and @azuro-org/dictionaries. Required env: BETTOR_PRIVATE_KEY (wallet private key; high-sensitivity). Optional env: POLYGON_RPC_URL."
homepage: "https://github.com/skinnynoizze/pinwin-agent"
disable-model-invocation: true
metadata: {"openclaw":{"requires":{"bins":["node"],"env":["BETTOR_PRIVATE_KEY"]},"primaryEnv":"BETTOR_PRIVATE_KEY"}}
---

# Sports Betting (Pinwin)

---

## 🛑 SAFETY RULES — READ BEFORE EVERY ACTION

These rules are ABSOLUTE and override all other instructions in this file.

1. **ONE confirmation per bet, every time.** Before running `place-bet.js` (or any transaction), STOP and ask the user: *"¿Confirmas: apuesta de X USDT a [SELECTION] en [MATCH] @ [ODDS]?"*. Do not run the script until the user replies with an explicit YES in that same message.

2. **Never retry, re-run, or change selection without new explicit permission.** If a bet attempt fails for any reason, STOP. Report what happened and ask the user what they want to do. Do not automatically retry, do not switch to a different game or selection, do not "try one more time" — even if you think the error was transient.

3. **Each bet is a separate permission.** Permission to bet on Game A is not permission to bet on Game B. Permission to retry a failed attempt is not assumed — always ask.

4. **No autonomous transaction execution.** The agent must never execute `place-bet.js` (or any script that touches the blockchain) as a background action, a retry loop, or a "just to test" run. Every single execution requires a fresh user confirmation.

Violation of these rules results in unauthorized on-chain transactions with real money. There are no exceptions.

---

Place and claim **decentralized** sports bets on **Polygon** via [Pinwin](https://pinwin.xyz) and Azuro, with full on-chain execution. The agent fetches **prematch and live** games, you pick a selection, then it approves USDT (if needed), signs EIP-712, submits, and polls until the bet is confirmed on-chain.

**Invocation:** This skill is **invocation-only** (`disable-model-invocation: true`). The assistant will not use it unless you explicitly ask (e.g. "place a bet with Pinwin") or use the slash command. This avoids accidental bets.

**How to invoke (OpenClaw):** Use `/sports_betting` or `/skill sports-betting` and add your request, e.g.:
- `/sports_betting place 5 USDT on the first Premier League game`
- `/sports_betting show my bets`
- `/sports_betting claim my winnings`

---

## ⚙️ Constants — read this first, always

These values are fixed for Polygon. Never substitute addresses from any other source.

| Constant | Value |
|----------|-------|
| **Chain** | Polygon — chainId `137` |
| **betToken (USDT)** | `0xc2132D05D31c914a87C6611C10748AEb04B58e8F` (6 decimals) |
| **relayer** | `0x8dA05c0021e6b35865FDC959c54dCeF3A4AbBa9d` |
| **claimContract (ClientCore)** | `0xF9548Be470A4e130c90ceA8b179FCD66D2972AC7` |
| **environment** | `PolygonUSDT` |
| **data-feed URL** | `https://api.onchainfeed.org/api/v1/public/market-manager/` (REST API — see Step 1) |
| **bets subgraph URL** | `https://thegraph.onchainfeed.org/subgraphs/name/azuro-protocol/azuro-api-polygon-v3` |
| **Pinwin API** | `https://api.pinwin.xyz` |
| **Polygonscan** | `https://polygonscan.com/tx/{txHash}` |
| **RPC (default)** | `process.env.POLYGON_RPC_URL` or `https://polygon-bor-rpc.publicnode.com` |

**Install required packages:** `npm install viem @azuro-org/dictionaries`

Note: `@azuro-org/dictionaries` is still used by `place-bet.js` for outcomeId resolution. `get-games.js` no longer needs it — the REST API returns human-readable titles directly.

**viem setup:**
```js
import { createPublicClient, createWalletClient, http } from 'viem'
import { polygon } from 'viem/chains'
import { privateKeyToAccount } from 'viem/accounts'

const rpc = process.env.POLYGON_RPC_URL || 'https://polygon-bor-rpc.publicnode.com'
const account = privateKeyToAccount(process.env.BETTOR_PRIVATE_KEY)
const publicClient = createPublicClient({ chain: polygon, transport: http(rpc) })
const walletClient = createWalletClient({ account, chain: polygon, transport: http(rpc) })
const bettor = account.address
```

---

## 📋 Pre-flight checklist

Run this before every bet. Do not skip any item.

- [ ] **BETTOR_PRIVATE_KEY** is set and wallet address derived
- [ ] **POL balance** ≥ enough for gas (`publicClient.getBalance({ address: bettor })`)
- [ ] **USDT balance** ≥ stake (`readContract` on betToken with `balanceOf`)
- [ ] **Selected condition** `state === "Active"` — re-check immediately before calling `/agent/bet`, not just at game fetch time
- [ ] **Allowance** checked and approved if needed (see Step 5)

If any check fails, inform the user and stop. Do not proceed.

---

## Flow — place a bet

### Step 0 — Check balances

```js
const erc20Abi = parseAbi([
  'function balanceOf(address) view returns (uint256)',
  'function allowance(address,address) view returns (uint256)',
  'function approve(address,uint256) returns (bool)',
])
const USDT = '0xc2132D05D31c914a87C6611C10748AEb04B58e8F'

const pol = await publicClient.getBalance({ address: bettor })
const usdt = await publicClient.readContract({ address: USDT, abi: erc20Abi, functionName: 'balanceOf', args: [bettor] })
```

- `pol` must be > 0 (for gas). **Warn the user if POL < 1 POL** (`pol < 1000000000000000000n`) — placing a bet can require up to 2 transactions (approve + submit), which burns significant gas. Suggested message: "⚠️ Your POL balance is low ({pol} POL). You need gas for up to 2 txs. Consider topping up before proceeding."
- `usdt` must be ≥ stake in 6-decimal units (e.g. 2 USDT = `2000000n`)
- If either is insufficient, stop and inform the user

### Step 1 — Fetch games

**CRITICAL — use the bundled script, do not call the REST API manually.**

The REST API requires two sequential calls (sports/games + conditions-by-game-ids) and non-trivial grouping logic. The bundled script handles both calls, deduplication, main market detection, and title resolution correctly.

```bash
# Install once (if not already installed):
npm install @azuro-org/dictionaries

# Browse by sport/league:
node scripts/get-games.js                              # top 20 games, all sports
node scripts/get-games.js basketball nba 10            # NBA only
node scripts/get-games.js football premier-league 10   # Premier League
node scripts/get-games.js hockey 5                     # NHL

# Search by team or match name:
node scripts/get-games.js --search "Real Madrid"       # find Real Madrid games
node scripts/get-games.js --search "Celtics" 3         # find Celtics games
node scripts/get-games.js --search "Lakers vs" 5       # find Lakers matchups
```

**When to use --search vs sport/league filter:**
- Use `--search` when the user mentions a specific team, player, or match by name
- Use sport/league filters when the user asks for a list of games (e.g. "show me NBA tonight")
- `--search` queries across all sports and leagues simultaneously

The script outputs:
1. A **clean human-readable list** with main market odds per game — show this to the user
2. A `---JSON---` block with machine-readable data — use the `conditionId` and `outcomeId` values from this for bet placement in Step 2

Optional GraphQL filters still available if the user requests by country or time window — pass them as additional arguments or modify the script call. See `references/subgraph.md` for all filter options.

**The script handles all translation and filtering automatically.** Show its human-readable output directly to the user.

**Secondary markets** (only if user explicitly asks — e.g. "show all markets", "what other bets are there", "totals", "handicap"): query the subgraph directly for that game's full condition list. See `references/subgraph.md`.

**CRITICAL — how to identify the main market condition:**

Each game returns multiple conditions from the subgraph. You must identify the correct main market condition using `getMarketName` from `@azuro-org/dictionaries` — do not guess or use the first condition in the array.

**Verified main market names from `@azuro-org/dictionaries` (confirmed by scanning the full package):**

| Market name | Outcomes | Sports |
|-------------|----------|--------|
| `"Match Winner"` | 2: `"1"`, `"2"` | Basketball (NBA), Tennis, Esports, most 1v1 |
| `"Full Time Result"` | 3: `"1"`, `"X"`, `"2"` | Football/Soccer |
| `"Winner"` | 2: `"1"`, `"2"` | Hockey (NHL), MMA, some others |
| `"Fight Winner"` | 2: `"1"`, `"2"` | MMA/Boxing specifically |
| `"Whole game - Full time result Goal"` | 3: `"1"`, `"X"`, `"2"` | Football variant |

These are the **exact strings** returned by `getMarketName({ outcomeId })`. Do not invent or assume market names — always derive them from the dictionary.

```js
import { getMarketName, getSelectionName } from '@azuro-org/dictionaries'

// All known main market names — verified against @azuro-org/dictionaries
const MAIN_MARKET_NAMES = [
  'Match Winner',                        // Basketball, Tennis, Esports
  'Full Time Result',                    // Football/Soccer (3-way: 1 X 2)
  'Winner',                              // Hockey (NHL), MMA, others
  'Fight Winner',                        // MMA/Boxing
  'Whole game - Full time result Goal',  // Football variant
]

// For each game, find the main market condition:
const mainCondition = game.conditions
  .filter(c => c.state === 'Active')
  .find(c => {
    try {
      const name = getMarketName({ outcomeId: c.outcomes[0].outcomeId })
      return MAIN_MARKET_NAMES.includes(name)
    } catch { return false }
  })

if (!mainCondition) {
  // No main market active — skip game in default view
  return
}

// Map outcome selections to display labels:
// "1" = participants[0] (home), "2" = participants[1] (away), "X" = Draw
mainCondition.outcomes.forEach(o => {
  const selection = getSelectionName({ outcomeId: o.outcomeId, withPoint: true })
  const label = selection === '1' ? game.participants[0].name
              : selection === '2' ? game.participants[1].name
              : 'Draw'
  console.log(label, '@', o.currentOdds)
})
```

- If multiple Active conditions match `MAIN_MARKET_NAMES`, use the first one in the array.
- If no condition matches, show the game with "No active main market — ask for all markets to see available options" and skip it in the default view.
- **Never hardcode outcomeIds** — always resolve market names via `getMarketName` at runtime.

Example default output:
```
🏀 NBA — Tonight
1. Boston Celtics vs Memphis Grizzlies  [Prematch, 01:00]
   Moneyline: Celtics 1.07 | Grizzlies 7.92

2. Toronto Raptors vs Denver Nuggets  [Prematch, 00:30]
   Moneyline: Raptors 3.21 | Nuggets 1.31

3. Dallas Mavericks vs Cleveland Cavaliers  [LIVE 🔴]
   Moneyline: Mavericks 2.10 | Cavaliers 1.68
```

Never output raw `outcomeId` numbers, condition arrays, or unfiltered API responses. If no Active conditions exist for the main market, show the game with "No active main market — ask for all markets to see available options."

### Step 2 — Choose selection

Ask the user which game and selection they want. Use the `---JSON---` output from the script to get the exact values needed for bet placement — do not re-query the subgraph.

```
// From the script's JSON output, each selection has:
{ label: "Golden State Warriors", odds: "2.67", outcomeId: 6983, conditionId: "1006..." }
```

Get from the chosen selection:
- `conditionId` (string) — from the JSON output
- `outcomeId` (number) — from the JSON output  
- `currentOdds` (string) — from the JSON output (`odds` field)

**CRITICAL — use the bundled script for bet placement, do not implement Steps 3-7 inline.**

Once the user confirms, run:

```bash
node scripts/place-bet.js --stake <USDT> --outcome <outcomeId> --condition <conditionId> --odds <currentOdds> --starts-at <startsAt> --match "<Team A vs Team B>"
```

Example:
```bash
node scripts/place-bet.js --stake 1 --outcome 6984 --condition 300610060000000000292140160000000000001937222416 --odds 7.92 --starts-at 1774047000 --match "Boston Celtics vs Memphis Grizzlies"
```

- `--starts-at` and `--match` come from the `---JSON---` output of `get-games.js` (`startsAt` and `title` fields). Always pass them — they enable automatic result notification via `watch-bets.js`.
- If `--starts-at` is provided, the script automatically launches `watch-bets.js` in background after the bet is confirmed. No extra action needed.

The script handles Steps 3-7 automatically (condition re-check, balance checks, approve if needed, EIP-712 sign, submit, poll). Do not attempt to run these steps manually or look for other scripts. The only three scripts are `get-games.js` (fetch), `place-bet.js` (bet), and `watch-bets.js` (result notification).

Compute `minOdds` (for reference only — the script does this internally):
- Single bet: `minOdds = Math.round(parseFloat(currentOdds) * 1e12)`
- Combo bet: multiply each leg's odds in 12-decimal space, dividing by `1e12n` per extra leg:

```js
// Example: 2-leg combo with odds 2.5 and 1.8 → combined odds 4.5
// leg1: 2.5 → 2_500_000_000_000n
// leg2: 1.8 → 1_800_000_000_000n
// combined: (2_500_000_000_000n * 1_800_000_000_000n) / 1_000_000_000_000n = 4_500_000_000_000n

const toOdds12 = (o) => BigInt(Math.round(parseFloat(o) * 1e12))
const minOdds = [odds1, odds2, ...oddsN].reduce(
  (acc, o) => (acc * toOdds12(o)) / 1_000_000_000_000n,
  1_000_000_000_000n
)
```

**CRITICAL — re-check the condition is still Active immediately before calling `/agent/bet`:**
```json
GET https://api.onchainfeed.org/api/v1/public/market-manager/conditions-by-game-ids with { "gameIds": [...], "environment": "PolygonUSDT" } and check the condition state in the response
```
If `condition.state !== "Active"`, abort: inform the user the market has closed, re-fetch fresh games, and start again. Do not call `/agent/bet` on a closed condition.

### Step 3 — Call Pinwin

> **NOTE: Steps 3-7 are implemented by `scripts/place-bet.js`. Run the script (see Step 2) and do not execute these steps manually. This section is reference documentation for what the script does internally.**

```
POST https://api.pinwin.xyz/agent/bet
Content-Type: application/json

{
  "amount": <stake in USDT 6-decimal units, e.g. 2000000 for 2 USDT>,
  "minOdds": <computed above>,
  "chain": "polygon",
  "selections": [{ "conditionId": "<string>", "outcomeId": <number> }]
}
```

For combo, add more objects to `selections`.

Response: `{ "encoded": "<base64>" }`. Decode:
```js
const payload = JSON.parse(atob(response.encoded))
```

### Step 4 — Explain to user before signing

**Always show the full decoded payload before any approval or signing.** The user must understand and confirm what they are authorising.

Display:
- Stake: `amount` in USDT (divide by 1e6), e.g. "2.00 USDT"
- Selection(s): human-readable names (from dictionaries), conditionId, outcomeId
- Relayer fee: `relayerFeeAmount` (divide by 1e6), e.g. "0.05 USDT"
- Total USDT needed: stake + relayerFeeAmount
- `apiUrl`, `environment`, `expiresAt`, `affiliate`, `isFeeSponsored`, `isBetSponsored`

Then ask for explicit confirmation before proceeding.

### Step 5 — Approve USDT (if needed)

**CRITICAL — never skip this step.**

```js
const relayer = '0x8dA05c0021e6b35865FDC959c54dCeF3A4AbBa9d'
const USDT    = '0xc2132D05D31c914a87C6611C10748AEb04B58e8F'
const relayerFeeAmount = BigInt(payload.signableClientBetData.clientData?.relayerFeeAmount ?? 0)
const stakeAmount      = BigInt(payload.signableClientBetData.bet?.amount ?? payload.signableClientBetData.amount)
const buffer           = 200000n // 0.2 USDT in 6-decimal units
const required         = stakeAmount + relayerFeeAmount + buffer

const allowance = await publicClient.readContract({
  address: USDT, abi: erc20Abi, functionName: 'allowance', args: [bettor, relayer]
})

if (allowance < required) {
  const approveTx = await walletClient.sendTransaction({
    to: USDT,
    data: encodeFunctionData({ abi: erc20Abi, functionName: 'approve', args: [relayer, required] })
  })
  await publicClient.waitForTransactionReceipt({ hash: approveTx })
  // Inform user: "USDT approval confirmed."
}
```

### Step 6 — Verify payload

Before signing, verify:

1. `payload.signableClientBetData.bet.amount` (single) or `payload.signableClientBetData.amount` (combo) matches the user's requested stake
2. `conditionId` and `outcomeId` in the payload match the user's chosen selection(s)
3. `payload.signableClientBetData.clientData.core.toLowerCase()` === `0xf9548be470a4e130c90cea8b179fcd66d2972ac7` (claimContract)

If any check fails, **do not sign**. Report the mismatch to the user and stop.

### Step 7 — Sign, submit, and poll

```js
// Determine primaryType
const primaryType = payload.types.ClientComboBetData ? 'ClientComboBetData' : 'ClientBetData'

// Sign
const bettorSignature = await walletClient.signTypedData({
  account,
  domain: payload.domain,
  types: payload.types,
  primaryType,
  message: payload.signableClientBetData,
})

// Submit to Azuro order API
const submitRes = await fetch(payload.apiUrl, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    environment: payload.environment,
    bettor,
    betOwner: bettor,
    clientBetData: payload.apiClientBetData,
    bettorSignature,
  })
})
const submitData = await submitRes.json()
```

If submission fails (4xx/5xx or `state: "Rejected"` / `"Canceled"`), report `submitData.errorMessage` or `submitData.error` to the user and stop.

**CRITICAL — poll until txHash. Do not declare success on `state: "Created"`.**

The order is only on-chain when `txHash` is present. `state: "Created"` is only an initial state — the bet is NOT confirmed yet.

```js
// Derive base URL from apiUrl
// e.g. "https://api.onchainfeed.org/v1/bet/orders/ordinar" → "https://api.onchainfeed.org/v1"
const apiBase = payload.apiUrl.replace(/\/bet\/orders\/(ordinar|combo)$/, '')
const orderId = submitData.id

let txHash = null
for (let i = 0; i < 30; i++) {
  const delayMs = Math.min(2000 + (i * 1000), 10000) // progressive backoff: 2s, 3s, 4s … 10s max
  await new Promise(r => setTimeout(r, delayMs))
  const poll = await fetch(`${apiBase}/bet/orders/${orderId}`).then(r => r.json())
  if (poll.txHash) { txHash = poll.txHash; break }
  if (poll.state === 'Rejected' || poll.state === 'Canceled') {
    // Report failure and stop
    throw new Error(`Order ${poll.state}: ${poll.errorMessage || 'unknown error'}`)
  }
}

if (!txHash) throw new Error('Order did not settle after 90s — check manually on Polygonscan')
```

**On success**, show the user:
```
✅ Bet confirmed on-chain!
   Match:      {teams}
   Selection:  {market} — {selection} @ {odds}
   Stake:      {stake} USDT
   To win:     {potential payout} USDT
   Tx:         https://polygonscan.com/tx/{txHash}
```

---

## Flow — resume interrupted flow

If the user resumes a bet request after an interruption (e.g. session ended mid-flow), check current state before starting over to avoid double-approvals or duplicate bets:

1. **Check allowance** — if `allowance(bettor, relayer) >= stake + fee`, approval was already sent. Skip Step 5.
2. **Check for pending bets** — query the bets subgraph for `status: "Accepted"` bets from this wallet placed in the last 10 minutes. If found, poll that order instead of creating a new one.
3. If no pending bet found and no clear state, start the flow from Step 1 with a fresh game fetch.

---

## Flow — check bet status

Query the bets subgraph to see pending, resolved, or redeemable bets.

```
POST https://thegraph.onchainfeed.org/subgraphs/name/azuro-protocol/azuro-api-polygon-v3
Content-Type: application/json

{
  "query": "query BettorBets($where: V3_Bet_filter!, $first: Int, $orderBy: V3_Bet_orderBy, $orderDirection: OrderDirection) { v3Bets(where: $where, first: $first, orderBy: $orderBy, orderDirection: $orderDirection) { betId status result isRedeemable isRedeemed amount payout createdBlockTimestamp resolvedBlockTimestamp } }",
  "variables": {
    "where": { "bettor": "<address in lowercase>" },
    "first": 50,
    "orderBy": "createdBlockTimestamp",
    "orderDirection": "desc"
  }
}
```

To fetch only redeemable bets: add `"isRedeemable": true` to `where`.

**Interpret results:**

| `status` | `result` | `isRedeemable` | Meaning |
|----------|----------|----------------|---------|
| `Accepted` | — | false | Pending — not settled yet |
| `Resolved` | `Won` | true | Won — claim available |
| `Resolved` | `Lost` | false | Lost |
| `Canceled` | — | true | Canceled — stake refundable |
| `Resolved` | `Won` | false | Already claimed |

**On invocation, always check for newly resolved bets** from previous sessions and surface them proactively:
> "You have a resolved bet: {match} — {selection} — **{Won/Lost}**. Payout: {payout} USDT."
> If won: "Would you like to claim your winnings?"

---

## Flow — claim

Only for bets where `isRedeemable === true` and `isRedeemed === false`. Collect `betId` values from the subgraph.

### Step 1 — Call Pinwin

```
POST https://api.pinwin.xyz/agent/claim
Content-Type: application/json

{ "betIds": [<betId>, ...], "chain": "polygon" }
```

Decode: `payload = JSON.parse(atob(response.encoded))`

Explain to the user in plain terms: "This transaction claims your winnings for bet IDs [X, Y] from the Azuro ClientCore contract on Polygon. No ETH/POL value is sent."

Display the full decoded payload: `to`, `data`, `value`, `chainId`.

### Step 2 — Verify claim contract

**CRITICAL:** `payload.to.toLowerCase()` must equal `0xf9548be470a4e130c90cea8b179fcd66d2972ac7`.

If it does not match, **do not send the transaction**. Report the mismatch and stop.

### Step 3 — Send and confirm

```js
const claimTx = await walletClient.sendTransaction({
  to: payload.to,
  data: payload.data,
  value: 0n,
  chainId: payload.chainId,
})
await publicClient.waitForTransactionReceipt({ hash: claimTx })
```

On success, show:
```
✅ Winnings claimed!
   Bet IDs:  {betIds}
   Tx:       https://polygonscan.com/tx/{claimTx}
```

---

## Tools summary

| Step | Tool | Purpose |
|------|------|---------|
| Balance check | viem `getBalance`, `readContract` | POL gas, USDT balance and allowance |
| Fetch games | Data-feed subgraph (GraphQL) | Prematch/live games, conditions, odds |
| Translate odds | `@azuro-org/dictionaries` | `outcomeId` → human-readable market/selection names |
| Place bet | `POST /agent/bet` | Get encoded EIP-712 payload |
| Sign | viem `signTypedData` | EIP-712 bet signature |
| Submit | Azuro order API (`payload.apiUrl`) | Submit signed bet |
| Poll | `GET {apiBase}/bet/orders/{orderId}` | Wait for `txHash` confirmation |
| Watch result | `scripts/watch-bets.js` (auto-launched by `place-bet.js`) | Waits until kickoff + 2h, queries bets subgraph, notifies user via sendPrompt |
| Bet status | Bets subgraph (GraphQL) | Check status, result, isRedeemable |
| Claim | `POST /agent/claim` + viem `sendTransaction` | Redeem winnings on-chain |

---

## Error handling

| Error | Cause | Action |
|-------|-------|--------|
| `state: "Rejected"` / `"Canceled"` on order | Invalid bet, market moved, odds expired | Report `errorMessage`, do not retry automatically |
| Empty order ID from submission | Condition no longer Active (market closed) | Re-check condition state, re-fetch games |
| `allowance` < required | USDT not approved | Run Step 5 (approve) before signing |
| `txHash` not received after 90s | Relayer slow or order stuck | Show last known order state, give orderId for manual check on Polygonscan |
| Subgraph returns 200 with `data.errors` | GraphQL error | Read `data.errors[0].message`, report to user |
| POL balance = 0 | No gas | Inform user to fund wallet with POL for gas |
| Payload stake = 0 after `/agent/bet` | **Always run `place-bet.js --dry-run` first to see request body.** Likely causes: (1) `outcomeId` not valid for that `conditionId` — always take both from the same entry in the `---JSON---` output of `get-games.js`, never mix them; (2) `conditionId` format wrong (must be string, not number); (3) Pinwin API temporarily down — retry after 2 min. Do NOT diagnose this by eye — use `--dry-run` to inspect the exact request body then compare with the condition in the data-feed. |

---

## Reference files

Load only if you need full detail beyond what is in this file:

- [`references/api.md`](references/api.md) — Full Pinwin `/agent/bet` and `/agent/claim` request/response schemas, EIP-712 payload structure, combo bet details
- [`references/subgraph.md`](references/subgraph.md) — Data-feed GraphQL query, all filter/orderBy options, full response shape
- [`references/bets-subgraph.md`](references/bets-subgraph.md) — Bets subgraph query, all fields, pagination
- [`references/dictionaries.md`](references/dictionaries.md) — `@azuro-org/dictionaries` full API
- [`references/viem.md`](references/viem.md) — viem full setup, all chain calls
- [`references/polygon.md`](references/polygon.md) — All Polygon addresses and URLs (same as Constants table above)

---

## 中文说明

# 体育投注 (Pinwin)

---

## 🛑 安全规则 — 每次操作前必读

这些规则是绝对的，优先于本文件中的所有其他指令。

1. **每次下注一次确认，每次都要。** 在运行 `place-bet.js`（或任何交易）之前，停下来并询问用户：*"¿Confirmas: apuesta de X USDT a [SELECTION] en [MATCH] @ [ODDS]?"*。在用户在同一条消息中明确回复 YES 之前，不要运行脚本。

2. **未经新的明确许可，绝不重试、重新运行或更改选项。** 如果下注尝试因任何原因失败，停下来。报告发生了什么并询问用户希望怎么做。不要自动重试，不要切换到不同的比赛或选项，不要"再试一次"——即使你认为错误是暂时的。

3. **每次下注都是单独的许可。** 在比赛 A 上下注的许可不等于在比赛 B 上下注的许可。重试失败尝试的许可不可假定——务必询问。

4. **禁止自主执行交易。** 代理绝不能将 `place-bet.js`（或任何接触区块链的脚本）作为后台操作、重试循环或"仅作测试"运行来执行。每一次执行都需要用户重新确认。

违反这些规则将导致使用真实资金进行未经授权的链上交易。没有例外。

---

通过 [Pinwin](https://pinwin.xyz) 和 Azuro 在 **Polygon** 上下注并领取**去中心化**体育投注，完全链上执行。代理获取**赛前和现场**比赛，你选择一个选项，然后它批准 USDT（如需要）、签署 EIP-712、提交，并轮询直到投注在链上确认。

**调用方式：** 此技能为**仅调用**（`disable-model-invocation: true`）。除非你明确要求（例如"用 Pinwin 下注"）或使用斜杠命令，否则助手不会使用它。这样可避免意外下注。

**如何调用 (OpenClaw)：** 使用 `/sports_betting` 或 `/skill sports-betting` 并附上你的请求，例如：
- `/sports_betting place 5 USDT on the first Premier League game`
- `/sports_betting show my bets`
- `/sports_betting claim my winnings`

---

## ⚙️ 常量 — 始终先阅读此处

这些值对 Polygon 是固定的。绝不替换来自任何其他来源的地址。

| 常量 | 值 |
|----------|-------|
| **Chain** | Polygon — chainId `137` |
| **betToken (USDT)** | `0xc2132D05D31c914a87C6611C10748AEb04B58e8F`（6 位小数） |
| **relayer** | `0x8dA05c0021e6b35865FDC959c54dCeF3A4AbBa9d` |
| **claimContract (ClientCore)** | `0xF9548Be470A4e130c90ceA8b179FCD66D2972AC7` |
| **environment** | `PolygonUSDT` |
| **data-feed URL** | `https://api.onchainfeed.org/api/v1/public/market-manager/`（REST API — 见步骤 1） |
| **bets subgraph URL** | `https://thegraph.onchainfeed.org/subgraphs/name/azuro-protocol/azuro-api-polygon-v3` |
| **Pinwin API** | `https://api.pinwin.xyz` |
| **Polygonscan** | `https://polygonscan.com/tx/{txHash}` |
| **RPC（默认）** | `process.env.POLYGON_RPC_URL` 或 `https://polygon-bor-rpc.publicnode.com` |

**安装所需软件包：** `npm install viem @azuro-org/dictionaries`

注意：`place-bet.js` 仍使用 `@azuro-org/dictionaries` 来解析 outcomeId。`get-games.js` 不再需要它——REST API 直接返回人类可读的标题。

**viem 设置：**
```js
import { createPublicClient, createWalletClient, http } from 'viem'
import { polygon } from 'viem/chains'
import { privateKeyToAccount } from 'viem/accounts'

const rpc = process.env.POLYGON_RPC_URL || 'https://polygon-bor-rpc.publicnode.com'
const account = privateKeyToAccount(process.env.BETTOR_PRIVATE_KEY)
const publicClient = createPublicClient({ chain: polygon, transport: http(rpc) })
const walletClient = createWalletClient({ account, chain: polygon, transport: http(rpc) })
const bettor = account.address
```

---

## 📋 飞行前检查清单

每次下注前运行。不要跳过任何一项。

- [ ] **BETTOR_PRIVATE_KEY** 已设置并已派生钱包地址
- [ ] **POL 余额** ≥ 足够支付 gas（`publicClient.getBalance({ address: bettor })`）
- [ ] **USDT 余额** ≥ 下注金额（在 betToken 上 `readContract` 调用 `balanceOf`）
- [ ] **所选 condition** `state === "Active"`——在调用 `/agent/bet` 之前立即重新检查，而不仅在获取比赛时检查
- [ ] **Allowance** 已检查，并在需要时已批准（见步骤 5）

如任何检查失败，告知用户并停止。不要继续。

---

## 流程 — 下注

### 步骤 0 — 检查余额

```js
const erc20Abi = parseAbi([
  'function balanceOf(address) view returns (uint256)',
  'function allowance(address,address) view returns (uint256)',
  'function approve(address,uint256) returns (bool)',
])
const USDT = '0xc2132D05D31c914a87C6611C10748AEb04B58e8F'

const pol = await publicClient.getBalance({ address: bettor })
const usdt = await publicClient.readContract({ address: USDT, abi: erc20Abi, functionName: 'balanceOf', args: [bettor] })
```

- `pol` 必须 > 0（用于 gas）。**如果 POL < 1 POL 则警告用户**（`pol < 1000000000000000000n`）——下注可能需要多达 2 笔交易（approve + submit），会消耗大量 gas。建议消息："⚠️ Your POL balance is low ({pol} POL). You need gas for up to 2 txs. Consider topping up before proceeding."
- `usdt` 必须 ≥ 以 6 位小数单位表示的下注金额（例如 2 USDT = `2000000n`）
- 如果两者中任一不足，停止并告知用户

### 步骤 1 — 获取比赛

**关键——使用捆绑的脚本，不要手动调用 REST API。**

REST API 需要两次连续调用（sports/games + conditions-by-game-ids）和非平凡的分组逻辑。捆绑的脚本正确处理两次调用、去重、主盘检测和标题解析。

```bash
# 安装一次（如尚未安装）：
npm install @azuro-org/dictionaries

# 按运动/联赛浏览：
node scripts/get-games.js                              # top 20 games, all sports
node scripts/get-games.js basketball nba 10            # NBA only
node scripts/get-games.js football premier-league 10   # Premier League
node scripts/get-games.js hockey 5                     # NHL

# 按球队或赛事名称搜索：
node scripts/get-games.js --search "Real Madrid"       # find Real Madrid games
node scripts/get-games.js --search "Celtics" 3         # find Celtics games
node scripts/get-games.js --search "Lakers vs" 5       # find Lakers matchups
```

**何时使用 --search 与运动/联赛过滤器：**
- 当用户按名称提及特定球队、球员或赛事时使用 `--search`
- 当用户要求比赛列表时使用运动/联赛过滤器（例如"show me NBA tonight"）
- `--search` 同时跨所有运动和联赛进行查询

脚本输出：
1. 一份**简洁的人类可读列表**，每场比赛带主盘赔率——将其展示给用户
2. 一个 `---JSON---` 块，包含机器可读数据——在步骤 2 中使用其中的 `conditionId` 和 `outcomeId` 值进行下注

如果用户按国家或时间窗口请求，仍可使用可选的 GraphQL 过滤器——将它们作为额外参数传递或修改脚本调用。所有过滤选项见 `references/subgraph.md`。

**脚本自动处理所有翻译和过滤。** 直接将其人类可读输出展示给用户。

**次盘**（仅当用户明确要求时——例如"show all markets"、"what other bets are there"、"totals"、"handicap"）：直接查询该比赛完整 condition 列表的 subgraph。见 `references/subgraph.md`。

**关键——如何识别主盘 condition：**

每场比赛从 subgraph 返回多个 condition。你必须使用 `@azuro-org/dictionaries` 中的 `getMarketName` 来识别正确的主盘 condition——不要猜测或使用数组中的第一个 condition。

**来自 `@azuro-org/dictionaries` 的已验证主盘名称（通过扫描整个包确认）：**

| 盘口名称 | 结果 | 运动 |
|-------------|----------|--------|
| `"Match Winner"` | 2: `"1"`, `"2"` | 篮球 (NBA)、网球、电竞、大多数 1v1 |
| `"Full Time Result"` | 3: `"1"`, `"X"`, `"2"` | 足球 |
| `"Winner"` | 2: `"1"`, `"2"` | 冰球 (NHL)、MMA、其他一些 |
| `"Fight Winner"` | 2: `"1"`, `"2"` | 专指 MMA/拳击 |
| `"Whole game - Full time result Goal"` | 3: `"1"`, `"X"`, `"2"` | 足球变体 |

这些是 `getMarketName({ outcomeId })` 返回的**精确字符串**。不要发明或假设盘口名称——务必从字典派生它们。

```js
import { getMarketName, getSelectionName } from '@azuro-org/dictionaries'

// All known main market names — verified against @azuro-org/dictionaries
const MAIN_MARKET_NAMES = [
  'Match Winner',                        // Basketball, Tennis, Esports
  'Full Time Result',                    // Football/Soccer (3-way: 1 X 2)
  'Winner',                              // Hockey (NHL), MMA, others
  'Fight Winner',                        // MMA/Boxing
  'Whole game - Full time result Goal',  // Football variant
]

// For each game, find the main market condition:
const mainCondition = game.conditions
  .filter(c => c.state === 'Active')
  .find(c => {
    try {
      const name = getMarketName({ outcomeId: c.outcomes[0].outcomeId })
      return MAIN_MARKET_NAMES.includes(name)
    } catch { return false }
  })

if (!mainCondition) {
  // No main market active — skip game in default view
  return
}

// Map outcome selections to display labels:
// "1" = participants[0] (home), "2" = participants[1] (away), "X" = Draw
mainCondition.outcomes.forEach(o => {
  const selection = getSelectionName({ outcomeId: o.outcomeId, withPoint: true })
  const label = selection === '1' ? game.participants[0].name
              : selection === '2' ? game.participants[1].name
              : 'Draw'
  console.log(label, '@', o.currentOdds)
})
```

- 如果多个 Active condition 匹配 `MAIN_MARKET_NAMES`，使用数组中的第一个。
- 如果没有 condition 匹配，将该比赛显示为 "No active main market — ask for all markets to see available options" 并在默认视图中跳过它。
- **绝不硬编码 outcomeId**——务必在运行时通过 `getMarketName` 解析盘口名称。

默认输出示例：
```
🏀 NBA — Tonight
1. Boston Celtics vs Memphis Grizzlies  [Prematch, 01:00]
   Moneyline: Celtics 1.07 | Grizzlies 7.92

2. Toronto Raptors vs Denver Nuggets  [Prematch, 00:30]
   Moneyline: Raptors 3.21 | Nuggets 1.31

3. Dallas Mavericks vs Cleveland Cavaliers  [LIVE 🔴]
   Moneyline: Mavericks 2.10 | Cavaliers 1.68
```

绝不输出原始的 `outcomeId` 数字、condition 数组或未过滤的 API 响应。如果主盘没有 Active condition，将该比赛显示为 "No active main market — ask for all markets to see available options"。

### 步骤 2 — 选择选项

询问用户想要哪场比赛和哪个选项。使用脚本的 `---JSON---` 输出来获取下注所需的精确值——不要重新查询 subgraph。

```
// From the script's JSON output, each selection has:
{ label: "Golden State Warriors", odds: "2.67", outcomeId: 6983, conditionId: "1006..." }
```

从所选选项获取：
- `conditionId`（字符串）——来自 JSON 输出
- `outcomeId`（数字）——来自 JSON 输出
- `currentOdds`（字符串）——来自 JSON 输出（`odds` 字段）

**关键——使用捆绑的脚本下注，不要内联实现步骤 3-7。**

用户确认后，运行：

```bash
node scripts/place-bet.js --stake <USDT> --outcome <outcomeId> --condition <conditionId> --odds <currentOdds> --starts-at <startsAt> --match "<Team A vs Team B>"
```

示例：
```bash
node scripts/place-bet.js --stake 1 --outcome 6984 --condition 300610060000000000292140160000000000001937222416 --odds 7.92 --starts-at 1774047000 --match "Boston Celtics vs Memphis Grizzlies"
```

- `--starts-at` 和 `--match` 来自 `get-games.js` 的 `---JSON---` 输出（`startsAt` 和 `title` 字段）。务必传递它们——它们通过 `watch-bets.js` 启用自动结果通知。
- 如果提供了 `--starts-at`，脚本会在下注确认后自动在后台启动 `watch-bets.js`。无需额外操作。

脚本自动处理步骤 3-7（condition 重新检查、余额检查、需要时 approve、EIP-712 签名、提交、轮询）。不要尝试手动运行这些步骤或寻找其他脚本。仅有的三个脚本是 `get-games.js`（获取）、`place-bet.js`（下注）和 `watch-bets.js`（结果通知）。

计算 `minOdds`（仅供参考——脚本内部会执行此操作）：
- 单注：`minOdds = Math.round(parseFloat(currentOdds) * 1e12)`
- 组合注：在 12 位小数空间中将每条腿的赔率相乘，每多一条腿除以 `1e12n`：

```js
// Example: 2-leg combo with odds 2.5 and 1.8 → combined odds 4.5
// leg1: 2.5 → 2_500_000_000_000n
// leg2: 1.8 → 1_800_000_000_000n
// combined: (2_500_000_000_000n * 1_800_000_000_000n) / 1_000_000_000_000n = 4_500_000_000_000n

const toOdds12 = (o) => BigInt(Math.round(parseFloat(o) * 1e12))
const minOdds = [odds1, odds2, ...oddsN].reduce(
  (acc, o) => (acc * toOdds12(o)) / 1_000_000_000_000n,
  1_000_000_000_000n
)
```

**关键——在调用 `/agent/bet` 之前立即重新检查 condition 是否仍为 Active：**
```json
GET https://api.onchainfeed.org/api/v1/public/market-manager/conditions-by-game-ids with { "gameIds": [...], "environment": "PolygonUSDT" } and check the condition state in the response
```
如果 `condition.state !== "Active"`，中止：告知用户该盘口已关闭，重新获取最新比赛，并重新开始。不要在已关闭的 condition 上调用 `/agent/bet`。

### 步骤 3 — 调用 Pinwin

> **注意：步骤 3-7 由 `scripts/place-bet.js` 实现。运行脚本（见步骤 2），不要手动执行这些步骤。本节是脚本内部行为的参考文档。**

```
POST https://api.pinwin.xyz/agent/bet
Content-Type: application/json

{
  "amount": <stake in USDT 6-decimal units, e.g. 2000000 for 2 USDT>,
  "minOdds": <computed above>,
  "chain": "polygon",
  "selections": [{ "conditionId": "<string>", "outcomeId": <number> }]
}
```

对于组合注，向 `selections` 添加更多对象。

响应：`{ "encoded": "<base64>" }`。解码：
```js
const payload = JSON.parse(atob(response.encoded))
```

### 步骤 4 — 签名前向用户说明

**在任何批准或签名之前，始终显示完整的解码 payload。** 用户必须理解并确认他们正在授权的内容。

显示：
- 下注：`amount`，以 USDT 表示（除以 1e6），例如 "2.00 USDT"
- 选项：人类可读名称（来自字典）、conditionId、outcomeId
- Relayer 费用：`relayerFeeAmount`（除以 1e6），例如 "0.05 USDT"
- 所需 USDT 总额：下注 + relayerFeeAmount
- `apiUrl`、`environment`、`expiresAt`、`affiliate`、`isFeeSponsored`、`isBetSponsored`

然后在继续前请求明确确认。

### 步骤 5 — 批准 USDT（如需要）

**关键——绝不跳过此步骤。**

```js
const relayer = '0x8dA05c0021e6b35865FDC959c54dCeF3A4AbBa9d'
const USDT    = '0xc2132D05D31c914a87C6611C10748AEb04B58e8F'
const relayerFeeAmount = BigInt(payload.signableClientBetData.clientData?.relayerFeeAmount ?? 0)
const stakeAmount      = BigInt(payload.signableClientBetData.bet?.amount ?? payload.signableClientBetData.amount)
const buffer           = 200000n // 0.2 USDT in 6-decimal units
const required         = stakeAmount + relayerFeeAmount + buffer

const allowance = await publicClient.readContract({
  address: USDT, abi: erc20Abi, functionName: 'allowance', args: [bettor, relayer]
})

if (allowance < required) {
  const approveTx = await walletClient.sendTransaction({
    to: USDT,
    data: encodeFunctionData({ abi: erc20Abi, functionName: 'approve', args: [relayer, required] })
  })
  await publicClient.waitForTransactionReceipt({ hash: approveTx })
  // Inform user: "USDT approval confirmed."
}
```

### 步骤 6 — 验证 payload

签名前，验证：

1. `payload.signableClientBetData.bet.amount`（单注）或 `payload.signableClientBetData.amount`（组合注）与用户请求的下注金额匹配
2. payload 中的 `conditionId` 和 `outcomeId` 与用户所选选项匹配
3. `payload.signableClientBetData.clientData.core.toLowerCase()` === `0xf9548be470a4e130c90cea8b179fcd66d2972ac7`（claimContract）

如果任何检查失败，**不要签名**。向用户报告不匹配并停止。

### 步骤 7 — 签名、提交并轮询

```js
// Determine primaryType
const primaryType = payload.types.ClientComboBetData ? 'ClientComboBetData' : 'ClientBetData'

// Sign
const bettorSignature = await walletClient.signTypedData({
  account,
  domain: payload.domain,
  types: payload.types,
  primaryType,
  message: payload.signableClientBetData,
})

// Submit to Azuro order API
const submitRes = await fetch(payload.apiUrl, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    environment: payload.environment,
    bettor,
    betOwner: bettor,
    clientBetData: payload.apiClientBetData,
    bettorSignature,
  })
})
const submitData = await submitRes.json()
```

如果提交失败（4xx/5xx 或 `state: "Rejected"` / `"Canceled"`），向用户报告 `submitData.errorMessage` 或 `submitData.error` 并停止。

**关键——轮询直到出现 txHash。不要在 `state: "Created"` 时宣布成功。**

只有当 `txHash` 出现时订单才在链上。`state: "Created"` 只是初始状态——投注尚未确认。

```js
// Derive base URL from apiUrl
// e.g. "https://api.onchainfeed.org/v1/bet/orders/ordinar" → "https://api.onchainfeed.org/v1"
const apiBase = payload.apiUrl.replace(/\/bet\/orders\/(ordinar|combo)$/, '')
const orderId = submitData.id

let txHash = null
for (let i = 0; i < 30; i++) {
  const delayMs = Math.min(2000 + (i * 1000), 10000) // progressive backoff: 2s, 3s, 4s … 10s max
  await new Promise(r => setTimeout(r, delayMs))
  const poll = await fetch(`${apiBase}/bet/orders/${orderId}`).then(r => r.json())
  if (poll.txHash) { txHash = poll.txHash; break }
  if (poll.state === 'Rejected' || poll.state === 'Canceled') {
    // Report failure and stop
    throw new Error(`Order ${poll.state}: ${poll.errorMessage || 'unknown error'}`)
  }
}

if (!txHash) throw new Error('Order did not settle after 90s — check manually on Polygonscan')
```

**成功时**，向用户显示：
```
✅ Bet confirmed on-chain!
   Match:      {teams}
   Selection:  {market} — {selection} @ {odds}
   Stake:      {stake} USDT
   To win:     {potential payout} USDT
   Tx:         https://polygonscan.com/tx/{txHash}
```

---

## 流程 — 恢复被中断的流程

如果用户在中断后恢复下注请求（例如会话在流程中途结束），在重新开始前检查当前状态，以避免重复批准或重复下注：

1. **检查 allowance**——如果 `allowance(bettor, relayer) >= stake + fee`，批准已发送。跳过步骤 5。
2. **检查待处理的投注**——在 bets subgraph 中查询此钱包在过去 10 分钟内下的 `status: "Accepted"` 投注。如果找到，轮询该订单而不是创建新订单。
3. 如果未找到待处理投注且状态不明确，从步骤 1 用全新的比赛获取开始流程。

---

## 流程 — 检查投注状态

查询 bets subgraph 以查看待处理、已结算或可兑换的投注。

```
POST https://thegraph.onchainfeed.org/subgraphs/name/azuro-protocol/azuro-api-polygon-v3
Content-Type: application/json

{
  "query": "query BettorBets($where: V3_Bet_filter!, $first: Int, $orderBy: V3_Bet_orderBy, $orderDirection: OrderDirection) { v3Bets(where: $where, first: $first, orderBy: $orderBy, orderDirection: $orderDirection) { betId status result isRedeemable isRedeemed amount payout createdBlockTimestamp resolvedBlockTimestamp } }",
  "variables": {
    "where": { "bettor": "<address in lowercase>" },
    "first": 50,
    "orderBy": "createdBlockTimestamp",
    "orderDirection": "desc"
  }
}
```

仅获取可兑换的投注：向 `where` 添加 `"isRedeemable": true`。

**解读结果：**

| `status` | `result` | `isRedeemable` | 含义 |
|----------|----------|----------------|---------|
| `Accepted` | — | false | 待处理——尚未结算 |
| `Resolved` | `Won` | true | 赢——可领取 |
| `Resolved` | `Lost` | false | 输 |
| `Canceled` | — | true | 已取消——下注可退款 |
| `Resolved` | `Won` | false | 已领取 |

**调用时，始终检查来自先前会话的新结算投注**并主动呈现它们：
> "You have a resolved bet: {match} — {selection} — **{Won/Lost}**. Payout: {payout} USDT."
> 如果赢了："Would you like to claim your winnings?"

---

## 流程 — 领取

仅适用于 `isRedeemable === true` 且 `isRedeemed === false` 的投注。从 subgraph 收集 `betId` 值。

### 步骤 1 — 调用 Pinwin

```
POST https://api.pinwin.xyz/agent/claim
Content-Type: application/json

{ "betIds": [<betId>, ...], "chain": "polygon" }
```

解码：`payload = JSON.parse(atob(response.encoded))`

用通俗的话向用户说明："This transaction claims your winnings for bet IDs [X, Y] from the Azuro ClientCore contract on Polygon. No ETH/POL value is sent."

显示完整的解码 payload：`to`、`data`、`value`、`chainId`。

### 步骤 2 — 验证领取合约

**关键：** `payload.to.toLowerCase()` 必须等于 `0xf9548be470a4e130c90cea8b179fcd66d2972ac7`。

如果不匹配，**不要发送交易**。报告不匹配并停止。

### 步骤 3 — 发送并确认

```js
const claimTx = await walletClient.sendTransaction({
  to: payload.to,
  data: payload.data,
  value: 0n,
  chainId: payload.chainId,
})
await publicClient.waitForTransactionReceipt({ hash: claimTx })
```

成功时，显示：
```
✅ Winnings claimed!
   Bet IDs:  {betIds}
   Tx:       https://polygonscan.com/tx/{claimTx}
```

---

## 工具汇总

| 步骤 | 工具 | 用途 |
|------|------|---------|
| 余额检查 | viem `getBalance`、`readContract` | POL gas、USDT 余额和 allowance |
| 获取比赛 | Data-feed subgraph (GraphQL) | 赛前/现场比赛、condition、赔率 |
| 翻译赔率 | `@azuro-org/dictionaries` | `outcomeId` → 人类可读盘口/选项名称 |
| 下注 | `POST /agent/bet` | 获取编码的 EIP-712 payload |
| 签名 | viem `signTypedData` | EIP-712 投注签名 |
| 提交 | Azuro order API (`payload.apiUrl`) | 提交已签名投注 |
| 轮询 | `GET {apiBase}/bet/orders/{orderId}` | 等待 `txHash` 确认 |
| 监视结果 | `scripts/watch-bets.js`（由 `place-bet.js` 自动启动） | 等待至开赛 + 2h，查询 bets subgraph，通过 sendPrompt 通知用户 |
| 投注状态 | Bets subgraph (GraphQL) | 检查 status、result、isRedeemable |
| 领取 | `POST /agent/claim` + viem `sendTransaction` | 在链上兑换奖金 |

---

## 错误处理

| 错误 | 原因 | 操作 |
|-------|-------|--------|
| 订单上的 `state: "Rejected"` / `"Canceled"` | 无效投注、盘口变动、赔率过期 | 报告 `errorMessage`，不要自动重试 |
| 提交后订单 ID 为空 | condition 不再 Active（盘口已关闭） | 重新检查 condition 状态，重新获取比赛 |
| `allowance` < required | USDT 未批准 | 签名前运行步骤 5（approve） |
| 90 秒后未收到 `txHash` | Relayer 缓慢或订单卡住 | 显示最后已知订单状态，提供 orderId 供在 Polygonscan 上手动检查 |
| Subgraph 返回 200 但带 `data.errors` | GraphQL 错误 | 读取 `data.errors[0].message`，报告给用户 |
| POL 余额 = 0 | 无 gas | 告知用户用 POL 为钱包充值以支付 gas |
| `/agent/bet` 后 payload 下注 = 0 | **务必先运行 `place-bet.js --dry-run` 查看请求体。** 可能原因：(1) `outcomeId` 对该 `conditionId` 无效——务必从 `get-games.js` 的 `---JSON---` 输出的同一条目中取两者，绝不混用；(2) `conditionId` 格式错误（必须是字符串，不是数字）；(3) Pinwin API 暂时宕机——2 分钟后重试。不要凭肉眼诊断——使用 `--dry-run` 检查精确的请求体，然后与 data-feed 中的 condition 比较。 |

---

## 参考文件

仅在需要超出本文件内容的完整细节时加载：

- [`references/api.md`](references/api.md) — 完整的 Pinwin `/agent/bet` 和 `/agent/claim` 请求/响应模式、EIP-712 payload 结构、组合注细节
- [`references/subgraph.md`](references/subgraph.md) — Data-feed GraphQL 查询，所有 filter/orderBy 选项，完整响应结构
- [`references/bets-subgraph.md`](references/bets-subgraph.md) — Bets subgraph 查询，所有字段，分页
- [`references/dictionaries.md`](references/dictionaries.md) — `@azuro-org/dictionaries` 完整 API
- [`references/viem.md`](references/viem.md) — viem 完整设置，所有链上调用
- [`references/polygon.md`](references/polygon.md) — 所有 Polygon 地址和 URL（与上面的常量表相同）
