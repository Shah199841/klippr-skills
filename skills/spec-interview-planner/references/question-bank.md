# High-Leverage Interview Question Bank

## Data & State
- What is the source of truth when client and server disagree?
- Is this operation idempotent if retried or double-clicked?
- What happens to existing records created before this change?

## API & UX
- What should the user see on slow networks, empty state, and permission failure?
- Does this need pagination, rate limiting, or undo?

## Security & Cost
- Who is allowed to read vs. mutate this resource?
- Could an unauthenticated caller abuse this to trigger extra reads/writes/emails?
- What is the expected worst-case cost per 1,000 requests?

## Rollout & Verification
- How do we verify this works without touching production user data?
- What is the fastest rollback path if it regresses?
