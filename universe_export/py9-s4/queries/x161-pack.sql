WITH c AS (
  SELECT 1 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'slack.slack_users', 'r', row_to_json(t))::text AS j FROM "slack"."slack_users" t) s
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('slice', 'py9-s4', 'chunk', 'x161-pack', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')), 'env', (SELECT count(*)::text FROM "gmail"."gmail_threads") || ':' || (SELECT count(*)::text FROM "public"."_changelog"))::text FROM c
) x
ORDER BY p, n;
