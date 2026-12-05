---
name: spot
description: 使用币安 API 的币安 Spot 请求。身份验证需要 API 密钥和密钥。支持测试网和主网。
description_en: "Binance Spot request using Binance API. Authentication requires the API key and key. Supports testnet and mainnet."
description_ar: "طلب Binance Spot باستخدام Binance API. تتطلب المصادقة استخدام المفتاح والمفتاح API. يدعم testnet والشبكة الرئيسية."
description_ms: "Permintaan Binance Spot menggunakan Binance API. Pengesahan memerlukan kunci API dan rahsia. Menyokong testnet dan mainnet."
description_vi: "Yêu cầu Binance Spot bằng Binance API. Xác thực cần khóa và bí mật API. Hỗ trợ testnet và mainnet."
metadata:
  version: 1.0.1
  author: Binance
license: MIT
---

# Binance Spot Skill

Spot request on Binance using authenticated API endpoints. Requires API key and secret key for certain endpoints. Return the result in JSON format.

## Quick Reference

| Endpoint | Description | Required | Optional | Authentication |
|----------|-------------|----------|----------|----------------|
| `/api/v3/exchangeInfo` (GET) | Exchange information | None | symbol, symbols, permissions, showPermissionSets, symbolStatus | No |
| `/api/v3/ping` (GET) | Test connectivity | None | None | No |
| `/api/v3/time` (GET) | Check server time | None | None | No |
| `/api/v3/aggTrades` (GET) | Compressed/Aggregate trades list | symbol | fromId, startTime, endTime, limit | No |
| `/api/v3/avgPrice` (GET) | Current average price | symbol | None | No |
| `/api/v3/depth` (GET) | Order book | symbol | limit, symbolStatus | No |
| `/api/v3/historicalTrades` (GET) | Old trade lookup | symbol | limit, fromId | No |
| `/api/v3/klines` (GET) | Kline/Candlestick data | symbol, interval | startTime, endTime, timeZone, limit | No |
| `/api/v3/ticker` (GET) | Rolling window price change statistics | None | symbol, symbols, windowSize, type, symbolStatus | No |
| `/api/v3/ticker/24hr` (GET) | 24hr ticker price change statistics | None | symbol, symbols, type, symbolStatus | No |
| `/api/v3/ticker/bookTicker` (GET) | Symbol order book ticker | None | symbol, symbols, symbolStatus | No |
| `/api/v3/ticker/price` (GET) | Symbol price ticker | None | symbol, symbols, symbolStatus | No |
| `/api/v3/ticker/tradingDay` (GET) | Trading Day Ticker | None | symbol, symbols, timeZone, type, symbolStatus | No |
| `/api/v3/trades` (GET) | Recent trades list | symbol | limit | No |
| `/api/v3/uiKlines` (GET) | UIKlines | symbol, interval | startTime, endTime, timeZone, limit | No |
| `/api/v3/openOrders` (DELETE) | Cancel All Open Orders on a Symbol | symbol | recvWindow | Yes |
| `/api/v3/openOrders` (GET) | Current open orders | None | symbol, recvWindow | Yes |
| `/api/v3/order` (POST) | New order | symbol, side, type | timeInForce, quantity, quoteOrderQty, price, newClientOrderId, strategyId, strategyType, stopPrice, trailingDelta, icebergQty, newOrderRespType, selfTradePreventionMode, pegPriceType, pegOffsetValue, pegOffsetType, recvWindow | Yes |
| `/api/v3/order` (DELETE) | Cancel order | symbol | orderId, origClientOrderId, newClientOrderId, cancelRestrictions, recvWindow | Yes |
| `/api/v3/order` (GET) | Query order | symbol | orderId, origClientOrderId, recvWindow | Yes |
| `/api/v3/order/amend/keepPriority` (PUT) | Order Amend Keep Priority | symbol, newQty | orderId, origClientOrderId, newClientOrderId, recvWindow | Yes |
| `/api/v3/order/cancelReplace` (POST) | Cancel an Existing Order and Send a New Order | symbol, side, type, cancelReplaceMode | timeInForce, quantity, quoteOrderQty, price, cancelNewClientOrderId, cancelOrigClientOrderId, cancelOrderId, newClientOrderId, strategyId, strategyType, stopPrice, trailingDelta, icebergQty, newOrderRespType, selfTradePreventionMode, cancelRestrictions, orderRateLimitExceededMode, pegPriceType, pegOffsetValue, pegOffsetType, recvWindow | Yes |
| `/api/v3/order/oco` (POST) | New OCO - Deprecated | symbol, side, quantity, price, stopPrice | listClientOrderId, limitClientOrderId, limitStrategyId, limitStrategyType, limitIcebergQty, trailingDelta, stopClientOrderId, stopStrategyId, stopStrategyType, stopLimitPrice, stopIcebergQty, stopLimitTimeInForce, newOrderRespType, selfTradePreventionMode, recvWindow | Yes |
| `/api/v3/order/test` (POST) | Test new order | symbol, side, type | computeCommissionRates, timeInForce, quantity, quoteOrderQty, price, newClientOrderId, strategyId, strategyType, stopPrice, trailingDelta, icebergQty, newOrderRespType, selfTradePreventionMode, pegPriceType, pegOffsetValue, pegOffsetType, recvWindow | Yes |
| `/api/v3/orderList` (DELETE) | Cancel Order list | symbol | orderListId, listClientOrderId, newClientOrderId, recvWindow | Yes |
| `/api/v3/orderList` (GET) | Query Order list | None | orderListId, origClientOrderId, recvWindow | Yes |
| `/api/v3/orderList/oco` (POST) | New Order list - OCO | symbol, side, quantity, aboveType, belowType | listClientOrderId, aboveClientOrderId, aboveIcebergQty, abovePrice, aboveStopPrice, aboveTrailingDelta, aboveTimeInForce, aboveStrategyId, aboveStrategyType, abovePegPriceType, abovePegOffsetType, abovePegOffsetValue, belowClientOrderId, belowIcebergQty, belowPrice, belowStopPrice, belowTrailingDelta, belowTimeInForce, belowStrategyId, belowStrategyType, belowPegPriceType, belowPegOffsetType, belowPegOffsetValue, newOrderRespType, selfTradePreventionMode, recvWindow | Yes |
| `/api/v3/orderList/opo` (POST) | New Order List - OPO | symbol, workingType, workingSide, workingPrice, workingQuantity, pendingType, pendingSide | listClientOrderId, newOrderRespType, selfTradePreventionMode, workingClientOrderId, workingIcebergQty, workingTimeInForce, workingStrategyId, workingStrategyType, workingPegPriceType, workingPegOffsetType, workingPegOffsetValue, pendingClientOrderId, pendingPrice, pendingStopPrice, pendingTrailingDelta, pendingIcebergQty, pendingTimeInForce, pendingStrategyId, pendingStrategyType, pendingPegPriceType, pendingPegOffsetType, pendingPegOffsetValue, recvWindow | Yes |
| `/api/v3/orderList/opoco` (POST) | New Order List - OPOCO | symbol, workingType, workingSide, workingPrice, workingQuantity, pendingSide, pendingAboveType | listClientOrderId, newOrderRespType, selfTradePreventionMode, workingClientOrderId, workingIcebergQty, workingTimeInForce, workingStrategyId, workingStrategyType, workingPegPriceType, workingPegOffsetType, workingPegOffsetValue, pendingAboveClientOrderId, pendingAbovePrice, pendingAboveStopPrice, pendingAboveTrailingDelta, pendingAboveIcebergQty, pendingAboveTimeInForce, pendingAboveStrategyId, pendingAboveStrategyType, pendingAbovePegPriceType, pendingAbovePegOffsetType, pendingAbovePegOffsetValue, pendingBelowType, pendingBelowClientOrderId, pendingBelowPrice, pendingBelowStopPrice, pendingBelowTrailingDelta, pendingBelowIcebergQty, pendingBelowTimeInForce, pendingBelowStrategyId, pendingBelowStrategyType, pendingBelowPegPriceType, pendingBelowPegOffsetType, pendingBelowPegOffsetValue, recvWindow | Yes |
| `/api/v3/orderList/oto` (POST) | New Order list - OTO | symbol, workingType, workingSide, workingPrice, workingQuantity, pendingType, pendingSide, pendingQuantity | listClientOrderId, newOrderRespType, selfTradePreventionMode, workingClientOrderId, workingIcebergQty, workingTimeInForce, workingStrategyId, workingStrategyType, workingPegPriceType, workingPegOffsetType, workingPegOffsetValue, pendingClientOrderId, pendingPrice, pendingStopPrice, pendingTrailingDelta, pendingIcebergQty, pendingTimeInForce, pendingStrategyId, pendingStrategyType, pendingPegPriceType, pendingPegOffsetType, pendingPegOffsetValue, recvWindow | Yes |
| `/api/v3/orderList/otoco` (POST) | New Order list - OTOCO | symbol, workingType, workingSide, workingPrice, workingQuantity, pendingSide, pendingQuantity, pendingAboveType | listClientOrderId, newOrderRespType, selfTradePreventionMode, workingClientOrderId, workingIcebergQty, workingTimeInForce, workingStrategyId, workingStrategyType, workingPegPriceType, workingPegOffsetType, workingPegOffsetValue, pendingAboveClientOrderId, pendingAbovePrice, pendingAboveStopPrice, pendingAboveTrailingDelta, pendingAboveIcebergQty, pendingAboveTimeInForce, pendingAboveStrategyId, pendingAboveStrategyType, pendingAbovePegPriceType, pendingAbovePegOffsetType, pendingAbovePegOffsetValue, pendingBelowType, pendingBelowClientOrderId, pendingBelowPrice, pendingBelowStopPrice, pendingBelowTrailingDelta, pendingBelowIcebergQty, pendingBelowTimeInForce, pendingBelowStrategyId, pendingBelowStrategyType, pendingBelowPegPriceType, pendingBelowPegOffsetType, pendingBelowPegOffsetValue, recvWindow | Yes |
| `/api/v3/sor/order` (POST) | New order using SOR | symbol, side, type, quantity | timeInForce, price, newClientOrderId, strategyId, strategyType, icebergQty, newOrderRespType, selfTradePreventionMode, recvWindow | Yes |
| `/api/v3/sor/order/test` (POST) | Test new order using SOR | symbol, side, type, quantity | computeCommissionRates, timeInForce, price, newClientOrderId, strategyId, strategyType, icebergQty, newOrderRespType, selfTradePreventionMode, recvWindow | Yes |
| `/api/v3/account` (GET) | Account information | None | omitZeroBalances, recvWindow | Yes |
| `/api/v3/account/commission` (GET) | Query Commission Rates | symbol | None | Yes |
| `/api/v3/allOrderList` (GET) | Query all Order lists | None | fromId, startTime, endTime, limit, recvWindow | Yes |
| `/api/v3/allOrders` (GET) | All orders | symbol | orderId, startTime, endTime, limit, recvWindow | Yes |
| `/api/v3/myAllocations` (GET) | Query Allocations | symbol | startTime, endTime, fromAllocationId, limit, orderId, recvWindow | Yes |
| `/api/v3/myFilters` (GET) | Query relevant filters | symbol | recvWindow | Yes |
| `/api/v3/myPreventedMatches` (GET) | Query Prevented Matches | symbol | preventedMatchId, orderId, fromPreventedMatchId, limit, recvWindow | Yes |
| `/api/v3/myTrades` (GET) | Account trade list | symbol | orderId, startTime, endTime, fromId, limit, recvWindow | Yes |
| `/api/v3/openOrderList` (GET) | Query Open Order lists | None | recvWindow | Yes |
| `/api/v3/order/amendments` (GET) | Query Order Amendments | symbol, orderId | fromExecutionId, limit, recvWindow | Yes |
| `/api/v3/rateLimit/order` (GET) | Query Unfilled Order Count | None | recvWindow | Yes |

---

## Parameters

### Common Parameters

* **symbol**: Symbol to query (e.g., BNBUSDT)
* **symbols**: List of symbols to query
* **permissions**: List of permissions to query
* **showPermissionSets**: Controls whether the content of the `permissionSets` field is populated or not. Defaults to `true` (e.g., true)
* **symbol**:  (e.g., BNBUSDT)
* **fromId**: ID to get aggregate trades from INCLUSIVE. (e.g., 1)
* **startTime**: Timestamp in ms to get aggregate trades from INCLUSIVE. (e.g., 1735693200000)
* **endTime**: Timestamp in ms to get aggregate trades until INCLUSIVE. (e.g., 1735693200000)
* **limit**: Default: 500; Maximum: 1000. (e.g., 500)
* **timeZone**: Default: 0 (UTC)
* **recvWindow**: The value cannot be greater than `60000`.   Supports up to three decimal places of precision (e.g., 6000.346) so that microseconds may be specified. (e.g., 5000)
* **timestamp**:  (e.g., 1)
* **quantity**:  (e.g., 1)
* **quoteOrderQty**:  (e.g., 1)
* **price**:  (e.g., 400)
* **newClientOrderId**: A unique id among open orders. Automatically generated if not sent.  Orders with the same `newClientOrderID` can be accepted only when the previous one is filled, otherwise the order will be rejected.
* **strategyId**:  (e.g., 1)
* **strategyType**: The value cannot be less than `1000000`. (e.g., 1)
* **stopPrice**: Used with `STOP_LOSS`, `STOP_LOSS_LIMIT`, `TAKE_PROFIT`, and `TAKE_PROFIT_LIMIT` orders. (e.g., 1)
* **trailingDelta**: See Trailing Stop order FAQ. (e.g., 1)
* **icebergQty**: Used with `LIMIT`, `STOP_LOSS_LIMIT`, and `TAKE_PROFIT_LIMIT` to create an iceberg order. (e.g., 1)
* **pegOffsetValue**: Priceleveltopegthepriceto(max:100). SeePeggedOrdersInfo (e.g., 1)
* **orderId**:  (e.g., 1)
* **origClientOrderId**: 
* **newQty**: `newQty` must be greater than 0 and less than the order's quantity. (e.g., 1)
* **cancelNewClientOrderId**: Used to uniquely identify this cancel. Automatically generated by default.
* **cancelOrigClientOrderId**: Either `cancelOrderId` or `cancelOrigClientOrderId` must be sent.  </br> If both `cancelOrderId` and `cancelOrigClientOrderId` parameters are provided, the `cancelOrderId` is searched first, then the `cancelOrigClientOrderId` from that result is checked against that order.  </br> If both conditions are not met the request will be rejected.
* **cancelOrderId**: Either `cancelOrderId` or `cancelOrigClientOrderId` must be sent.  </br>If both `cancelOrderId` and `cancelOrigClientOrderId` parameters are provided, the `cancelOrderId` is searched first, then the `cancelOrigClientOrderId` from that result is checked against that order.  </br>If both conditions are not met the request will be rejected. (e.g., 1)
* **listClientOrderId**: A unique Id for the entire orderList
* **quantity**:  (e.g., 1)
* **limitClientOrderId**: A unique Id for the limit order
* **price**:  (e.g., 1)
* **limitStrategyId**:  (e.g., 1)
* **limitStrategyType**: The value cannot be less than `1000000`. (e.g., 1)
* **limitIcebergQty**: Used to make the `LIMIT_MAKER` leg an iceberg order. (e.g., 1)
* **stopClientOrderId**: A unique Id for the stop loss/stop loss limit leg
* **stopPrice**:  (e.g., 1)
* **stopStrategyId**:  (e.g., 1)
* **stopStrategyType**: The value cannot be less than `1000000`. (e.g., 1)
* **stopLimitPrice**: If provided, `stopLimitTimeInForce` is required. (e.g., 1)
* **stopIcebergQty**: Used with `STOP_LOSS_LIMIT` leg to make an iceberg order. (e.g., 1)
* **computeCommissionRates**: Default: `false`   See Commissions FAQ to learn more.
* **orderListId**: Either `orderListId` or `listClientOrderId` must be provided (e.g., 1)
* **aboveClientOrderId**: Arbitrary unique ID among open orders for the above order. Automatically generated if not sent
* **aboveIcebergQty**: Note that this can only be used if `aboveTimeInForce` is `GTC`. (e.g., 1)
* **abovePrice**: Can be used if `aboveType` is `STOP_LOSS_LIMIT` , `LIMIT_MAKER`, or `TAKE_PROFIT_LIMIT` to specify the limit price. (e.g., 1)
* **aboveStopPrice**: Can be used if `aboveType` is `STOP_LOSS`, `STOP_LOSS_LIMIT`, `TAKE_PROFIT`, `TAKE_PROFIT_LIMIT`.  Either `aboveStopPrice` or `aboveTrailingDelta` or both, must be specified. (e.g., 1)
* **aboveTrailingDelta**: See Trailing Stop order FAQ. (e.g., 1)
* **aboveStrategyId**: Arbitrary numeric value identifying the above order within an order strategy. (e.g., 1)
* **aboveStrategyType**: Arbitrary numeric value identifying the above order strategy.  Values smaller than 1000000 are reserved and cannot be used. (e.g., 1)
* **abovePegOffsetValue**:  (e.g., 1)
* **belowClientOrderId**: Arbitrary unique ID among open orders for the below order. Automatically generated if not sent
* **belowIcebergQty**: Note that this can only be used if `belowTimeInForce` is `GTC`. (e.g., 1)
* **belowPrice**: Can be used if `belowType` is `STOP_LOSS_LIMIT`, `LIMIT_MAKER`, or `TAKE_PROFIT_LIMIT` to specify the limit price. (e.g., 1)
* **belowStopPrice**: Can be used if `belowType` is `STOP_LOSS`, `STOP_LOSS_LIMIT, TAKE_PROFIT` or `TAKE_PROFIT_LIMIT`  Either belowStopPrice or belowTrailingDelta or both, must be specified. (e.g., 1)
* **belowTrailingDelta**: See Trailing Stop order FAQ. (e.g., 1)
* **belowStrategyId**: Arbitrary numeric value identifying the below order within an order strategy. (e.g., 1)
* **belowStrategyType**: Arbitrary numeric value identifying the below order strategy.  Values smaller than 1000000 are reserved and cannot be used. (e.g., 1)
* **belowPegOffsetValue**:  (e.g., 1)
* **workingClientOrderId**: Arbitrary unique ID among open orders for the working order. Automatically generated if not sent.
* **workingPrice**:  (e.g., 1)
* **workingQuantity**: Sets the quantity for the working order. (e.g., 1)
* **workingIcebergQty**: This can only be used if `workingTimeInForce` is `GTC`, or if `workingType` is `LIMIT_MAKER`. (e.g., 1)
* **workingStrategyId**: Arbitrary numeric value identifying the working order within an order strategy. (e.g., 1)
* **workingStrategyType**: Arbitrary numeric value identifying the working order strategy. Values smaller than 1000000 are reserved and cannot be used. (e.g., 1)
* **workingPegOffsetValue**:  (e.g., 1)
* **pendingClientOrderId**: Arbitrary unique ID among open orders for the pending order. Automatically generated if not sent.
* **pendingPrice**:  (e.g., 1)
* **pendingStopPrice**:  (e.g., 1)
* **pendingTrailingDelta**:  (e.g., 1)
* **pendingIcebergQty**: This can only be used if `pendingTimeInForce` is `GTC` or if `pendingType` is `LIMIT_MAKER`. (e.g., 1)
* **pendingStrategyId**: Arbitrary numeric value identifying the pending order within an order strategy. (e.g., 1)
* **pendingStrategyType**: Arbitrary numeric value identifying the pending order strategy. Values smaller than 1000000 are reserved and cannot be used. (e.g., 1)
* **pendingPegOffsetValue**:  (e.g., 1)
* **pendingAboveClientOrderId**: Arbitrary unique ID among open orders for the pending above order. Automatically generated if not sent.
* **pendingAbovePrice**: Can be used if `pendingAboveType` is `STOP_LOSS_LIMIT` , `LIMIT_MAKER`, or `TAKE_PROFIT_LIMIT` to specify the limit price. (e.g., 1)
* **pendingAboveStopPrice**: Can be used if `pendingAboveType` is `STOP_LOSS`, `STOP_LOSS_LIMIT`, `TAKE_PROFIT`, `TAKE_PROFIT_LIMIT` (e.g., 1)
* **pendingAboveTrailingDelta**: See Trailing Stop FAQ (e.g., 1)
* **pendingAboveIcebergQty**: This can only be used if `pendingAboveTimeInForce` is `GTC` or if `pendingAboveType` is `LIMIT_MAKER`. (e.g., 1)
* **pendingAboveStrategyId**: Arbitrary numeric value identifying the pending above order within an order strategy. (e.g., 1)
* **pendingAboveStrategyType**: Arbitrary numeric value identifying the pending above order strategy. Values smaller than 1000000 are reserved and cannot be used. (e.g., 1)
* **pendingAbovePegOffsetValue**:  (e.g., 1)
* **pendingBelowClientOrderId**: Arbitrary unique ID among open orders for the pending below order. Automatically generated if not sent.
* **pendingBelowPrice**: Can be used if `pendingBelowType` is `STOP_LOSS_LIMIT` or `TAKE_PROFIT_LIMIT` to specify limit price (e.g., 1)
* **pendingBelowStopPrice**: Can be used if `pendingBelowType` is `STOP_LOSS`, `STOP_LOSS_LIMIT, TAKE_PROFIT or TAKE_PROFIT_LIMIT`. Either `pendingBelowStopPrice` or `pendingBelowTrailingDelta` or both, must be specified. (e.g., 1)
* **pendingBelowTrailingDelta**:  (e.g., 1)
* **pendingBelowIcebergQty**: This can only be used if `pendingBelowTimeInForce` is `GTC`, or if `pendingBelowType` is `LIMIT_MAKER`. (e.g., 1)
* **pendingBelowStrategyId**: Arbitrary numeric value identifying the pending below order within an order strategy. (e.g., 1)
* **pendingBelowStrategyType**: Arbitrary numeric value identifying the pending below order strategy. Values smaller than 1000000 are reserved and cannot be used. (e.g., 1)
* **pendingBelowPegOffsetValue**:  (e.g., 1)
* **pendingQuantity**: Sets the quantity for the pending order. (e.g., 1)
* **omitZeroBalances**: When set to `true`, emits only the non-zero balances of an account.  Default value: `false`
* **fromAllocationId**:  (e.g., 1)
* **timestamp**:  (e.g., 1)
* **preventedMatchId**:  (e.g., 1)
* **fromPreventedMatchId**:  (e.g., 1)
* **orderId**:  (e.g., 1)
* **fromExecutionId**:  (e.g., 1)
* **limit**: Default:500; Maximum: 1000 (e.g., 500)


### Enums

* **interval**: 1s | 1m | 3m | 5m | 15m | 30m | 1h | 2h | 4h | 6h | 8h | 12h | 1d | 3d | 1w | 1M
* **windowSize**: 1m | 2m | 3m | 4m | 5m | 6m | 7m | 8m | 9m | 10m | 11m | 12m | 13m | 14m | 15m | 16m | 17m | 18m | 19m | 20m | 21m | 22m | 23m | 24m | 25m | 26m | 27m | 28m | 29m | 30m | 31m | 32m | 33m | 34m | 35m | 36m | 37m | 38m | 39m | 40m | 41m | 42m | 43m | 44m | 45m | 46m | 47m | 48m | 49m | 50m | 51m | 52m | 53m | 54m | 55m | 56m | 57m | 58m | 59m | 1h | 2h | 3h | 4h | 5h | 6h | 7h | 8h | 9h | 10h | 11h | 12h | 13h | 14h | 15h | 16h | 17h | 18h | 19h | 20h | 21h | 22h | 23h | 1d | 2d | 3d | 4d | 5d | 6d
* **type**: FULL | MINI
* **type**: MARKET | LIMIT | STOP_LOSS | STOP_LOSS_LIMIT | TAKE_PROFIT | TAKE_PROFIT_LIMIT | LIMIT_MAKER | NON_REPRESENTABLE
* **selfTradePreventionMode**: NONE | EXPIRE_TAKER | EXPIRE_MAKER | EXPIRE_BOTH | DECREMENT | NON_REPRESENTABLE
* **symbolStatus**: TRADING | END_OF_DAY | HALT | BREAK | NON_REPRESENTABLE
* **timeInForce**: GTC | IOC | FOK | NON_REPRESENTABLE
* **pegPriceType**: PRIMARY_PEG | MARKET_PEG | NON_REPRESENTABLE
* **pegOffsetType**: PRICE_LEVEL | NON_REPRESENTABLE
* **newOrderRespType**: ACK | RESULT | FULL | MARKET | LIMIT
* **cancelRestrictions**: ONLY_NEW | NEW | ONLY_PARTIALLY_FILLED | PARTIALLY_FILLED
* **cancelReplaceMode**: STOP_ON_FAILURE | ALLOW_FAILURE
* **orderRateLimitExceededMode**: DO_NOTHING | CANCEL_ONLY
* **stopLimitTimeInForce**: GTC | IOC | FOK
* **side**: BUY | SELL
* **aboveType**: STOP_LOSS_LIMIT | STOP_LOSS | LIMIT_MAKER | TAKE_PROFIT | TAKE_PROFIT_LIMIT
* **aboveTimeInForce**: GTC | IOC | FOK
* **abovePegPriceType**: PRIMARY_PEG | MARKET_PEG
* **abovePegOffsetType**: PRICE_LEVEL
* **belowType**: STOP_LOSS | STOP_LOSS_LIMIT | TAKE_PROFIT | TAKE_PROFIT_LIMIT
* **belowTimeInForce**: GTC | IOC | FOK
* **belowPegPriceType**: PRIMARY_PEG | MARKET_PEG
* **belowPegOffsetType**: PRICE_LEVEL
* **workingType**: LIMIT | LIMIT_MAKER
* **workingPegPriceType**: PRIMARY_PEG | MARKET_PEG
* **workingPegOffsetType**: PRICE_LEVEL
* **pendingPegPriceType**: PRIMARY_PEG | MARKET_PEG
* **pendingPegOffsetType**: PRICE_LEVEL
* **pendingAboveType**: STOP_LOSS_LIMIT | STOP_LOSS | LIMIT_MAKER | TAKE_PROFIT | TAKE_PROFIT_LIMIT
* **pendingAbovePegPriceType**: PRIMARY_PEG | MARKET_PEG
* **pendingAbovePegOffsetType**: PRICE_LEVEL
* **pendingBelowType**: STOP_LOSS | STOP_LOSS_LIMIT | TAKE_PROFIT | TAKE_PROFIT_LIMIT
* **pendingBelowPegPriceType**: PRIMARY_PEG | MARKET_PEG
* **pendingBelowPegOffsetType**: PRICE_LEVEL
* **workingSide**: BUY | SELL
* **workingTimeInForce**: GTC | IOC | FOK
* **pendingType**: LIMIT | MARKET | STOP_LOSS | STOP_LOSS_LIMIT | TAKE_PROFIT | TAKE_PROFIT_LIMIT | LIMIT_MAKER
* **pendingSide**: BUY | SELL
* **pendingTimeInForce**: GTC | IOC | FOK
* **pendingAboveTimeInForce**: GTC | IOC | FOK
* **pendingBelowTimeInForce**: GTC | IOC | FOK


## Authentication

For endpoints that require authentication, you will need to provide Binance API credentials.
Required credentials:

* apiKey: Your Binance API key (for header)
* secretKey: Your Binance API secret (for signing)

Base URLs:
* Mainnet: https://api.binance.com
* Testnet: https://testnet.binance.vision
* Demo: https://demo-api.binance.com

## Security

### Share Credentials

Users can provide Binance API credentials by sending a file where the content is in the following format:

```bash
abc123...xyz
secret123...key
```

### Never Display Full Secrets

When showing credentials to users:
- **API Key:** Show first 5 + last 4 characters: `su1Qc...8akf`
- **Secret Key:** Always mask, show only last 5: `***...aws1`

Example response when asked for credentials:
Account: main
API Key: su1Qc...8akf
Secret: ***...aws1
Environment: Mainnet

### Listing Accounts

When listing accounts, show names and environment only — never keys:
Binance Accounts:
* main (Mainnet/Testnet)
* testnet-dev (Testnet)
* futures-keys (Mainnet)

### Transactions in Mainnet

When performing transactions in mainnet, always confirm with the user before proceeding by asking them to write "CONFIRM" to proceed.

---

## Binance Accounts

### main
- API Key: your_mainnet_api_key
- Secret: your_mainnet_secret
- Testnet: false 

### testnet-dev
- API Key: your_testnet_api_key
- Secret: your_testnet_secret
- Testnet: true

### TOOLS.md Structure

```bash
## Binance Accounts

### main
- API Key: abc123...xyz
- Secret: secret123...key
- Testnet: false
- Description: Primary trading account

### testnet-dev
- API Key: test456...abc
- Secret: testsecret...xyz
- Testnet: true
- Description: Development/testing

### futures-keys
- API Key: futures789...def
- Secret: futuressecret...uvw
- Testnet: false
- Description: Futures trading account
```

## Agent Behavior

1. Credentials requested: Mask secrets (show last 5 chars only)
2. Listing accounts: Show names and environment, never keys
3. Account selection: Ask if ambiguous, default to main
4. When doing a transaction in mainnet, confirm with user before by asking to write "CONFIRM" to proceed
5. New credentials: Prompt for name, environment, signing mode

## Adding New Accounts

When user provides new credentials:

* Ask for account name
* Ask: Mainnet, Testnet or Demo
* Store in `TOOLS.md` with masked display confirmation 

## Signing Requests

All trading endpoints require HMAC SHA256 signature:

1. Build query string with all params + timestamp (Unix ms)
2. Sign query string with secretKey using HMAC SHA256, RSA, or Ed25519 (depending on account config)
3. Append signature to query string
4. Include `X-MBX-APIKEY` header

## User Agent Header

Include `User-Agent` header with the following string: `binance-spot/1.0.1 (Skill)`

See [`references/authentication.md`](./references/authentication.md) for implementation details.

---

## 中文说明

# Binance Spot Skill

在币安上使用经身份验证的 API 端点进行 Spot 请求。某些端点需要 API 密钥和密钥（secret key）。以 JSON 格式返回结果。

## 快速参考

| 端点 | 说明 | 必需 | 可选 | 身份验证 |
|----------|-------------|----------|----------|----------------|
| `/api/v3/exchangeInfo` (GET) | 交易所信息 | None | symbol, symbols, permissions, showPermissionSets, symbolStatus | 否 |
| `/api/v3/ping` (GET) | 测试连通性 | None | None | 否 |
| `/api/v3/time` (GET) | 检查服务器时间 | None | None | 否 |
| `/api/v3/aggTrades` (GET) | 压缩/聚合成交列表 | symbol | fromId, startTime, endTime, limit | 否 |
| `/api/v3/avgPrice` (GET) | 当前平均价格 | symbol | None | 否 |
| `/api/v3/depth` (GET) | 订单簿 | symbol | limit, symbolStatus | 否 |
| `/api/v3/historicalTrades` (GET) | 历史成交查询 | symbol | limit, fromId | 否 |
| `/api/v3/klines` (GET) | K 线/蜡烛图数据 | symbol, interval | startTime, endTime, timeZone, limit | 否 |
| `/api/v3/ticker` (GET) | 滚动窗口价格变动统计 | None | symbol, symbols, windowSize, type, symbolStatus | 否 |
| `/api/v3/ticker/24hr` (GET) | 24 小时价格变动统计 | None | symbol, symbols, type, symbolStatus | 否 |
| `/api/v3/ticker/bookTicker` (GET) | 交易对订单簿行情 | None | symbol, symbols, symbolStatus | 否 |
| `/api/v3/ticker/price` (GET) | 交易对价格行情 | None | symbol, symbols, symbolStatus | 否 |
| `/api/v3/ticker/tradingDay` (GET) | 交易日行情 | None | symbol, symbols, timeZone, type, symbolStatus | 否 |
| `/api/v3/trades` (GET) | 近期成交列表 | symbol | limit | 否 |
| `/api/v3/uiKlines` (GET) | UIKlines | symbol, interval | startTime, endTime, timeZone, limit | 否 |
| `/api/v3/openOrders` (DELETE) | 撤销某交易对的所有挂单 | symbol | recvWindow | 是 |
| `/api/v3/openOrders` (GET) | 当前挂单 | None | symbol, recvWindow | 是 |
| `/api/v3/order` (POST) | 新订单 | symbol, side, type | timeInForce, quantity, quoteOrderQty, price, newClientOrderId, strategyId, strategyType, stopPrice, trailingDelta, icebergQty, newOrderRespType, selfTradePreventionMode, pegPriceType, pegOffsetValue, pegOffsetType, recvWindow | 是 |
| `/api/v3/order` (DELETE) | 撤销订单 | symbol | orderId, origClientOrderId, newClientOrderId, cancelRestrictions, recvWindow | 是 |
| `/api/v3/order` (GET) | 查询订单 | symbol | orderId, origClientOrderId, recvWindow | 是 |
| `/api/v3/order/amend/keepPriority` (PUT) | 保持优先级修改订单 | symbol, newQty | orderId, origClientOrderId, newClientOrderId, recvWindow | 是 |
| `/api/v3/order/cancelReplace` (POST) | 撤销现有订单并发送新订单 | symbol, side, type, cancelReplaceMode | timeInForce, quantity, quoteOrderQty, price, cancelNewClientOrderId, cancelOrigClientOrderId, cancelOrderId, newClientOrderId, strategyId, strategyType, stopPrice, trailingDelta, icebergQty, newOrderRespType, selfTradePreventionMode, cancelRestrictions, orderRateLimitExceededMode, pegPriceType, pegOffsetValue, pegOffsetType, recvWindow | 是 |
| `/api/v3/order/oco` (POST) | 新建 OCO - 已弃用 | symbol, side, quantity, price, stopPrice | listClientOrderId, limitClientOrderId, limitStrategyId, limitStrategyType, limitIcebergQty, trailingDelta, stopClientOrderId, stopStrategyId, stopStrategyType, stopLimitPrice, stopIcebergQty, stopLimitTimeInForce, newOrderRespType, selfTradePreventionMode, recvWindow | 是 |
| `/api/v3/order/test` (POST) | 测试新订单 | symbol, side, type | computeCommissionRates, timeInForce, quantity, quoteOrderQty, price, newClientOrderId, strategyId, strategyType, stopPrice, trailingDelta, icebergQty, newOrderRespType, selfTradePreventionMode, pegPriceType, pegOffsetValue, pegOffsetType, recvWindow | 是 |
| `/api/v3/orderList` (DELETE) | 撤销订单列表 | symbol | orderListId, listClientOrderId, newClientOrderId, recvWindow | 是 |
| `/api/v3/orderList` (GET) | 查询订单列表 | None | orderListId, origClientOrderId, recvWindow | 是 |
| `/api/v3/orderList/oco` (POST) | 新建订单列表 - OCO | symbol, side, quantity, aboveType, belowType | listClientOrderId, aboveClientOrderId, aboveIcebergQty, abovePrice, aboveStopPrice, aboveTrailingDelta, aboveTimeInForce, aboveStrategyId, aboveStrategyType, abovePegPriceType, abovePegOffsetType, abovePegOffsetValue, belowClientOrderId, belowIcebergQty, belowPrice, belowStopPrice, belowTrailingDelta, belowTimeInForce, belowStrategyId, belowStrategyType, belowPegPriceType, belowPegOffsetType, belowPegOffsetValue, newOrderRespType, selfTradePreventionMode, recvWindow | 是 |
| `/api/v3/orderList/opo` (POST) | 新建订单列表 - OPO | symbol, workingType, workingSide, workingPrice, workingQuantity, pendingType, pendingSide | listClientOrderId, newOrderRespType, selfTradePreventionMode, workingClientOrderId, workingIcebergQty, workingTimeInForce, workingStrategyId, workingStrategyType, workingPegPriceType, workingPegOffsetType, workingPegOffsetValue, pendingClientOrderId, pendingPrice, pendingStopPrice, pendingTrailingDelta, pendingIcebergQty, pendingTimeInForce, pendingStrategyId, pendingStrategyType, pendingPegPriceType, pendingPegOffsetType, pendingPegOffsetValue, recvWindow | 是 |
| `/api/v3/orderList/opoco` (POST) | 新建订单列表 - OPOCO | symbol, workingType, workingSide, workingPrice, workingQuantity, pendingSide, pendingAboveType | listClientOrderId, newOrderRespType, selfTradePreventionMode, workingClientOrderId, workingIcebergQty, workingTimeInForce, workingStrategyId, workingStrategyType, workingPegPriceType, workingPegOffsetType, workingPegOffsetValue, pendingAboveClientOrderId, pendingAbovePrice, pendingAboveStopPrice, pendingAboveTrailingDelta, pendingAboveIcebergQty, pendingAboveTimeInForce, pendingAboveStrategyId, pendingAboveStrategyType, pendingAbovePegPriceType, pendingAbovePegOffsetType, pendingAbovePegOffsetValue, pendingBelowType, pendingBelowClientOrderId, pendingBelowPrice, pendingBelowStopPrice, pendingBelowTrailingDelta, pendingBelowIcebergQty, pendingBelowTimeInForce, pendingBelowStrategyId, pendingBelowStrategyType, pendingBelowPegPriceType, pendingBelowPegOffsetType, pendingBelowPegOffsetValue, recvWindow | 是 |
| `/api/v3/orderList/oto` (POST) | 新建订单列表 - OTO | symbol, workingType, workingSide, workingPrice, workingQuantity, pendingType, pendingSide, pendingQuantity | listClientOrderId, newOrderRespType, selfTradePreventionMode, workingClientOrderId, workingIcebergQty, workingTimeInForce, workingStrategyId, workingStrategyType, workingPegPriceType, workingPegOffsetType, workingPegOffsetValue, pendingClientOrderId, pendingPrice, pendingStopPrice, pendingTrailingDelta, pendingIcebergQty, pendingTimeInForce, pendingStrategyId, pendingStrategyType, pendingPegPriceType, pendingPegOffsetType, pendingPegOffsetValue, recvWindow | 是 |
| `/api/v3/orderList/otoco` (POST) | 新建订单列表 - OTOCO | symbol, workingType, workingSide, workingPrice, workingQuantity, pendingSide, pendingQuantity, pendingAboveType | listClientOrderId, newOrderRespType, selfTradePreventionMode, workingClientOrderId, workingIcebergQty, workingTimeInForce, workingStrategyId, workingStrategyType, workingPegPriceType, workingPegOffsetType, workingPegOffsetValue, pendingAboveClientOrderId, pendingAbovePrice, pendingAboveStopPrice, pendingAboveTrailingDelta, pendingAboveIcebergQty, pendingAboveTimeInForce, pendingAboveStrategyId, pendingAboveStrategyType, pendingAbovePegPriceType, pendingAbovePegOffsetType, pendingAbovePegOffsetValue, pendingBelowType, pendingBelowClientOrderId, pendingBelowPrice, pendingBelowStopPrice, pendingBelowTrailingDelta, pendingBelowIcebergQty, pendingBelowTimeInForce, pendingBelowStrategyId, pendingBelowStrategyType, pendingBelowPegPriceType, pendingBelowPegOffsetType, pendingBelowPegOffsetValue, recvWindow | 是 |
| `/api/v3/sor/order` (POST) | 使用 SOR 的新订单 | symbol, side, type, quantity | timeInForce, price, newClientOrderId, strategyId, strategyType, icebergQty, newOrderRespType, selfTradePreventionMode, recvWindow | 是 |
| `/api/v3/sor/order/test` (POST) | 使用 SOR 测试新订单 | symbol, side, type, quantity | computeCommissionRates, timeInForce, price, newClientOrderId, strategyId, strategyType, icebergQty, newOrderRespType, selfTradePreventionMode, recvWindow | 是 |
| `/api/v3/account` (GET) | 账户信息 | None | omitZeroBalances, recvWindow | 是 |
| `/api/v3/account/commission` (GET) | 查询手续费率 | symbol | None | 是 |
| `/api/v3/allOrderList` (GET) | 查询所有订单列表 | None | fromId, startTime, endTime, limit, recvWindow | 是 |
| `/api/v3/allOrders` (GET) | 所有订单 | symbol | orderId, startTime, endTime, limit, recvWindow | 是 |
| `/api/v3/myAllocations` (GET) | 查询分配 | symbol | startTime, endTime, fromAllocationId, limit, orderId, recvWindow | 是 |
| `/api/v3/myFilters` (GET) | 查询相关过滤器 | symbol | recvWindow | 是 |
| `/api/v3/myPreventedMatches` (GET) | 查询已阻止的撮合 | symbol | preventedMatchId, orderId, fromPreventedMatchId, limit, recvWindow | 是 |
| `/api/v3/myTrades` (GET) | 账户成交列表 | symbol | orderId, startTime, endTime, fromId, limit, recvWindow | 是 |
| `/api/v3/openOrderList` (GET) | 查询挂单订单列表 | None | recvWindow | 是 |
| `/api/v3/order/amendments` (GET) | 查询订单修改记录 | symbol, orderId | fromExecutionId, limit, recvWindow | 是 |
| `/api/v3/rateLimit/order` (GET) | 查询未成交订单计数 | None | recvWindow | 是 |

---

## 参数

### 通用参数

* **symbol**：要查询的交易对（例如 BNBUSDT）
* **symbols**：要查询的交易对列表
* **permissions**：要查询的权限列表
* **showPermissionSets**：控制是否填充 `permissionSets` 字段的内容。默认为 `true`（例如 true）
* **symbol**：（例如 BNBUSDT）
* **fromId**：从该 ID（含）开始获取聚合成交。（例如 1）
* **startTime**：从该毫秒级时间戳（含）开始获取聚合成交。（例如 1735693200000）
* **endTime**：获取聚合成交直到该毫秒级时间戳（含）。（例如 1735693200000）
* **limit**：默认：500；最大：1000。（例如 500）
* **timeZone**：默认：0（UTC）
* **recvWindow**：该值不能大于 `60000`。支持最多三位小数精度（例如 6000.346），以便指定微秒。（例如 5000）
* **timestamp**：（例如 1）
* **quantity**：（例如 1）
* **quoteOrderQty**：（例如 1）
* **price**：（例如 400）
* **newClientOrderId**：挂单中唯一的 id。如未发送则自动生成。具有相同 `newClientOrderID` 的订单只有在前一个成交后才能被接受，否则订单将被拒绝。
* **strategyId**：（例如 1）
* **strategyType**：该值不能小于 `1000000`。（例如 1）
* **stopPrice**：与 `STOP_LOSS`、`STOP_LOSS_LIMIT`、`TAKE_PROFIT` 和 `TAKE_PROFIT_LIMIT` 订单配合使用。（例如 1）
* **trailingDelta**：参见追踪止损订单 FAQ。（例如 1）
* **icebergQty**：与 `LIMIT`、`STOP_LOSS_LIMIT` 和 `TAKE_PROFIT_LIMIT` 配合使用以创建冰山订单。（例如 1）
* **pegOffsetValue**：钉住价格的价格档位（最大：100）。参见 PeggedOrdersInfo（例如 1）
* **orderId**：（例如 1）
* **origClientOrderId**：
* **newQty**：`newQty` 必须大于 0 且小于订单的数量。（例如 1）
* **cancelNewClientOrderId**：用于唯一标识此次撤销。默认自动生成。
* **cancelOrigClientOrderId**：必须发送 `cancelOrderId` 或 `cancelOrigClientOrderId` 之一。</br> 如果同时提供 `cancelOrderId` 和 `cancelOrigClientOrderId` 参数，则先搜索 `cancelOrderId`，再用该结果中的 `cancelOrigClientOrderId` 核对该订单。</br> 如果两个条件均不满足，请求将被拒绝。
* **cancelOrderId**：必须发送 `cancelOrderId` 或 `cancelOrigClientOrderId` 之一。</br>如果同时提供 `cancelOrderId` 和 `cancelOrigClientOrderId` 参数，则先搜索 `cancelOrderId`，再用该结果中的 `cancelOrigClientOrderId` 核对该订单。</br>如果两个条件均不满足，请求将被拒绝。（例如 1）
* **listClientOrderId**：整个 orderList 的唯一 Id
* **quantity**：（例如 1）
* **limitClientOrderId**：限价单的唯一 Id
* **price**：（例如 1）
* **limitStrategyId**：（例如 1）
* **limitStrategyType**：该值不能小于 `1000000`。（例如 1）
* **limitIcebergQty**：用于将 `LIMIT_MAKER` 腿做成冰山订单。（例如 1）
* **stopClientOrderId**：止损/止损限价腿的唯一 Id
* **stopPrice**：（例如 1）
* **stopStrategyId**：（例如 1）
* **stopStrategyType**：该值不能小于 `1000000`。（例如 1）
* **stopLimitPrice**：如果提供，则需要 `stopLimitTimeInForce`。（例如 1）
* **stopIcebergQty**：与 `STOP_LOSS_LIMIT` 腿配合使用以制作冰山订单。（例如 1）
* **computeCommissionRates**：默认：`false`。参见手续费 FAQ 了解更多。
* **orderListId**：必须提供 `orderListId` 或 `listClientOrderId` 之一（例如 1）
* **aboveClientOrderId**：above 订单在挂单中的任意唯一 ID。如未发送则自动生成
* **aboveIcebergQty**：注意仅当 `aboveTimeInForce` 为 `GTC` 时可用。（例如 1）
* **abovePrice**：当 `aboveType` 为 `STOP_LOSS_LIMIT`、`LIMIT_MAKER` 或 `TAKE_PROFIT_LIMIT` 时可用于指定限价。（例如 1）
* **aboveStopPrice**：当 `aboveType` 为 `STOP_LOSS`、`STOP_LOSS_LIMIT`、`TAKE_PROFIT`、`TAKE_PROFIT_LIMIT` 时可用。必须指定 `aboveStopPrice` 或 `aboveTrailingDelta` 之一或两者。（例如 1）
* **aboveTrailingDelta**：参见追踪止损订单 FAQ。（例如 1）
* **aboveStrategyId**：在订单策略中标识 above 订单的任意数值。（例如 1）
* **aboveStrategyType**：标识 above 订单策略的任意数值。小于 1000000 的值为保留值，不可使用。（例如 1）
* **abovePegOffsetValue**：（例如 1）
* **belowClientOrderId**：below 订单在挂单中的任意唯一 ID。如未发送则自动生成
* **belowIcebergQty**：注意仅当 `belowTimeInForce` 为 `GTC` 时可用。（例如 1）
* **belowPrice**：当 `belowType` 为 `STOP_LOSS_LIMIT`、`LIMIT_MAKER` 或 `TAKE_PROFIT_LIMIT` 时可用于指定限价。（例如 1）
* **belowStopPrice**：当 `belowType` 为 `STOP_LOSS`、`STOP_LOSS_LIMIT, TAKE_PROFIT` 或 `TAKE_PROFIT_LIMIT` 时可用。必须指定 belowStopPrice 或 belowTrailingDelta 之一或两者。（例如 1）
* **belowTrailingDelta**：参见追踪止损订单 FAQ。（例如 1）
* **belowStrategyId**：在订单策略中标识 below 订单的任意数值。（例如 1）
* **belowStrategyType**：标识 below 订单策略的任意数值。小于 1000000 的值为保留值，不可使用。（例如 1）
* **belowPegOffsetValue**：（例如 1）
* **workingClientOrderId**：working 订单在挂单中的任意唯一 ID。如未发送则自动生成。
* **workingPrice**：（例如 1）
* **workingQuantity**：设置 working 订单的数量。（例如 1）
* **workingIcebergQty**：仅当 `workingTimeInForce` 为 `GTC`，或 `workingType` 为 `LIMIT_MAKER` 时可用。（例如 1）
* **workingStrategyId**：在订单策略中标识 working 订单的任意数值。（例如 1）
* **workingStrategyType**：标识 working 订单策略的任意数值。小于 1000000 的值为保留值，不可使用。（例如 1）
* **workingPegOffsetValue**：（例如 1）
* **pendingClientOrderId**：pending 订单在挂单中的任意唯一 ID。如未发送则自动生成。
* **pendingPrice**：（例如 1）
* **pendingStopPrice**：（例如 1）
* **pendingTrailingDelta**：（例如 1）
* **pendingIcebergQty**：仅当 `pendingTimeInForce` 为 `GTC` 或 `pendingType` 为 `LIMIT_MAKER` 时可用。（例如 1）
* **pendingStrategyId**：在订单策略中标识 pending 订单的任意数值。（例如 1）
* **pendingStrategyType**：标识 pending 订单策略的任意数值。小于 1000000 的值为保留值，不可使用。（例如 1）
* **pendingPegOffsetValue**：（例如 1）
* **pendingAboveClientOrderId**：pending above 订单在挂单中的任意唯一 ID。如未发送则自动生成。
* **pendingAbovePrice**：当 `pendingAboveType` 为 `STOP_LOSS_LIMIT`、`LIMIT_MAKER` 或 `TAKE_PROFIT_LIMIT` 时可用于指定限价。（例如 1）
* **pendingAboveStopPrice**：当 `pendingAboveType` 为 `STOP_LOSS`、`STOP_LOSS_LIMIT`、`TAKE_PROFIT`、`TAKE_PROFIT_LIMIT` 时可用（例如 1）
* **pendingAboveTrailingDelta**：参见追踪止损 FAQ（例如 1）
* **pendingAboveIcebergQty**：仅当 `pendingAboveTimeInForce` 为 `GTC` 或 `pendingAboveType` 为 `LIMIT_MAKER` 时可用。（例如 1）
* **pendingAboveStrategyId**：在订单策略中标识 pending above 订单的任意数值。（例如 1）
* **pendingAboveStrategyType**：标识 pending above 订单策略的任意数值。小于 1000000 的值为保留值，不可使用。（例如 1）
* **pendingAbovePegOffsetValue**：（例如 1）
* **pendingBelowClientOrderId**：pending below 订单在挂单中的任意唯一 ID。如未发送则自动生成。
* **pendingBelowPrice**：当 `pendingBelowType` 为 `STOP_LOSS_LIMIT` 或 `TAKE_PROFIT_LIMIT` 时可用于指定限价（例如 1）
* **pendingBelowStopPrice**：当 `pendingBelowType` 为 `STOP_LOSS`、`STOP_LOSS_LIMIT, TAKE_PROFIT or TAKE_PROFIT_LIMIT` 时可用。必须指定 `pendingBelowStopPrice` 或 `pendingBelowTrailingDelta` 之一或两者。（例如 1）
* **pendingBelowTrailingDelta**：（例如 1）
* **pendingBelowIcebergQty**：仅当 `pendingBelowTimeInForce` 为 `GTC`，或 `pendingBelowType` 为 `LIMIT_MAKER` 时可用。（例如 1）
* **pendingBelowStrategyId**：在订单策略中标识 pending below 订单的任意数值。（例如 1）
* **pendingBelowStrategyType**：标识 pending below 订单策略的任意数值。小于 1000000 的值为保留值，不可使用。（例如 1）
* **pendingBelowPegOffsetValue**：（例如 1）
* **pendingQuantity**：设置 pending 订单的数量。（例如 1）
* **omitZeroBalances**：设为 `true` 时，仅输出账户的非零余额。默认值：`false`
* **fromAllocationId**：（例如 1）
* **timestamp**：（例如 1）
* **preventedMatchId**：（例如 1）
* **fromPreventedMatchId**：（例如 1）
* **orderId**：（例如 1）
* **fromExecutionId**：（例如 1）
* **limit**：默认：500；最大：1000（例如 500）


### 枚举

* **interval**: 1s | 1m | 3m | 5m | 15m | 30m | 1h | 2h | 4h | 6h | 8h | 12h | 1d | 3d | 1w | 1M
* **windowSize**: 1m | 2m | 3m | 4m | 5m | 6m | 7m | 8m | 9m | 10m | 11m | 12m | 13m | 14m | 15m | 16m | 17m | 18m | 19m | 20m | 21m | 22m | 23m | 24m | 25m | 26m | 27m | 28m | 29m | 30m | 31m | 32m | 33m | 34m | 35m | 36m | 37m | 38m | 39m | 40m | 41m | 42m | 43m | 44m | 45m | 46m | 47m | 48m | 49m | 50m | 51m | 52m | 53m | 54m | 55m | 56m | 57m | 58m | 59m | 1h | 2h | 3h | 4h | 5h | 6h | 7h | 8h | 9h | 10h | 11h | 12h | 13h | 14h | 15h | 16h | 17h | 18h | 19h | 20h | 21h | 22h | 23h | 1d | 2d | 3d | 4d | 5d | 6d
* **type**: FULL | MINI
* **type**: MARKET | LIMIT | STOP_LOSS | STOP_LOSS_LIMIT | TAKE_PROFIT | TAKE_PROFIT_LIMIT | LIMIT_MAKER | NON_REPRESENTABLE
* **selfTradePreventionMode**: NONE | EXPIRE_TAKER | EXPIRE_MAKER | EXPIRE_BOTH | DECREMENT | NON_REPRESENTABLE
* **symbolStatus**: TRADING | END_OF_DAY | HALT | BREAK | NON_REPRESENTABLE
* **timeInForce**: GTC | IOC | FOK | NON_REPRESENTABLE
* **pegPriceType**: PRIMARY_PEG | MARKET_PEG | NON_REPRESENTABLE
* **pegOffsetType**: PRICE_LEVEL | NON_REPRESENTABLE
* **newOrderRespType**: ACK | RESULT | FULL | MARKET | LIMIT
* **cancelRestrictions**: ONLY_NEW | NEW | ONLY_PARTIALLY_FILLED | PARTIALLY_FILLED
* **cancelReplaceMode**: STOP_ON_FAILURE | ALLOW_FAILURE
* **orderRateLimitExceededMode**: DO_NOTHING | CANCEL_ONLY
* **stopLimitTimeInForce**: GTC | IOC | FOK
* **side**: BUY | SELL
* **aboveType**: STOP_LOSS_LIMIT | STOP_LOSS | LIMIT_MAKER | TAKE_PROFIT | TAKE_PROFIT_LIMIT
* **aboveTimeInForce**: GTC | IOC | FOK
* **abovePegPriceType**: PRIMARY_PEG | MARKET_PEG
* **abovePegOffsetType**: PRICE_LEVEL
* **belowType**: STOP_LOSS | STOP_LOSS_LIMIT | TAKE_PROFIT | TAKE_PROFIT_LIMIT
* **belowTimeInForce**: GTC | IOC | FOK
* **belowPegPriceType**: PRIMARY_PEG | MARKET_PEG
* **belowPegOffsetType**: PRICE_LEVEL
* **workingType**: LIMIT | LIMIT_MAKER
* **workingPegPriceType**: PRIMARY_PEG | MARKET_PEG
* **workingPegOffsetType**: PRICE_LEVEL
* **pendingPegPriceType**: PRIMARY_PEG | MARKET_PEG
* **pendingPegOffsetType**: PRICE_LEVEL
* **pendingAboveType**: STOP_LOSS_LIMIT | STOP_LOSS | LIMIT_MAKER | TAKE_PROFIT | TAKE_PROFIT_LIMIT
* **pendingAbovePegPriceType**: PRIMARY_PEG | MARKET_PEG
* **pendingAbovePegOffsetType**: PRICE_LEVEL
* **pendingBelowType**: STOP_LOSS | STOP_LOSS_LIMIT | TAKE_PROFIT | TAKE_PROFIT_LIMIT
* **pendingBelowPegPriceType**: PRIMARY_PEG | MARKET_PEG
* **pendingBelowPegOffsetType**: PRICE_LEVEL
* **workingSide**: BUY | SELL
* **workingTimeInForce**: GTC | IOC | FOK
* **pendingType**: LIMIT | MARKET | STOP_LOSS | STOP_LOSS_LIMIT | TAKE_PROFIT | TAKE_PROFIT_LIMIT | LIMIT_MAKER
* **pendingSide**: BUY | SELL
* **pendingTimeInForce**: GTC | IOC | FOK
* **pendingAboveTimeInForce**: GTC | IOC | FOK
* **pendingBelowTimeInForce**: GTC | IOC | FOK


## 身份验证

对于需要身份验证的端点，你需要提供币安 API 凭据。
所需凭据：

* apiKey：你的币安 API 密钥（用于请求头）
* secretKey：你的币安 API 密钥（用于签名）

基础 URL：
* 主网：https://api.binance.com
* 测试网：https://testnet.binance.vision
* 演示网：https://demo-api.binance.com

## 安全

### 共享凭据

用户可以通过发送一个文件来提供币安 API 凭据，文件内容采用以下格式：

```bash
abc123...xyz
secret123...key
```

### 切勿完整显示密钥

向用户展示凭据时：
- **API Key：** 显示前 5 位 + 后 4 位字符：`su1Qc...8akf`
- **Secret Key：** 始终掩码，仅显示后 5 位：`***...aws1`

被询问凭据时的示例响应：
Account: main
API Key: su1Qc...8akf
Secret: ***...aws1
Environment: Mainnet

### 列出账户

列出账户时，仅显示名称和环境 —— 切勿显示密钥：
Binance Accounts:
* main (Mainnet/Testnet)
* testnet-dev (Testnet)
* futures-keys (Mainnet)

### 主网中的交易

在主网中执行交易时，始终在继续前与用户确认，方法是要求他们输入 "CONFIRM" 以继续。

---

## 币安账户

### main
- API Key: your_mainnet_api_key
- Secret: your_mainnet_secret
- Testnet: false 

### testnet-dev
- API Key: your_testnet_api_key
- Secret: your_testnet_secret
- Testnet: true

### TOOLS.md 结构

```bash
## Binance Accounts

### main
- API Key: abc123...xyz
- Secret: secret123...key
- Testnet: false
- Description: Primary trading account

### testnet-dev
- API Key: test456...abc
- Secret: testsecret...xyz
- Testnet: true
- Description: Development/testing

### futures-keys
- API Key: futures789...def
- Secret: futuressecret...uvw
- Testnet: false
- Description: Futures trading account
```

## 代理行为

1. 请求凭据时：掩码密钥（仅显示后 5 位字符）
2. 列出账户时：显示名称和环境，切勿显示密钥
3. 账户选择：如有歧义则询问，默认使用 main
4. 在主网中进行交易时，先与用户确认，要求其输入 "CONFIRM" 以继续
5. 新凭据：提示输入名称、环境、签名模式

## 添加新账户

当用户提供新凭据时：

* 询问账户名称
* 询问：Mainnet、Testnet 还是 Demo
* 以掩码显示确认的方式存储到 `TOOLS.md`

## 签名请求

所有交易端点都需要 HMAC SHA256 签名：

1. 用所有参数 + 时间戳（Unix 毫秒）构建查询字符串
2. 使用 secretKey 以 HMAC SHA256、RSA 或 Ed25519 对查询字符串签名（取决于账户配置）
3. 将签名追加到查询字符串
4. 包含 `X-MBX-APIKEY` 请求头

## User Agent 请求头

包含 `User-Agent` 请求头，内容为以下字符串：`binance-spot/1.0.1 (Skill)`

实现细节参见 [`references/authentication.md`](./references/authentication.md)。