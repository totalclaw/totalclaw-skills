---
name: macos-spm-app-packaging
description: |
  无需 Xcode 项目即可搭建、构建和打包基于 SwiftPM 的 macOS 应用程序。当您需要从头开始的 macOS 应用程序布局、SwiftPM 目标/资源、自定义 .app 捆绑程序集脚本或 Xcode 外部的签名/公证/appcast 步骤时使用。
description_en: "Set up, build, and package SwiftPM-based macOS apps without an Xcode project. Use when you need a from-scratch macOS app layout, SwiftPM targets/resources, custom .app bundle assembly scripts, or signing/notarization/appcast steps outside Xcode."
description_ar: "أنشئ وابنِ وحزم تطبيقات macOS القائمة على SwiftPM دون مشروع Xcode. استخدمه عندما تحتاج إلى تخطيط تطبيق macOS من الصفر، أو أهداف/موارد SwiftPM، أو نصوص تجميع حزمة .app مخصصة، أو خطوات التوقيع/التوثيق/appcast خارج Xcode."
description_ms: "Sediakan, bina dan pakejkan aplikasi macOS berasaskan SwiftPM tanpa projek Xcode. Gunakan apabila anda memerlukan susun atur aplikasi macOS dari awal, sasaran/sumber SwiftPM, skrip pemasangan bundle .app tersuai atau langkah tandatangan/notari/appcast di luar Xcode."
description_vi: "Thiết lập, xây dựng và đóng gói ứng dụng macOS dựa trên SwiftPM mà không cần dự án Xcode. Dùng khi bạn cần bố cục ứng dụng macOS từ đầu, mục tiêu/tài nguyên SwiftPM, tập lệnh lắp gói .app tùy chỉnh hoặc các bước ký/notarization/appcast bên ngoài Xcode."

---

# macOS SwiftPM App Packaging (No Xcode)

## Overview
Bootstrap a complete SwiftPM macOS app folder, then build, package, and run it without Xcode. Use `assets/templates/bootstrap/` for the starter layout and `references/packaging.md` + `references/release.md` for packaging and release details.

## Two-Step Workflow
1) Bootstrap the project folder
   - Copy `assets/templates/bootstrap/` into a new repo.
   - Rename `MyApp` in `Package.swift`, `Sources/MyApp/`, and `version.env`.
   - Customize `APP_NAME`, `BUNDLE_ID`, and versions.

2) Build, package, and run the bootstrapped app
   - Copy scripts from `assets/templates/` into your repo (for example, `Scripts/`).
   - Build/tests: `swift build` and `swift test`.
   - Package: `Scripts/package_app.sh`.
   - Run: `Scripts/compile_and_run.sh` (preferred) or `Scripts/launch.sh`.
   - Release (optional): `Scripts/sign-and-notarize.sh` and `Scripts/make_appcast.sh`.
   - Tag + GitHub release (optional): create a git tag, upload the zip/appcast to the GitHub release, and publish.

## Templates
- `assets/templates/package_app.sh`: Build binaries, create the .app bundle, copy resources, sign.
- `assets/templates/compile_and_run.sh`: Dev loop to kill running app, package, launch.
- `assets/templates/build_icon.sh`: Generate .icns from an Icon Composer file (requires Xcode install).
- `assets/templates/sign-and-notarize.sh`: Notarize, staple, and zip a release build.
- `assets/templates/make_appcast.sh`: Generate Sparkle appcast entries for updates.
- `assets/templates/setup_dev_signing.sh`: Create a stable dev code-signing identity.
- `assets/templates/launch.sh`: Simple launcher for a packaged .app.
- `assets/templates/version.env`: Example version file consumed by packaging scripts.
- `assets/templates/bootstrap/`: Minimal SwiftPM macOS app skeleton (Package.swift, Sources/, version.env).

## Notes
- Keep entitlements and signing configuration explicit; edit the template scripts instead of reimplementing.
- Remove Sparkle steps if you do not use Sparkle for updates.
- Sparkle relies on the bundle build number (`CFBundleVersion`), so `BUILD_NUMBER` in `version.env` must increase for each update.
- For menu bar apps, set `MENU_BAR_APP=1` when packaging to emit `LSUIElement` in Info.plist.
