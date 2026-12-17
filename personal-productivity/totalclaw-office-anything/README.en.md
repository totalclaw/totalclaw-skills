# TotalClaw Office Anything — User Guide

[中文](README.md) · **English** · [العربية](README.ar.md) · [Bahasa Melayu](README.ms.md) · [Tiếng Việt](README.vi.md)

Lets the TotalClaw assistant write Word reports, build Excel sheets and make presentation decks for you, and export them to PDF with the office suite on your computer (Microsoft Office or WPS).

## What it can do

| You want to | Examples |
|---|---|
| Write a Word document | Work reports, official letters, notices, meeting minutes, with heading levels, lists, tables, images and a table of contents |
| Build an Excel sheet | Data tables, formulas, number formats, frozen panes, filters, column / line / pie charts |
| Make a presentation | 14 slide layouts (cover, agenda, bullets, cards, figures, timeline, table, chart and more) and 6 themes |
| Fill a template in bulk | Put `{{name}}` in a Word / Excel / PowerPoint template and generate one file per record |
| Understand an existing file | Headings, tables and placeholders of a document, the data in a sheet, the text and charts on every slide |
| Convert formats, export PDF | doc → docx, xls → xlsx, ppt → pptx, WPS .wps / .et / .dps, any of them to PDF |
| Write in any language | Chinese, English, Arabic, Malay, Vietnamese and more; Arabic and Hebrew are laid out right to left automatically |

## Supported systems

The skill shop gives your computer the matching version: Windows computers get the Windows version, Macs get the macOS version.

| System | Software used for PDF export and conversion (tried in this order) |
|---|---|
| Windows | Microsoft Office → WPS Office → LibreOffice |
| macOS | WPS Office for Mac → Microsoft Office → Keynote / Pages / Numbers → LibreOffice |

Creating .docx / .xlsx / .pptx files needs no office software at all. Exporting to PDF or converting formats needs at least one of the programs above.

## Installation

1. Python 3 is required (tested on 3.11 and 3.13).
2. Install the dependencies in the skill folder:
   - Windows: `python -m pip install -r requirements.txt`
   - macOS: `python3 -m pip install -r requirements.txt`
3. Check the setup: `python scripts/office.py doctor` (`python3` on macOS). `"ready_to_build": true` means you are ready.

## Using it in TotalClaw

Tell the assistant what you need in plain language, for example:

- "Write a Q4 2026 work summary with four parts: overview, key work, open issues and next quarter's plan. Give me Word and PDF."
- "Turn this sales data into an Excel sheet, totalled by region, with a column chart."
- "Make a 10-slide annual review deck in the government theme and export it to PDF."
- "Use this contract template to create one contract for each person on the list."
- "Convert every .doc and .wps file in this folder to .docx."
- "Tell me what each slide in this presentation says."

The assistant creates the files, checks the layout itself and tells you where they were saved. It can also open them in your office software for you.

## Using the command line

Run these in the skill folder. `office` stands for `python scripts/office.py` (`python3` on macOS). Every command prints JSON; `"ok": true` means it worked.

```bash
# Word
office new doc report.json --title "Quarterly report"
office doc heading report.json "1. Overview" --level 1
office doc paragraph report.json "Twelve systems were connected this quarter."
office doc table report.json --rows '[["Department","Done"],["Office","100%"]]'
office build report.json -o report.docx --pdf

# Excel
office new sheet sales.json --title "Sales"
office sheet fill sales.json A1 --rows '[["Region","Q1","Q2"],["East",120,135],["South",98,110]]'
office sheet chart sales.json --json '{"chart":"column","data":"B1:C3","categories":"A2:A3","anchor":"E2"}'
office build sales.json -o sales.xlsx

# Presentation: write a deck JSON, using examples/deck-demo.json as a model
office lint deck.json
office build deck.json -o deck.pptx --pdf --verify

# Existing files
office inspect contract-template.docx
office fill contract-template.docx -o contract-smith.docx --data '{"name":"J. Smith","amount":"12,000"}'
office export old.doc -o new.docx
office export review.pptx -o review.pdf
office open review.pdf
```

The full deck format is in [reference/deck-spec.md](reference/deck-spec.md) and the layout rules in [reference/design-rules.md](reference/design-rules.md) (both in Chinese). Messages printed by the commands are in Chinese; the assistant translates them for you.

## Languages and right-to-left text

- Write the content in any language; no settings are needed.
- When Arabic or Hebrew letters are the majority, the file is laid out right to left: Word paragraphs and tables run right to left, the Excel sheet has column A on the right, and every slide is mirrored (title bar, cards and timeline start on the right, page numbers move to the bottom left).
- Mixed text works too: an English line in an Arabic file stays left to right, and an Arabic line in an English file runs right to left and is right-aligned.
- To force a direction, put `"direction": "rtl"` (right to left) or `"ltr"` (left to right) at the top level of the project file.

## macOS: exporting PDF with WPS

WPS for Mac has no interface for other programs, so the tool clicks WPS's own File › Export to PDF menu for you:

- Before the first use, allow Terminal (or the app that runs TotalClaw) under System Settings › Privacy & Security › Accessibility.
- The WPS window comes to the front for a few seconds during the export. Please don't use the keyboard or mouse during that time.
- Keep "Output location" in WPS's Export to PDF window at its default, the source folder.
- The tool puts a copy in a hidden temporary folder inside Downloads and deletes it afterwards; your original file is never changed.
- The first time Keynote, Pages, Numbers or Microsoft Office is used, macOS asks whether Terminal may control it. Click OK.

## Safety and privacy

- No network access and nothing is uploaded. Only the public Python packages listed in `requirements.txt` are installed.
- No office program is ever force-closed, so documents you are editing are safe. On Windows, Word and Excel run as a separate background instance that is closed after the export; on macOS only the window opened for the export is closed.
- Source files are opened read-only. Existing output files are not overwritten unless you ask.

## Troubleshooting

| Problem | What to do |
|---|---|
| `ready_to_build` is false | Install the missing Python packages shown in the `hint` of `doctor` |
| "All backends failed" | No usable office software was found, or a permission is missing. Installing LibreOffice also works for export |
| macOS mentions Accessibility | System Settings › Privacy & Security › Accessibility: allow Terminal |
| Windows mentions "Session 0" | Office and WPS can't be used from a remote command line or a service. Run it on a signed-in desktop |
| Arabic came out left to right | Put `"direction": "rtl"` at the top level of the project file |
| The deck says a layout doesn't recognise a field | A field name is wrong; use the fields listed in the message |

## Known limitations

- WPS for Mac is only used to export PDF. Converting to .docx / .wps / .et / .dps needs LibreOffice.
- Excel formulas are calculated when the file is opened in Excel, WPS or Numbers.
- In right-to-left decks, charts are moved to the mirrored position, but the chart axes keep their direction.
- Fonts differ between computers, so a file opened on another system can look slightly different. To make it identical, name fonts in the theme that both systems have.

Version 1.1.0 · TotalClaw
