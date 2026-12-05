---
name: netlify
description: |
  使用 Netlify CLI (netlify) 创建/链接 Netlify 站点并从 GitHub 设置 CI/CD（持续部署），特别是对于 monorepos（一个存储库中的多个站点，如站点/<domain> 下的 Hugo 站点）。当 Avery 要求部署新站点、将存储库连接到 Netlify、配置构建/发布设置、设置环境变量、启用部署预览或自动创建 Netlify 站点时使用。
description_en: "Create/link Netlify sites using Netlify CLI (netlify) and set up CI/CD (continuous deployment) from GitHub, especially for monorepos (multiple sites in one repository, such as Hugo sites under sites/<domain>). Use when Avery asks to deploy a new site, connect a repository to Netlify, configure build/publish settings, set environment variables, enable deploy previews, or automatically create Netlify sites."
description_ar: "إنشاء/ربط مواقع Netlify وإعداد CI/CD (النشر المستمر) من GitHub باستخدام Netlify CLI (netlify)، خاصة للمستودعات الأحادية (مواقع متعددة في مستودع واحد، مثل مواقع Hugo تحت sites/<domain>). استخدمه عندما يطلب Avery نشر موقع جديد، ربط مستودع بـ Netlify، تكوين إعدادات البناء/النشر، تعيين متغيرات البيئة، تفعيل معاينات النشر أو إنشاء مواقع Netlify تلقائيًا."
description_ms: "Cipta/pautkan laman Netlify dan CI/CD (penghantaran berterusan) daripada GitHub Tetapan menggunakan Netlify CLI (netlify), terutamanya untuk monorepo (berbilang laman dalam satu repositori, seperti laman Hugo di bawah laman/<domain>). Gunakan apabila Avery meminta untuk menggunakan laman baharu, menyambungkan repositori ke Netlify, mengkonfigurasi Tetapan binaan/terbitan, Tetapan pemboleh ubah persekitaran, mendayakan pratonton penggunaan atau mencipta laman Netlify secara automatik."
description_vi: "Tạo/liên kết trang Netlify bằng Netlify CLI (netlify) và CI/CD (triển khai liên tục) từ GitHub Cài đặt, đặc biệt cho monorepo (nhiều trang trong một kho lưu trữ, như trang Hugo dưới sites/<domain>). Dùng khi Avery yêu cầu triển khai trang mới, kết nối kho lưu trữ với Netlify, cấu hình Cài đặt build/publish, Cài đặt biến môi trường, bật xem trước triển khai hoặc tự động tạo trang Netlify."

---

# netlify

Use the `netlify` CLI to create projects (“sites”), link local folders, and configure CI/CD from GitHub.

## Pre-reqs

- `netlify --version`
- Logged in (`netlify login`) **or** provide `--auth $NETLIFY_AUTH_TOKEN`.
- Know the Netlify team/account slug you want to create sites under (optional but recommended).

Helpful checks:

```bash
netlify status
netlify sites:list
```

## Monorepo pattern (recommended)

For **one repo with multiple sites** (e.g. `sites/seattlecustomboatparts.com`, `sites/floridacustomerboatparts.com`):

- Create **one Netlify site per domain**.
- Set the site’s **Base directory** to that subfolder.
- Put a `netlify.toml` *inside that subfolder*.

This keeps each domain’s build config self-contained.

### Hugo subfolder `netlify.toml`

Create `sites/<domain>/netlify.toml`:

```toml
[build]
  command = "hugo --minify"
  publish = "public"

[build.environment]
  HUGO_VERSION = "0.155.1"
```

(Adjust HUGO_VERSION as needed.)

## Fast workflow: create + link + init CI/CD

### 1) Create a Netlify site (project)
Run inside the site folder you want to deploy (base dir):

```bash
cd sites/<domain>
netlify sites:create --name <netlify-site-name> --account-slug <team> --with-ci
```

Notes:
- `--with-ci` starts CI hooks setup.
- If you need manual control, add `--manual`.

### 2) Link local folder to the created site
If not linked already:

```bash
netlify link
```

### 3) Connect to GitHub for continuous deployment

```bash
netlify init
```

This is usually interactive (select Git remote/repo + build settings). For automation we can pre-create `netlify.toml` and then accept defaults.

## Environment variables

Set per-site vars:

```bash
netlify env:set VAR_NAME value
netlify env:list
```

Useful for monorepos:
- `CONTACT_EMAIL` (or other shared config)

## Deploy

Manual deploys (handy for quick preview):

```bash
netlify deploy            # draft deploy
netlify deploy --prod     # production deploy
```

## Included scripts

- `scripts/hugo_netlify_toml.sh`: create a `netlify.toml` in a Hugo subfolder
- `scripts/netlify_monorepo_site.sh`: helper to create/link/init a site for a subfolder

When using scripts, prefer passing `NETLIFY_AUTH_TOKEN` via env for non-interactive runs.

---

## 中文说明

# netlify

使用 `netlify` CLI 创建项目（"站点"）、链接本地文件夹，并从 GitHub 配置 CI/CD。

## 前置条件

- `netlify --version`
- 已登录（`netlify login`）**或** 提供 `--auth $NETLIFY_AUTH_TOKEN`。
- 了解你想要在其下创建站点的 Netlify 团队/账户 slug（可选但推荐）。

有用的检查命令：

```bash
netlify status
netlify sites:list
```

## Monorepo 模式（推荐）

对于**一个仓库包含多个站点**的情况（例如 `sites/seattlecustomboatparts.com`、`sites/floridacustomerboatparts.com`）：

- **每个域名创建一个 Netlify 站点**。
- 将站点的 **Base directory** 设置为该子文件夹。
- 在*该子文件夹内*放置一个 `netlify.toml`。

这样可以使每个域名的构建配置保持自包含。

### Hugo 子文件夹的 `netlify.toml`

创建 `sites/<domain>/netlify.toml`：

```toml
[build]
  command = "hugo --minify"
  publish = "public"

[build.environment]
  HUGO_VERSION = "0.155.1"
```

（根据需要调整 HUGO_VERSION。）

## 快速工作流：创建 + 链接 + 初始化 CI/CD

### 1) 创建 Netlify 站点（项目）
在你想要部署的站点文件夹（基础目录）内运行：

```bash
cd sites/<domain>
netlify sites:create --name <netlify-site-name> --account-slug <team> --with-ci
```

注意：
- `--with-ci` 会启动 CI 钩子设置。
- 如果你需要手动控制，添加 `--manual`。

### 2) 将本地文件夹链接到已创建的站点
如果尚未链接：

```bash
netlify link
```

### 3) 连接到 GitHub 以实现持续部署

```bash
netlify init
```

这通常是交互式的（选择 Git 远程仓库/仓库 + 构建设置）。对于自动化场景，我们可以预先创建 `netlify.toml`，然后接受默认值。

## 环境变量

设置每个站点的变量：

```bash
netlify env:set VAR_NAME value
netlify env:list
```

对 monorepos 很有用：
- `CONTACT_EMAIL`（或其他共享配置）

## 部署

手动部署（便于快速预览）：

```bash
netlify deploy            # draft deploy
netlify deploy --prod     # production deploy
```

## 包含的脚本

- `scripts/hugo_netlify_toml.sh`：在 Hugo 子文件夹中创建 `netlify.toml`
- `scripts/netlify_monorepo_site.sh`：为子文件夹创建/链接/初始化站点的辅助脚本

使用脚本时，对于非交互式运行，优先通过 env 传递 `NETLIFY_AUTH_TOKEN`。
