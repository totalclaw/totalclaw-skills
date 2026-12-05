---
name: native-app-performance
description: Native macOS/iOS app performance profiling via xctrace/Time Profiler and CLI-only analysis of Instruments traces. Use when asked to profile, attach, record, or analyze Instruments .trace files, find hotspots, or optimize native app performance without opening Instruments UI.
description_zh: "通过 xctrace/Time Profiler 进行原生 macOS/iOS 应用性能分析，并仅用 CLI 分析 Instruments 跟踪记录。当被要求分析、附加、记录或分析 Instruments .trace 文件、查找热点，或在不打开 Instruments UI 的情况下优化原生应用性能时使用。"
description_ar: "تحليل أداء تطبيقات macOS/iOS الأصلية عبر xctrace/Time Profiler وتحليل مسارات Instruments عبر سطر الأوامر فقط. استخدمه عند طلب تحليل الأداء أو الإرفاق أو التسجيل أو تحليل ملفات .trace الخاصة بـ Instruments، أو إيجاد نقاط الاختناق، أو تحسين أداء التطبيقات الأصلية دون فتح واجهة Instruments."
description_ms: "Pemprofilan prestasi aplikasi asli macOS/iOS melalui xctrace/Time Profiler dan analisis jejak Instruments melalui CLI sahaja. Gunakan apabila diminta untuk memprofil, melampirkan, merakam atau menganalisis fail .trace Instruments, mencari titik panas atau mengoptimumkan prestasi aplikasi asli tanpa membuka UI Instruments."
description_vi: "Phân tích hiệu năng ứng dụng gốc macOS/iOS qua xctrace/Time Profiler và phân tích chỉ bằng CLI các bản ghi Instruments. Dùng khi được yêu cầu phân tích, đính kèm, ghi hoặc phân tích tệp .trace của Instruments, tìm điểm nóng hoặc tối ưu hiệu năng ứng dụng gốc mà không mở giao diện Instruments."
---

# Native App Performance (CLI-only)

Goal: record Time Profiler via `xctrace`, extract samples, symbolicate, and propose hotspots without opening Instruments.

## Quick start (CLI)

1) Record Time Profiler (attach):

```bash
# Start app yourself, then attach
xcrun xctrace record --template 'Time Profiler' --time-limit 90s --output /tmp/App.trace --attach <pid>
```

2) Record Time Profiler (launch):

```bash
xcrun xctrace record --template 'Time Profiler' --time-limit 90s --output /tmp/App.trace --launch -- /path/App.app/Contents/MacOS/App
```

3) Extract time samples:

```bash
scripts/extract_time_samples.py --trace /tmp/App.trace --output /tmp/time-sample.xml
```

4) Get load address for symbolication:

```bash
# While app is running
vmmap <pid> | rg -m1 "__TEXT" -n
```

5) Symbolicate + rank hotspots:

```bash
scripts/top_hotspots.py --samples /tmp/time-sample.xml \
  --binary /path/App.app/Contents/MacOS/App \
  --load-address 0x100000000 --top 30
```

## Workflow notes

- Always confirm you’re profiling the correct binary (local build vs /Applications). Prefer direct binary path for `--launch`.
- Ensure you trigger the slow path during capture (menu open/close, refresh, etc.).
- If stacks are empty, capture longer or avoid idle sections.
- `xcrun xctrace help record` and `xcrun xctrace help export` show correct flags.

## Included scripts

- `scripts/record_time_profiler.sh`: record via attach or launch.
- `scripts/extract_time_samples.py`: export time-sample XML from a trace.
- `scripts/top_hotspots.py`: symbolicate and rank top app frames.

## Gotchas

- ASLR means you must use the runtime `__TEXT` load address from `vmmap`.
- If using a new build, update the `--binary` path; symbols must match the trace.
- CLI-only flow: no need to open Instruments if stacks are symbolicated via `atos`.
