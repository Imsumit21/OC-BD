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
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('slice', 'py9-s2', 'chunk', 'x021-pack', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')), 'env', (SELECT count(*)::text FROM "gmail"."gmail_threads") || ':' || (SELECT count(*)::text FROM "public"."_changelog"))::text FROM c
) x
ORDER BY p, n;
