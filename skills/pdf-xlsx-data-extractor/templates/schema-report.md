# Data Extraction Audit Report

- **Source File:** `<filename>`
- **Pages / Sheets Processed:** `<N>`
- **Output File:** `<output.csv / output.json>`
- **Rows Extracted:** `<N>`

## Normalization Applied
- Dates converted to ISO `YYYY-MM-DD`
- Accounting negatives `(x)` converted to `-x`
- IDs / codes kept as strings (leading zeros preserved)

## Reconciliation & Anomalies
| Field / Row | Issue | Action Taken |
|---|---|---|
| | | Marked `null` for manual check |
