# HTTP Status Retry Matrix

| Status / Error | Retry? | Strategy |
|---|---|---|
| `429 Too Many Requests` | Yes | Honor `Retry-After` or exponential backoff + jitter |
| `502 / 503 / 504` | Yes | Max 3–5 attempts, jittered backoff (`base * 2^n * rand()`) |
| `400 / 401 / 403 / 404` | No | Surface immediately & log context (fix request/auth) |
| Timeout on `GET` / idempotent `PUT` | Yes | Bounded retries with total deadline cap |
| Timeout on `POST` (no key) | No | Risk of duplicate side effect — add `Idempotency-Key` first |
