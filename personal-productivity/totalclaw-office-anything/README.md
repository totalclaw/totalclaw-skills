# TotalClaw Office Anything 使用手册

**中文** · [English](README.en.md) · [العربية](README.ar.md) · [Bahasa Melayu](README.ms.md) · [Tiếng Việt](README.vi.md)

让 TotalClaw 助手直接帮你写 Word 报告、做 Excel 表格、做汇报 PPT，并用你电脑上的办公软件（Microsoft Office 或 WPS）导出 PDF。

## 能做什么

| 你想要的 | 例子 |
|---|---|
| 写 Word 文档 | 工作报告、公文、通知、会议纪要，带标题层级、列表、表格、图片、目录 |
| 做 Excel 表格 | 数据表、公式、格式、冻结窗格、筛选、柱状图 / 折线图 / 饼图 |
| 做汇报 PPT | 封面、目录、要点、卡片、数字、时间轴、表格、图表等 14 种版式，6 套主题 |
| 按模板批量出文件 | 在 Word / Excel / PPT 模板里写 `{{姓名}}`，一次生成多份 |
| 读懂已有文件 | 列出文档的标题、表格、占位符，表格的数据，PPT 每页的文字和图表 |
| 转换格式、导出 PDF | doc → docx、xls → xlsx、ppt → pptx、WPS 的 .wps / .et / .dps 互转、任意文件转 PDF |
| 多语言内容 | 中文、英文、阿拉伯文、马来文、越南文等；阿拉伯文 / 希伯来文自动从右往左排版 |

## 支持的系统

技能商城会按你的电脑自动下发对应版本：Windows 电脑拿到 Windows 版，Mac 拿到 macOS 版。

| 系统 | 导出 PDF / 转换格式用的软件（按顺序尝试） |
|---|---|
| Windows | Microsoft Office → WPS Office → LibreOffice |
| macOS | WPS Office for Mac → Microsoft Office → Keynote / Pages / Numbers → LibreOffice |

只生成 .docx / .xlsx / .pptx 文件时不需要任何办公软件；导出 PDF 或转换格式时需要装其中至少一个。

## 安装

1. 需要 Python 3（已在 3.11 和 3.13 上测试）。
2. 在技能目录下安装依赖：
   - Windows：`python -m pip install -r requirements.txt`
   - macOS：`python3 -m pip install -r requirements.txt`
3. 检查环境：`python scripts/office.py doctor`（macOS 用 `python3`）。看到 `"ready_to_build": true` 就可以用了。

## 在 TotalClaw 里怎么用

直接用自然语言告诉助手你要什么，例如：

- 「帮我写一份 2026 年第四季度工作总结，分总体情况、重点工作、存在问题、下季度计划四部分，导出 Word 和 PDF。」
- 「把这份销售数据做成 Excel，按地区汇总，加一个柱状图。」
- 「做一份 10 页左右的年度汇报 PPT，用政务主题，最后导出 PDF。」
- 「用这个合同模板，按名单给每个人生成一份合同。」
- 「把这个文件夹里的 .doc 和 .wps 文件都转成 .docx。」
- 「看一下这份 PPT 每页讲了什么。」

助手会生成文件、自己检查排版，再告诉你文件保存在哪里；需要时会直接用办公软件打开给你看。

## 直接用命令行

以下命令在技能目录下运行，`office` 代表 `python scripts/office.py`（macOS 用 `python3`）。每条命令都输出 JSON，`"ok": true` 表示成功。

```bash
# Word
office new doc report.json --title "季度工作报告"
office doc heading report.json "一、总体情况" --level 1
office doc paragraph report.json "本季度共完成 12 个系统接入。"
office doc table report.json --rows '[["部门","完成率"],["办公室","100%"]]'
office build report.json -o report.docx --pdf

# Excel
office new sheet sales.json --title "销售"
office sheet fill sales.json A1 --rows '[["地区","Q1","Q2"],["华东",120,135],["华南",98,110]]'
office sheet chart sales.json --json '{"chart":"column","data":"B1:C3","categories":"A2:A3","anchor":"E2"}'
office build sales.json -o sales.xlsx

# PPT：参照 examples/deck-demo.json 写一份 deck JSON
office lint deck.json
office build deck.json -o deck.pptx --pdf --verify

# 已有文件
office inspect 合同模板.docx
office fill 合同模板.docx -o 合同-张三.docx --data '{"姓名":"张三","金额":"12,000"}'
office export 旧文件.doc -o 新文件.docx
office export 汇报.pptx -o 汇报.pdf
office open 汇报.pdf
```

完整的 PPT 格式见 [reference/deck-spec.md](reference/deck-spec.md)，排版规则见 [reference/design-rules.md](reference/design-rules.md)。

## 多语言与从右往左

- 内容写什么语言都可以，不需要额外设置。
- 阿拉伯文 / 希伯来文占多数时，文件自动按从右往左排版：Word 段落和表格从右往左，Excel 工作表 A 列在右边，PPT 整页左右镜像（标题色条、卡片、时间轴从右开始，页码在左下）。
- 混排也没问题：阿语文件里的英文行仍从左往右，英文文件里的阿语行会从右往左并靠右对齐。
- 想强制指定方向时，在项目文件顶层写 `"direction": "rtl"`（从右往左）或 `"ltr"`（从左往右）。

## macOS：用 WPS 导出 PDF

WPS for Mac 没有给其他程序调用的接口，所以导出 PDF 时工具会替你点 WPS 的「文件 › 输出为PDF格式」：

- 第一次使用前，在「系统设置 › 隐私与安全性 › 辅助功能」里允许终端（或运行 TotalClaw 的应用）。
- 导出时 WPS 窗口会到前台几秒，这期间请不要操作键盘鼠标。
- WPS 的「输出为PDF」窗口里「输出位置」请保持默认的「源文件夹」。
- 工具会在「下载」文件夹里建一个隐藏的临时文件夹放副本，导完自动删除；你的原文件不会被改动。
- 用 Keynote / Pages / Numbers 或 Microsoft Office 导出时，macOS 第一次会询问是否允许终端控制该应用，点「好」即可。

## 安全与隐私

- 不联网，不上传任何内容；只安装 `requirements.txt` 里列出的公开 Python 包。
- 不会结束任何办公软件进程：你正在编辑的文档不受影响。Windows 上 Word / Excel 使用单独的后台实例，导完只关闭这个实例；macOS 上只关闭为导出而打开的窗口。
- 源文件以只读方式打开；输出文件已存在时默认不覆盖。

## 常见问题

| 现象 | 处理 |
|---|---|
| `ready_to_build` 是 false | 按 `doctor` 输出里的 `hint` 安装缺的 Python 包 |
| 提示「所有后端都失败」 | 电脑上没有可用的办公软件，或权限没开；装 LibreOffice 也可以导出 |
| macOS 提示「辅助功能」 | 系统设置 › 隐私与安全性 › 辅助功能，允许终端 |
| Windows 提示「Session 0」 | 通过远程命令行或服务运行时无法调用 Office / WPS；请在已登录的桌面上运行 |
| 阿拉伯文排成了从左往右 | 在项目文件顶层写 `"direction": "rtl"` |
| PPT 提示「版式不认识字段」 | 字段名写错了，按提示里列出的字段改 |

## 已知限制

- WPS for Mac 只用来导出 PDF；转成 .docx / .wps / .et / .dps 等格式需要 LibreOffice。
- Excel 公式在用 Excel / WPS / Numbers 打开文件时才计算。
- 从右往左的 PPT 里，图表的位置会镜像，但图表内部的坐标轴方向不变。
- 不同电脑上字体不同，跨系统打开时版式可能有细微差别；需要完全一致时在主题里指定两边都有的字体。

版本 1.1.0 · TotalClaw
