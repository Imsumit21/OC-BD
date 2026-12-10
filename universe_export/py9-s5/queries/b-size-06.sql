WITH c AS (
  SELECT p, 0::bigint AS n, json_build_object('t', tn, 'rows', r, 'row_bytes', coalesce(b, 0), 'max_row', coalesce(m, 0))::text AS j FROM (
    SELECT 77 AS p, 'linear.linear_team_memberships'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "linear"."linear_team_memberships" t) s
    UNION ALL
    SELECT 78 AS p, 'linear.linear_teams'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "linear"."linear_teams" t) s
    UNION ALL
    SELECT 79 AS p, 'linear.linear_users'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "linear"."linear_users" t) s
    UNION ALL
    SELECT 80 AS p, 'linear.linear_workflow_states'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "linear"."linear_workflow_states" t) s
    UNION ALL
    SELECT 81 AS p, 'linear.linear_workspace'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "linear"."linear_workspace" t) s
    UNION ALL
    SELECT 82 AS p, 'notion._universe_scalars'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "notion"."_universe_scalars" t) s
    UNION ALL
    SELECT 83 AS p, 'notion.notion_blocks'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "notion"."notion_blocks" t) s
    UNION ALL
    SELECT 84 AS p, 'notion.notion_comments'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "notion"."notion_comments" t) s
    UNION ALL
    SELECT 85 AS p, 'notion.notion_databases'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "notion"."notion_databases" t) s
    UNION ALL
    SELECT 86 AS p, 'notion.notion_pages'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "notion"."notion_pages" t) s
    UNION ALL
    SELECT 87 AS p, 'notion.notion_properties'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "notion"."notion_properties" t) s
    UNION ALL
    SELECT 88 AS p, 'notion.notion_property_values'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "notion"."notion_property_values" t) s
    UNION ALL
    SELECT 89 AS p, 'notion.notion_users'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "notion"."notion_users" t) s
    UNION ALL
    SELECT 90 AS p, 'public._changelog'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "public"."_changelog" t) s
    UNION ALL
    SELECT 91 AS p, 'slack._universe_scalars'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "slack"."_universe_scalars" t) s
    UNION ALL
    SELECT 92 AS p, 'slack.slack_channels'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "slack"."slack_channels" t) s
  ) z
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('slice', 'py9-s5', 'chunk', 'b-size-06', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')), 'env', (SELECT count(*)::text FROM "gmail"."gmail_threads") || ':' || (SELECT count(*)::text FROM "public"."_changelog"))::text FROM c
) x
ORDER BY p, n;
