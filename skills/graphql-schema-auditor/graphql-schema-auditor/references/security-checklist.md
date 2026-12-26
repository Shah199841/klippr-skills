# GraphQL Security Checklist

- Enforce maximum query depth (typically 5-7) and cost/complexity limits.
- Batch list/child resolvers with DataLoader to eliminate N+1 queries.
- Apply authorization checks inside resolvers/services, never only at the edge gateway.
- Disable introspection in production if the API is private.
