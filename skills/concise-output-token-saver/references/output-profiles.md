# Output Profiles

| Profile | Max Prose | When to Use |
|---|---|---|
| `terse` | 5 lines | Quick bug diagnosis, shell commands, yes/no checks |
| `brief` | 12 lines + table | Code reviews, architecture trade-offs, status reports |
| `exact` | 0–2 lines | Returning a patch, SQL query, regex, or JSON schema |

## Never Compress
- Security risks & destructive-command warnings
- Exact reproduction steps & failing test output
- Licensing, pricing, or quota caveats
