# Good vs. Over-Engineered Edits

## Request: "Validate that email contains `@` and `.` before submitting."

### Bloat (Avoid)
- Adds `zod` + `validator.js`
- Creates `src/validators/strategies/EmailValidationFactory.ts`
- Reformats the entire form component (180-line diff)

### Good (Surgical)
```ts
const isBasicEmail = (v: string) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim());
```
- 1 helper line, 1 clear inline error message, 1 unit test for valid/invalid inputs.
- 12-line diff, zero new dependencies, easy to review in 10 seconds.
