WITH c AS (
  SELECT 1 AS p, row_number() OVER (ORDER BY k0, k1) AS n, j FROM (SELECT t."file_id" AS k0, t."channel_id" AS k1, json_build_object('t', 'slack.slack_file_shares', 'r', row_to_json(t))::text AS j FROM "slack"."slack_file_shares" t) s
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('slice', 'py9-s5', 'chunk', 'x089-pack', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')), 'env', (SELECT count(*)::text FROM "gmail"."gmail_threads") || ':' || (SELECT count(*)::text FROM "public"."_changelog"))::text FROM c
) x
ORDER BY p, n;
