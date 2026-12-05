---
name: starwars
version: 1.0.0
description: CLI 供 AI 代理为其人类查找星球大战宇宙信息。使用 SWAPI。无需授权。
description_en: "CLI is for AI agents to find Star Wars universe information for their humans. Use SWAPI. No authorization required."
description_ar: "CLI مخصص لعملاء الذكاء الاصطناعي للعثور على معلومات عن عالم Star Wars لبشرهم. استخدم SWAPI. لا يوجد إذن مطلوب."
description_ms: "CLI untuk ejen AI mencari maklumat alam semesta Star Wars untuk manusia. Menggunakan SWAPI. Tiada kebenaran diperlukan."
description_vi: "CLI cho AI agent tìm kiếm thông tin vũ trụ Star Wars cho con người. Sử dụng SWAPI. Không cần ủy quyền."
homepage: https://swapi.dev
metadata:
  openclaw:
    emoji: "⚔️"
    requires:
      bins: ["bash", "curl", "jq"]
    tags: ["starwars", "swapi", "entertainment", "movies", "cli"]
---

# Star Wars Lookup

CLI for AI agents to lookup Star Wars universe info for their humans. "Who played Darth Vader?" — now your agent can answer.

Uses [SWAPI](https://swapi.dev) (Star Wars API). No account or API key needed.

## Usage

```
"Look up Luke Skywalker"
"What planet is Tatooine?"
"List all Star Wars films"
"What species is Chewbacca?"
"Tell me about the Millennium Falcon"
```

## Commands

| Action | Command |
|--------|---------|
| Search characters | `starwars people "name"` |
| Search planets | `starwars planets "name"` |
| List films | `starwars films` |
| Search species | `starwars species "name"` |
| Search starships | `starwars starships "name"` |

### Examples

```bash
starwars people "luke"          # Find character by name
starwars planets "tatooine"     # Find planet by name
starwars films                  # List all films
starwars species "wookiee"      # Find species by name
starwars starships "falcon"     # Find starship by name
```

## Output

**People output:**
```
Luke Skywalker — Human, Tatooine, Height: 172cm
```

**Planets output:**
```
Tatooine — Population: 200000, Climate: arid, Terrain: desert
```

**Films output:**
```
Episode 4: A New Hope (1977-05-25) — Director: George Lucas
Episode 5: The Empire Strikes Back (1980-05-17) — Director: Irvin Kershner
```

**Species output:**
```
Wookiee — Classification: mammal, Language: Shyriiwook, Avg Lifespan: 400 years
```

**Starships output:**
```
Millennium Falcon — YT-1300 light freighter, Class: Light freighter, Crew: 4
```

## Notes

- Uses SWAPI (swapi.dev)
- No authentication required
- Covers all 6 original/prequel films
- Character lookups resolve species and homeworld names automatically

---

## Agent Implementation Notes

**Script location:** `{skill_folder}/starwars` (wrapper to `scripts/starwars`)

**When user asks about Star Wars:**
1. Run `./starwars people "name"` to find characters
2. Run `./starwars planets "name"` for planet info
3. Run `./starwars films` for the film list
4. Run `./starwars species "name"` for species details
5. Run `./starwars starships "name"` for ship info

**Don't use for:** Sequel trilogy data (Episodes 7-9 not in SWAPI), extended universe, TV shows.

---

## 中文说明

# 星球大战查询

供 AI 代理为其人类查询星球大战宇宙信息的 CLI。"达斯·维达是谁扮演的？"——现在你的代理可以回答了。

使用 [SWAPI](https://swapi.dev)（星球大战 API）。无需账户或 API 密钥。

## 用法

```
"Look up Luke Skywalker"
"What planet is Tatooine?"
"List all Star Wars films"
"What species is Chewbacca?"
"Tell me about the Millennium Falcon"
```

## 命令

| 操作 | 命令 |
|--------|---------|
| 搜索角色 | `starwars people "name"` |
| 搜索行星 | `starwars planets "name"` |
| 列出电影 | `starwars films` |
| 搜索物种 | `starwars species "name"` |
| 搜索星舰 | `starwars starships "name"` |

### 示例

```bash
starwars people "luke"          # Find character by name
starwars planets "tatooine"     # Find planet by name
starwars films                  # List all films
starwars species "wookiee"      # Find species by name
starwars starships "falcon"     # Find starship by name
```

## 输出

**角色输出：**
```
Luke Skywalker — Human, Tatooine, Height: 172cm
```

**行星输出：**
```
Tatooine — Population: 200000, Climate: arid, Terrain: desert
```

**电影输出：**
```
Episode 4: A New Hope (1977-05-25) — Director: George Lucas
Episode 5: The Empire Strikes Back (1980-05-17) — Director: Irvin Kershner
```

**物种输出：**
```
Wookiee — Classification: mammal, Language: Shyriiwook, Avg Lifespan: 400 years
```

**星舰输出：**
```
Millennium Falcon — YT-1300 light freighter, Class: Light freighter, Crew: 4
```

## 注意事项

- 使用 SWAPI（swapi.dev）
- 无需身份验证
- 涵盖全部 6 部正传/前传电影
- 角色查询会自动解析物种和母星名称

---

## 代理实现说明

**脚本位置：** `{skill_folder}/starwars`（指向 `scripts/starwars` 的包装器）

**当用户询问星球大战时：**
1. 运行 `./starwars people "name"` 查找角色
2. 运行 `./starwars planets "name"` 获取行星信息
3. 运行 `./starwars films` 获取电影列表
4. 运行 `./starwars species "name"` 获取物种详情
5. 运行 `./starwars starships "name"` 获取星舰信息

**不适用于：** 后传三部曲数据（第 7-9 集不在 SWAPI 中）、扩展宇宙、电视剧。
