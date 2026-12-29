---
name: api-rate-limit-resilience-kit
description: Designs and reviews resilient backend API integrations with timeouts, retries with jitter, idempotency keys, circuit breakers, and safe rate-limit handling (429/503).
---

# API Rate Limit & Resilience Kit

## Production Checklist
1. **Explicit Timeouts** — Never issue an outbound HTTP call with no timeout.
2. **Retry Only Safe/Transient Errors** — Retry `429`, `502`, `503`, `504` and network resets. Never blindly retry `400`, `401`, `403`, `404`, or non-idempotent `POST` without an idempotency key.
3. **Honor `Retry-After`** — Parse server-sent `Retry-After` headers before applying exponential backoff with full jitter.
4. **Idempotency Keys** — Attach deterministic `Idempotency-Key` headers for payments, emails, and job creation.
5. **Circuit Breakers & Fallbacks** — Fail fast when downstream error rates spike; route unrecoverable async events to a dead-letter queue (DLQ).

Use `references/backoff-matrix.md` and `examples/idempotent-handler.ts` as starting baselines.
