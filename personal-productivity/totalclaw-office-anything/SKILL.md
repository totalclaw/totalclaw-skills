---
name: totalclaw-office-anything
displayName: TotalClaw Office Anything
description: "生成、读取和转换 Word、Excel、PowerPoint 及 WPS（.wps/.et/.dps）文件，并用本机办公软件导出 PDF：Windows 用 Microsoft Office 或 WPS，macOS 优先 WPS Office for Mac，都可退回 LibreOffice。支持中文、英文、阿拉伯文（自动从右往左排版）等多语言内容。用于写报告、做表格、做汇报 PPT、按模板批量出文件、转换旧格式、读取已有办公文件。"
description_en: "Create, read and convert Word, Excel, PowerPoint and WPS (.wps/.et/.dps) files, and export PDF with the office suite on the computer: Microsoft Office or WPS on Windows, WPS Office for Mac first on macOS, LibreOffice as fallback on both. Handles Chinese, English, Arabic (automatic right-to-left layout) and other languages. Use it for reports, spreadsheets, presentation decks, template-based batch documents, converting old formats and reading existing office files."
description_ar: "إنشاء ملفات Word وExcel وPowerPoint وWPS (.wps/.et/.dps) وقراءتها وتحويلها، وتصديرها إلى PDF باستخدام برنامج المكتب المثبت على الجهاز: Microsoft Office أو WPS على Windows، وWPS Office for Mac أولًا على macOS، مع LibreOffice بديلًا على النظامين. يدعم الصينية والإنجليزية والعربية (تخطيط تلقائي من اليمين إلى اليسار) ولغات أخرى. يُستخدم لكتابة التقارير وإعداد الجداول والعروض التقديمية وإنشاء المستندات دفعةً واحدة من القوالب وتحويل الصيغ القديمة وقراءة ملفات المكتب الموجودة."
description_ms: "Cipta, baca dan tukar fail Word, Excel, PowerPoint dan WPS (.wps/.et/.dps), serta eksport ke PDF menggunakan perisian pejabat pada komputer: Microsoft Office atau WPS di Windows, WPS Office for Mac diutamakan di macOS, dengan LibreOffice sebagai sandaran pada kedua-duanya. Menyokong bahasa Cina, Inggeris, Arab (susun atur kanan-ke-kiri automatik) dan bahasa lain. Gunakan untuk laporan, hamparan, slaid pembentangan, dokumen berkelompok daripada templat, menukar format lama dan membaca fail pejabat sedia ada."
description_vi: "Tạo, đọc và chuyển đổi tệp Word, Excel, PowerPoint và WPS (.wps/.et/.dps), xuất PDF bằng bộ phần mềm văn phòng trên máy: Microsoft Office hoặc WPS trên Windows, ưu tiên WPS Office for Mac trên macOS, LibreOffice làm dự phòng trên cả hai. Hỗ trợ tiếng Trung, tiếng Anh, tiếng Ả Rập (tự động bố cục từ phải sang trái) và các ngôn ngữ khác. Dùng để viết báo cáo, lập bảng tính, làm slide thuyết trình, tạo hàng loạt tài liệu từ mẫu, chuyển đổi định dạng cũ và đọc tệp văn phòng có sẵn."
version: 1.1.0
author: TotalClaw
platforms: windows, macos
keywords: word, excel, powerpoint, ppt, docx, xlsx, pptx, pdf, wps, keynote, arabic, rtl, 办公, 公文, 汇报
---

# TotalClaw Office Anything

用 JSON「项目文件」描述文档，一条命令生成 .docx / .xlsx / .pptx；再用本机办公软件导出 PDF、转换旧格式、打开给用户看。生成本身是纯 Python，不依赖装了哪个办公软件；办公软件只负责转换和导出。

所有命令都输出一个 JSON 对象：成功 `{"ok": true, ...}`，失败 `{"ok": false, "error": "..."}` 且退出码非 0。每一步先看 `ok` 再继续；`error` 是中文，转述给用户时换成用户的语言。

下文的 `office` 指 `python scripts/office.py`（Windows 写 `python scripts\office.py`，macOS 写 `python3 scripts/office.py`），在技能目录下运行。

## 工作流程

1. **检查环境**（每台机器一次）：`office doctor`，`ready_to_build` 为 true 才能生成文件。
2. **写内容**：`office new …` 建项目，再用 `doc` / `sheet` / `deck` 命令逐步添加；PPT 直接写 deck JSON 更快。
3. **检查**：PPT 先 `office lint`，error 必须为 0，warn 逐条处理。
4. **生成**：`office build 项目.json -o 文件 [--pdf] [--verify]`。
5. **交付**：告诉用户文件路径；需要时 `office open 文件` 直接打开给用户看。

## 快速开始

```bash
office doctor
office new doc report.json --title "季度工作报告"
office doc heading report.json "一、总体情况" --level 1
office doc paragraph report.json "本季度共完成 12 个系统接入。"
office build report.json -o report.docx --pdf
```

结果里 `output` 是 .docx 路径，`pdf.output` 是 PDF 路径，`pdf.via` 是实际完成导出的办公软件。

## 准备（每台机器一次）

<!-- platform:windows -->
```powershell
python -m pip install -r requirements.txt
python scripts\office.py doctor
```

`requirements.txt` 在 Windows 上会一并装好 pywin32（调用 Office / WPS 要用）。`doctor` 里 `windows.suites.office` / `windows.suites.wps` 列出已注册的 Word / Excel / PowerPoint（WPS 文字 / 表格 / 演示）。导出顺序：Microsoft Office → WPS → LibreOffice。

`doctor` 的 `windows.desktop_session` 为 false 表示当前不在已登录的桌面会话里（例如通过 SSH 或作为服务运行）。这种情况下 Office / WPS 会卡在看不见的对话框上，所以工具直接跳过它们，只能用 LibreOffice 导出。
<!-- /platform -->
<!-- platform:macos -->
```bash
python3 -m pip install -r requirements.txt
python3 scripts/office.py doctor
```

macOS 上以 **WPS Office for Mac** 为主：生成的 .docx / .xlsx / .pptx 直接用 WPS 打开编辑，`open` 默认用 WPS 打开，导出 PDF 首选 WPS。`doctor` 里 `macos.wps` 为 true 表示装了 WPS；`macos.office` / `macos.iwork` 是备用的 Microsoft Office 与 Pages / Numbers / Keynote。导出顺序：WPS → Microsoft Office → iWork → LibreOffice。

WPS for Mac 没有脚本接口，导出 PDF 是通过 macOS「辅助功能」点它自己的 文件 › 输出为PDF格式：

- 需要在 系统设置 › 隐私与安全性 › 辅助功能 里允许终端（或运行本工具的应用）。没开时 WPS 后端报错并自动换下一个后端。
- 导出时 WPS 窗口会到前台几秒，这期间不要操作键盘鼠标；开始前先告诉用户。
- WPS 是沙盒应用，只能不经询问地写入「下载」文件夹，所以源文件会先复制到「下载」里的一个隐藏临时文件夹，导出后移到目标位置并删除临时文件夹；源文件本身不会被 WPS 打开或修改。
- WPS 的「输出位置」需保持默认的「源文件夹」；改过的话工具会报错提示改回。
- 第一次用 Keynote / Pages / Numbers / Microsoft Office 导出时，macOS 会询问是否允许终端控制该应用，需要用户点允许（系统设置 › 隐私与安全性 › 自动化）。
<!-- /platform -->

缺库时 `doctor` 的 `hint` 会给出安装命令。

## 选哪条路

| 用户要的 | 做法 |
|---|---|
| 新写一份 Word 报告 / 公文 | `new doc` → `doc heading/paragraph/list/table/image` → `build` |
| 新做一张 Excel 表 | `new sheet` → `sheet fill/set/format/chart` → `build` |
| 做一份汇报 PPT | 直接写 deck JSON（见 `reference/deck-spec.md`），`lint` → `build --pdf --verify` |
| 已有模板，批量替换内容 | 模板里写 `{{字段}}`，`fill 模板 -o 输出 --data '{...}'` |
| 读懂一个已有文件 | `inspect 文件` |
| 转格式 / 出 PDF | `export 源文件 -o 目标文件`（目标扩展名决定格式） |
| 让用户自己看看 | `open 文件`（macOS 装了 WPS 时默认用 WPS 打开） |
| 用户问这个技能怎么用 | 按用户语言给对应的使用手册：`README.md`（中文）、`README.en.md`、`README.ar.md`、`README.ms.md`、`README.vi.md` |

## Word

```bash
office new doc report.json --title "季度工作报告"
office doc heading report.json "一、总体情况" --level 1
office doc paragraph report.json "本季度共完成……" -p align=justify -p indent=24
office doc list report.json "完成系统接入" "上线移动审批" --ordered
office doc table report.json --rows '[["部门","完成率"],["办公室","100%"]]' --caption "表 1 各部门进度"
office doc image report.json chart.png --width 14cm --caption "图 1 趋势"
office doc toc report.json --at 0          # 在最前面插目录（打开后右键“更新域”）
office doc style report.json 强调 -p bold=true -p color=#C00000
office doc paragraph report.json "请于周五前反馈" --style 强调
office build report.json -o report.docx --pdf
```

改内容：`doc set 序号 --text ...`、`doc remove 序号`、`doc move 从 到`、`doc replace 旧 新`。序号从 0 开始，`show report.json` 看大纲和序号。每次修改都可 `undo report.json` 撤销。

## Excel

```bash
office new sheet sales.json --title "销售"
office sheet rename sales.json "明细"
office sheet fill sales.json A1 --rows '[["地区","Q1","Q2"],["华东",120,135],["华南",98,110]]'
office sheet set sales.json D1 "合计" -p bold=true
office sheet set sales.json D2 "=SUM(B2:C2)" -p fmt=#,##0
office sheet format sales.json A1:D1 -p bold=true -p fill=#DDEBF7 -p align=center
office sheet layout sales.json --width A=14 --freeze A2 --filter A1:D3
office sheet chart sales.json --json '{"chart":"column","data":"B1:C3","categories":"A2:A3","anchor":"F2","title":"季度对比"}'
office build sales.json -o sales.xlsx
```

`-s/--sheet` 选工作表（序号或名称，默认第一个）。以 `=` 开头的值是公式，打开文件时由 Excel / WPS / Numbers 计算。

## PowerPoint

做 PPT 时直接写一份 deck JSON 最快，逐页命令适合小改。结构、版式和组件见 `reference/deck-spec.md`，排版规则见 `reference/design-rules.md`，`examples/deck-demo.json` 是一份 13 页的完整示例。版式只认规格里列出的字段，写错字段名会直接报错并列出可用字段。

```bash
office layouts                                   # 版式和组件清单（含每个版式的字段）
office themes                                    # 主题：business / academic / consulting / government / tech / minimal
office lint deck.json                            # 先查：出界、字太小、溢出、重叠、对比度
office build deck.json -o deck.pptx --pdf --verify
office verify deck.pdf --preview previews/       # 每页渲染成 PNG，自己看一遍
```

小改：`deck add deck.json --layout cards --json '{...}'`、`deck set deck.json 3 --json '{"title":"新标题"}'`、`deck element deck.json 3 --json '{"type":"pill",...}'`、`deck move / duplicate / remove`、`deck theme deck.json government`。

交付前必须：`lint` 无 error 且 warn 都处理过；`build --pdf --verify` 的 `verify.ok` 为 true；用 `--preview` 出图看过至少封面和两张内容页。

## 已有文件

```bash
office inspect 合同模板.docx                 # 段落、标题级别、表格、{{占位符}} 清单
office inspect 报表.xlsx --max-rows 20
office inspect 汇报.pptx                     # 每页形状、文字、表格、图表、备注
office fill 合同模板.docx -o 合同-张三.docx --data '{"name":"张三","amount":"12,000"}'
office export 旧文件.doc -o 新文件.docx       # 也支持 .xls/.ppt/.wps/.et/.dps 等
office export 汇报.pptx -o 汇报.pdf --via libreoffice
```

WPS 原生格式 .wps / .et / .dps 与 Office 97-2003 的 .doc / .xls / .ppt 是同一种存储格式：`inspect` 会先在临时目录转成 .docx/.xlsx/.pptx 再读（原文件不动），`export x.docx -o x.wps` 可生成 WPS 原生格式（需要 LibreOffice）。

`fill` 能处理被 Word 拆成多段的占位符，保留第一段的格式；`missing` 列出模板里有、数据里没给的字段。xlsx 里整格就是一个占位符时会按原类型写入（数字仍是数字）。

## 多语言内容

- 文件内容可以是任何语言：中文、英文、阿拉伯文、马来文、越南文等直接写进项目文件即可，不需要额外设置。
- **阿拉伯文 / 希伯来文自动从右往左排版**。项目里的 `direction` 默认 `auto`：这类字母占多数时整份文件按从右往左处理——Word 段落和表格从右往左、Excel 工作表从右往左（A 列在右）、PPT 整页左右镜像（标题色条、卡片、时间轴从右开始，页码在左下）。每一段仍按自己的首个字母定方向，所以阿语稿里的英文行、英文稿里的阿语行都会正确显示。要强制指定时在项目顶层写 `"direction": "rtl"` 或 `"ltr"`（Excel 也可写在单个工作表上）。
- 字体：中文用系统字体（Windows 微软雅黑，macOS 苹方）；阿拉伯文 / 希伯来文用 Arial（Office 的「复杂文种」字体槽），缺字时办公软件会按字符自动换字体。拉丁字母语言（英、马来、越南文）用主题字体。
- 文件要在另一种系统上打开且版式必须一致时，在 deck 的 theme 里写 `"fonts": {"heading": "...", "body": "...", "complex": "..."}` 指定两边都有的字体。
- 和用户沟通用用户的语言；命令输出里的说明文字是中文，转述时翻译过去。

## 使用约束

- 输出文件已存在时默认报错，确认可以覆盖再加 `--overwrite`；`fill` 和 `export` 不允许输出覆盖源文件。
- 生成和读取都不联网，不安装任何东西；`requirements.txt` 只列 PyPI 上的公开包。
<!-- platform:windows -->
- 导出时 Word / Excel 用独立的后台实例，导完只退出这个实例；PowerPoint 只有一个实例，若用户已打开则复用、只关闭本工具打开的那个演示文稿。不会结束任何办公软件进程，用户正在编辑的文档不受影响。
- 某个后端报错时会自动换下一个，结果里 `via` 是实际完成导出的后端，`skipped` 是失败的后端及原因。WPS 与 Microsoft Office 都装了时，可用 `--via wps` 指定 WPS。
<!-- /platform -->
<!-- platform:macos -->
- 导出前本来没开的应用（WPS、Keynote 等），导完会退出；用户已经开着的应用不退出，只关闭本工具为导出打开的那个窗口，用户自己打开的文档不动。
- 某个后端报错时会自动换下一个，结果里 `via` 是实际完成导出的后端，`skipped` 是失败的后端及原因，`notes` 是不影响结果的提示（例如 WPS 窗口没能自动关上）。WPS 之外想指定后端用 `--via office|iwork|libreoffice`。
- WPS for Mac 只用来导出 PDF 和给用户打开文件；转 .docx/.wps/.et/.dps 等格式由 LibreOffice 完成。
<!-- /platform -->

## 排错

| 现象 | 处理 |
|---|---|
| `缺少 python-pptx` 等 | `pip install -r requirements.txt` |
| `所有后端都失败` | 看 `error` 里每个后端的原因；装 LibreOffice 后可用 `--via libreoffice` |
| lint 报「文字可能溢出」 | 删字、拆页，或把该元素 `size` 调小（不低于主题 `min`） |
| `xx 版式不认识字段` / `缺少 items` | 按报错里列出的字段改 deck JSON，或看 `office layouts` |
| 图片不显示 | 路径相对于项目 JSON 所在目录；`build` 结果的 `warnings` 会列出缺失图片 |
| 阿拉伯文排成了从左往右 | 内容里阿拉伯字母不占多数时 `auto` 判为 `ltr`；在项目顶层写 `"direction": "rtl"` |

<!-- platform:windows -->
- 报 `本机未注册 Word.Application`：没装 Microsoft Office，换 `--via wps` 或 `--via libreoffice`。
- 报 `缺少 pywin32`：`python -m pip install pywin32`。
- 报 `当前进程运行在 Session 0`：在已登录的桌面上运行，或用 `--via libreoffice`。
<!-- /platform -->
<!-- platform:macos -->
- WPS 后端报「辅助功能」相关错误：系统设置 › 隐私与安全性 › 辅助功能，允许终端。
- WPS 报「输出位置不是源文件夹」：在 WPS 的「输出为PDF」窗口把输出位置改回「源文件夹」。
- 报 `AppleScript 失败 … -1743`：系统设置 › 隐私与安全性 › 自动化，允许终端控制对应应用。
<!-- /platform -->
