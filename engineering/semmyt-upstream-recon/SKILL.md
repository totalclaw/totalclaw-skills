---
name: upstream-recon
description: |
  在与开源项目交互之前对其进行调查——PR、问题或评论。
  使用之前：提出问题、提交 PR 或评论现有线程。
  触发条件：“上游侦察”、“我应该公关这个吗”、“他们会合并吗”、
  “检查项目”、“调查回购协议”、“公关策略”、“提出问题”、
  “检查现有问题”、“我应该发表评论吗”或用户想要的任何时间
  与他们不维护的存储库进行交互。
  在要提交问题或 PR 时也要主动使用 - 检查现有的
  线程可以防止重复和浪费精力。
description_en: >-
  Investigate an open-source project before interacting with it — PRs, issues, or comments. Use before: asking a question, submitting a PR, or commenting on an existing thread. Triggers: "upstream recon", "should I PR this", "will they merge it", "check the project", "investigate the repo", "PR strategy", "ask a question", "check existing issues", "should I comment", or any time the user wants to interact with a repository they don't maintain. Also use proactively when about to file an issue or PR — checking existing threads prevents duplicates and wasted effort.
description_ar: >-
  تحقّق من مشروع مفتوح المصدر قبل التفاعل معه — PR أو مشكلة أو تعليق. استخدمه قبل: طرح سؤال، أو تقديم PR، أو التعليق على خيط موجود. يُفعَّل عند: "استطلاع المنبع"، "هل يجب أن أقدم PR لهذا"، "هل سيدمجونه"، "تحقق من المشروع"، "تحقق من المستودع"، "استراتيجية PR"، "اطرح سؤالًا"، "تحقق من المشكلات الموجودة"، "هل يجب أن أعلّق" أو أي وقت يريد فيه المستخدم التفاعل مع مستودع لا يصونه. استخدمه أيضًا بشكل استباقي عند تقديم مشكلة أو PR — فحص الخيوط الموجودة يمنع التكرار وإهدار الجهد.
description_ms: >-
  Siasat projek sumber terbuka sebelum berinteraksi dengannya—PR, isu atau komen. Sebelum penggunaan: ajukan soalan, hantar PR atau komen pada urutan sedia ada. Pencetus: "peninjauan huluan", "patutkah saya buat PR untuk ini", "adakah mereka akan gabungkan", "semak projek", "siasat repo", "strategi PR", "ajukan soalan", "semak isu sedia ada", "patutkah saya komen" atau bila-bila masa pengguna mahu berinteraksi dengan repositori yang tidak mereka selenggara. Gunakan secara proaktif juga semasa hendak menghantar isu atau PR - menyemak urutan sedia ada mengelakkan pertindihan dan pembaziran usaha.
description_vi: >-
  Điều tra dự án mã nguồn mở trước khi tương tác với nó — PR, issue hoặc bình luận. Dùng trước khi: đặt câu hỏi, gửi PR hoặc bình luận vào luồng hiện có. Điều kiện kích hoạt: "trinh sát upstream", "tôi có nên gửi PR cái này không", "họ có merge không", "kiểm tra dự án", "điều tra repo", "chiến lược PR", "đặt câu hỏi", "kiểm tra issue hiện có", "tôi có nên bình luận không" hoặc bất cứ khi nào người dùng muốn tương tác với kho lưu trữ mà họ không bảo trì. Cũng chủ động dùng khi sắp gửi issue hoặc PR - kiểm tra các luồng hiện có giúp tránh trùng lặp và lãng phí công sức.

---

# Upstream Recon

Investigate a repo's culture and existing threads before interacting. Prevents
duplicate issues, wasted PR effort, and uninformed comments.

**Arguments**: `<owner/repo> [topic-keyword]`

## Procedure

Use `gh` CLI throughout. Run independent queries in parallel.

1. **Repo metadata** — stars, forks, license, last push date, archived status
2. **Top 10 contributors** — commit counts. Is it one person with 90%+ commits?
3. **Existing issues search** — search open AND closed issues for the topic keyword.
   Check for duplicates, prior art, and maintainer responses. Report what was found.
4. **Recent 30 PRs** (all states) — get the lay of the land
5. **Merged PRs** (last 20) — who merges them? How fast? What types get accepted?
6. **Closed-without-merge PRs** (last 50, filter `mergedAt == null`) — deep-dive
   2-3 notable rejections: read comments for maintainer reasoning
7. **Open PRs** — how many sit with 0 reviews? For how long?
8. **Topic deep-dive** (if keyword given) — read comments on 2-3 most relevant
   existing issues/PRs to understand maintainer sentiment and community workarounds

## Analysis Dimensions

- **Governance**: Solo maintainer / small team / community-driven
- **External PR reception**: Welcoming / selective (bugs yes, features no) / closed shop
- **Issue responsiveness**: How fast do maintainers respond to issues? Do they engage or auto-close?
- **Merge velocity**: Days from open to merge for external contributors
- **Rejection patterns**: Ghosted? "Building it myself"? "File issue first"? Bot auto-closed?
- **Topic overlap**: Has this been attempted or discussed before? Active workarounds?

## Recommendation

End the report with one of:

- **MERGE-LIKELY** — project merges external feature PRs, no competing work, maintainer receptive
- **MERGE-UNLIKELY** — maintainer builds features themselves, similar PRs closed/ignored, feature contradicts direction
- **FILE-ISSUE-FIRST** — feature not yet discussed, maintainer is selective but responsive to issues, gauge interest before coding
- **COMMENT-ON-EXISTING** — existing issue/PR already covers this, add your workaround or +1 there instead
- **DUPLICATE-EXISTS** — exact issue already filed, do not create another

Include concrete next steps (e.g., "comment on #13738 with your workaround",
"start with a bug fix PR to build credibility", "file an issue referencing #189",
"fork and maintain independently").
