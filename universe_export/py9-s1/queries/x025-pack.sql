WITH c AS (
  SELECT 1 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'gmail.gmail_threads', 'r', row_to_json(t))::text AS j FROM "gmail"."gmail_threads" t) s
  UNION ALL
  SELECT 2 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."email_address" AS k0, json_build_object('t', 'gmail.gmail_users', 'r', row_to_json(t))::text AS j FROM "gmail"."gmail_users" t) s
  UNION ALL
  SELECT 3 AS p, row_number() OVER (ORDER BY k0, k1) AS n, j FROM (SELECT t."component" AS k0, t."key" AS k1, json_build_object('t', 'gmail.google_accounts', 'r', row_to_json(t))::text AS j FROM "gmail"."google_accounts" t) s
  UNION ALL
  SELECT 4 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'gsheets._universe_scalars', 'r', row_to_json(t))::text AS j FROM "gsheets"."_universe_scalars" t) s
  UNION ALL
  SELECT 5 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'gsheets._workspace_contract', 'r', row_to_json(t))::text AS j FROM "gsheets"."_workspace_contract" t) s
  UNION ALL
  SELECT 6 AS p, row_number() OVER (ORDER BY k0, k1) AS n, j FROM (SELECT t."component" AS k0, t."key" AS k1, json_build_object('t', 'gsheets.google_accounts', 'r', row_to_json(t))::text AS j FROM "gsheets"."google_accounts" t) s
  UNION ALL
  SELECT 7 AS p, row_number() OVER (ORDER BY k0, k1) AS n, j FROM (SELECT t."spreadsheet_id" AS k0, t."sheet_id" AS k1, json_build_object('t', 'gsheets.sheets_sheets', 'r', row_to_json(t))::text AS j FROM "gsheets"."sheets_sheets" t) s
  UNION ALL
  SELECT 8 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."spreadsheet_id" AS k0, json_build_object('t', 'gsheets.sheets_spreadsheets', 'r', row_to_json(t))::text AS j FROM "gsheets"."sheets_spreadsheets" t) s
  UNION ALL
  SELECT 9 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'gslides._universe_scalars', 'r', row_to_json(t))::text AS j FROM "gslides"."_universe_scalars" t) s
  UNION ALL
  SELECT 10 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'gslides._workspace_contract', 'r', row_to_json(t))::text AS j FROM "gslides"."_workspace_contract" t) s
  UNION ALL
  SELECT 11 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'linear._universe_scalars', 'r', row_to_json(t))::text AS j FROM "linear"."_universe_scalars" t) s
  UNION ALL
  SELECT 12 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_project_statuses', 'r', row_to_json(t))::text AS j FROM "linear"."linear_project_statuses" t) s
  UNION ALL
  SELECT 13 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'notion._universe_scalars', 'r', row_to_json(t))::text AS j FROM "notion"."_universe_scalars" t) s
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('chunk', 'x025-pack', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')))::text FROM c
) x
ORDER BY p, n;
