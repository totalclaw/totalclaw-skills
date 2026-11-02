# subskill-generate-rule

Defines file placement rules for skill evolution, so the main skill root stays clean and maintainable.

## Rules

1. Store newly generated recommendation/analysis artifacts in `data/`.
2. Put newly generated feature scripts in `subskills/<feature>/`.
3. Use one folder per feature under `subskills/`.
4. Add a local `SKILL.md` inside each feature folder when usage instructions are needed.
5. Do not place one-off scripts or generated artifacts in the skill root.

## Recommended Layout

```text
<skill>/
  SKILL.md
  config.json
  data/
  subskills/
    <feature-a>/
      SKILL.md
      *.py
    <feature-b>/
      SKILL.md
      *.py
```

## Examples

- Config optimization script: `subskills/config-optimization/optimize_from_aggressive.py`
- Daily recommendation script: `subskills/daily-recommendation/generate_daily_recommendation.py`
- Recommendation artifact: `data/today_recommendation_2026-02-14.json`

## When to Use

- The skill is iterated frequently and root-level temporary files accumulate.
- The workflow usually follows: optimize config first, then generate recommendations.
- New features should be independently maintainable by module.

---

## 中文说明

# subskill-generate-rule

为技能演进定义文件放置规则，使主技能根目录保持整洁和可维护。

## 规则

1. 将新生成的推荐/分析产物存储在 `data/` 中。
2. 将新生成的功能脚本放在 `subskills/<feature>/` 中。
3. 在 `subskills/` 下每个功能使用一个文件夹。
4. 当需要使用说明时，在每个功能文件夹内添加一个本地 `SKILL.md`。
5. 不要将一次性脚本或生成的产物放在技能根目录中。

## 推荐布局

```text
<skill>/
  SKILL.md
  config.json
  data/
  subskills/
    <feature-a>/
      SKILL.md
      *.py
    <feature-b>/
      SKILL.md
      *.py
```

## 示例

- 配置优化脚本：`subskills/config-optimization/optimize_from_aggressive.py`
- 每日推荐脚本：`subskills/daily-recommendation/generate_daily_recommendation.py`
- 推荐产物：`data/today_recommendation_2026-02-14.json`

## 何时使用

- 技能被频繁迭代，根级临时文件不断累积。
- 工作流通常遵循：先优化配置，再生成推荐。
- 新功能应可按模块独立维护。
