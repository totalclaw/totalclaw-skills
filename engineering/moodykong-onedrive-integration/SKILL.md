---
name: onedrive-integration
description: 当用户使用 Telegram 或 WhatsApp 并想要查看完整文档或长文件时，将大/长文件复制到 OneDrive 进行共享。用于将文件放入 OneDrive 中的 OpenClaw 文件夹下并提供新的文件名/位置。
description_en: "Copy large/long files to OneDrive for sharing when users are using Telegram or WhatsApp and want to view full documents or long files. Used to place the file under the OpenClaw folder in OneDrive and provide a new filename/location."
description_ar: "انسخ الملفات الكبيرة/الطويلة إلى OneDrive لمشاركتها عندما يستخدم المستخدمون Telegram أو WhatsApp ويريدون عرض المستندات الكاملة أو الملفات الطويلة. يُستخدم لوضع الملف ضمن المجلد OpenClaw في OneDrive وتوفير اسم/موقع ملف جديد."
description_ms: "Apabila pengguna menggunakan Telegram atau WhatsApp dan ingin melihat dokumen penuh atau fail panjang, salin fail besar/panjang ke OneDrive untuk dikongsi. Digunakan untuk meletakkan fail di bawah folder OpenClaw dalam OneDrive dan menyediakan nama lokasi fail baharu."
description_vi: "Khi người dùng dùng Telegram hoặc WhatsApp và muốn xem tài liệu đầy đủ hoặc tệp dài, hãy sao chép tệp lớn/dài sang OneDrive để chia sẻ. Dùng để đặt tệp vào thư mục OpenClaw trong OneDrive và cung cấp tên/vị trí tệp mới."

---

# onedrive-integration

## Goal

When the user needs a *full* document / long file in Telegram/WhatsApp (where pasting is awkward), copy the file(s) into OneDrive so the user can open/share from there.

## Prerequisites

```bash
command -v python3
python3 --version
```

## Configuration (portable)

Machine-specific config lives alongside the skill:

- Example (do not edit): `~/.openclaw/skills/onedrive-integration/config.env.example`
- Real (machine-specific): `~/.openclaw/skills/onedrive-integration/config.env`

Keys:

- `ONEDRIVE_ROOT` (required) — e.g. `/mnt/c/Users/<windows_user>/OneDrive`
- `ONEDRIVE_SUBDIR` (optional) — default `openclaw`

If config is missing/unset, do **not** guess—ask Boss to confirm the correct OneDrive folder, then write `config.env`.

## Initialization / installation / onboarding

### Preferred (chat-first)

Because the primary interface is chat (Telegram), the preferred onboarding flow is:

1. Ask Boss to confirm the correct OneDrive root folder.
2. Write the real config file: `config.env`.
3. Run a smoke test by copying a small temp file.

### Optional (terminal)

If you are running in a real terminal, you can use the interactive onboarding script:

```bash
~/.openclaw/skills/onedrive-integration/scripts/onboard.sh
```

## How it works

Copy requested file(s) into:

- `${ONEDRIVE_ROOT}/${ONEDRIVE_SUBDIR}/` (defaults to `openclaw/`)

During copy, rename files to include their source path to avoid collisions.

### Rename rules

- Convert absolute path into a safe filename:
  - strip leading `/`
  - replace path separators (`/` and `\\`) with `-`
  - lowercase
  - replace any non `[a-z0-9._-]` with `-`
  - collapse multiple `-`

Examples:
- `/home/miles/folder1/file1.md` → `wsl-home-miles-folder1-file1.md`
- `/mnt/c/Users/<user>/folder1/file1.md` → `c-users-<user>-folder1-file1.md`

### Implementation

Canonical executable lives inside the skill folder:

- `~/.openclaw/skills/onedrive-integration/scripts/copy_to_onedrive.py`

Run:

```bash
~/.openclaw/skills/onedrive-integration/scripts/copy_to_onedrive.py <paths...>
```

(Reads `config.env` automatically.)

Optional overrides:

- `.../copy_to_onedrive.py --onedrive-root "..." --subdir "..." <paths...>`
- `.../copy_to_onedrive.py --config /path/to/config.env <paths...>`

The script:

- creates `${ONEDRIVE_ROOT}/${ONEDRIVE_SUBDIR}/` if missing
- copies files (preserve timestamps)
- prints the destination paths (no secrets)

## Notes

- If the request is a *browser-only* document (no local file), download it to a temp path first, then copy.
- If `ONEDRIVE_ROOT` is unset, do **not** guess—ask for confirmation.

## Executables / bin placement

- Keep the canonical script inside the skill folder.
- Optional: symlink into a common PATH dir (only if you want a short command):

```bash
mkdir -p ~/.local/bin
ln -sf ~/.openclaw/skills/onedrive-integration/scripts/copy_to_onedrive.py ~/.local/bin/copy-to-onedrive
```
