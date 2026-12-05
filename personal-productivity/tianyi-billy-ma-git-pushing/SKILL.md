---
name: git-pushing
description: 使用传统的提交消息暂存、提交和推送 git 更改。当用户想要提交并推送更改、提到推送到远程或要求保存并推送其工作时使用。当用户说“推送更改”、“提交并推送”、“推送此”、“推送到 github”或类似的 git 工作流程请求时也会激活。
description_en: >-
  Stage, commit, and push git changes using traditional commit messages. Used when the user wants to commit and push changes, mention pushing to a remote, or ask to save and push their work. Also activated when the user says "push changes", "commit and push", "push this", "push to github" or similar git Workflow process requests.
description_ar: >-
  قم بإعداد تغييرات git وتنفيذها ودفعها باستخدام رسائل الالتزام التقليدية. يُستخدم عندما يريد المستخدم الالتزام بالتغييرات ودفعها، أو ذكر الدفع إلى جهاز التحكم عن بُعد، أو طلب حفظ عمله ودفعه. يتم تنشيطه أيضًا عندما يقول المستخدم "ادفع التغييرات"، أو "التزم وادفع"، أو "ادفع هذا"، أو "ادفع إلى github" أو طلبات معالجة git سير العمل المشابهة.
description_ms: >-
  Stage, komit dan tolak perubahan git menggunakan mesej komit konvensional. Gunakan apabila pengguna ingin komit dan tolak perubahan, menyebut menolak ke remote atau meminta untuk menyimpan dan menolak kerja mereka. Juga diaktifkan apabila pengguna berkata "tolak perubahan", "komit dan tolak", "tolak ini", "tolak ke github" atau permintaan Aliran Kerja git yang serupa.
description_vi: >-
  Chuẩn bị, cam kết và đẩy các thay đổi git bằng thông điệp cam kết truyền thống. Sử dụng khi người dùng muốn cam kết và đẩy thay đổi, đề cập đến việc đẩy lên remote hoặc yêu cầu lưu và đẩy công việc của họ. Cũng kích hoạt khi người dùng nói "đẩy thay đổi", "cam kết và đẩy", "đẩy cái này", "đẩy lên github" hoặc các yêu cầu quy trình git Quy trình tương tự.

---

# Git Push Workflow

Stage all changes, create a conventional commit, and push to the remote branch.

## When to Use

Automatically activate when the user:
- Explicitly asks to push changes ("push this", "commit and push")
- Mentions saving work to remote ("save to github", "push to remote")
- Completes a feature and wants to share it
- Says phrases like "let's push this up" or "commit these changes"

## Workflow

**ALWAYS use the script** - do NOT use manual git commands:

```bash
bash skills/git-pushing/scripts/smart_commit.sh
```

With custom message:
```bash
bash skills/git-pushing/scripts/smart_commit.sh "feat: add feature"
```

Script handles: staging, conventional commit message, Claude footer, push with -u flag.
