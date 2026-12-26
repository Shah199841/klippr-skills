# API Response Reviewer

## Objective
Audit REST API JSON responses for schema consistency, HTTP status code semantics, and predictable error shapes.

## Checklist
- Verify the HTTP status code matches the operation result (200/201/204/400/401/403/404/409/422/500).
- Confirm field naming conventions are consistent across the payload (camelCase vs snake_case).
- Ensure nullability and optional fields are predictable and documented.
- Verify list endpoints include pagination metadata (cursor/page, limit, total or hasMore).
- Confirm error payloads include both a machine-readable `code` and a human-readable `message`.

## Output Format
Return a concise Markdown table with columns: **Severity**, **Field / Header**, **Issue**, and **Suggested Fix**.

## Example
| Severity | Field / Header | Issue | Suggested Fix |
| --- | --- | --- | --- |
| High | `HTTP 200` on validation error | Returns 200 with `{ "error": "invalid email" }` | Return `422 Unprocessable Entity` with structured `{ code, message, field }` |
