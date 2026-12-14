WITH c AS (
  SELECT 1 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'notion.notion_blocks', 'r', row_to_json(t))::text AS j FROM "notion"."notion_blocks" t) s
  UNION ALL
  SELECT 2 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'notion.notion_databases', 'r', row_to_json(t))::text AS j FROM "notion"."notion_databases" t) s
  UNION ALL
  SELECT 3 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'notion.notion_pages', 'r', row_to_json(t))::text AS j FROM "notion"."notion_pages" t) s
  UNION ALL
  SELECT 4 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'notion.notion_properties', 'r', row_to_json(t))::text AS j FROM "notion"."notion_properties" t) s
  UNION ALL
  SELECT 5 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'notion.notion_property_values', 'r', row_to_json(t))::text AS j FROM "notion"."notion_property_values" t) s
  UNION ALL
  SELECT 6 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'notion.notion_users', 'r', row_to_json(t))::text AS j FROM "notion"."notion_users" t) s
  UNION ALL
  SELECT 7 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'slack._universe_scalars', 'r', row_to_json(t))::text AS j FROM "slack"."_universe_scalars" t) s
  UNION ALL
  SELECT 8 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'slack.slack_channels', 'r', row_to_json(t))::text AS j FROM "slack"."slack_channels" t) s
  UNION ALL
  SELECT 9 AS p, row_number() OVER (ORDER BY k0, k1) AS n, j FROM (SELECT t."file_id" AS k0, t."channel_id" AS k1, json_build_object('t', 'slack.slack_file_shares', 'r', row_to_json(t))::text AS j FROM "slack"."slack_file_shares" t) s
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('chunk', 'x026-pack', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')))::text FROM c
) x
ORDER BY p, n;
