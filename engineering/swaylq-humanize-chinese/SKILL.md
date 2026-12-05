---
name: humanize-chinese
description: 检测人工智能生成的中文文本并将其人性化。 20+检测类别，句子级分析的加权0-100评分，7种风格转换（休闲/知乎/小红书/微信/学术/文学/微博），句子重组，上下文感知替换。纯Python，无依赖。 v2.0.0
description_en: "Detect and humanize AI-generated Chinese text. 20+ detection categories, weighted 0-100 scoring for sentence-level analysis, 7 style conversions (casual/Zhihu/Xiaohongshu/WeChat/academic/literary/Weibo), sentence reorganization, context-aware replacement. Pure Python, no dependencies. v2.0.0"
description_ar: "كشف وإضفاء الطابع الإنساني على النص الصيني الذي تم إنشاؤه بواسطة الذكاء الاصطناعي. أكثر من 20 فئة اكتشاف، درجة مرجحة من 0 إلى 100 للتحليل على مستوى الجملة، 7 تحويلات للأسلوب (عادي/Zhihu/Xiaohongshu/WeChat/أكاديمي/أدبي/Weibo)، إعادة تنظيم الجملة، الاستبدال المراعي للسياق. نقي Python، لا توجد تبعيات. v2.0.0"
description_ms: "Kesan dan humanisasi teks Cina yang dijana AI. 20+ kategori pengesanan, skor berwajaran 0-100 dengan analisis peringkat ayat, 7 gaya transformasi (santai/Zhihu/Xiaohongshu/WeChat/akademik/sastera/Weibo), penyusunan semula ayat, penggantian sedar konteks. Python tulen, tanpa kebergantungan. v2.0.0"
description_vi: "Phát hiện văn bản tiếng Trung do AI tạo và nhân bản hóa. Hơn 20 danh mục phát hiện, chấm điểm có trọng số 0-100 ở cấp độ câu, 7 kiểu chuyển đổi phong cách (thoải mái/Zhihu/Xiaohongshu/WeChat/học thuật/văn học/Weibo), tái cấu trúc câu, thay thế theo ngữ cảnh. Thuần Python, không phụ thuộc. v2.0.0"
allowed-tools:
  - Read
  - Write
  - Edit
  - exec
---

# Humanize Chinese AI Text v2.0

Comprehensive CLI for detecting and transforming Chinese AI-generated text. Makes robotic AI writing natural and human-like.

**v2.0 highlights:** weighted 0-100 scoring, sentence-level analysis, sentence restructuring (merge/split), context-aware replacement, rhythm variation, vocabulary diversification, 7 style transforms, external pattern config (`patterns_cn.json`).

## Quick Start

```bash
# Detect AI patterns (20+ categories, 0-100 score)
python scripts/detect_cn.py text.txt
python scripts/detect_cn.py text.txt -v          # verbose + worst sentences
python scripts/detect_cn.py text.txt -s           # score only
python scripts/detect_cn.py text.txt -j           # JSON output

# Humanize text
python scripts/humanize_cn.py text.txt -o clean.txt
python scripts/humanize_cn.py text.txt --scene social
python scripts/humanize_cn.py text.txt --scene tech -a   # aggressive mode
python scripts/humanize_cn.py text.txt --seed 42         # reproducible

# Apply writing styles
python scripts/style_cn.py text.txt --style zhihu -o zhihu.txt
python scripts/style_cn.py text.txt --style xiaohongshu
python scripts/style_cn.py --list

# Compare before/after
python scripts/compare_cn.py text.txt --scene tech -a
python scripts/compare_cn.py text.txt -o clean.txt
```

---

## Detection System

### Scoring

Weighted 0-100 score with 4 severity levels:

| Score | Level | Meaning |
|-------|-------|---------|
| 0-24  | LOW | Likely human-written |
| 25-49 | MEDIUM | Some AI signals |
| 50-74 | HIGH | Probably AI-generated |
| 75-100 | VERY HIGH | Almost certainly AI |

### Detection Categories

#### 🔴 Critical (weight: 8)
| Category | Examples |
|----------|----------|
| Three-Part Structure | 首先...其次...最后, 一方面...另一方面, 其一...其二...其三 |
| Mechanical Connectors | 值得注意的是, 综上所述, 不难发现, 归根结底, 由此可见 |
| Empty Grand Words | 赋能, 闭环, 数字化转型, 协同增效, 全方位, 多维度 |

#### 🟠 High Signal (weight: 4)
| Category | Examples |
|----------|----------|
| AI High-Frequency Words | 助力, 彰显, 底层逻辑, 抓手, 触达, 沉淀, 复盘 |
| Filler Phrases | 值得一提的是, 众所周知, 毫无疑问 |
| Balanced Arguments | 虽然...但是...同时, 既有...也有...更有 |
| Template Sentences | 随着...的不断发展, 在当今...时代, 作为...的重要组成部分 |

#### 🟡 Medium Signal (weight: 2)
| Category | Examples |
|----------|----------|
| Hedging Language | 在一定程度上, 某种程度上, 通常情况下 (>5 occurrences) |
| List Addiction | Excessive numbered/bulleted lists |
| Punctuation Overuse | Dense em dashes, semicolons |
| Excessive Rhetoric | 对偶/排比句过多 |

#### ⚪ Style Signal (weight: 1.5)
| Category | Description |
|----------|-------------|
| Uniform Paragraphs | Low CV in paragraph lengths |
| Low Burstiness | Monotonous sentence lengths |
| Emotional Flatness | Lack of emotional/personal expressions |
| Repetitive Starters | Same sentence starters >3 times |
| Low Entropy | Low character-level entropy (predictable text) |

### Sentence-Level Analysis

With `-v` (verbose) mode, the detector identifies the most AI-like sentences:

```
── 最可疑句子 ──
  1. [16分] 随着人工智能技术的不断发展，在当今数字化转型时代...
     原因: 数字化转型, 深度融合, 模板: 随着.*?的(不断)?发展
```

---

## Humanization Engine

### Transforms (applied in order)

1. **Structure cleanup** — Remove three-part structure (首先/其次/最后)
2. **Phrase replacement** — Context-aware replacement of AI phrases (regex patterns first, then plain text, longest-first matching)
3. **Sentence merge** — Merge overly short consecutive sentences
4. **Sentence split** — Split long sentences at natural breakpoints (但是/不过/同时)
5. **Punctuation normalization** — Reduce excessive semicolons, em dashes
6. **Vocabulary diversification** — Replace repeated words (进行/实现/提供 etc.) with synonyms
7. **Paragraph rhythm** — Vary uniform paragraph lengths (merge short, split long)
8. **Casual injection** — Add human expressions (scene-dependent)
9. **Paragraph shortening** — For social/chat scenes

### Scenes

| Scene | Casualness | Best For |
|-------|-----------|----------|
| `general` | 0.3 | Default, balanced |
| `social` | 0.7 | Social media, short posts |
| `tech` | 0.3 | Tech blogs, tutorials |
| `formal` | 0.1 | Formal articles, reports |
| `chat` | 0.8 | Conversations, messaging |

### Aggressive Mode (`-a`)

Adds +0.3 casualness, more colloquial expressions, stronger sentence restructuring. Typical score reduction: **60-80 points** on heavily AI-generated text.

### Reproducibility

Use `--seed N` for reproducible results (same input + seed = same output).

---

## Writing Style Transforms

7 specialized Chinese writing styles:

| Style | Name | Description |
|-------|------|-------------|
| `casual` | 口语化 | Like chatting with friends — natural, relaxed |
| `zhihu` | 知乎 | Rational, in-depth, personal opinions |
| `xiaohongshu` | 小红书 | Enthusiastic, emoji-rich, product-focused |
| `wechat` | 公众号 | Storytelling, engaging, relatable |
| `academic` | 学术 | Rigorous, precise, no colloquialisms |
| `literary` | 文艺 | Poetic, imagery-rich, metaphorical |
| `weibo` | 微博 | Short, opinionated, shareable |

### Combine humanize + style

```bash
python scripts/humanize_cn.py text.txt --style xiaohongshu -o xhs.txt
```

This first humanizes (removes AI patterns) then applies the style transform.

---

## External Configuration

All patterns, replacements, and scoring weights are in `scripts/patterns_cn.json`. Edit this file to:

- Add new AI vocabulary patterns
- Customize replacement alternatives
- Adjust scoring weights per severity
- Add regex patterns for template detection
- Set thresholds for hedging language detection

---

## Scripts Reference

### detect_cn.py

```bash
python scripts/detect_cn.py [file] [-j] [-s] [-v] [--sentences N]
```

| Flag | Description |
|------|-------------|
| `-j` | JSON output |
| `-s` | Score only (e.g. "72/100 (high)") |
| `-v` | Verbose: show worst sentences |
| `--sentences N` | Number of worst sentences to show (default: 5) |

### humanize_cn.py

```bash
python scripts/humanize_cn.py [file] [-o output] [--scene S] [--style S] [-a] [--seed N]
```

| Flag | Description |
|------|-------------|
| `-o` | Output file |
| `--scene` | general/social/tech/formal/chat |
| `--style` | casual/zhihu/xiaohongshu/wechat/academic/literary/weibo |
| `-a` | Aggressive mode |
| `--seed` | Random seed for reproducibility |

### style_cn.py

```bash
python scripts/style_cn.py [file] --style S [-o output] [--seed N] [--list]
```

### compare_cn.py

```bash
python scripts/compare_cn.py [file] [-o output] [--scene S] [--style S] [-a]
```

Shows score diff, category changes, and metric comparison before/after humanization.

---

## Workflow

```bash
# 1. Check AI score
python scripts/detect_cn.py document.txt -v

# 2. Humanize with comparison
python scripts/compare_cn.py document.txt --scene tech -a -o clean.txt

# 3. Verify improvement
python scripts/detect_cn.py clean.txt -s

# 4. Optional: apply specific style
python scripts/style_cn.py clean.txt --style zhihu -o final.txt
```

---

## Batch Processing

```bash
# Scan all files
for f in *.txt; do
  echo "=== $f ==="
  python scripts/detect_cn.py "$f" -s
done

# Transform all markdown
for f in *.md; do
  python scripts/humanize_cn.py "$f" --scene tech -a -o "${f%.md}_clean.md"
done
```

---

## 中文说明

# 中文 AI 文本人性化 v2.0

用于检测和转换中文 AI 生成文本的全面命令行工具。让机械化的 AI 写作变得自然、富有人情味。

**v2.0 亮点：** 加权 0-100 评分、句子级分析、句子重组（合并/拆分）、上下文感知替换、节奏变化、词汇多样化、7 种风格转换、外部模式配置（`patterns_cn.json`）。

## 快速开始

```bash
# Detect AI patterns (20+ categories, 0-100 score)
python scripts/detect_cn.py text.txt
python scripts/detect_cn.py text.txt -v          # verbose + worst sentences
python scripts/detect_cn.py text.txt -s           # score only
python scripts/detect_cn.py text.txt -j           # JSON output

# Humanize text
python scripts/humanize_cn.py text.txt -o clean.txt
python scripts/humanize_cn.py text.txt --scene social
python scripts/humanize_cn.py text.txt --scene tech -a   # aggressive mode
python scripts/humanize_cn.py text.txt --seed 42         # reproducible

# Apply writing styles
python scripts/style_cn.py text.txt --style zhihu -o zhihu.txt
python scripts/style_cn.py text.txt --style xiaohongshu
python scripts/style_cn.py --list

# Compare before/after
python scripts/compare_cn.py text.txt --scene tech -a
python scripts/compare_cn.py text.txt -o clean.txt
```

---

## 检测系统

### 评分

带 4 个严重级别的加权 0-100 评分：

| 分数 | 级别 | 含义 |
|-------|-------|---------|
| 0-24  | LOW | 很可能为人工撰写 |
| 25-49 | MEDIUM | 存在部分 AI 信号 |
| 50-74 | HIGH | 很可能为 AI 生成 |
| 75-100 | VERY HIGH | 几乎肯定为 AI |

### 检测类别

#### 🔴 关键（权重：8）
| 类别 | 示例 |
|----------|----------|
| 三段式结构 | 首先...其次...最后, 一方面...另一方面, 其一...其二...其三 |
| 机械式连接词 | 值得注意的是, 综上所述, 不难发现, 归根结底, 由此可见 |
| 空洞的宏大词汇 | 赋能, 闭环, 数字化转型, 协同增效, 全方位, 多维度 |

#### 🟠 强信号（权重：4）
| 类别 | 示例 |
|----------|----------|
| AI 高频词 | 助力, 彰显, 底层逻辑, 抓手, 触达, 沉淀, 复盘 |
| 填充短语 | 值得一提的是, 众所周知, 毫无疑问 |
| 平衡式论证 | 虽然...但是...同时, 既有...也有...更有 |
| 模板句 | 随着...的不断发展, 在当今...时代, 作为...的重要组成部分 |

#### 🟡 中等信号（权重：2）
| 类别 | 示例 |
|----------|----------|
| 模棱两可的措辞 | 在一定程度上, 某种程度上, 通常情况下 (>5 occurrences) |
| 列表成瘾 | 过多的编号/项目符号列表 |
| 标点滥用 | 密集的破折号、分号 |
| 过度修辞 | 对偶/排比句过多 |

#### ⚪ 风格信号（权重：1.5）
| 类别 | 描述 |
|----------|-------------|
| 段落整齐划一 | 段落长度的变异系数（CV）偏低 |
| 突发性偏低 | 句子长度单调 |
| 情感平淡 | 缺乏情感/个人化表达 |
| 重复的开头 | 相同的句子开头出现 >3 次 |
| 低熵 | 字符级熵偏低（文本可预测性高） |

### 句子级分析

在 `-v`（详细）模式下，检测器会识别最像 AI 的句子：

```
── 最可疑句子 ──
  1. [16分] 随着人工智能技术的不断发展，在当今数字化转型时代...
     原因: 数字化转型, 深度融合, 模板: 随着.*?的(不断)?发展
```

---

## 人性化引擎

### 转换（按顺序应用）

1. **结构清理** — 移除三段式结构（首先/其次/最后）
2. **短语替换** — 上下文感知地替换 AI 短语（先匹配正则模式，再匹配纯文本，最长优先匹配）
3. **句子合并** — 合并过短的连续句子
4. **句子拆分** — 在自然断点处拆分长句（但是/不过/同时）
5. **标点规范化** — 减少过多的分号、破折号
6. **词汇多样化** — 用同义词替换重复词（进行/实现/提供等）
7. **段落节奏** — 改变整齐划一的段落长度（合并短段、拆分长段）
8. **口语注入** — 添加人性化表达（视场景而定）
9. **段落缩短** — 用于社交/聊天场景

### 场景

| 场景 | 口语化程度 | 最适合 |
|-------|-----------|----------|
| `general` | 0.3 | 默认，平衡 |
| `social` | 0.7 | 社交媒体、短帖 |
| `tech` | 0.3 | 技术博客、教程 |
| `formal` | 0.1 | 正式文章、报告 |
| `chat` | 0.8 | 对话、即时消息 |

### 激进模式（`-a`）

增加 +0.3 口语化程度、更多口语化表达、更强的句子重组。在重度 AI 生成文本上的典型分数降低幅度：**60-80 分**。

### 可复现性

使用 `--seed N` 获得可复现结果（相同输入 + 种子 = 相同输出）。

---

## 写作风格转换

7 种专门的中文写作风格：

| 风格 | 名称 | 描述 |
|-------|------|-------------|
| `casual` | 口语化 | 像与朋友聊天 — 自然、放松 |
| `zhihu` | 知乎 | 理性、深入、个人观点 |
| `xiaohongshu` | 小红书 | 热情、表情符号丰富、聚焦产品 |
| `wechat` | 公众号 | 讲故事、引人入胜、有共鸣 |
| `academic` | 学术 | 严谨、精确、无口语化 |
| `literary` | 文艺 | 诗意、意象丰富、富含隐喻 |
| `weibo` | 微博 | 简短、有观点、易分享 |

### 结合人性化 + 风格

```bash
python scripts/humanize_cn.py text.txt --style xiaohongshu -o xhs.txt
```

这会先进行人性化（移除 AI 模式），然后应用风格转换。

---

## 外部配置

所有模式、替换项和评分权重都在 `scripts/patterns_cn.json` 中。编辑此文件可以：

- 添加新的 AI 词汇模式
- 自定义替换备选项
- 按严重级别调整评分权重
- 添加用于模板检测的正则模式
- 设置模棱两可措辞检测的阈值

---

## 脚本参考

### detect_cn.py

```bash
python scripts/detect_cn.py [file] [-j] [-s] [-v] [--sentences N]
```

| 标志 | 描述 |
|------|-------------|
| `-j` | JSON 输出 |
| `-s` | 仅分数（例如 "72/100 (high)"） |
| `-v` | 详细：显示最差的句子 |
| `--sentences N` | 要显示的最差句子数量（默认：5） |

### humanize_cn.py

```bash
python scripts/humanize_cn.py [file] [-o output] [--scene S] [--style S] [-a] [--seed N]
```

| 标志 | 描述 |
|------|-------------|
| `-o` | 输出文件 |
| `--scene` | general/social/tech/formal/chat |
| `--style` | casual/zhihu/xiaohongshu/wechat/academic/literary/weibo |
| `-a` | 激进模式 |
| `--seed` | 用于可复现性的随机种子 |

### style_cn.py

```bash
python scripts/style_cn.py [file] --style S [-o output] [--seed N] [--list]
```

### compare_cn.py

```bash
python scripts/compare_cn.py [file] [-o output] [--scene S] [--style S] [-a]
```

显示人性化前后的分数差异、类别变化和指标对比。

---

## 工作流

```bash
# 1. Check AI score
python scripts/detect_cn.py document.txt -v

# 2. Humanize with comparison
python scripts/compare_cn.py document.txt --scene tech -a -o clean.txt

# 3. Verify improvement
python scripts/detect_cn.py clean.txt -s

# 4. Optional: apply specific style
python scripts/style_cn.py clean.txt --style zhihu -o final.txt
```

---

## 批量处理

```bash
# Scan all files
for f in *.txt; do
  echo "=== $f ==="
  python scripts/detect_cn.py "$f" -s
done

# Transform all markdown
for f in *.md; do
  python scripts/humanize_cn.py "$f" --scene tech -a -o "${f%.md}_clean.md"
done
```
