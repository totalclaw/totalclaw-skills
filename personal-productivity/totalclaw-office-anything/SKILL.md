---
name: totalclaw-office-anything
displayName: TotalClaw Office Anything
description: 生成、读取、转换 Word / Excel / PowerPoint 及 WPS 文字 / 表格 / 演示（.wps/.et/.dps）文件，并调用本机办公软件导出 PDF。Windows 上走 Microsoft Office 或 WPS，macOS 上首选 WPS Office for Mac（其次 Microsoft Office、Keynote / Pages / Numbers），都可退回 LibreOffice。用户要写报告、做表格、做汇报 PPT、套模板批量出文件、把 doc/xls/ppt/wps/et/dps 转成新格式或 PDF、读取已有办公文件内容时使用。
version: 1.0.0
author: TotalClaw
platforms: windows, macos
keywords: word, excel, powerpoint, ppt, docx, xlsx, pptx, pdf, wps, keynote, 办公, 公文, 汇报
---

# TotalClaw Office Anything

用 JSON「项目文件」描述文档，一条命令生成 .docx / .xlsx / .pptx；再用本机办公软件导出 PDF、转换旧格式、打开给用户看。生成本身是纯 Python，不依赖装了哪个办公软件；办公软件只负责转换和导出。

所有命令都输出一个 JSON 对象：成功 `{"ok": true, ...}`，失败 `{"ok": false, "error": "..."}` 且退出码非 0。先看 `ok` 再继续。

## 准备（每台机器一次）

<!-- platform:windows -->
```powershell
python -m pip install -r requirements.txt
python -m pip install pywin32
python scripts\office.py doctor
```

`doctor` 里 `windows.suites.office` / `windows.suites.wps` 列出已注册的 Word / Excel / PowerPoint（WPS 文字 / 表格 / 演示）。导出顺序：Microsoft Office → WPS → LibreOffice。
<!-- /platform -->
<!-- platform:macos -->
```bash
python3 -m pip install -r requirements.txt
python3 scripts/office.py doctor
```

macOS 上以 **WPS Office for Mac** 为主：生成的 .docx / .xlsx / .pptx 直接用 WPS 打开编辑，`open` 默认用 WPS 打开，导出 PDF 首选 WPS。`doctor` 里 `macos.wps` 为 true 表示装了 WPS；`macos.office` / `macos.iwork` 是备用的 Microsoft Office 与 Pages / Numbers / Keynote。导出顺序：WPS → Microsoft Office → iWork → LibreOffice。

WPS for Mac 没有脚本接口，导出 PDF 是通过 macOS「辅助功能」点它自己的 文件 › 输出为PDF格式：

- 需要在 系统设置 › 隐私与安全性 › 辅助功能 里允许终端（或运行本工具的应用）。没开时 WPS 后端报错并自动换下一个后端。
- 导出时 WPS 窗口会到前台几秒，这期间不要操作键盘鼠标。
- WPS 是沙盒应用，只能不经询问地写入「下载」文件夹，所以源文件会先复制到「下载」里的一个隐藏临时文件夹，导出后移到目标位置并删除临时文件夹；源文件本身不会被 WPS 打开或修改。
- WPS 的「输出位置」需保持默认的「源文件夹」；改过的话工具会报错提示改回。
- 第一次用 Keynote / Pages / Numbers / Microsoft Office 导出时，macOS 会询问是否允许终端控制该应用，需要用户点允许（系统设置 › 隐私与安全性 › 自动化）。
<!-- /platform -->

`ready_to_build: true` 才能生成文件；缺库时按 `hint` 安装。下文命令里的 `office` 指 `python scripts/office.py`（Windows 用 `python scripts\office.py`，macOS 用 `python3 scripts/office.py`）。

## 选哪条路

| 用户要的 | 做法 |
|---|---|
| 新写一份 Word 报告 / 公文 | `new doc` → `doc heading/paragraph/list/table/image` → `build` |
| 新做一张 Excel 表 | `new sheet` → `sheet fill/set/format/chart` → `build` |
| 做一份汇报 PPT | 直接写 deck JSON（见 `reference/deck-spec.md`），`lint` → `build --pdf --verify` |
| 已有模板，批量替换内容 | 模板里写 `{{字段}}`，`fill 模板 -o 输出 --data '{...}'` |
| 读懂一个已有文件 | `inspect 文件` |
| 转格式 / 出 PDF | `export 源文件 -o 目标文件`（扩展名决定格式） |
| 让用户自己看看 | `open 文件`（macOS 装了 WPS 时默认用 WPS 打开） |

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

做 PPT 时直接写一份 deck JSON 最快，逐页命令适合小改。结构、版式和组件见 `reference/deck-spec.md`，排版规则见 `reference/design-rules.md`，`examples/deck-demo.json` 是一份 13 页的完整示例。

```bash
office layouts                                   # 版式和组件清单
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
- 字体默认用本机系统字体（Windows 微软雅黑，macOS 苹方）。文件要在另一种系统上打开且版式必须一致时，在 deck 的 theme 里写 `"fonts": {"heading": "...", "body": "..."}` 指定两边都有的字体。

## 排错

| 现象 | 处理 |
|---|---|
| `缺少 python-pptx` 等 | `pip install -r requirements.txt` |
| `所有后端都失败` | 看 `error` 里每个后端的原因；装 LibreOffice 后可用 `--via libreoffice` |
| lint 报「文字可能溢出」 | 删字、拆页，或把该元素 `size` 调小（不低于主题 `min`） |
| 图片不显示 | 路径相对于项目 JSON 所在目录；`build` 结果的 `warnings` 会列出缺失图片 |

<!-- platform:windows -->
- 报 `本机未注册 Word.Application`：没装 Microsoft Office，换 `--via wps` 或 `--via libreoffice`。
- 报 `缺少 pywin32`：`python -m pip install pywin32`。
<!-- /platform -->
<!-- platform:macos -->
- WPS 后端报「辅助功能」相关错误：系统设置 › 隐私与安全性 › 辅助功能，允许终端。
- WPS 报「输出位置不是源文件夹」：在 WPS 的「输出为PDF」窗口把输出位置改回「源文件夹」。
- 报 `AppleScript 失败 … -1743`：系统设置 › 隐私与安全性 › 自动化，允许终端控制对应应用。
<!-- /platform -->
