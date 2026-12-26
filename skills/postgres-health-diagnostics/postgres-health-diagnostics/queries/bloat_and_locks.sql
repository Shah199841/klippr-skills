-- Top sequential scans on larger tables
SELECT
  relname AS table_name,
  seq_scan,
  idx_scan,
  n_live_tup AS live_rows
FROM pg_stat_user_tables
WHERE n_live_tup > 10000
ORDER BY seq_scan DESC
LIMIT 15;

-- Currently blocked queries waiting on locks
SELECT
  pid,
  now() - query_start AS duration,
  wait_event_type,
  left(query, 120) AS query_snippet
FROM pg_stat_activity
WHERE state = 'active'
  AND wait_event_type = 'Lock'
ORDER BY duration DESC;
