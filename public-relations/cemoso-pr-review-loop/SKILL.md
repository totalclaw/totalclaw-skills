---
name: pr-review-loop
description: |
  使用 Greptile 进行自主 PR 审查循环。当代理创建 PR 并需要自主处理代码审查反馈时使用 - 阅读 Greptile 审查、修复问题、推送修复、重新触发审查以及在分数为 4/5 以上时自动合并。在“pr review {url}”、“review my PR”等命令上触发，或者在 Greptile review webhook/poll 提供反馈时触发。
description_en: >-
  Autonomous PR review loop using Greptile. Use when an agent creates a PR and needs to autonomously handle code review feedback - read Greptile reviews, fix issues, push fixes, re-trigger reviews, and auto-merge when the score is 4/5 or above. Triggers on commands like "pr review {url}", "review my PR", or when a Greptile review webhook/poll provides feedback.
description_ar: >-
  حلقة مراجعة PR مستقلة باستخدام Greptile. استخدمه عندما ينشئ الوكيل PR ويحتاج إلى معالجة ملاحظات مراجعة الكود بشكل مستقل - قراءة مراجعة Greptile، إصلاح المشكلات، دفع الإصلاحات، إعادة تفعيل المراجعة والدمج التلقائي عند درجة 4/5 أو أعلى. يُفعَّل على أوامر مثل "pr review {url}"، "review my PR"، أو عندما يقدم webhook/استطلاع مراجعة Greptile ملاحظات.
description_ms: >-
  Gunakan Greptile untuk gelung semakan PR autonomi. Gunakan apabila agen mencipta PR dan perlu mengendalikan maklum balas semakan kod secara autonomi - baca semakan Greptile, betulkan isu, tolak pembetulan, cetus semula semakan dan gabungkan secara automatik apabila skor melebihi 4/5. Picu pada arahan seperti "pr review {url}", "review my PR", atau apabila webhook/poll semakan Greptile memberikan maklum balas.
description_vi: >-
  Sử dụng Greptile cho vòng lặp đánh giá PR tự động. Sử dụng khi tác nhân tạo PR và cần tự động xử lý phản hồi đánh giá mã - đọc đánh giá Greptile, sửa lỗi, đẩy bản sửa, kích hoạt lại đánh giá và tự động hợp nhất khi điểm trên 4/5. Kích hoạt trên các lệnh như "pr review {url}", "review my PR", hoặc khi webhook/poll đánh giá Greptile cung cấp phản hồi.

---

# PR Review Loop

Autonomous cycle: Greptile reviews PR → agent fixes feedback → pushes → re-triggers → repeats until score ≥ 4/5 or max rounds.

## Quick Start

When triggered with a PR URL or review payload:

```bash
# Run the review loop
bash scripts/pr-review-loop.sh <owner/repo> <pr-number>
```

Or invoke steps manually — see below.

## Workflow

### 1. Fetch Review

```bash
# Get latest Greptile review
gh api "/repos/{owner}/{repo}/pulls/{pr}/reviews" \
  --jq '[.[] | select(.user.login == "greptile-apps[bot]")] | last'

# Get inline comments
gh api "/repos/{owner}/{repo}/pulls/{pr}/comments" \
  --jq '[.[] | select(.user.login == "greptile-apps[bot]")]'
```

### 2. Parse Score

Look for confidence/quality score in review body. Greptile typically includes a score like `Score: X/5` or `Confidence: X/5`. Extract it:

- **Score ≥ 4/5** → auto-merge
- **Score < 4/5** → fix issues
- **No score found** → treat as needing fixes if there are comments, otherwise merge

### 3. Auto-Merge (score ≥ 4)

```bash
gh pr merge <number> --merge --delete-branch --repo <owner/repo>
```

### 4. Fix Issues (score < 4)

For each Greptile comment:
1. Read the file and line referenced
2. Understand the feedback
3. Apply the fix
4. Stage changes

Commit with a descriptive message listing each fix:
```
Address Greptile review feedback (round N)

- Fix X in path/to/file.ts
- Fix Y in path/to/other.ts
- Improve Z per reviewer suggestion
```

Push and re-trigger:
```bash
git push
gh pr comment <number> --repo <owner/repo> --body "@greptileai review"
```

### 5. Track State

Maintain `review-state.json` in workspace:
```json
{
  "owner/repo#123": {
    "rounds": 2,
    "maxRounds": 5,
    "lastScore": 3,
    "sameScoreCount": 1
  }
}
```

Update after each round. Check exit conditions:
- **rounds ≥ 5** → merge anyway, notify Master
- **sameScoreCount ≥ 2** (same score 2 rounds in a row) → merge anyway, notify Master

### 6. Escalation

- **Architectural decisions** (review mentions architecture, design patterns, breaking changes) → ping Master on Telegram, don't auto-fix
- **Max rounds reached** → merge + notify Master with summary
- **Unclear feedback** → ask Master

## Command Interface

Agents should respond to:
- `pr review <url>` — start review loop on a PR
- `pr review <owner/repo#number>` — same, by reference
- `pr status` — show active review loops and their state

## References

See `references/greptile-patterns.md` for common Greptile feedback patterns and fix strategies.
