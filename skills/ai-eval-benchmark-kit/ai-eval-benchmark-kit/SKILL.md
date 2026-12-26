---
title: LLM Prompt Evaluation & Benchmark Kit
description: Evaluates AI prompt changes consistently using a CSV test dataset, a Python scoring script, and a structured grading rubric.
category: AI & Prompts
tags: [llm-evals, prompts, python, csv]
---

# LLM Prompt Evaluation & Benchmark Kit

## Objective
Stop guessing whether a prompt edit improved quality by scoring outputs systematically against a repeatable test set and rubric.

## What This Skill Does
- Stores golden input/expectation rows inside `assets/eval-cases.csv`
- Computes exact pass-rate summaries with `scripts/score_outputs.py`
- Grades accuracy, format compliance, and hallucination risk via `references/rubric.md`

## Input / Output
Input: Candidate prompt outputs and expected cases. Output: Scored pass-rate summary and regression cases.
