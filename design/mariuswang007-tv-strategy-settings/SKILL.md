---
name: tv-strategy-settings
description: |
  在当前图表页面上打开并修改TradingView策略设置。使用时机：用户想要更改策略参数、调整止损/止盈/周期/金额等输入、修改初始资本/佣金/滑点等策略属性，或调整 TradingView 上的任何策略设置。支持自然语言（例如“把止损改成2%”）和精确的参数名称。不适合：创建新策略、编写 Pine 脚本代码或绘制图表。
description_en: >-
  Open and modify TradingView strategy settings on the current chart page. Use when: the user wants to change strategy parameters, adjust inputs like stop loss/take profit/period/amount, modify strategy properties like initial capital/commission/slippage, or adjust any strategy setting on TradingView. Supports natural language (e.g., "change the stop loss to 2%") and exact parameter names. Not for: creating new strategies, writing Pine script code, or drawing charts.
description_ar: >-
  افتح وعدّل إعدادات استراتيجية TradingView على صفحة المخطط الحالية. وقت الاستخدام: عندما يريد المستخدم تغيير معاملات الاستراتيجية، أو ضبط مدخلات مثل وقف الخسارة/جني الأرباح/الفترة/المبلغ، أو تعديل خصائص الاستراتيجية مثل رأس المال الأولي/العمولة/الانزلاق، أو ضبط أي إعداد استراتيجية على TradingView. يدعم اللغة الطبيعية (مثل "غيّر وقف الخسارة إلى 2%") وأسماء المعاملات الدقيقة. لا يصلح لـ: إنشاء استراتيجيات جديدة، أو كتابة كود Pine، أو رسم المخططات.
description_ms: >-
  Buka dan ubah suai Tetapan strategi TradingView pada halaman carta semasa. Bila untuk guna: pengguna ingin menukar parameter strategi, melaraskan input seperti henti rugi/ambil untung/kitaran/jumlah, mengubah sifat strategi seperti modal awal/komisen/slip, atau melaraskan mana-mana Tetapan strategi pada TradingView. Menyokong bahasa semula jadi (contohnya "tukar henti rugi kepada 2%") dan nama parameter tepat. Tidak sesuai untuk: mencipta strategi baharu, menulis kod skrip Pine atau melukis carta.
description_vi: >-
  Mở và sửa Cài đặt chiến lược TradingView trên trang biểu đồ hiện tại. Khi dùng: người dùng muốn thay đổi tham số chiến lược, điều chỉnh đầu vào như dừng lỗ/chốt lời/chu kỳ/số tiền, sửa thuộc tính chiến lược như vốn ban đầu/hoa hồng/trượt giá, hoặc điều chỉnh bất kỳ Cài đặt chiến lược nào trên TradingView. Hỗ trợ ngôn ngữ tự nhiên (ví dụ "đổi dừng lỗ thành 2%") và tên tham số chính xác. Không phù hợp: tạo chiến lược mới, viết mã script Pine hoặc vẽ biểu đồ.

---

# TradingView Strategy Settings

Modify strategy parameters on an already-open TradingView chart page via browser automation.

## Prerequisites

- TradingView chart page must be open in the managed browser with a strategy loaded
- Use `BrowserTool` with action `tabs` to find the TradingView tab first

## Core Workflow

### 1. Locate the TradingView Tab

```
BrowserTool action=tabs
```

Find the tab with "TradingView" in the title. If multiple tabs match, pick the one with a chart URL (`tradingview.com/chart/`). Focus it:

```
BrowserTool action=focus tabId=<id>
```

### 2. Take Page Snapshot

```
BrowserTool action=snapshot format=ai
```

Identify the strategy panel at the bottom of the chart. Look for the strategy name in the "Strategy Tester" panel area.

### 3. Open Strategy Settings Dialog

The settings gear icon is located near the strategy name in the Strategy Tester panel header, or on the strategy overlay on the chart itself. Locate it via the snapshot and click:

```
BrowserTool action=click ref=<gear-icon-ref>
```

**Alternative approaches if gear icon is not visible:**

- Double-click the strategy name on the chart overlay
- Right-click the strategy name → select "Settings..."
- Look for a "⚙" or settings icon adjacent to the strategy title in the Strategy Tester tab header

Wait for the dialog to appear:

```
BrowserTool action=wait type=text text="Inputs" timeout=5000
```

### 4. Navigate to the Correct Tab

The settings dialog has tabs: **Inputs**, **Properties**, **Style**, **Visibility**.

- **Inputs** tab: User-defined parameters (`input.*()` in Pine Script) — stop-loss, take-profit, period lengths, thresholds, etc.
- **Properties** tab: Strategy engine settings — initial capital, currency, order size, pyramiding, commission, slippage, margin, date range.
- **Style** tab: Visual appearance.
- **Visibility** tab: Timeframe visibility.

**Parameter routing:**

| User says | Target tab |
|-----------|------------|
| 止损 / stop loss / take profit / 周期 / period / length / threshold / amount | Inputs |
| 初始资金 / initial capital / commission / 手续费 / slippage / 滑点 / pyramiding / 加仓 / order size / margin | Properties |
| 颜色 / color / line width / plot style | Style |

Click the appropriate tab:

```
BrowserTool action=click ref=<tab-ref>
```

### 5. Snapshot the Settings Panel

```
BrowserTool action=snapshot format=ai
```

This reveals all parameter names and their current values. The dialog content is organized by groups with input fields (number inputs, checkboxes, dropdowns, color pickers).

### 6. Locate the Target Parameter

**For exact parameter names:** Match directly against input labels in the snapshot.

**For natural language:** Map the user's description to the closest matching label. Common mappings:

| Natural language (zh/en) | Likely parameter labels |
|--------------------------|----------------------|
| 止损 / stop loss | Stop Loss, SL, Stop Loss % |
| 止盈 / take profit | Take Profit, TP, Take Profit % |
| 周期 / period / length | Length, Period, Lookback |
| 初始资金 / initial capital | Initial Capital |
| 手续费 / commission | Commission |
| 滑点 / slippage | Slippage |
| 加仓 / pyramiding | Pyramiding |
| 订单大小 / order size | Order Size |

If ambiguous, take a snapshot and present the available parameters to the user for confirmation before modifying.

### 7. Modify the Parameter Value

For number/text inputs — triple-click to select all, then type new value:

```
BrowserTool action=click ref=<input-ref> clickCount=3
BrowserTool action=type ref=<input-ref> text="<new-value>"
```

For checkboxes:

```
BrowserTool action=click ref=<checkbox-ref>
```

For dropdowns — click to open, then click the desired option:

```
BrowserTool action=click ref=<dropdown-ref>
BrowserTool action=snapshot format=ai
BrowserTool action=click ref=<option-ref>
```

### 8. Apply Changes

Click the "Ok" or "确定" button to apply and close the dialog:

```
BrowserTool action=click ref=<ok-button-ref>
```

Or click "Apply" / "应用" to apply without closing (useful for batch changes).

### 9. Verify

Take a snapshot or screenshot to confirm the strategy has recalculated with the new parameters:

```
BrowserTool action=screenshot
```

## Batch Modifications

When the user requests multiple parameter changes at once:

1. Open settings dialog once
2. Modify each parameter sequentially (re-snapshot between changes if the dialog layout shifts)
3. Click "Ok" once at the end

## Error Handling

- **Dialog not opening**: Try double-clicking the strategy name on chart, or use keyboard shortcut
- **Parameter not found**: Snapshot the full Inputs/Properties tabs and present available parameters to the user
- **Value rejected**: TradingView may enforce min/max ranges — report the constraint to the user
- **Page loading**: Use `wait type=networkidle` if the chart is still loading

## Language Notes

- TradingView UI language depends on user settings — parameter labels may be in English or Chinese
- Always match against the actual labels shown in the snapshot, not assumed names
- The dialog buttons may show as "Ok"/"Cancel" or "确定"/"取消"
