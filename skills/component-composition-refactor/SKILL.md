---
name: component-composition-refactor
description: Refactors overgrown React/TypeScript components plagued by boolean-prop sprawl into clean compound components, slot props, and discriminated union variants.
---

# Component Composition Refactor Kit

## Red Flags to Fix
- 4+ boolean mode flags (`isCompact`, `withFooter`, `showBack`, `hasBadge`, `isEditable`)
- Nested ternaries rendering completely different layouts inside one component
- Impossible states allowed by TypeScript (`loading: true, error: 'boom', data: [...]`)

## Preferred Patterns
1. **Compound Components** — `<Card><Card.Header /><Card.Body /><Card.Footer /></Card>`
2. **Discriminated Unions** — Make invalid combinations unrepresentable in TS.
3. **Explicit Slots (`ReactNode`)** — Replace `iconName`, `showIcon`, `iconPosition` with `leading?: ReactNode`.
4. **Preserve Public API Gradually** — Add the composable API first, migrate callers, then remove deprecated flags.
