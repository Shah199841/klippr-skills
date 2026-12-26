# Resilient Playwright Selector Guide

1. Prefer `getByRole()` with accessible name (`button`, `link`, `heading`, `dialog`).
2. Use `getByLabel()` for form inputs and `getByPlaceholder()` as fallback.
3. Avoid brittle CSS class chains (`.btn-primary > span:nth-child(2)`).
4. Never use `waitForTimeout(ms)` when `expect(locator).toBeVisible()` works.
