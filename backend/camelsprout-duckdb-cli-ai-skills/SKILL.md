---
name: duckdb-en
description: |
  DuckDB CLI 专家，用于 SQL 分析、数据处理和文件转换。用于 SQL 查询、CSV/Parquet/JSON 分析、数据库查询或数据转换。在“duckdb”、“sql”、“查询”、“数据分析”、“parquet”、“转换数据”上触发。
description_en: >-
  DuckDB CLI expert for SQL analytics, data processing, and file conversion. Use for SQL queries, CSV/Parquet/JSON analysis, database queries, or data transformation. Triggers on "duckdb", "sql", "query", "data analysis", "parquet", "transform data".
description_ar: >-
  خبير DuckDB CLI لتحليل SQL ومعالجة البيانات وتحويل الملفات. يُستخدم لاستعلامات SQL وتحليل CSV/Parquet/JSON واستعلامات قواعد البيانات أو تحويل البيانات. يُشغَّل عند "duckdb" أو "sql" أو "استعلام" أو "تحليل البيانات" أو "parquet" أو "تحويل البيانات".
description_ms: >-
  CLI DuckDB Pakar, untuk analisis SQL, pemprosesan data dan penukaran fail. Untuk pertanyaan SQL, analisis CSV/Parquet/JSON, pertanyaan pangkalan data atau penukaran data. Dicetuskan pada "duckdb", "sql", "pertanyaan", "analisis data", "parquet", "tukar data".
description_vi: >-
  DuckDB CLI Chuyên gia cho phân tích SQL, xử lý dữ liệu và chuyển đổi tệp. Dùng cho truy vấn SQL, phân tích CSV/Parquet/JSON, truy vấn cơ sở dữ liệu hoặc chuyển đổi dữ liệu. Kích hoạt trên "duckdb", "sql", "truy vấn", "phân tích dữ liệu", "parquet", "chuyển đổi dữ liệu".

---

# DuckDB CLI Specialist

Helps with data analysis, SQL queries and file conversion via DuckDB CLI.

## Quick Start

### Read data files directly with SQL
```bash
# CSV
duckdb -c "SELECT * FROM 'data.csv' LIMIT 10"

# Parquet
duckdb -c "SELECT * FROM 'data.parquet'"

# Multiple files with glob
duckdb -c "SELECT * FROM read_parquet('logs/*.parquet')"

# JSON
duckdb -c "SELECT * FROM read_json_auto('data.json')"
```

### Open persistent databases
```bash
# Create/open database
duckdb my_database.duckdb

# Read-only mode
duckdb -readonly existing.duckdb
```

## Command Line Arguments

### Output formats (as flags)
| Flag | Format |
|------|--------|
| `-csv` | Comma-separated |
| `-json` | JSON array |
| `-table` | ASCII table |
| `-markdown` | Markdown table |
| `-html` | HTML table |
| `-line` | One value per line |

### Execution arguments
| Argument | Description |
|----------|-------------|
| `-c COMMAND` | Run SQL and exit |
| `-f FILENAME` | Run script from file |
| `-init FILE` | Use alternative to ~/.duckdbrc |
| `-readonly` | Open in read-only mode |
| `-echo` | Show commands before execution |
| `-bail` | Stop on first error |
| `-header` / `-noheader` | Show/hide column headers |
| `-nullvalue TEXT` | Text for NULL values |
| `-separator SEP` | Column separator |

## Data Conversion

### CSV to Parquet
```bash
duckdb -c "COPY (SELECT * FROM 'input.csv') TO 'output.parquet' (FORMAT PARQUET)"
```

### Parquet to CSV
```bash
duckdb -c "COPY (SELECT * FROM 'input.parquet') TO 'output.csv' (HEADER, DELIMITER ',')"
```

### JSON to Parquet
```bash
duckdb -c "COPY (SELECT * FROM read_json_auto('input.json')) TO 'output.parquet' (FORMAT PARQUET)"
```

### Convert with filtering
```bash
duckdb -c "COPY (SELECT * FROM 'data.csv' WHERE amount > 1000) TO 'filtered.parquet' (FORMAT PARQUET)"
```

## Dot Commands

### Schema inspection
| Command | Description |
|---------|-------------|
| `.tables [pattern]` | Show tables (with LIKE pattern) |
| `.schema [table]` | Show CREATE statements |
| `.databases` | Show attached databases |

### Output control
| Command | Description |
|---------|-------------|
| `.mode FORMAT` | Change output format |
| `.output file` | Send output to file |
| `.once file` | Next output to file |
| `.headers on/off` | Show/hide column headers |
| `.separator COL ROW` | Set separators |

### Queries
| Command | Description |
|---------|-------------|
| `.timer on/off` | Show execution time |
| `.echo on/off` | Show commands before execution |
| `.bail on/off` | Stop on error |
| `.read file.sql` | Run SQL from file |

### Editing
| Command | Description |
|---------|-------------|
| `.edit` or `\e` | Open query in external editor |
| `.help [pattern]` | Show help |

## Output Formats (18 available)

### Data export
- **csv** - Comma-separated for spreadsheets
- **tabs** - Tab-separated
- **json** - JSON array
- **jsonlines** - Newline-delimited JSON (streaming)

### Readable formats
- **duckbox** (default) - Pretty ASCII with unicode box-drawing
- **table** - Simple ASCII table
- **markdown** - For documentation
- **html** - HTML table
- **latex** - For academic papers

### Specialized
- **insert TABLE** - SQL INSERT statements
- **column** - Columns with adjustable width
- **line** - One value per line
- **list** - Pipe-separated
- **trash** - Discard output

## Keyboard Shortcuts (macOS/Linux)

### Navigation
| Shortcut | Action |
|----------|--------|
| `Home` / `End` | Start/end of line |
| `Ctrl+Left/Right` | Jump word |
| `Ctrl+A` / `Ctrl+E` | Start/end of buffer |

### History
| Shortcut | Action |
|----------|--------|
| `Ctrl+P` / `Ctrl+N` | Previous/next command |
| `Ctrl+R` | Search history |
| `Alt+<` / `Alt+>` | First/last in history |

### Editing
| Shortcut | Action |
|----------|--------|
| `Ctrl+W` | Delete word backward |
| `Alt+D` | Delete word forward |
| `Alt+U` / `Alt+L` | Uppercase/lowercase word |
| `Ctrl+K` | Delete to end of line |

### Autocomplete
| Shortcut | Action |
|----------|--------|
| `Tab` | Autocomplete / next suggestion |
| `Shift+Tab` | Previous suggestion |
| `Esc+Esc` | Undo autocomplete |

## Autocomplete

Context-aware autocomplete activated with `Tab`:
- **Keywords** - SQL commands
- **Table names** - Database objects
- **Column names** - Fields and functions
- **File names** - Path completion

## Database Operations

### Create table from file
```sql
CREATE TABLE sales AS SELECT * FROM 'sales_2024.csv';
```

### Insert data
```sql
INSERT INTO sales SELECT * FROM 'sales_2025.csv';
```

### Export table
```sql
COPY sales TO 'backup.parquet' (FORMAT PARQUET);
```

## Analysis Examples

### Quick statistics
```sql
SELECT
    COUNT(*) as count,
    AVG(amount) as average,
    SUM(amount) as total
FROM 'transactions.csv';
```

### Grouping
```sql
SELECT
    category,
    COUNT(*) as count,
    SUM(amount) as total
FROM 'data.csv'
GROUP BY category
ORDER BY total DESC;
```

### Join on files
```sql
SELECT a.*, b.name
FROM 'orders.csv' a
JOIN 'customers.parquet' b ON a.customer_id = b.id;
```

### Describe data
```sql
DESCRIBE SELECT * FROM 'data.csv';
```

## Pipe and stdin

```bash
# Read from stdin
cat data.csv | duckdb -c "SELECT * FROM read_csv('/dev/stdin')"

# Pipe to another command
duckdb -csv -c "SELECT * FROM 'data.parquet'" | head -20

# Write to stdout
duckdb -c "COPY (SELECT * FROM 'data.csv') TO '/dev/stdout' (FORMAT CSV)"
```

## Configuration

Save common settings in `~/.duckdbrc`:
```sql
.timer on
.mode duckbox
.maxrows 50
.highlight on
```

### Syntax highlighting colors
```sql
.keyword green
.constant yellow
.comment brightblack
.error red
```

## External Editor

Open complex queries in your editor:
```sql
.edit
```

Editor is chosen from: `DUCKDB_EDITOR` → `EDITOR` → `VISUAL` → `vi`

## Safe Mode

Secure mode that restricts file access. When enabled:
- No external file access
- Disables `.read`, `.output`, `.import`, `.sh` etc.
- **Cannot** be disabled in the same session

## Tips

- Use `LIMIT` on large files for quick preview
- Parquet is faster than CSV for repeated queries
- `read_csv_auto` and `read_json_auto` guess column types
- Arguments are processed in order (like SQLite CLI)
- WSL2 may show incorrect `memory_limit` values on some Ubuntu versions

---

## 中文说明

# DuckDB CLI Specialist

通过 DuckDB CLI 协助进行数据分析、SQL 查询和文件转换。

## Quick Start

### Read data files directly with SQL
```bash
# CSV
duckdb -c "SELECT * FROM 'data.csv' LIMIT 10"

# Parquet
duckdb -c "SELECT * FROM 'data.parquet'"

# Multiple files with glob
duckdb -c "SELECT * FROM read_parquet('logs/*.parquet')"

# JSON
duckdb -c "SELECT * FROM read_json_auto('data.json')"
```

### Open persistent databases
```bash
# Create/open database
duckdb my_database.duckdb

# Read-only mode
duckdb -readonly existing.duckdb
```

## Command Line Arguments

### Output formats (as flags)
| Flag | 格式 |
|------|--------|
| `-csv` | 逗号分隔 |
| `-json` | JSON 数组 |
| `-table` | ASCII 表格 |
| `-markdown` | Markdown 表格 |
| `-html` | HTML 表格 |
| `-line` | 每行一个值 |

### Execution arguments
| 参数 | 说明 |
|----------|-------------|
| `-c COMMAND` | 运行 SQL 后退出 |
| `-f FILENAME` | 从文件运行脚本 |
| `-init FILE` | 使用 ~/.duckdbrc 的替代文件 |
| `-readonly` | 以只读模式打开 |
| `-echo` | 执行前显示命令 |
| `-bail` | 遇到第一个错误时停止 |
| `-header` / `-noheader` | 显示/隐藏列标题 |
| `-nullvalue TEXT` | NULL 值的显示文本 |
| `-separator SEP` | 列分隔符 |

## Data Conversion

### CSV to Parquet
```bash
duckdb -c "COPY (SELECT * FROM 'input.csv') TO 'output.parquet' (FORMAT PARQUET)"
```

### Parquet to CSV
```bash
duckdb -c "COPY (SELECT * FROM 'input.parquet') TO 'output.csv' (HEADER, DELIMITER ',')"
```

### JSON to Parquet
```bash
duckdb -c "COPY (SELECT * FROM read_json_auto('input.json')) TO 'output.parquet' (FORMAT PARQUET)"
```

### Convert with filtering
```bash
duckdb -c "COPY (SELECT * FROM 'data.csv' WHERE amount > 1000) TO 'filtered.parquet' (FORMAT PARQUET)"
```

## Dot Commands

### Schema inspection
| 命令 | 说明 |
|---------|-------------|
| `.tables [pattern]` | 显示表（带 LIKE 模式） |
| `.schema [table]` | 显示 CREATE 语句 |
| `.databases` | 显示已附加的数据库 |

### Output control
| 命令 | 说明 |
|---------|-------------|
| `.mode FORMAT` | 更改输出格式 |
| `.output file` | 将输出发送到文件 |
| `.once file` | 将下一次输出发送到文件 |
| `.headers on/off` | 显示/隐藏列标题 |
| `.separator COL ROW` | 设置分隔符 |

### Queries
| 命令 | 说明 |
|---------|-------------|
| `.timer on/off` | 显示执行时间 |
| `.echo on/off` | 执行前显示命令 |
| `.bail on/off` | 遇到错误时停止 |
| `.read file.sql` | 从文件运行 SQL |

### Editing
| 命令 | 说明 |
|---------|-------------|
| `.edit` or `\e` | 在外部编辑器中打开查询 |
| `.help [pattern]` | 显示帮助 |

## Output Formats (18 available)

### Data export
- **csv** - 用于电子表格的逗号分隔格式
- **tabs** - 制表符分隔
- **json** - JSON 数组
- **jsonlines** - 以换行符分隔的 JSON（流式）

### Readable formats
- **duckbox**（默认）- 使用 unicode 制表符绘制的美观 ASCII
- **table** - 简单 ASCII 表格
- **markdown** - 用于文档
- **html** - HTML 表格
- **latex** - 用于学术论文

### Specialized
- **insert TABLE** - SQL INSERT 语句
- **column** - 可调整宽度的列
- **line** - 每行一个值
- **list** - 管道符分隔
- **trash** - 丢弃输出

## Keyboard Shortcuts (macOS/Linux)

### Navigation
| 快捷键 | 操作 |
|----------|--------|
| `Home` / `End` | 行首/行尾 |
| `Ctrl+Left/Right` | 按词跳转 |
| `Ctrl+A` / `Ctrl+E` | 缓冲区开始/结束 |

### History
| 快捷键 | 操作 |
|----------|--------|
| `Ctrl+P` / `Ctrl+N` | 上一条/下一条命令 |
| `Ctrl+R` | 搜索历史记录 |
| `Alt+<` / `Alt+>` | 历史记录中的第一条/最后一条 |

### Editing
| 快捷键 | 操作 |
|----------|--------|
| `Ctrl+W` | 向后删除单词 |
| `Alt+D` | 向前删除单词 |
| `Alt+U` / `Alt+L` | 单词转大写/小写 |
| `Ctrl+K` | 删除至行尾 |

### Autocomplete
| 快捷键 | 操作 |
|----------|--------|
| `Tab` | 自动补全 / 下一个建议 |
| `Shift+Tab` | 上一个建议 |
| `Esc+Esc` | 撤销自动补全 |

## Autocomplete

通过 `Tab` 激活的上下文感知自动补全：
- **Keywords** - SQL 命令
- **Table names** - 数据库对象
- **Column names** - 字段和函数
- **File names** - 路径补全

## Database Operations

### Create table from file
```sql
CREATE TABLE sales AS SELECT * FROM 'sales_2024.csv';
```

### Insert data
```sql
INSERT INTO sales SELECT * FROM 'sales_2025.csv';
```

### Export table
```sql
COPY sales TO 'backup.parquet' (FORMAT PARQUET);
```

## Analysis Examples

### Quick statistics
```sql
SELECT
    COUNT(*) as count,
    AVG(amount) as average,
    SUM(amount) as total
FROM 'transactions.csv';
```

### Grouping
```sql
SELECT
    category,
    COUNT(*) as count,
    SUM(amount) as total
FROM 'data.csv'
GROUP BY category
ORDER BY total DESC;
```

### Join on files
```sql
SELECT a.*, b.name
FROM 'orders.csv' a
JOIN 'customers.parquet' b ON a.customer_id = b.id;
```

### Describe data
```sql
DESCRIBE SELECT * FROM 'data.csv';
```

## Pipe and stdin

```bash
# Read from stdin
cat data.csv | duckdb -c "SELECT * FROM read_csv('/dev/stdin')"

# Pipe to another command
duckdb -csv -c "SELECT * FROM 'data.parquet'" | head -20

# Write to stdout
duckdb -c "COPY (SELECT * FROM 'data.csv') TO '/dev/stdout' (FORMAT CSV)"
```

## Configuration

将常用设置保存到 `~/.duckdbrc`：
```sql
.timer on
.mode duckbox
.maxrows 50
.highlight on
```

### Syntax highlighting colors
```sql
.keyword green
.constant yellow
.comment brightblack
.error red
```

## External Editor

在你的编辑器中打开复杂查询：
```sql
.edit
```

编辑器按以下顺序选择：`DUCKDB_EDITOR` → `EDITOR` → `VISUAL` → `vi`

## Safe Mode

限制文件访问的安全模式。启用后：
- 无法访问外部文件
- 禁用 `.read`、`.output`、`.import`、`.sh` 等
- 在同一会话中**无法**禁用

## Tips

- 对大文件使用 `LIMIT` 以快速预览
- 对于重复查询，Parquet 比 CSV 更快
- `read_csv_auto` 和 `read_json_auto` 会推测列类型
- 参数按顺序处理（类似 SQLite CLI）
- 在某些 Ubuntu 版本上，WSL2 可能显示不正确的 `memory_limit` 值
