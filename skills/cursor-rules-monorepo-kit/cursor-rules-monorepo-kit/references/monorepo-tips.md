# Monorepo AI Rules Best Practices

- Keep each rule file under 80 lines so context stays high-signal.
- Always list exact build, lint, and test commands per workspace.
- Flag generated directories (`dist/`, `.next/`, `generated/`) as read-only.
- Prefer glob-scoped rules over dumping backend conventions into frontend prompts.
