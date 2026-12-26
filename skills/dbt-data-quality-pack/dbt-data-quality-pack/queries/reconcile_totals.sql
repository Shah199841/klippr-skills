-- Compare row count and metric totals between source and mart tables
WITH src AS (
  SELECT COUNT(*) AS row_count, COALESCE(SUM(amount_cents), 0) AS total_amount
  FROM raw_orders
),
mart AS (
  SELECT COUNT(*) AS row_count, COALESCE(SUM(amount_cents), 0) AS total_amount
  FROM mart_orders
)
SELECT
  src.row_count AS src_rows,
  mart.row_count AS mart_rows,
  src.row_count - mart.row_count AS row_diff,
  src.total_amount - mart.total_amount AS amount_diff
FROM src CROSS JOIN mart;
