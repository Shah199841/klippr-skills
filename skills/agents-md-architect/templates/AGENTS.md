# AGENTS.md

## Commands (Verified Against CI)
- **Install:** `<command>`
- **Dev:** `<command>`
- **Test:** `<command>`
- **Lint / Typecheck:** `<command>`
- **Build:** `<command>`

## Architecture Map
- `src/` — <core app code>
- `tests/` — <unit / integration tests>

## Conventions
- <naming, error handling, state management rules>

## Safety Boundaries (Do Not Do)
- Never commit `.env`, API keys, or credentials.
- Never edit already-applied database migrations; create a new migration.
- Do not add dependencies without confirming necessity.

## Definition of Done
- Relevant tests pass locally.
- Lint and typecheck pass with zero new errors.
- Diff stays strictly scoped to the request.
