WITH c AS (
  SELECT 1 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'gmail.gmail_attachments', 'r', row_to_json(t))::text AS j FROM "gmail"."gmail_attachments" t) s
  UNION ALL
  SELECT 2 AS p, row_number() OVER (ORDER BY k0, k1) AS n, j FROM (SELECT t."label_id" AS k0, t."user_email" AS k1, json_build_object('t', 'gmail.gmail_label_user_counters', 'r', row_to_json(t))::text AS j FROM "gmail"."gmail_label_user_counters" t) s
  UNION ALL
  SELECT 3 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'gmail.gmail_labels', 'r', row_to_json(t))::text AS j FROM "gmail"."gmail_labels" t) s
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('slice', 'py9-s5', 'chunk', 'x013-pack', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')), 'env', (SELECT count(*)::text FROM "gmail"."gmail_threads") || ':' || (SELECT count(*)::text FROM "public"."_changelog"))::text FROM c
) x
ORDER BY p, n;
