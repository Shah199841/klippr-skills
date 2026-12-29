# Before vs. After

## Before (68 words)
> Great question! That's a very common issue in PostgreSQL when your table grows larger. What happens is that without an index on `created_at`, Postgres has to scan the whole table. I'd be happy to help you fix it! You can try creating a concurrent index so it doesn't lock writes in production. Here is the SQL command you should run:

## After (14 words)
> Add a concurrent index to avoid locking writes:
> ```sql
> CREATE INDEX CONCURRENTLY idx_orders_created_at ON orders (created_at);
> ```
