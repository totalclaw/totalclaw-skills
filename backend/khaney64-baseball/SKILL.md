---
name: baseball
description: |
  获取 MLB 比赛时间表、实时比赛状态、比分、球员搜索和赛季
  通过 MLB Stats API 进行统计。当用户询问棒球比赛时使用，
  比分、今天谁在比赛、比赛结果、实时更新、投球比赛、
  MLB 赛程信息、球员查找或球员统计数据。
description_en: "Get MLB game schedules, live game status, scores, player search, and season stats via the MLB Stats API. Use when the user asks about baseball games, scores, who's playing today, game results, live updates, pitching matchups, MLB schedule info, player lookup, or player stats."
description_ar: "احصل على جداول مباريات MLB وحالة المباريات المباشرة والنتائج والبحث عن اللاعبين وإحصاءات الموسم عبر MLB Stats API. استخدمها عندما يسأل المستخدم عن مباريات البيسبول أو النتائج أو من يلعب اليوم أو نتائج المباريات أو التحديثات المباشرة أو مباريات الرمي أو معلومات جدول MLB أو البحث عن لاعبين أو إحصاءات اللاعبين."
description_ms: "Dapatkan jadual perlawanan MLB, status perlawanan langsung, skor, carian pemain dan statistik musim melalui API MLB Stats. Gunakan apabila pengguna bertanya tentang perlawanan besbol, skor, siapa bermain hari ini, keputusan perlawanan, kemas kini langsung, perlawanan pitching, maklumat jadual MLB, carian pemain atau statistik pemain."
description_vi: "Lấy lịch thi đấu MLB, trạng thái trận đấu trực tiếp, tỷ số, tìm kiếm cầu thủ và thống kê mùa giải qua MLB Stats API. Dùng khi người dùng hỏi về trận bóng chày, tỷ số, hôm nay ai thi đấu, kết quả trận đấu, cập nhật trực tiếp, trận đấu ném bóng, thông tin lịch MLB, tra cứu cầu thủ hoặc thống kê cầu thủ."
metadata: {"openclaw":{"emoji":"⚾","requires":{"bins":["python3"]}}}
---

# Baseball — MLB Game Tracker

Fetch real-time MLB game schedules, live game status, box scores, player search, and season statistics via the MLB Stats API.

## Quick Start

```bash
# List today's games
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py games

# Live game status for the Phillies
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py live PHI

# Box score for a specific game
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py score 718415

# Box score for last Tuesday's Phillies game
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py score PHI --date 02/15/2026

# Search for a player
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py player Judge

# Search with team filter
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py player Wheeler --team PHI

# Player season stats by ID
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py stats 592450

# Player season stats by name
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py stats Aaron Judge --season 2025
```

## Usage

### List Teams

```bash
# Show all team abbreviations
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py teams
```

### List Games

```bash
# Today's games
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py games

# Games on a specific date
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py games --date 09/15/2025

# Next 7 days of games
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py games --days 7

# Upcoming week for a specific team
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py games --team PHI --days 7

# Filter by team
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py games --team PHI

# JSON output
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py games --format json
```

### Live Game Status

Show live count, runners, batter/pitcher matchup, and line score for an in-progress game.

```bash
# By team abbreviation (finds today's game)
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py live PHI

# By game PK
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py live 718415

# Game status from a specific date
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py live NYY --date 02/10/2026

# JSON output
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py live PHI --format json
```

### Box Score

Show the line score for any game (in-progress or final).

```bash
# By team abbreviation (today's game)
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py score PHI

# By game PK (works for any game, past or present)
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py score 718415

# By team abbreviation for a past date
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py score PHI --date 02/15/2026

# JSON output
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py score PHI --format json
```

### Search Players

```bash
# Search by last name
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py player Judge

# Search by full name
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py player Aaron Judge

# Filter by team
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py player Wheeler --team PHI

# JSON output
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py player Judge --format json
```

### Player Stats

```bash
# By player ID (from player search results)
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py stats 592450

# By player name (auto-resolves if unique match)
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py stats Aaron Judge

# Specific season
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py stats Aaron Judge --season 2024

# JSON output
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py stats 592450 --format json
```

## Output Format

### Text (Default)

**games:**

```
MLB Games - 09/15/2025
Away              Record     Home              Record     Time       Status               Game ID
-----------------------------------------------------------------------------------------------
PHI Phillies      85-62      NYM Mets          80-67      7:10 PM    In Progress          718415
BOS Red Sox       72-75      TB Rays           78-69      6:40 PM    Final (5-3)          718420
```

**live:**

```
PHI Phillies 3  @  NYM Mets 5
  Top 6th  |  1 out  |  2-1 count
  Bases: 1B [X]  2B [ ]  3B [X]
  AB: Kyle Schwarber  vs  P: Sean Manaea
  Last: Trea Turner singled on a line drive to left field.

       1  2  3  4  5  6  7  8  9    R  H  E
PHI    0  1  0  2  0  0  -  -  -    3  7  1
NYM    2  0  0  1  2  0  -  -  -    5  9  0
```

**score:**

```
Final: PHI Phillies 6  @  NYM Mets 4

       1  2  3  4  5  6  7  8  9    R  H  E
PHI    0  1  0  2  0  0  2  0  1    6  11  0
NYM    2  0  0  1  2  0  0  0  0    4   9  1
```

**player:**

```
Player Search: "Judge"
ID         Name                      Pos   Team                 #     B/T   Age
--------------------------------------------------------------------------------
592450     Aaron Judge               RF    NYY Yankees          99    R/R   33
```

**stats (batting):**

```
Aaron Judge  #99  RF  |  New York Yankees  |  R/R  |  Age 33
2025 Season Batting Statistics
  G     AB    R     H    2B   3B   HR   RBI   SB   BB    K    AVG    OBP    SLG    OPS
  152   541   137   179  30   2    53   114   12   124   160  .331   .457   .688   1.145
```

**stats (pitching):**

```
Zack Wheeler  #45  P  |  Philadelphia Phillies  |  L/R  |  Age 35
2025 Season Pitching Statistics
  G    GS   W    L    ERA    IP      H    R    ER   HR   SO   BB   SV   HLD  WHIP   K/9    BB/9
  30   30   14   6    2.85   198.1   155  68   63   18   210  42   0    0    0.99   9.55   1.91
```

### JSON

```json
{
  "date": "09/15/2025",
  "games": [
    {
      "game_pk": 718415,
      "status": "In Progress",
      "away_team": {"id": 143, "name": "Philadelphia Phillies", "abbreviation": "PHI"},
      "home_team": {"id": 121, "name": "New York Mets", "abbreviation": "NYM"},
      "away_record": "85-62",
      "home_record": "80-67",
      "away_score": 3,
      "home_score": 5,
      "venue": "Citi Field",
      "start_time": "2025-09-15T19:10:00-04:00"
    }
  ]
}
```

**player search (JSON):**

```json
{
  "query": "Judge",
  "players": [
    {
      "id": 592450,
      "full_name": "Aaron Judge",
      "position": "RF",
      "position_name": "Right Fielder",
      "primary_number": "99",
      "bats": "R",
      "throws": "R",
      "age": 33,
      "team": "New York Yankees",
      "team_abbreviation": "NYY",
      "active": true
    }
  ]
}
```

## Output Fields

- **game_pk** — Unique MLB game identifier
- **status** — Game state: Scheduled, Pre-Game, Warmup, In Progress, Final, Postponed, etc.
- **away_team / home_team** — Team id, full name, and abbreviation
- **away_record / home_record** — Win-loss record (schedule only)
- **away_score / home_score** — Current or final score
- **inning / inning_half** — Current inning number and half (Top/Bottom)
- **balls / strikes / outs** — Current count
- **runners** — Base occupancy: first, second, third (true/false)
- **matchup** — Current batter and pitcher names
- **last_play** — Description of the last completed play
- **line_score** — Inning-by-inning runs with R/H/E totals
- **venue** — Ballpark name
- **start_time** — Scheduled start in local time (ISO 8601)
- **id** — MLB player identifier (use with `stats` command)
- **full_name** — Player's full name
- **position** — Position abbreviation (RF, P, C, SS, etc.)
- **primary_number** — Jersey number
- **bats / throws** — Batting side and throwing hand (R, L, S)
- **batting** — Season batting stats (avg, obp, slg, ops, hr, rbi, etc.)
- **pitching** — Season pitching stats (era, wins, losses, whip, strikeouts, etc.)

## Team Abbreviations

Run `python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py teams` to list all abbreviations. Partial team names also work (e.g., "Phillies", "Dodgers", "Red Sox").

ARI, ATL, BAL, BOS, CHC, CWS, CIN, CLE, COL, DET, HOU, KC, LAA, LAD, MIA, MIL, MIN, NYM, NYY, OAK, PHI, PIT, SD, SF, SEA, STL, TB, TEX, TOR, WSH

## Notes

- Data is sourced from the MLB Stats API. See [copyright](http://gdx.mlb.com/components/copyright.txt).
- The MLB Stats API is free and open — no API key or authentication is required. Please don't abuse it. Excessive requests (rapid polling, bulk scraping, etc.) may result in your IP being blocked. When checking live games, poll no more than once every 15 seconds.
- The `live` and `score` commands accept either a numeric game PK or a team abbreviation. When using an abbreviation, the script looks up today's schedule to find the team's game. Use `--date MM/DD/YYYY` to look up a game on a different date.
- The `games` text output includes a Game ID column. Use this ID with `score` or `live` to drill into a specific game — especially useful for doubleheaders where team abbreviation alone is ambiguous.
- The `player` command searches active MLB players. Use `stats <ID>` with the player ID from search results to view season statistics.
- The `stats` command accepts either a numeric player ID or a player name. If a name matches multiple players, you'll be prompted to use a specific ID.
- During the offseason, use `--season` to view stats from a previous year (e.g., `--season 2025`).

---

## 中文说明

# Baseball — MLB 比赛追踪器

通过 MLB Stats API 获取实时 MLB 比赛日程、实时比赛状态、box score（盒式比分表）、球员搜索及赛季统计数据。

## 快速开始

```bash
# 列出今天的比赛
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py games

# 费城人队（Phillies）的实时比赛状态
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py live PHI

# 某场指定比赛的 box score
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py score 718415

# 上周二费城人队比赛的 box score
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py score PHI --date 02/15/2026

# 搜索某位球员
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py player Judge

# 带球队过滤的搜索
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py player Wheeler --team PHI

# 按 ID 查询球员赛季统计
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py stats 592450

# 按姓名查询球员赛季统计
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py stats Aaron Judge --season 2025
```

## 使用方式

### 列出球队

```bash
# 显示所有球队缩写
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py teams
```

### 列出比赛

```bash
# 今天的比赛
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py games

# 指定日期的比赛
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py games --date 09/15/2025

# 未来 7 天的比赛
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py games --days 7

# 指定球队未来一周的比赛
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py games --team PHI --days 7

# 按球队过滤
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py games --team PHI

# JSON 输出
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py games --format json
```

### 实时比赛状态

显示进行中比赛的实时球数、垒上跑垒员、打击者/投手对决以及逐局比分表。

```bash
# 按球队缩写（查找今天的比赛）
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py live PHI

# 按 game PK
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py live 718415

# 指定日期的比赛状态
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py live NYY --date 02/10/2026

# JSON 输出
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py live PHI --format json
```

### Box Score（盒式比分表）

显示任意比赛（进行中或已结束）的逐局比分表。

```bash
# 按球队缩写（今天的比赛）
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py score PHI

# 按 game PK（适用于任意比赛，无论过去或当前）
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py score 718415

# 按球队缩写查询过去某日期的比赛
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py score PHI --date 02/15/2026

# JSON 输出
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py score PHI --format json
```

### 搜索球员

```bash
# 按姓氏搜索
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py player Judge

# 按全名搜索
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py player Aaron Judge

# 按球队过滤
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py player Wheeler --team PHI

# JSON 输出
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py player Judge --format json
```

### 球员统计

```bash
# 按球员 ID（来自球员搜索结果）
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py stats 592450

# 按球员姓名（若唯一匹配则自动解析）
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py stats Aaron Judge

# 指定赛季
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py stats Aaron Judge --season 2024

# JSON 输出
python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py stats 592450 --format json
```

## 输出格式

### 文本（默认）

**games：**

```
MLB Games - 09/15/2025
Away              Record     Home              Record     Time       Status               Game ID
-----------------------------------------------------------------------------------------------
PHI Phillies      85-62      NYM Mets          80-67      7:10 PM    In Progress          718415
BOS Red Sox       72-75      TB Rays           78-69      6:40 PM    Final (5-3)          718420
```

**live：**

```
PHI Phillies 3  @  NYM Mets 5
  Top 6th  |  1 out  |  2-1 count
  Bases: 1B [X]  2B [ ]  3B [X]
  AB: Kyle Schwarber  vs  P: Sean Manaea
  Last: Trea Turner singled on a line drive to left field.

       1  2  3  4  5  6  7  8  9    R  H  E
PHI    0  1  0  2  0  0  -  -  -    3  7  1
NYM    2  0  0  1  2  0  -  -  -    5  9  0
```

**score：**

```
Final: PHI Phillies 6  @  NYM Mets 4

       1  2  3  4  5  6  7  8  9    R  H  E
PHI    0  1  0  2  0  0  2  0  1    6  11  0
NYM    2  0  0  1  2  0  0  0  0    4   9  1
```

**player：**

```
Player Search: "Judge"
ID         Name                      Pos   Team                 #     B/T   Age
--------------------------------------------------------------------------------
592450     Aaron Judge               RF    NYY Yankees          99    R/R   33
```

**stats（打击）：**

```
Aaron Judge  #99  RF  |  New York Yankees  |  R/R  |  Age 33
2025 Season Batting Statistics
  G     AB    R     H    2B   3B   HR   RBI   SB   BB    K    AVG    OBP    SLG    OPS
  152   541   137   179  30   2    53   114   12   124   160  .331   .457   .688   1.145
```

**stats（投球）：**

```
Zack Wheeler  #45  P  |  Philadelphia Phillies  |  L/R  |  Age 35
2025 Season Pitching Statistics
  G    GS   W    L    ERA    IP      H    R    ER   HR   SO   BB   SV   HLD  WHIP   K/9    BB/9
  30   30   14   6    2.85   198.1   155  68   63   18   210  42   0    0    0.99   9.55   1.91
```

### JSON

```json
{
  "date": "09/15/2025",
  "games": [
    {
      "game_pk": 718415,
      "status": "In Progress",
      "away_team": {"id": 143, "name": "Philadelphia Phillies", "abbreviation": "PHI"},
      "home_team": {"id": 121, "name": "New York Mets", "abbreviation": "NYM"},
      "away_record": "85-62",
      "home_record": "80-67",
      "away_score": 3,
      "home_score": 5,
      "venue": "Citi Field",
      "start_time": "2025-09-15T19:10:00-04:00"
    }
  ]
}
```

**球员搜索（JSON）：**

```json
{
  "query": "Judge",
  "players": [
    {
      "id": 592450,
      "full_name": "Aaron Judge",
      "position": "RF",
      "position_name": "Right Fielder",
      "primary_number": "99",
      "bats": "R",
      "throws": "R",
      "age": 33,
      "team": "New York Yankees",
      "team_abbreviation": "NYY",
      "active": true
    }
  ]
}
```

## 输出字段

- **game_pk** — MLB 比赛的唯一标识符
- **status** — 比赛状态：Scheduled、Pre-Game、Warmup、In Progress、Final、Postponed 等
- **away_team / home_team** — 球队 id、全名及缩写
- **away_record / home_record** — 胜负记录（仅日程中提供）
- **away_score / home_score** — 当前或最终比分
- **inning / inning_half** — 当前局数及上下半局（Top/Bottom）
- **balls / strikes / outs** — 当前球数（坏球/好球/出局数）
- **runners** — 垒包占用情况：一垒、二垒、三垒（true/false）
- **matchup** — 当前打击者与投手姓名
- **last_play** — 最近一次完成的击球/比赛描述
- **line_score** — 逐局得分，含 R/H/E 合计
- **venue** — 球场名称
- **start_time** — 当地时间的预定开赛时间（ISO 8601）
- **id** — MLB 球员标识符（配合 `stats` 命令使用）
- **full_name** — 球员全名
- **position** — 位置缩写（RF、P、C、SS 等）
- **primary_number** — 球衣号码
- **bats / throws** — 打击侧与投球手（R、L、S）
- **batting** — 赛季打击数据（avg、obp、slg、ops、hr、rbi 等）
- **pitching** — 赛季投球数据（era、wins、losses、whip、strikeouts 等）

## 球队缩写

运行 `python3 /home/claw/.openclaw/workspace/skills/baseball/scripts/baseball.py teams` 列出所有缩写。部分球队名称也可识别（例如 "Phillies"、"Dodgers"、"Red Sox"）。

ARI, ATL, BAL, BOS, CHC, CWS, CIN, CLE, COL, DET, HOU, KC, LAA, LAD, MIA, MIL, MIN, NYM, NYY, OAK, PHI, PIT, SD, SF, SEA, STL, TB, TEX, TOR, WSH

## 注意事项

- 数据来源于 MLB Stats API。参见 [copyright](http://gdx.mlb.com/components/copyright.txt)。
- MLB Stats API 免费且开放——无需 API key 或身份验证。请勿滥用。过量请求（快速轮询、批量抓取等）可能导致你的 IP 被封禁。查看实时比赛时，轮询间隔不要短于 15 秒一次。
- `live` 和 `score` 命令既接受数字 game PK，也接受球队缩写。使用缩写时，脚本会查询当天日程以找到该球队的比赛。使用 `--date MM/DD/YYYY` 可查询其他日期的比赛。
- `games` 文本输出包含一列 Game ID。用此 ID 配合 `score` 或 `live` 可深入查看某场指定比赛——这对于仅凭球队缩写无法区分的双重赛（doubleheader）尤其有用。
- `player` 命令搜索现役 MLB 球员。使用搜索结果中的球员 ID 配合 `stats <ID>` 即可查看赛季统计数据。
- `stats` 命令既接受数字球员 ID，也接受球员姓名。若某个姓名匹配多名球员，系统会提示你使用具体的 ID。
- 在休赛期，使用 `--season` 查看往年的统计数据（例如 `--season 2025`）。
