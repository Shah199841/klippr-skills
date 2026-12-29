---
name: spec-interview-planner
description: Conducts a focused, sequential architecture and requirements interview before writing code. Use when a feature request is ambiguous, spans multiple files, or carries irreversible trade-offs.
---

# Spec Interview Planner

## Core Rule
Do **not** write implementation code until every critical ambiguity is resolved and confirmed by the user.

## Workflow
1. **Restate Goal & Non-Goals (2 sentences)** — Confirm what is in scope and explicitly excluded.
2. **Walk the Decision Tree** — Ask at most **2–3 high-impact questions per turn**, starting with data model/API contracts, failure modes, and security/permissions.
3. **Offer Concrete Defaults** — Recommend one practical option per question (`(Recommended)`) and note the trade-off in one line.
4. **Surface Hidden Risks** — Flag migrations, backwards compatibility, rate limits, auth boundaries, and rollback needs.
5. **Lock the Spec** — Populate `templates/decision-log.md` and ask for a single explicit "Proceed" confirmation before editing files.

## Stop Conditions
- Move straight to implementation if the task is a trivial 1-file typo or already has a signed-off spec.
- Escalate immediately if a requirement conflicts with existing tests or security rules.

## Output Format
End the interview with:
- **Approved Scope** (bullets)
- **Explicit Non-Goals** (bullets)
- **Acceptance Criteria** (testable checklist)
- **Verification Command** (exact build/test check)
