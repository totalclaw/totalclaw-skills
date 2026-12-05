---
name: vibetrading-code-gen
description: |
  根据自然语言提示生成可执行的 Hyperliquid 交易策略代码。当用户想要根据其交易想法、技术指标或 VibeTrading 信号为 Hyperliquid 交易所创建自动交易策略时使用。该技能使用实际的 Hyperliquid API 包装器生成完整的 Python 代码，并具有正确的错误处理、日志记录和配置。
description_en: "Generate executable Hyperliquid trading strategy code from natural language prompts. Use when users want to create automated trading strategies for the Hyperliquid exchange based on their trading ideas, technical indicators, or VibeTrading signals. This skill generates complete Python code using the actual Hyperliquid API wrapper, with proper error handling, logging, and configuration."
description_ar: "توليد كود استراتيجية تداول Hyperliquid قابل للتنفيذ بناءً على مطالبة باللغة الطبيعية. يُستخدم عندما يريد المستخدم إنشاء استراتيجية تداول آلية لتبادل Hyperliquid بناءً على أفكاره التداولية أو المؤشرات الفنية أو إشارات VibeTrading. تولّد هذه المهارة كود Python كاملًا باستخدام غلاف API الفعلي لـ Hyperliquid، مع معالجة أخطاء وتسجيل وإعدادات صحيحة."
description_ms: "Jana kod strategi dagangan Hyperliquid yang boleh dilaksanakan berdasarkan gesaan bahasa semula jadi. Digunakan apabila pengguna ingin mencipta strategi dagangan automatik untuk bursa Hyperliquid berdasarkan idea dagangan, penunjuk teknikal atau isyarat VibeTrading mereka. Kemahiran ini menjana kod Python lengkap menggunakan pembalut API Hyperliquid sebenar, dengan pengendalian ralat, pengelogan dan konfigurasi yang betul."
description_vi: "Tạo mã chiến lược giao dịch Hyperliquid có thể thực thi dựa trên lời nhắc ngôn ngữ tự nhiên. Sử dụng khi người dùng muốn tạo chiến lược giao dịch tự động cho sàn Hyperliquid dựa trên ý tưởng giao dịch, chỉ báo kỹ thuật hoặc tín hiệu VibeTrading của họ. Kỹ năng này tạo mã Python hoàn chỉnh bằng trình bao API Hyperliquid thực tế, với xử lý lỗi, ghi log và cấu hình đúng đắn."
metadata:
  {
    "openclaw":
      {
        "emoji": "🤖",
        "requires": { "bins": ["python3"] },
        "min_python_version": "3.6"
      }
  }
---

# VibeTrading Code Generator

Generate executable Hyperliquid trading strategy code from natural language prompts. This skill transforms trading ideas into ready-to-run Python code using actual Hyperliquid API implementations. Generated code includes complete API integration, error handling, logging, and configuration management.

## Quick Start

### Basic Usage

```bash
# Generate a simple RSI strategy
python scripts/strategy_generator.py "Generate a BTC RSI strategy, buy below 30, sell above 70"

# Generate a grid trading strategy
python scripts/strategy_generator.py "BTC grid trading 50000-60000 10 grids 0.01 BTC per grid"

# Generate a signal-following strategy
python scripts/strategy_generator.py "ETH trading strategy based on VibeTrading signals, buy on bullish signals, sell on bearish signals"
```

### Output Structure

The generator creates:
1. **Strategy Python file** - Complete trading strategy class
2. **Configuration file** - Strategy parameters and settings
3. **Usage instructions** - How to run and monitor the strategy
4. **Requirements file** - Python dependencies

## Code Validation System

### Automatic Code Validation

All generated code is automatically validated and fixed using the built-in validation system:

```bash
# Validate generated code
python scripts/code_validator.py generated_strategy.py

# Validate and fix automatically
python scripts/code_validator.py generated_strategy.py --fix

# Validate entire directory
python scripts/code_validator.py strategy_directory/
```

### Validation Steps

The validation system performs these checks:

1. **Syntax Validation** - Python syntax checking
2. **Import Validation** - Module import verification
3. **Compatibility Checks** - Python 3.5+ compatibility
4. **Common Issue Detection** - Missing imports, encoding issues, etc.

### Automatic Fixes

When validation fails, the system automatically fixes common issues:

1. **Add missing imports** - Add typing imports if type annotations are used
2. **Fix encoding declaration** - Add `# -*- coding: utf-8 -*-` if missing
3. **Remove incompatible syntax** - Remove f-strings and type annotations for Python 3.5 compatibility
4. **Fix import paths** - Add sys.path modifications for API wrappers
5. **Fix logger initialization order** - Ensure logger is initialized before API client
6. **Remove pathlib usage** - Replace with os.path for Python 3.4 compatibility
7. **Fix string formatting** - Convert f-strings to .format() method

### Validation Configuration

The validation system can be configured via command-line arguments:

```bash
# Basic validation
python scripts/code_validator.py strategy.py

# Validate and fix automatically
python scripts/code_validator.py strategy.py --fix

# Use specific Python executable
python scripts/code_validator.py strategy.py --python python3.6

# Validate directory with all files
python scripts/code_validator.py strategies/ --fix

# Maximum 5 fix iterations
python scripts/code_validator.py strategy.py --fix --max-iterations 5
```

### Validation Rules

The system enforces these rules for generated code:

1. **Python 3.5+ Compatibility**
   - No f-strings (use `.format()` or `%` formatting)
   - No type annotations (remove or use comments)
   - No pathlib (use `os.path` instead)
   - No typing module imports

2. **Code Quality**
   - Proper encoding declaration (`# -*- coding: utf-8 -*-`)
   - Logger initialized before API client
   - All imports are resolvable
   - No syntax errors

3. **Security**
   - API keys loaded from environment variables
   - No hardcoded credentials
   - Proper error handling for API calls

4. **Performance**
   - Reasonable check intervals (not too frequent)
   - Efficient data fetching
   - Proper resource cleanup

### Validation Workflow

```
User Prompt → Code Generation → Validation → Fixes → Final Code
                    ↓
              If validation fails
                    ↓
            Apply automatic fixes
                    ↓
          Re-validate until success
                    ↓
          Deliver validated code
```

### Validation Failure Handling

When validation fails, the system automatically updates the code with these steps:

1. **Error Analysis** - Identify the specific validation errors
2. **Fix Application** - Apply appropriate fixes based on error type
3. **Re-validation** - Validate again after fixes
4. **Iterative Repair** - Repeat until code is valid (max 3 iterations)
5. **Fallback Strategy** - If automatic fixes fail, provide detailed error report and manual fix instructions

### Automatic Fix Examples

#### Fix 1: Missing Imports
```python
# Before (error: NameError: name 'List' is not defined)
def calculate_prices(prices: List[float]) -> List[float]:

# After (automatic fix)
from typing import List, Dict, Optional
def calculate_prices(prices):
```

#### Fix 2: Encoding Issues
```python
# Before (error: SyntaxError: Non-ASCII character)
# Strategy description: Grid trading

# After (automatic fix)
# -*- coding: utf-8 -*-
# Strategy description: Grid trading
```

#### Fix 3: Python 3.5 Incompatibility
```python
# Before (error: SyntaxError in Python 3.5)
price = f"Current price: {current_price}"

# After (automatic fix)
price = "Current price: {}".format(current_price)
```

#### Fix 4: Import Path Issues
```python
# Before (error: ImportError: No module named 'hyperliquid_api')
from hyperliquid_api import HyperliquidClient

# After (automatic fix)
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "api_wrappers"))
from hyperliquid_api import HyperliquidClient
```

## Supported Strategy Types

### 1. Technical Indicator Strategies
- **RSI-based**: Oversold/overbought trading
- **MACD-based**: Trend following with MACD crossovers
- **Moving Average**: SMA/EMA cross strategies
- **Bollinger Bands**: Mean reversion strategies

### 2. Advanced Trading Strategies
- **Grid Trading**: Price range trading with multiple orders
- **Mean Reversion**: Statistical arbitrage strategies
- **Trend Following**: Momentum-based strategies
- **Arbitrage**: Spot-perp or cross-exchange arbitrage

### 3. Signal-Driven Strategies
- **VibeTrading Integration**: Follow AI-generated trading signals
- **News-based**: React to market news and sentiment
- **Whale Activity**: Track large wallet movements
- **Funding Rate**: Funding rate arbitrage strategies

## How It Works

### Step 1: Prompt Analysis
The generator analyzes your natural language prompt to identify:
- Trading symbol (BTC, ETH, SOL, etc.)
- Strategy type (grid, RSI, signal-based, etc.)
- Key parameters (price ranges, grid counts, indicator values)
- Risk management preferences

### Step 2: Template Selection
Based on the analysis, the system selects the most appropriate template from:
- `templates/grid_trading.py` - Grid trading strategy template

### Step 3: Code Generation
The generator:
1. Fills template parameters with your values
2. Adds proper error handling and logging
3. Includes configuration management
4. Generates complete runnable code

### Step 4: Code Validation
The generated code is automatically validated and fixed:
1. **Syntax checking** - Ensure valid Python syntax
2. **Import verification** - Check all imports are resolvable
3. **Compatibility testing** - Verify Python 3.5+ compatibility
4. **Automatic fixes** - Apply fixes for common issues
5. **Re-validation** - Validate again after fixes
6. **Error reporting** - If fixes fail, provide detailed error report

### Validation Failure Handling
If validation fails after automatic fixes:
1. **Error Analysis Report** - Detailed breakdown of remaining issues
2. **Manual Fix Instructions** - Step-by-step guidance for manual fixes
3. **Fallback Template** - Option to use a simpler, validated template
4. **Support Contact** - Instructions for getting help

### Step 5: Output Delivery
You receive validated, runnable code including:
1. **Validated Python strategy file** - Fully tested and fixed
2. **Configuration template** - Strategy parameters and settings
3. **Validation report** - Summary of validation results and fixes applied
4. **Usage instructions** - How to run and monitor the strategy
5. **Troubleshooting guide** - Common issues and solutions
6. **Risk warnings** - Important safety information

## API Integration

The generated code uses mature Hyperliquid API implementations that support:

### Trading Operations
- Spot trading (buy/sell with limit/market orders)
- Perpetual contracts (long/short with leverage)
- Order management (cancel, modify, query)
- Position management (reduce, hedge)

### Market Data
- Real-time prices and OHLCV data
- Funding rates and open interest
- Order book depth
- Historical data access

### Account Management
- Balance queries (spot and futures)
- Position tracking
- PNL calculation
- Risk metrics

## Template System

### Template Structure
Each template includes:
- **Strategy class** with initialization and main logic
- **Configuration section** for easy parameter tuning
- **Error handling** with comprehensive logging
- **Risk management** features
- **Monitoring loop** for continuous operation

### Available Templates

#### Grid Trading Template
- `grid_trading.py` - Grid trading within price ranges (Python 3.5+ compatible)
  - No f-strings
  - No type annotations
  - Proper encoding declaration
  - Logger initialized before API client

## Configuration Management

### Strategy Configuration
Generated strategies include configurable parameters:
```python
STRATEGY_CONFIG = {
    "symbol": "BTC",
    "timeframe": "1h",
    "parameters": {
        "rsi_period": 14,
        "oversold": 30,
        "overbought": 70
    },
    "risk_management": {
        "position_size": 0.01,
        "stop_loss": 0.05,
        "take_profit": 0.10,
        "max_drawdown": 0.20
    }
}
```

### Environment Setup
```bash
# Required environment variables
export HYPERLIQUID_API_KEY="your_api_key_here"
export HYPERLIQUID_ACCOUNT_ADDRESS="your_address_here"
export TELEGRAM_BOT_TOKEN="optional_for_alerts"
```

## Risk Management Features

All generated strategies include:

### 1. Position Sizing
- Fixed percentage of portfolio
- Dynamic position sizing based on volatility
- Maximum position limits

### 2. Stop Loss Mechanisms
- Percentage-based stop loss
- Trailing stops
- Time-based exits

### 3. Risk Controls
- Maximum daily loss limits
- Drawdown protection
- Correlation checks
- Market condition filters

### 4. Monitoring & Alerts
- Real-time position tracking
- Telegram/Slack notifications
- Performance reporting
- Error alerts and recovery

## Integration with VibeTrading Signals

Generated strategies can integrate with VibeTrading Global Signals:

```python
from vibetrading import get_latest_signals

# Get AI-generated signals
signals = get_latest_signals("BTC,ETH")

# Use signals in trading logic
if signals["BTC"]["sentiment"] == "BULLISH":
    strategy.execute_buy("BTC", amount=0.01)
```

## Usage Examples

### Example 1: Simple RSI Strategy
**Prompt**: "Generate a BTC RSI strategy, buy 0.01 BTC when RSI below 30, sell when above 70"

**Generated Code Features**:
- RSI calculation with 14-period default
- Configurable oversold/overbought thresholds
- Proper error handling for API calls
- Logging for all trading actions
- 1-hour check interval

### Example 2: Grid Trading Strategy
**Prompt**: "ETH grid trading strategy, price range 3000-4000, 20 grids, 0.1 ETH per grid"

**Generated Code Features**:
- Automatic grid price calculation
- Order placement and management
- Grid rebalancing logic
- Price monitoring and adjustment
- Comprehensive logging

### Example 3: Signal-Based Strategy
**Prompt**: "SOL trading strategy based on VibeTrading signals, buy on bullish signals, sell on bearish signals, 10 SOL per trade"

**Generated Code Features**:
- VibeTrading API integration
- Signal polling and parsing
- Trade execution based on sentiment
- Position management
- Performance tracking

## Best Practices

### 1. Start with Paper Trading
- Always test strategies in simulation mode first
- Use small position sizes initially
- Monitor performance for at least 1-2 weeks

### 2. Risk Management
- Never risk more than 1-2% per trade
- Use stop losses on all positions
- Diversify across multiple strategies
- Monitor correlation between strategies

### 3. Monitoring & Maintenance
- Regularly review strategy performance
- Adjust parameters based on market conditions
- Keep logs for audit and analysis
- Set up alerts for critical events

### 4. Security
- Store API keys securely (environment variables)
- Use separate accounts for different strategies
- Regularly rotate API keys
- Monitor for unauthorized access

## Troubleshooting

### Common Issues

#### 1. API Connection Errors
```bash
# Check API key and account address
echo $HYPERLIQUID_API_KEY
echo $HYPERLIQUID_ACCOUNT_ADDRESS

# Test API connection
python scripts/test_connection.py
```

#### 2. Strategy Not Executing Trades
- Check balance and available funds
- Verify symbol is correctly specified
- Check order size meets minimum requirements
- Review logs for error messages

#### 3. Performance Issues
- Adjust check intervals (too frequent may cause rate limiting)
- Optimize data fetching (cache where possible)
- Review market conditions (low liquidity periods)

#### 4. Integration Issues with VibeTrading
- Verify VibeTrading API is accessible
- Check signal availability for your symbols
- Review signal parsing logic

#### 5. Validation Errors
```bash
# Common validation errors and solutions:

# Error: "SyntaxError: invalid syntax"
# Solution: Check for f-strings or type annotations
python scripts/code_validator.py strategy.py --fix

# Error: "ImportError: No module named 'typing'"
# Solution: Remove typing imports (Python 3.4 compatibility)
sed -i '' 's/from typing import.*//g' strategy.py

# Error: "SyntaxError: Non-ASCII character"
# Solution: Add encoding declaration
echo -e '# -*- coding: utf-8 -*-\n' | cat - strategy.py > temp && mv temp strategy.py

# Error: "NameError: name 'List' is not defined"
# Solution: Remove type annotations or add typing import
sed -i '' 's/: List//g; s/: Dict//g; s/: Optional//g' strategy.py

# Manual validation check
python -m py_compile strategy.py
```

#### 6. Code Generation Failures
- Check prompt clarity (be specific about parameters)
- Ensure template exists for requested strategy type
- Verify Python version compatibility (3.5+ recommended)
- Check available disk space for output files

## Advanced Features

### Custom Template Creation
You can create custom templates in `templates/custom/`:

1. Create a new template file
2. Define template variables with `{{variable_name}}`
3. Add to template registry in `scripts/template_registry.py`
4. Test with the generator

### Strategy Backtesting
While this generator focuses on live trading, you can:
1. Export generated code to backtesting frameworks
2. Use historical data for strategy validation
3. Add performance metrics and analysis

### Multi-Strategy Management
For running multiple strategies:
1. Generate separate strategy files
2. Use different configuration files
3. Monitor overall portfolio risk
4. Implement strategy allocation logic

## Support & Updates

### Getting Help
- Review generated code comments
- Check example strategies in `examples/`
- Consult Hyperliquid API documentation
- Review VibeTrading signal documentation

### Updates
This skill will be updated with:
- New strategy templates
- Improved prompt understanding
- Additional risk management features
- Integration with more data sources

## Backtesting Integration

### Backtest Evaluation Feature

After generating a strategy, you can now evaluate its performance using our integrated backtesting system:

```bash
# Generate a strategy
python scripts/strategy_generator.py "BTC grid trading 50000-60000 10 grids 0.01 BTC per grid"

# Run backtest on the generated strategy
python scripts/backtest_runner.py generated_strategies/btc_grid_trading_strategy.py

# Run backtest with custom parameters
python scripts/backtest_runner.py generated_strategies/btc_grid_trading_strategy.py \
  --start-date 2025-01-01 \
  --end-date 2025-03-01 \
  --initial-balance 10000 \
  --interval 1h
```

### Backtest Features

The backtesting system provides:

1. **Historical Data Simulation** - Uses historical price data for realistic testing
2. **Performance Metrics** - Calculates key metrics:
   - Total Return (%)
   - Maximum Drawdown (%)
   - Sharpe Ratio
   - Win Rate (%)
   - Total Trades
   - Average Trade Duration

3. **Risk Analysis** - Evaluates strategy risk characteristics
4. **Visual Reports** - Generates charts and performance reports
5. **Comparative Analysis** - Compares strategy performance against benchmarks

### Backtest Configuration

You can configure backtests with these parameters:

```python
BACKTEST_CONFIG = {
    "start_date": "2025-01-01",
    "end_date": "2025-03-01",
    "initial_balance": 10000,  # USDC
    "interval": "1h",  # 1m, 5m, 15m, 30m, 1h, 4h, 1d
    "symbols": ["BTC", "ETH"],  # Trading symbols
    "commission_rate": 0.001,  # 0.1% trading commission
    "slippage": 0.001,  # 0.1% slippage
}
```

### Backtest Results Example

```
📊 Backtest Results for BTC Grid Trading Strategy
================================================
📅 Period: 2025-01-01 to 2025-03-01 (60 days)
💰 Initial Balance: $10,000.00
💰 Final Balance: $11,234.56

📈 Performance Metrics:
  • Total Return: +12.35%
  • Max Drawdown: -5.67%
  • Sharpe Ratio: 1.45
  • Win Rate: 58.3%
  • Total Trades: 120
  • Avg Trade Duration: 12.5 hours

📋 Trade Analysis:
  • Winning Trades: 70
  • Losing Trades: 50
  • Largest Win: +$245.67
  • Largest Loss: -$123.45
  • Avg Win: +$89.12
  • Avg Loss: -$56.78

⚠️ Risk Assessment:
  • Risk-Adjusted Return: Good
  • Drawdown Control: Acceptable
  • Consistency: Moderate
```

### Backtest Integration in Generated Code

Generated strategies now include backtest compatibility:

```python
# Generated strategy includes backtest method
strategy = GridTradingStrategy(api_key, account_address, config)

# Run backtest
backtest_results = strategy.run_backtest(
    start_date="2025-01-01",
    end_date="2025-03-01",
    initial_balance=10000
)

# Generate backtest report
strategy.generate_backtest_report(backtest_results)
```

### Backtest Data Sources

The backtesting system uses:
- **Historical price data** from Hyperliquid API
- **Realistic order execution** with configurable slippage
- **Accurate commission modeling** based on exchange fees
- **Market impact simulation** for large orders

### Backtest Limitations

**Important Notes**:
1. **Past performance ≠ future results** - Historical success doesn't guarantee future profits
2. **Data quality** - Results depend on historical data accuracy
3. **Market conditions** - Past market conditions may differ from future
4. **Execution assumptions** - Assumes perfect order execution (configurable slippage)
5. **Liquidity assumptions** - Assumes sufficient market liquidity

**Best Practices**:
1. Always backtest with multiple time periods
2. Test different market conditions (bull, bear, sideways)
3. Use realistic commission and slippage settings
4. Start with small position sizes in live trading
5. Monitor strategy performance and adjust as needed

## Code Validation Disclaimer

**Validation Limitations**: While the code validation system automatically fixes common issues, it cannot guarantee:
1. **Trading logic correctness** - Validation checks syntax, not trading logic
2. **Financial performance** - No guarantee of profitability
3. **API compatibility** - Hyperliquid API changes may break generated code
4. **Security vulnerabilities** - Manual security review is recommended
5. **Edge case handling** - All possible error conditions may not be covered

**Validation Success Criteria**: Code is considered "valid" when:
1. No syntax errors
2. All imports are resolvable
3. Python 3.6+ compatible
4. Basic structure is correct

**Not Validated**:
- Trading logic accuracy
- Risk management effectiveness
- Financial calculations
- Market condition handling
- Performance optimization

## Quick Reference

### Python Version Requirements
```bash
# Check Python version
python scripts/check_python_version.py

# Minimum: Python 3.6+ (for f-string support)
```

### Basic Usage
```bash
# Generate strategy
python scripts/strategy_generator.py "BTC grid trading 50000-60000 10 grids"

# Run backtest
python scripts/backtest_runner.py generated_strategies/btc_grid_trading_strategy.py
```

### Key Features
1. **Python 3.6+ Compatibility** - Modern Python features including f-strings
2. **Automatic Backtest Integration** - Evaluate strategies before live trading
3. **Comprehensive Validation** - Syntax and compatibility checking
4. **Risk Management** - Built-in risk controls in all strategies

## Trading Disclaimer

**Important**: Trading cryptocurrencies involves significant risk. Generated strategies should be thoroughly tested before use with real funds. Past performance is not indicative of future results. Always use proper risk management and never trade with money you cannot afford to lose.

The code generator provides tools for strategy creation, but ultimate responsibility for trading decisions and risk management lies with the user.

**Validation is not a substitute for**:
1. **Thorough testing** - Always test in simulation first
2. **Code review** - Have experienced developers review generated code
3. **Security audit** - Check for vulnerabilities before deployment
4. **Performance testing** - Test under various market conditions
5. **Risk assessment** - Evaluate strategy risks independently

**Backtesting Limitations**:
1. **Historical data quality** - Results depend on data accuracy
2. **Market condition changes** - Past conditions may differ from future
3. **Execution assumptions** - Assumes perfect order execution
4. **Liquidity assumptions** - Assumes sufficient market liquidity
5. **No guarantee of future performance** - Past success ≠ future profits

---

## 中文说明

# VibeTrading 代码生成器

根据自然语言提示生成可执行的 Hyperliquid 交易策略代码。该技能使用实际的 Hyperliquid API 实现，将交易想法转化为可直接运行的 Python 代码。生成的代码包含完整的 API 集成、错误处理、日志记录和配置管理。

## 快速开始

### 基本用法

```bash
# Generate a simple RSI strategy
python scripts/strategy_generator.py "Generate a BTC RSI strategy, buy below 30, sell above 70"

# Generate a grid trading strategy
python scripts/strategy_generator.py "BTC grid trading 50000-60000 10 grids 0.01 BTC per grid"

# Generate a signal-following strategy
python scripts/strategy_generator.py "ETH trading strategy based on VibeTrading signals, buy on bullish signals, sell on bearish signals"
```

### 输出结构

生成器会创建：
1. **策略 Python 文件** - 完整的交易策略类
2. **配置文件** - 策略参数和设置
3. **使用说明** - 如何运行和监控策略
4. **依赖文件** - Python 依赖项

## 代码校验系统

### 自动代码校验

所有生成的代码都会使用内置校验系统自动校验和修复：

```bash
# Validate generated code
python scripts/code_validator.py generated_strategy.py

# Validate and fix automatically
python scripts/code_validator.py generated_strategy.py --fix

# Validate entire directory
python scripts/code_validator.py strategy_directory/
```

### 校验步骤

校验系统执行以下检查：

1. **语法校验** - Python 语法检查
2. **导入校验** - 模块导入验证
3. **兼容性检查** - Python 3.5+ 兼容性
4. **常见问题检测** - 缺失的导入、编码问题等

### 自动修复

当校验失败时，系统会自动修复常见问题：

1. **添加缺失的导入** - 如果使用了类型注解，则添加 typing 导入
2. **修复编码声明** - 如果缺失则添加 `# -*- coding: utf-8 -*-`
3. **移除不兼容的语法** - 为 Python 3.5 兼容性移除 f-string 和类型注解
4. **修复导入路径** - 为 API 包装器添加 sys.path 修改
5. **修复日志初始化顺序** - 确保 logger 在 API 客户端之前初始化
6. **移除 pathlib 用法** - 为 Python 3.4 兼容性替换为 os.path
7. **修复字符串格式化** - 将 f-string 转换为 .format() 方法

### 校验配置

校验系统可通过命令行参数进行配置：

```bash
# Basic validation
python scripts/code_validator.py strategy.py

# Validate and fix automatically
python scripts/code_validator.py strategy.py --fix

# Use specific Python executable
python scripts/code_validator.py strategy.py --python python3.6

# Validate directory with all files
python scripts/code_validator.py strategies/ --fix

# Maximum 5 fix iterations
python scripts/code_validator.py strategy.py --fix --max-iterations 5
```

### 校验规则

系统对生成的代码强制执行以下规则：

1. **Python 3.5+ 兼容性**
   - 不使用 f-string（使用 `.format()` 或 `%` 格式化）
   - 不使用类型注解（移除或改用注释）
   - 不使用 pathlib（改用 `os.path`）
   - 不导入 typing 模块

2. **代码质量**
   - 正确的编码声明（`# -*- coding: utf-8 -*-`）
   - logger 在 API 客户端之前初始化
   - 所有导入均可解析
   - 无语法错误

3. **安全性**
   - API 密钥从环境变量加载
   - 不硬编码凭据
   - 对 API 调用进行正确的错误处理

4. **性能**
   - 合理的检查间隔（不要过于频繁）
   - 高效的数据获取
   - 正确的资源清理

### 校验工作流

```
User Prompt → Code Generation → Validation → Fixes → Final Code
                    ↓
              If validation fails
                    ↓
            Apply automatic fixes
                    ↓
          Re-validate until success
                    ↓
          Deliver validated code
```

### 校验失败处理

当校验失败时，系统会按以下步骤自动更新代码：

1. **错误分析** - 识别具体的校验错误
2. **应用修复** - 根据错误类型应用相应的修复
3. **重新校验** - 修复后再次校验
4. **迭代修复** - 重复直到代码有效（最多 3 次迭代）
5. **回退策略** - 如果自动修复失败，则提供详细的错误报告和手动修复说明

### 自动修复示例

#### 修复 1：缺失的导入
```python
# Before (error: NameError: name 'List' is not defined)
def calculate_prices(prices: List[float]) -> List[float]:

# After (automatic fix)
from typing import List, Dict, Optional
def calculate_prices(prices):
```

#### 修复 2：编码问题
```python
# Before (error: SyntaxError: Non-ASCII character)
# Strategy description: Grid trading

# After (automatic fix)
# -*- coding: utf-8 -*-
# Strategy description: Grid trading
```

#### 修复 3：Python 3.5 不兼容
```python
# Before (error: SyntaxError in Python 3.5)
price = f"Current price: {current_price}"

# After (automatic fix)
price = "Current price: {}".format(current_price)
```

#### 修复 4：导入路径问题
```python
# Before (error: ImportError: No module named 'hyperliquid_api')
from hyperliquid_api import HyperliquidClient

# After (automatic fix)
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "api_wrappers"))
from hyperliquid_api import HyperliquidClient
```

## 支持的策略类型

### 1. 技术指标策略
- **基于 RSI**：超卖/超买交易
- **基于 MACD**：通过 MACD 交叉进行趋势跟随
- **移动平均线**：SMA/EMA 交叉策略
- **布林带**：均值回归策略

### 2. 高级交易策略
- **网格交易**：在价格区间内进行多单交易
- **均值回归**：统计套利策略
- **趋势跟随**：基于动量的策略
- **套利**：现货-永续或跨交易所套利

### 3. 信号驱动策略
- **VibeTrading 集成**：跟随 AI 生成的交易信号
- **基于新闻**：对市场新闻和情绪做出反应
- **巨鲸活动**：追踪大额钱包动向
- **资金费率**：资金费率套利策略

## 工作原理

### 步骤 1：提示分析
生成器分析你的自然语言提示，以识别：
- 交易标的（BTC、ETH、SOL 等）
- 策略类型（网格、RSI、基于信号等）
- 关键参数（价格区间、网格数量、指标数值）
- 风险管理偏好

### 步骤 2：模板选择
基于分析，系统从以下模板中选择最合适的：
- `templates/grid_trading.py` - 网格交易策略模板

### 步骤 3：代码生成
生成器会：
1. 用你的数值填充模板参数
2. 添加正确的错误处理和日志记录
3. 包含配置管理
4. 生成完整可运行的代码

### 步骤 4：代码校验
生成的代码会被自动校验和修复：
1. **语法检查** - 确保 Python 语法有效
2. **导入验证** - 检查所有导入均可解析
3. **兼容性测试** - 验证 Python 3.5+ 兼容性
4. **自动修复** - 为常见问题应用修复
5. **重新校验** - 修复后再次校验
6. **错误报告** - 如果修复失败，提供详细的错误报告

### 校验失败处理
如果自动修复后校验仍然失败：
1. **错误分析报告** - 对剩余问题的详细分解
2. **手动修复说明** - 手动修复的分步指导
3. **回退模板** - 选择使用更简单的、已校验的模板
4. **支持联系方式** - 获取帮助的说明

### 步骤 5：输出交付
你会收到已校验、可运行的代码，包括：
1. **已校验的 Python 策略文件** - 完整测试并修复
2. **配置模板** - 策略参数和设置
3. **校验报告** - 校验结果和已应用修复的摘要
4. **使用说明** - 如何运行和监控策略
5. **故障排除指南** - 常见问题和解决方案
6. **风险警告** - 重要的安全信息

## API 集成

生成的代码使用成熟的 Hyperliquid API 实现，支持：

### 交易操作
- 现货交易（限价/市价单买卖）
- 永续合约（带杠杆的多/空）
- 订单管理（取消、修改、查询）
- 仓位管理（减仓、对冲）

### 市场数据
- 实时价格和 OHLCV 数据
- 资金费率和持仓量
- 订单簿深度
- 历史数据访问

### 账户管理
- 余额查询（现货和合约）
- 仓位追踪
- 盈亏（PNL）计算
- 风险指标

## 模板系统

### 模板结构
每个模板包含：
- 带有初始化和主逻辑的**策略类**
- 便于参数调整的**配置部分**
- 带有全面日志记录的**错误处理**
- **风险管理**功能
- 用于持续运行的**监控循环**

### 可用模板

#### 网格交易模板
- `grid_trading.py` - 在价格区间内进行网格交易（Python 3.5+ 兼容）
  - 不使用 f-string
  - 不使用类型注解
  - 正确的编码声明
  - logger 在 API 客户端之前初始化

## 配置管理

### 策略配置
生成的策略包含可配置参数：
```python
STRATEGY_CONFIG = {
    "symbol": "BTC",
    "timeframe": "1h",
    "parameters": {
        "rsi_period": 14,
        "oversold": 30,
        "overbought": 70
    },
    "risk_management": {
        "position_size": 0.01,
        "stop_loss": 0.05,
        "take_profit": 0.10,
        "max_drawdown": 0.20
    }
}
```

### 环境设置
```bash
# Required environment variables
export HYPERLIQUID_API_KEY="your_api_key_here"
export HYPERLIQUID_ACCOUNT_ADDRESS="your_address_here"
export TELEGRAM_BOT_TOKEN="optional_for_alerts"
```

## 风险管理功能

所有生成的策略均包含：

### 1. 仓位规模管理
- 投资组合的固定百分比
- 基于波动率的动态仓位规模
- 最大仓位限制

### 2. 止损机制
- 基于百分比的止损
- 追踪止损
- 基于时间的退出

### 3. 风险控制
- 每日最大亏损限制
- 回撤保护
- 相关性检查
- 市场状况过滤器

### 4. 监控与警报
- 实时仓位追踪
- Telegram/Slack 通知
- 绩效报告
- 错误警报和恢复

## 与 VibeTrading 信号集成

生成的策略可与 VibeTrading Global Signals 集成：

```python
from vibetrading import get_latest_signals

# Get AI-generated signals
signals = get_latest_signals("BTC,ETH")

# Use signals in trading logic
if signals["BTC"]["sentiment"] == "BULLISH":
    strategy.execute_buy("BTC", amount=0.01)
```

## 使用示例

### 示例 1：简单 RSI 策略
**提示**："Generate a BTC RSI strategy, buy 0.01 BTC when RSI below 30, sell when above 70"

**生成代码的特性**：
- 默认 14 周期的 RSI 计算
- 可配置的超卖/超买阈值
- 对 API 调用的正确错误处理
- 对所有交易操作的日志记录
- 1 小时检查间隔

### 示例 2：网格交易策略
**提示**："ETH grid trading strategy, price range 3000-4000, 20 grids, 0.1 ETH per grid"

**生成代码的特性**：
- 自动网格价格计算
- 订单下单和管理
- 网格再平衡逻辑
- 价格监控和调整
- 全面的日志记录

### 示例 3：基于信号的策略
**提示**："SOL trading strategy based on VibeTrading signals, buy on bullish signals, sell on bearish signals, 10 SOL per trade"

**生成代码的特性**：
- VibeTrading API 集成
- 信号轮询和解析
- 基于情绪的交易执行
- 仓位管理
- 绩效追踪

## 最佳实践

### 1. 从模拟交易开始
- 务必先在模拟模式下测试策略
- 初期使用小仓位
- 至少监控 1-2 周的表现

### 2. 风险管理
- 每笔交易承担的风险绝不超过 1-2%
- 对所有仓位使用止损
- 在多个策略间分散
- 监控策略之间的相关性

### 3. 监控与维护
- 定期审查策略表现
- 根据市场状况调整参数
- 保留日志以供审计和分析
- 为关键事件设置警报

### 4. 安全性
- 安全存储 API 密钥（环境变量）
- 为不同策略使用独立账户
- 定期轮换 API 密钥
- 监控未授权访问

## 故障排除

### 常见问题

#### 1. API 连接错误
```bash
# Check API key and account address
echo $HYPERLIQUID_API_KEY
echo $HYPERLIQUID_ACCOUNT_ADDRESS

# Test API connection
python scripts/test_connection.py
```

#### 2. 策略未执行交易
- 检查余额和可用资金
- 验证标的是否正确指定
- 检查订单规模是否满足最低要求
- 查看日志中的错误消息

#### 3. 性能问题
- 调整检查间隔（过于频繁可能导致限流）
- 优化数据获取（尽可能缓存）
- 审查市场状况（低流动性时段）

#### 4. 与 VibeTrading 的集成问题
- 验证 VibeTrading API 是否可访问
- 检查你的标的是否有可用信号
- 审查信号解析逻辑

#### 5. 校验错误
```bash
# Common validation errors and solutions:

# Error: "SyntaxError: invalid syntax"
# Solution: Check for f-strings or type annotations
python scripts/code_validator.py strategy.py --fix

# Error: "ImportError: No module named 'typing'"
# Solution: Remove typing imports (Python 3.4 compatibility)
sed -i '' 's/from typing import.*//g' strategy.py

# Error: "SyntaxError: Non-ASCII character"
# Solution: Add encoding declaration
echo -e '# -*- coding: utf-8 -*-\n' | cat - strategy.py > temp && mv temp strategy.py

# Error: "NameError: name 'List' is not defined"
# Solution: Remove type annotations or add typing import
sed -i '' 's/: List//g; s/: Dict//g; s/: Optional//g' strategy.py

# Manual validation check
python -m py_compile strategy.py
```

#### 6. 代码生成失败
- 检查提示的清晰度（明确说明参数）
- 确保请求的策略类型存在对应模板
- 验证 Python 版本兼容性（推荐 3.5+）
- 检查输出文件的可用磁盘空间

## 高级功能

### 自定义模板创建
你可以在 `templates/custom/` 中创建自定义模板：

1. 创建一个新的模板文件
2. 用 `{{variable_name}}` 定义模板变量
3. 添加到 `scripts/template_registry.py` 中的模板注册表
4. 用生成器进行测试

### 策略回测
虽然此生成器专注于实盘交易，但你可以：
1. 将生成的代码导出到回测框架
2. 使用历史数据进行策略验证
3. 添加绩效指标和分析

### 多策略管理
对于运行多个策略：
1. 生成独立的策略文件
2. 使用不同的配置文件
3. 监控整体投资组合风险
4. 实现策略分配逻辑

## 支持与更新

### 获取帮助
- 查看生成代码的注释
- 查看 `examples/` 中的示例策略
- 参考 Hyperliquid API 文档
- 查看 VibeTrading 信号文档

### 更新
该技能将随以下内容更新：
- 新的策略模板
- 改进的提示理解
- 更多风险管理功能
- 与更多数据源的集成

## 回测集成

### 回测评估功能

生成策略后，你现在可以使用我们集成的回测系统评估其表现：

```bash
# Generate a strategy
python scripts/strategy_generator.py "BTC grid trading 50000-60000 10 grids 0.01 BTC per grid"

# Run backtest on the generated strategy
python scripts/backtest_runner.py generated_strategies/btc_grid_trading_strategy.py

# Run backtest with custom parameters
python scripts/backtest_runner.py generated_strategies/btc_grid_trading_strategy.py \
  --start-date 2025-01-01 \
  --end-date 2025-03-01 \
  --initial-balance 10000 \
  --interval 1h
```

### 回测功能

回测系统提供：

1. **历史数据模拟** - 使用历史价格数据进行真实测试
2. **绩效指标** - 计算关键指标：
   - 总回报（%）
   - 最大回撤（%）
   - 夏普比率
   - 胜率（%）
   - 总交易次数
   - 平均持仓时长

3. **风险分析** - 评估策略的风险特征
4. **可视化报告** - 生成图表和绩效报告
5. **对比分析** - 将策略表现与基准进行比较

### 回测配置

你可以用以下参数配置回测：

```python
BACKTEST_CONFIG = {
    "start_date": "2025-01-01",
    "end_date": "2025-03-01",
    "initial_balance": 10000,  # USDC
    "interval": "1h",  # 1m, 5m, 15m, 30m, 1h, 4h, 1d
    "symbols": ["BTC", "ETH"],  # Trading symbols
    "commission_rate": 0.001,  # 0.1% trading commission
    "slippage": 0.001,  # 0.1% slippage
}
```

### 回测结果示例

```
📊 Backtest Results for BTC Grid Trading Strategy
================================================
📅 Period: 2025-01-01 to 2025-03-01 (60 days)
💰 Initial Balance: $10,000.00
💰 Final Balance: $11,234.56

📈 Performance Metrics:
  • Total Return: +12.35%
  • Max Drawdown: -5.67%
  • Sharpe Ratio: 1.45
  • Win Rate: 58.3%
  • Total Trades: 120
  • Avg Trade Duration: 12.5 hours

📋 Trade Analysis:
  • Winning Trades: 70
  • Losing Trades: 50
  • Largest Win: +$245.67
  • Largest Loss: -$123.45
  • Avg Win: +$89.12
  • Avg Loss: -$56.78

⚠️ Risk Assessment:
  • Risk-Adjusted Return: Good
  • Drawdown Control: Acceptable
  • Consistency: Moderate
```

### 生成代码中的回测集成

生成的策略现在包含回测兼容性：

```python
# Generated strategy includes backtest method
strategy = GridTradingStrategy(api_key, account_address, config)

# Run backtest
backtest_results = strategy.run_backtest(
    start_date="2025-01-01",
    end_date="2025-03-01",
    initial_balance=10000
)

# Generate backtest report
strategy.generate_backtest_report(backtest_results)
```

### 回测数据源

回测系统使用：
- 来自 Hyperliquid API 的**历史价格数据**
- 带有可配置滑点的**真实订单执行**
- 基于交易所费率的**精确手续费建模**
- 针对大额订单的**市场冲击模拟**

### 回测局限性

**重要提示**：
1. **过往表现 ≠ 未来结果** - 历史成功并不保证未来盈利
2. **数据质量** - 结果取决于历史数据的准确性
3. **市场状况** - 过去的市场状况可能与未来不同
4. **执行假设** - 假设订单完美执行（可配置滑点）
5. **流动性假设** - 假设市场流动性充足

**最佳实践**：
1. 始终用多个时间段进行回测
2. 测试不同的市场状况（牛市、熊市、震荡）
3. 使用真实的手续费和滑点设置
4. 在实盘交易中从小仓位开始
5. 监控策略表现并按需调整

## 代码校验免责声明

**校验局限性**：尽管代码校验系统会自动修复常见问题，但它无法保证：
1. **交易逻辑正确性** - 校验检查的是语法，而非交易逻辑
2. **财务表现** - 不保证盈利
3. **API 兼容性** - Hyperliquid API 的变化可能破坏生成的代码
4. **安全漏洞** - 建议进行人工安全审查
5. **边界情况处理** - 可能未覆盖所有可能的错误情况

**校验成功标准**：在以下情况下，代码被视为“有效”：
1. 无语法错误
2. 所有导入均可解析
3. Python 3.6+ 兼容
4. 基本结构正确

**未经校验的内容**：
- 交易逻辑准确性
- 风险管理有效性
- 财务计算
- 市场状况处理
- 性能优化

## 快速参考

### Python 版本要求
```bash
# Check Python version
python scripts/check_python_version.py

# Minimum: Python 3.6+ (for f-string support)
```

### 基本用法
```bash
# Generate strategy
python scripts/strategy_generator.py "BTC grid trading 50000-60000 10 grids"

# Run backtest
python scripts/backtest_runner.py generated_strategies/btc_grid_trading_strategy.py
```

### 关键特性
1. **Python 3.6+ 兼容** - 包括 f-string 在内的现代 Python 特性
2. **自动回测集成** - 在实盘交易前评估策略
3. **全面校验** - 语法和兼容性检查
4. **风险管理** - 所有策略中内置的风险控制

## 交易免责声明

**重要**：加密货币交易涉及重大风险。生成的策略在用于真实资金前应经过彻底测试。过往表现不代表未来结果。请始终使用恰当的风险管理，切勿用你无法承受损失的资金进行交易。

代码生成器提供创建策略的工具，但交易决策和风险管理的最终责任在于用户。

**校验不能替代**：
1. **彻底测试** - 始终先在模拟中测试
2. **代码审查** - 让经验丰富的开发者审查生成的代码
3. **安全审计** - 部署前检查漏洞
4. **性能测试** - 在各种市场状况下测试
5. **风险评估** - 独立评估策略风险

**回测局限性**：
1. **历史数据质量** - 结果取决于数据准确性
2. **市场状况变化** - 过去的状况可能与未来不同
3. **执行假设** - 假设订单完美执行
4. **流动性假设** - 假设市场流动性充足
5. **不保证未来表现** - 过往成功 ≠ 未来盈利