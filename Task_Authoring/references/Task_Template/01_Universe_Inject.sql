-- Injection SQL for this task. Leave empty for a no-injection task.
-- Rules: service.table names, exact SQL column names, every timestamp on or before the slice clock,
-- DELETE before INSERT for each new row id, wrapped in one transaction.
BEGIN;

COMMIT;
