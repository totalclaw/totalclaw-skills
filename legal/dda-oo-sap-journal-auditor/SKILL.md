---
name: "dda-oo-sap-journal-auditor"
description: "Audit SAP FI/CO journal entry exports for anomalies, duplicate postings, unusual cost center assignments, period-end outliers, and approval bypass patterns."
description_zh: "审计 SAP FI/CO 日记账分录导出中的异常、重复过账、异常成本中心分配、期末离群值和审批绕过模式。"
description_ar: "دقّق في صادرات قيود اليومية في SAP FI/CO بحثًا عن الشذوذ والترحيلات المكررة وتعيينات مراكز التكلفة غير المعتادة والقيم الشاذة في نهاية الفترة وأنماط تجاوز الموافقات."
description_ms: "Audit eksport entri jurnal SAP FI/CO untuk anomali, pengeposan pendua, penetapan pusat kos luar biasa, outlier akhir tempoh, dan corak pemintasan kelulusan."
description_vi: "Kiểm toán dữ liệu xuất bút toán SAP FI/CO để phát hiện bất thường, bút toán trùng, gán trung tâm chi phí bất thường, ngoại lệ cuối kỳ và mẫu bỏ qua phê duyệt."
---

# SAP Journal Auditor

Audit SAP FI/CO journal entry exports for anomalies, duplicate postings, unusual cost center assignments, period-end outliers, and approval bypass patterns.

## Triggers

- audit journal
- check journal entries  
- SAP audit
- review postings
- flag anomalies
- prüfe buchungen
- journal analyse

## Description

This skill analyzes SAP FI/CO journal exports (CSV or Excel) and identifies potential audit issues:

- **Duplicate Postings** - Same amount, account, reference posted multiple times
- **Round Amount Anomalies** - Large round numbers that may indicate estimates or accruals
- **Cost Center Mismatches** - Expenses booked to unusual cost centers
- **Approval Bypass** - Missing references, manual journal entries
- **Intercompany Issues** - IC postings without proper clearing references
- **User Patterns** - Unusual posting activity by specific users

Supports SAP exports from:
- FB03 (Document Display)
- FAGLL03 (G/L Account Line Items)
- KSB1 (Cost Center Line Items)
- ACDOCA (S/4HANA Universal Journal)

## Inputs

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `file` | file | Yes | CSV or Excel export from SAP FI/CO |
| `language` | string | No | Output language: `en` (English) or `de` (German). Default: `en` |
| `period` | string | No | Fiscal period to focus on, e.g., `2025-03` or `Q1-2025` |

## Outputs

- Structured audit memo with findings categorized by severity (CRITICAL, HIGH, MEDIUM, LOW)
- CSV export of flagged entries for further review
- Summary statistics and risk assessment

## Example

```
Audit the attached journal_march_2025.csv for anomalies
```

```
Prüfe die angehängte Buchungsdatei auf Auffälligkeiten
```

## Author

**Daryoosh Dehestani**  
RadarRoster | [https://radarroster.com](https://radarroster.com)

## License

CC-BY-4.0
