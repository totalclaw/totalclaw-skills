---
name: swiftui-empty-app-init
description: 通过使用 XcodeGen 生成单个“.xcodeproj”，在当前目录中初始化一个最小的 SwiftUI iOS 应用程序（除非明确请求，否则没有工作区、包或测试）。
description_en: >-
  Initializes a minimal SwiftUI iOS application in the current directory by using XcodeGen to generate a single ".xcodeproj" (no Workspace, packages, or tests unless explicitly requested).
description_ar: >-
  تهيئة الحد الأدنى من تطبيق SwiftUI iOS في الدليل الحالي باستخدام XcodeGen لإنشاء ".xcodeproj" واحد (لا يوجد مساحة العمل أو حزم أو اختبارات ما لم يتم طلب ذلك صراحة).
description_ms: >-
  Mulakan aplikasi iOS SwiftUI minimum dalam direktori semasa menggunakan XcodeGen untuk menjana satu ".xcodeproj" tunggal (tanpa ruang kerja, pakej atau ujian melainkan diminta secara jelas).
description_vi: >-
  Khởi tạo một ứng dụng SwiftUI iOS tối giản trong thư mục hiện tại bằng cách dùng XcodeGen tạo một ".xcodeproj" duy nhất (không có Không gian làm việc, gói hay kiểm thử trừ khi được yêu cầu rõ ràng).

---

# SwiftUI Empty App Init

## Overview
Initialize a clean, single-target SwiftUI iOS app in the current directory.
The project is generated using **XcodeGen** to produce a single `.xcodeproj`, leaving developers ready to start adding features immediately.

## Prerequisites
- Xcode installed and selected via `xcode-select`
- **XcodeGen** available on `PATH`

If any prerequisite is missing:
- Stop execution
- Tell the user exactly what is missing
- Do **not** attempt alternative scaffolding or auto-installation

## Inputs
- **Project name** (required)
- **Minimum iOS deployment target**
- **Optional bundle identifier** (or use default)

## Defaults (use without extra confirmation)
- Bundle identifier default: `com.example.<ProjectName>`
- Proceed immediately once required inputs are provided (do not ask extra confirmations)

## Core Requirements
The resulting project must:
- Be generated via **XcodeGen** (do not hand-author `project.pbxproj`)
- Use a single `.xcodeproj` (no `.xcworkspace`)
- Contain exactly one **app target**
- Use the SwiftUI `@main App` lifecycle
- Contain a minimal `ContentView` placeholder
- Contain a minimal `Info.plist` (avoid unnecessary scene or delegate keys)
- Contain **no Swift packages**
- Contain **no test targets** unless explicitly requested

## Generation
- Create a minimal `project.yml` using the provided inputs
- Generate `YourApp.xcodeproj` using XcodeGen
- Ensure the output matches all Core Requirements

## Expected Structure
- `project.yml`
- `YourApp.xcodeproj`
- `YourApp/` (app target source files)
- Optional config files only

No additional folders, packages, workspaces, scripts, or assets should be present.

## Minimal Verification (fast)
- Confirm `YourApp.xcodeproj` is generated successfully by XcodeGen.
- Confirm the default scheme exists (e.g., via a lightweight scheme listing).
- Do **not** boot simulators, build, install, or launch unless explicitly requested.

## Notes
- Keep the project minimal and unopinionated
- Do not add icons/scripts, packages, workspaces, or architecture scaffolding
- This skill is for **app initialization only**, not feature scaffolding
