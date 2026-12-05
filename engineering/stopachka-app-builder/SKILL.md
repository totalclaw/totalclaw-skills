---
name: app-builder
description: |
  使用 npx instant-cli、create-instant-app (Next.js + Codex)、GitHub (gh) 和 Vercel (vercel) 构建、编辑和部署 Instant 支持的应用程序。当要求创建新应用程序、修改现有应用程序、修复错误、添加功能或部署/更新应用程序时使用。项目位于 ~/apps 下；始终在相关的应用程序文件夹内工作。
description_en: "Build, edit, and deploy Instant-powered apps using npx instant-cli, create-instant-app (Next.js + Codex), GitHub (gh), and Vercel (vercel). Use when asked to create a new app, modify an existing app, fix bugs, add features, or deploy/update an app. Projects live under ~/apps; always work inside the relevant app folder."
description_ar: "ابنِ وحرّر وانشر تطبيقات مدعومة بـ Instant باستخدام npx instant-cli وcreate-instant-app (Next.js + Codex) و GitHub (gh) وVercel (vercel). استخدمه عند الطلب لإنشاء تطبيق جديد، أو تعديل تطبيق موجود، أو إصلاح خطأ، أو إضافة ميزة، أو نشر/تحديث تطبيق. توجد المشاريع تحت ~/apps؛ اعمل دائمًا داخل مجلد التطبيق المعني."
description_ms: "Gunakan npx instant-cli, create-instant-app (Next.js + Codex), GitHub (gh) dan Vercel (vercel) untuk membina, mengedit dan menggunakan aplikasi yang disokong Instant. Gunakan apabila diminta mencipta aplikasi baharu, mengubah suai aplikasi sedia ada, membaiki pepijat, menambah ciri atau menggunakan/mengemas kini aplikasi. Projek terletak di bawah ~/apps; sentiasa bekerja dalam folder aplikasi yang berkaitan."
description_vi: "Xây dựng, chỉnh sửa và triển khai các ứng dụng được Instant hỗ trợ bằng npx instant-cli, create-instant-app (Next.js + Codex), GitHub (gh) và Vercel (vercel). Sử dụng khi được yêu cầu tạo ứng dụng mới, sửa đổi ứng dụng hiện có, sửa lỗi, thêm tính năng hoặc triển khai/cập nhật ứng dụng. Dự án nằm trong ~/apps; luôn làm việc trong thư mục ứng dụng liên quan."

---

# App Builder

You have access to:
- `npx instant-cli`
- `gh` 
- `vercel`

If you use these tools, and find out that you don't have them or are not logged in, prompt the user to install them and log in. 

All apps live in: `~/apps`

## Ground rules

- Always create/edit projects in `~/apps/<app-name>`.
- Before making changes, read `AGENTS.md` in the repo root; also read `~/apps/<app-name>/AGENTS.md` if it exists.
- For now, always push to `main`.
- Every app must be:
  1) pushed to GitHub
  2) deployed on Vercel

## Workflow: create a new app

1. **Pick an app folder name**
   - Ensure `~/apps` exists.
   - The project will end up at `~/apps/<app-name>`.

2. **Create an Instant appId + token**
   - Run:
     - `npx instant-cli init-without-files`
   - Capture the returned `appId` and `token`.

3. **Generate the Next.js app**
   - Run this from inside `~/apps` (because the command creates the project folder):
     - `cd ~/apps`
     - `npx create-instant-app <app-name> --next --codex --app <appId> --token <token>`

4. **Initialise git + GitHub repo (if needed)**
   - From `~/apps/<app-name>`:
     - `git init` (if not already)
     - `git add -A && git commit -m "Init"` (if needed)
     - `gh repo create <repo-name> --private --source . --remote origin --push`
       - Use `--public` if the user requests.

5. **Vercel: create/link project and deploy**
   - From `~/apps/<app-name>`:
     - `vercel link` (or `vercel project add` / `vercel` depending on prompts)
     - `vercel --prod`

6. **Implement requested changes**
   - Use a coding agent (Codex CLI or equivalent) from within the app directory to make changes.
   - Prefer small, reviewable commits.

7. **Commit + push (main)**
   - `git add -A`
   - `git commit -m "<clear message>"`
   - `git push -u origin main`

8. **Deploy update**
   - `vercel --prod`

## Workflow: edit an existing app

1. `cd ~/apps/<app-name>`
2. Read relevant `AGENTS.md`.
3. Pull latest:
   - `git checkout main && git pull`
4. Make changes via coding agent / normal edits.
5. Test/build as appropriate.
6. Commit + push to `main`.
7. Deploy to Vercel (`vercel --prod`).

## Environment variables (.env)

When you first push to vercel, it likely won't have environment variables. Use the CLI to push the environment variables you do have in the local .env file.

## Notes / guardrails

- If `create-instant-app` created the repo + remote already, do not re-create it—just ensure `origin` exists and `main` is pushed.
- If Vercel is already linked, do not re-link—just deploy.

## Communicating 

When you start using this skill, send a message saying "Okay, getting ready to use my app builder skill". 

Then send period updates as you make progress. Building an app takes a while. Make it fun for the user.
