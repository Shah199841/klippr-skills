---
name: pdf-xlsx-data-extractor
description: Extracts structured, audited data from messy PDFs, Excel workbooks (.xlsx), and CSV files without silently dropping rows, corrupting numbers, or hallucinating missing cells.
---

# PDF, XLSX & CSV Safe Data Extractor

## Core Rule: Never Guess Missing Numbers
If a cell, table column, or OCR scan is ambiguous or unreadable, emit `null` and log it in the **Anomalies** report — never fabricate a plausible figure.

## Workflow
1. **Inventory Structure First** — Count pages/sheets, inspect headers, detect merged cells, footnotes, currency symbols, and date formats (`DD/MM/YYYY` vs `MM/DD/YYYY`).
2. **Extract Deterministically** — Prefer Python (`pypdf`/`pdfplumber`, `openpyxl`, `csv`) over pure visual guessing when files are accessible.
3. **Normalize Types Explicitly** — Strip thousand separators carefully, convert `(1,200)` accounting negatives to `-1200`, keep IDs/ZIP codes as strings to preserve leading zeros.
4. **Reconcile Totals** — Compare sum of extracted line items against stated document totals; flag any delta `> 0.01`.
5. **Run Validation** — Check exported JSON/CSV with `scripts/validate_extract.py`.
