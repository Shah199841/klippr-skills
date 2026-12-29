# Refactoring Decision Table

| Symptom | Best Pattern |
|---|---|
| Too many `showX` / `hideY` booleans | Slots (`header`, `footer`, `actions`) |
| Mutual exclusion (`isLoading` + `isError`) | Discriminated union (`state: 'loading' \| 'error' \| 'ready'`) |
| Rigid parent-child markup | Compound components (`Tabs.List`, `Tabs.Trigger`, `Tabs.Panel`) |
| Deeply drilled props (4+ levels) | Composition (`children`) before reaching for Context |
