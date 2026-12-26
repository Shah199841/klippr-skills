---
title: Gemini Structured JSON Extractor
description: Extracts validated JSON objects from messy PDFs, notes, and emails using strict JSON Schema definitions and a Python validator.
category: Backend & APIs
tags: [gemini, chatgpt, json-schema, extraction]
---

# Gemini Structured JSON Extractor

## Objective
Turn unstructured text, invoices, or meeting notes into strict, schema-validated JSON ready for databases and APIs with zero flaky parsing.

## What This Skill Does
- Ships a strict sample schema with required fields and enums in `assets/output-schema.json`
- Validates extracted JSON payloads locally using `scripts/validate_schema.py`
- Handles missing/optional fields gracefully with explicit `null` types

## Input / Output
Input: Unstructured source text and target schema. Output: Strict JSON payload matching `assets/output-schema.json`.
