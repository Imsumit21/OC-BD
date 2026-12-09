WITH c AS (
  SELECT 1 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."document_id" AS k0, json_build_object('t', 'gdocs.docs_documents', 'r', row_to_json(t))::text AS j FROM "gdocs"."docs_documents" t) s
  UNION ALL
  SELECT 2 AS p, row_number() OVER (ORDER BY k0, k1) AS n, j FROM (SELECT t."component" AS k0, t."key" AS k1, json_build_object('t', 'gdocs.google_accounts', 'r', row_to_json(t))::text AS j FROM "gdocs"."google_accounts" t) s
  UNION ALL
  SELECT 3 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'gdrive._universe_scalars', 'r', row_to_json(t))::text AS j FROM "gdrive"."_universe_scalars" t) s
  UNION ALL
  SELECT 4 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'gdrive._workspace_contract', 'r', row_to_json(t))::text AS j FROM "gdrive"."_workspace_contract" t) s
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('slice', 'py9-s4', 'chunk', 'x002-pack', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')), 'env', (SELECT count(*)::text FROM "gmail"."gmail_threads") || ':' || (SELECT count(*)::text FROM "public"."_changelog"))::text FROM c
) x
ORDER BY p, n;
