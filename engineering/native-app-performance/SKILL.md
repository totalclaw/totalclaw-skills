---
name: native-app-performance
description: |
  通过 xctrace/Time Profiler 进行本机 macOS/iOS 应用程序性能分析以及仅 CLI 分析仪器跟踪。当要求在不打开 Instruments UI 的情况下分析、附加、记录或分析 Instruments .trace 文件、查找热点或优化本机应用程序性能时使用。
description_en: "Native macOS/iOS app performance profiling via xctrace/Time Profiler and CLI-only analysis of Instruments traces. Use when asked to profile, attach to, record or analyze Instruments .trace files, find hotspots or optimize native app performance without opening the Instruments UI."
description_ar: "تحليل أداء تطبيقات macOS/iOS الأصلية عبر xctrace/Time Profiler وتحليل مسارات أدوات Instruments فقط لـ CLI. استخدمها عند الطلب لتحليل أو إرفاق أو تسجيل أو تحليل ملفات Instruments .trace دون فتح واجهة Instruments، أو العثور على النقاط الساخنة أو تحسين أداء التطبيقات الأصلية."
description_ms: "Analisis prestasi aplikasi macOS/iOS asli melalui xctrace/Time Profiler serta analisis jejak instrumen CLI sahaja. Gunakan apabila diminta untuk menganalisis, melampirkan, merakam atau menganalisis fail .trace Instruments tanpa membuka UI Instruments, mencari titik panas atau mengoptimumkan prestasi aplikasi asli."
description_vi: "Phân tích hiệu năng ứng dụng gốc macOS/iOS qua xctrace/Time Profiler và phân tích dấu vết công cụ chỉ CLI. Sử dụng khi được yêu cầu phân tích, đính kèm, ghi hoặc phân tích tệp .trace của Instruments, tìm điểm nóng hoặc tối ưu hiệu năng ứng dụng gốc mà không mở giao diện Instruments."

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
