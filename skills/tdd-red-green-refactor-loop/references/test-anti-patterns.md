# Test Anti-Patterns to Catch During Review

| Anti-Pattern | Symptom | Fix |
|---|---|---|
| Testing implementation details | Breaks on harmless rename/refactor | Assert inputs → observable outputs |
| Over-mocking | Test passes while prod crashes | Mock only I/O boundaries (network, clock, DB) |
| Flaky time/order tests | Passes locally, fails in CI | Inject fixed clock / deterministic seeds |
| Giant kitchen-sink test | Hard to diagnose which rule failed | One behavior per test case |
| Silent skipped assertions | `try { ... } catch {}` with no fail | Assert thrown error type/message explicitly |
