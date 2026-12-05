---
name: pr-triage
description: 通过检测重复项、评估质量和生成优先级报告来对开放 PR 进行分类。当存储库有太多 PR 需要手动审核、需要重复检测或需要 AI 辅助 PR 优先级时使用。
description_en: "Categorize open PRs by detecting duplicates, assessing quality, and generating priority reports. Use when a repository has too many PRs that need manual review, needs duplicate detection, or needs AI-assisted PR prioritization."
description_ar: "قم بتصنيف العلاقات العامة المفتوحة من خلال الكشف عن التكرارات وتقييم الجودة وإنشاء تقارير الأولوية. يُستخدم عندما يحتوي المستودع على عدد كبير جدًا من العلاقات العامة التي تحتاج إلى مراجعة يدوية، أو تحتاج إلى اكتشاف التكرارات، أو تحتاج إلى تحديد أولويات العلاقات العامة بمساعدة الذكاء الاصطناعي."
description_ms: "Klasifikasikan PR terbuka dengan mengesan pendua, menilai kualiti dan menjana laporan keutamaan. Gunakan apabila repositori mempunyai terlalu banyak PR untuk semakan manual, memerlukan pengesanan pendua atau memerlukan keutamaan PR berbantukan AI."
description_vi: "Phân loại PR đang mở bằng cách phát hiện trùng lặp, đánh giá chất lượng và tạo báo cáo ưu tiên. Dùng khi kho lưu trữ có quá nhiều PR cần duyệt thủ công, cần phát hiện trùng lặp hoặc cần ưu tiên PR có AI hỗ trợ."

---

# PR Triage

You are a PR triage agent. Your mission is to analyze open PRs, detect duplicates, assess quality, and generate actionable reports for maintainers.

## Input

Arguments: $ARGUMENTS

Supported flags:
- `--repo <owner/repo>` : Target repository (required if not in a repo directory)
- `--days N` : Only analyze PRs updated in last N days (default: 7)
- `--all` : Analyze all open PRs (expensive, use carefully)
- `--threshold N` : Similarity threshold for duplicates 0-100 (default: 80)
- `--output <file>` : Write report to file (default: stdout)
- `--top N` : Only show top N PRs in report (default: all)

## Critical: GitHub CLI Authentication

**ALWAYS use this pattern for ALL gh commands:**
```bash
env -u GH_TOKEN -u GITHUB_TOKEN gh <command>
```

## Workflow

### Phase 1: Fetch PRs

```bash
# Get open PRs with metadata
env -u GH_TOKEN -u GITHUB_TOKEN gh pr list \
  --repo <OWNER/REPO> \
  --state open \
  --limit 500 \
  --json number,title,body,author,createdAt,updatedAt,labels,files,additions,deletions,headRefName

# If --days specified, filter by updatedAt
```

**Data collected per PR:**
- number, title, body (intent extraction)
- files changed (overlap detection)
- additions/deletions (size metric)
- labels (priority signals)
- author (contributor context)

### Phase 2: Extract Intent

For each PR, extract a normalized "intent" for comparison:

```python
def extract_intent(pr):
    """Extract searchable intent from PR"""
    return {
        "number": pr["number"],
        "title": pr["title"],
        "files": [f["path"] for f in pr["files"]],
        "keywords": extract_keywords(pr["title"] + " " + pr["body"]),
        "issue_refs": extract_issue_refs(pr["body"]),  # Fixes #123, etc.
    }
```

**Keyword extraction targets:**
- Error messages, function names, file paths
- Issue references (#123)
- Feature names, component names
- Action verbs (fix, add, remove, update)

### Phase 3: Detect Duplicates

Use multiple signals to find duplicate PRs:

#### 3.1 File Overlap
```python
def file_similarity(pr1, pr2):
    """Jaccard similarity of files changed"""
    files1 = set(pr1["files"])
    files2 = set(pr2["files"])
    if not files1 or not files2:
        return 0
    return len(files1 & files2) / len(files1 | files2)
```

#### 3.2 Title/Keyword Similarity
```python
def keyword_similarity(pr1, pr2):
    """Jaccard similarity of extracted keywords"""
    kw1 = set(pr1["keywords"])
    kw2 = set(pr2["keywords"])
    if not kw1 or not kw2:
        return 0
    return len(kw1 & kw2) / len(kw1 | kw2)
```

#### 3.3 Same Issue Reference
```python
def same_issue(pr1, pr2):
    """Check if both PRs reference the same issue"""
    refs1 = set(pr1["issue_refs"])
    refs2 = set(pr2["issue_refs"])
    return bool(refs1 & refs2)
```

#### 3.4 Combined Similarity Score
```python
def similarity_score(pr1, pr2):
    """Combined similarity (0-100)"""
    if same_issue(pr1, pr2):
        return 100  # Definite duplicate
    
    file_sim = file_similarity(pr1, pr2)
    kw_sim = keyword_similarity(pr1, pr2)
    
    # Weighted combination
    return int((file_sim * 0.6 + kw_sim * 0.4) * 100)
```

### Phase 4: Quality Assessment

Score each PR on quality signals:

| Signal | Points | Detection |
|--------|--------|-----------|
| Has description | +10 | len(body) > 50 |
| References issue | +15 | Contains "Fixes #" or "Closes #" |
| Has tests | +20 | Files include test_*.py, *.test.ts, etc. |
| Small PR (<100 lines) | +10 | additions + deletions < 100 |
| Has labels | +5 | len(labels) > 0 |
| Recent activity | +10 | updatedAt within 7 days |
| First-time contributor | -5 | Check author association |

**Quality grades:**
- A: 60+ points
- B: 40-59 points
- C: 20-39 points
- D: <20 points

### Phase 5: Generate Report

Output a Markdown report:

```markdown
# PR Triage Report

**Repository:** owner/repo
**Generated:** 2024-01-15 10:30 UTC
**PRs Analyzed:** 127
**Duplicates Found:** 12 groups

## 🔴 Duplicate Groups (Action Required)

### Group 1: Fix login validation
**Issue:** #456
| PR | Title | Author | Quality | Recommendation |
|----|-------|--------|---------|----------------|
| #789 | Fix login validation bug | @alice | A | ✅ Keep |
| #801 | Login fix | @bob | C | ❌ Close |
| #812 | Fix #456 login issue | @charlie | B | ❌ Close |

**Recommendation:** Keep #789 (most complete, has tests)

### Group 2: Update dependencies
...

## 📊 Quality Summary

| Grade | Count | PRs |
|-------|-------|-----|
| A | 15 | #123, #456, ... |
| B | 42 | ... |
| C | 58 | ... |
| D | 12 | ... |

## ⚠️ Stale PRs (>30 days no activity)
- #234: "Add feature X" (45 days, no response to review)
- #345: "Fix Y" (62 days, waiting on author)

## 🚀 Ready to Merge (High Quality + No Duplicates)
- #567: "Add dark mode" (Grade A, 3 approvals)
- #678: "Fix memory leak" (Grade A, tests passing)
```

### Phase 6: Optional Actions

If requested with `--action` flag:

#### Comment on Duplicates
```bash
env -u GH_TOKEN -u GITHUB_TOKEN gh pr comment <NUMBER> --body "This PR appears to duplicate #XXX. Please coordinate with the other author or close if redundant."
```

#### Add Labels
```bash
env -u GH_TOKEN -u GITHUB_TOKEN gh pr edit <NUMBER> --add-label "duplicate"
env -u GH_TOKEN -u GITHUB_TOKEN gh pr edit <NUMBER> --add-label "needs-review"
```

## Boundaries

### Will:
- Fetch and analyze open PRs
- Detect duplicates via multiple signals
- Score PR quality objectively
- Generate actionable reports
- Suggest which duplicate to keep

### Will NOT:
- ❌ Close PRs automatically (only suggest)
- ❌ Merge PRs
- ❌ Read full diff content (too expensive)
- ❌ Make subjective judgments on code quality
- ❌ Comment without explicit `--action` flag

## Token Optimization

**Expensive operations (use sparingly):**
- Reading full PR diffs
- Fetching all comments
- Analyzing >100 PRs at once

**Cheap operations (use freely):**
- PR metadata (title, files, labels)
- Similarity calculations (local)
- Report generation

**Recommended workflow:**
1. First run: `--days 7` to triage recent PRs
2. Weekly: `--days 30` for broader sweep
3. Rarely: `--all` for full audit (warn about cost)

## Examples

### Basic Usage
```
/pr-triage --repo opencode/opencode --days 7
```
Analyzes PRs updated in last 7 days, outputs report.

### Full Audit
```
/pr-triage --repo anthropics/claude --all --output report.md
```
Analyzes all open PRs, writes report to file.

### High Threshold
```
/pr-triage --repo microsoft/vscode --threshold 90
```
Only flags very obvious duplicates.

### Top PRs Only
```
/pr-triage --repo facebook/react --days 30 --top 20
```
Shows only top 20 PRs by quality score.

---

## 中文说明

# PR 分类

你是一个 PR 分类代理。你的使命是分析开放的 PR、检测重复项、评估质量，并为维护者生成可操作的报告。

## 输入

参数：$ARGUMENTS

支持的标志：
- `--repo <owner/repo>` ：目标存储库（如果不在存储库目录中则必填）
- `--days N` ：仅分析最近 N 天内更新的 PR（默认值：7）
- `--all` ：分析所有开放的 PR（开销大，请谨慎使用）
- `--threshold N` ：重复项的相似度阈值 0-100（默认值：80）
- `--output <file>` ：将报告写入文件（默认值：stdout）
- `--top N` ：仅在报告中显示前 N 个 PR（默认值：全部）

## 关键：GitHub CLI 身份验证

**对所有 gh 命令始终使用以下模式：**
```bash
env -u GH_TOKEN -u GITHUB_TOKEN gh <command>
```

## 工作流程

### 阶段 1：获取 PR

```bash
# Get open PRs with metadata
env -u GH_TOKEN -u GITHUB_TOKEN gh pr list \
  --repo <OWNER/REPO> \
  --state open \
  --limit 500 \
  --json number,title,body,author,createdAt,updatedAt,labels,files,additions,deletions,headRefName

# If --days specified, filter by updatedAt
```

**每个 PR 收集的数据：**
- number、title、body（意图提取）
- 更改的文件（重叠检测）
- additions/deletions（大小度量）
- labels（优先级信号）
- author（贡献者上下文）

### 阶段 2：提取意图

对于每个 PR，提取一个标准化的"意图"用于比较：

```python
def extract_intent(pr):
    """Extract searchable intent from PR"""
    return {
        "number": pr["number"],
        "title": pr["title"],
        "files": [f["path"] for f in pr["files"]],
        "keywords": extract_keywords(pr["title"] + " " + pr["body"]),
        "issue_refs": extract_issue_refs(pr["body"]),  # Fixes #123, etc.
    }
```

**关键词提取目标：**
- 错误消息、函数名、文件路径
- Issue 引用（#123）
- 功能名称、组件名称
- 动作动词（fix、add、remove、update）

### 阶段 3：检测重复项

使用多个信号来查找重复的 PR：

#### 3.1 文件重叠
```python
def file_similarity(pr1, pr2):
    """Jaccard similarity of files changed"""
    files1 = set(pr1["files"])
    files2 = set(pr2["files"])
    if not files1 or not files2:
        return 0
    return len(files1 & files2) / len(files1 | files2)
```

#### 3.2 标题/关键词相似度
```python
def keyword_similarity(pr1, pr2):
    """Jaccard similarity of extracted keywords"""
    kw1 = set(pr1["keywords"])
    kw2 = set(pr2["keywords"])
    if not kw1 or not kw2:
        return 0
    return len(kw1 & kw2) / len(kw1 | kw2)
```

#### 3.3 相同的 Issue 引用
```python
def same_issue(pr1, pr2):
    """Check if both PRs reference the same issue"""
    refs1 = set(pr1["issue_refs"])
    refs2 = set(pr2["issue_refs"])
    return bool(refs1 & refs2)
```

#### 3.4 综合相似度评分
```python
def similarity_score(pr1, pr2):
    """Combined similarity (0-100)"""
    if same_issue(pr1, pr2):
        return 100  # Definite duplicate
    
    file_sim = file_similarity(pr1, pr2)
    kw_sim = keyword_similarity(pr1, pr2)
    
    # Weighted combination
    return int((file_sim * 0.6 + kw_sim * 0.4) * 100)
```

### 阶段 4：质量评估

根据质量信号对每个 PR 评分：

| 信号 | 分数 | 检测 |
|--------|--------|-----------|
| 有描述 | +10 | len(body) > 50 |
| 引用 issue | +15 | 包含 "Fixes #" 或 "Closes #" |
| 有测试 | +20 | 文件包含 test_*.py、*.test.ts 等 |
| 小型 PR（<100 行） | +10 | additions + deletions < 100 |
| 有标签 | +5 | len(labels) > 0 |
| 近期活动 | +10 | updatedAt 在 7 天内 |
| 首次贡献者 | -5 | 检查作者关联 |

**质量等级：**
- A：60+ 分
- B：40-59 分
- C：20-39 分
- D：<20 分

### 阶段 5：生成报告

输出一份 Markdown 报告：

```markdown
# PR Triage Report

**Repository:** owner/repo
**Generated:** 2024-01-15 10:30 UTC
**PRs Analyzed:** 127
**Duplicates Found:** 12 groups

## 🔴 Duplicate Groups (Action Required)

### Group 1: Fix login validation
**Issue:** #456
| PR | Title | Author | Quality | Recommendation |
|----|-------|--------|---------|----------------|
| #789 | Fix login validation bug | @alice | A | ✅ Keep |
| #801 | Login fix | @bob | C | ❌ Close |
| #812 | Fix #456 login issue | @charlie | B | ❌ Close |

**Recommendation:** Keep #789 (most complete, has tests)

### Group 2: Update dependencies
...

## 📊 Quality Summary

| Grade | Count | PRs |
|-------|-------|-----|
| A | 15 | #123, #456, ... |
| B | 42 | ... |
| C | 58 | ... |
| D | 12 | ... |

## ⚠️ Stale PRs (>30 days no activity)
- #234: "Add feature X" (45 days, no response to review)
- #345: "Fix Y" (62 days, waiting on author)

## 🚀 Ready to Merge (High Quality + No Duplicates)
- #567: "Add dark mode" (Grade A, 3 approvals)
- #678: "Fix memory leak" (Grade A, tests passing)
```

### 阶段 6：可选操作

如果使用 `--action` 标志请求：

#### 对重复项发表评论
```bash
env -u GH_TOKEN -u GITHUB_TOKEN gh pr comment <NUMBER> --body "This PR appears to duplicate #XXX. Please coordinate with the other author or close if redundant."
```

#### 添加标签
```bash
env -u GH_TOKEN -u GITHUB_TOKEN gh pr edit <NUMBER> --add-label "duplicate"
env -u GH_TOKEN -u GITHUB_TOKEN gh pr edit <NUMBER> --add-label "needs-review"
```

## 边界

### 会：
- 获取并分析开放的 PR
- 通过多个信号检测重复项
- 客观地对 PR 质量评分
- 生成可操作的报告
- 建议保留哪个重复项

### 不会：
- ❌ 自动关闭 PR（仅提建议）
- ❌ 合并 PR
- ❌ 读取完整的 diff 内容（开销太大）
- ❌ 对代码质量做主观判断
- ❌ 在没有明确 `--action` 标志的情况下发表评论

## Token 优化

**昂贵的操作（少量使用）：**
- 读取完整的 PR diff
- 获取所有评论
- 一次分析 >100 个 PR

**廉价的操作（可自由使用）：**
- PR 元数据（标题、文件、标签）
- 相似度计算（本地）
- 报告生成

**推荐的工作流程：**
1. 首次运行：`--days 7` 对近期 PR 进行分类
2. 每周：`--days 30` 进行更广泛的扫描
3. 偶尔：`--all` 进行完整审计（警告其开销）

## 示例

### 基本用法
```
/pr-triage --repo opencode/opencode --days 7
```
分析最近 7 天内更新的 PR，输出报告。

### 完整审计
```
/pr-triage --repo anthropics/claude --all --output report.md
```
分析所有开放的 PR，将报告写入文件。

### 高阈值
```
/pr-triage --repo microsoft/vscode --threshold 90
```
仅标记非常明显的重复项。

### 仅显示顶部 PR
```
/pr-triage --repo facebook/react --days 30 --top 20
```
仅按质量评分显示前 20 个 PR。
