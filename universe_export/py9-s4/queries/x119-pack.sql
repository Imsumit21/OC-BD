WITH c AS (
  SELECT 1 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."spreadsheet_id" AS k0, json_build_object('t', 'gsheets.sheets_spreadsheets', 'r', row_to_json(t))::text AS j FROM "gsheets"."sheets_spreadsheets" t) s
  UNION ALL
  SELECT 2 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'gslides._universe_scalars', 'r', row_to_json(t))::text AS j FROM "gslides"."_universe_scalars" t) s
  UNION ALL
  SELECT 3 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'gslides._workspace_contract', 'r', row_to_json(t))::text AS j FROM "gslides"."_workspace_contract" t) s
  UNION ALL
  SELECT 4 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'linear._universe_scalars', 'r', row_to_json(t))::text AS j FROM "linear"."_universe_scalars" t) s
  UNION ALL
  SELECT 5 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_issue_labels', 'r', row_to_json(t))::text AS j FROM "linear"."linear_issue_labels" t) s
  UNION ALL
  SELECT 6 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_issue_relations', 'r', row_to_json(t))::text AS j FROM "linear"."linear_issue_relations" t) s
  UNION ALL
  SELECT 7 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_issues', 'r', row_to_json(t))::text AS j FROM "linear"."linear_issues" t) s
  UNION ALL
  SELECT 8 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_project_statuses', 'r', row_to_json(t))::text AS j FROM "linear"."linear_project_statuses" t) s
  UNION ALL
  SELECT 9 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_project_teams', 'r', row_to_json(t))::text AS j FROM "linear"."linear_project_teams" t) s
  UNION ALL
  SELECT 10 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_projects', 'r', row_to_json(t))::text AS j FROM "linear"."linear_projects" t) s
  UNION ALL
  SELECT 11 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_team_memberships', 'r', row_to_json(t))::text AS j FROM "linear"."linear_team_memberships" t) s
  UNION ALL
  SELECT 12 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_teams', 'r', row_to_json(t))::text AS j FROM "linear"."linear_teams" t) s
  UNION ALL
  SELECT 13 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_users', 'r', row_to_json(t))::text AS j FROM "linear"."linear_users" t) s
  UNION ALL
  SELECT 14 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_workflow_states', 'r', row_to_json(t))::text AS j FROM "linear"."linear_workflow_states" t) s
  UNION ALL
  SELECT 15 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'notion._universe_scalars', 'r', row_to_json(t))::text AS j FROM "notion"."_universe_scalars" t) s
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('slice', 'py9-s4', 'chunk', 'x119-pack', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')), 'env', (SELECT count(*)::text FROM "gmail"."gmail_threads") || ':' || (SELECT count(*)::text FROM "public"."_changelog"))::text FROM c
) x
ORDER BY p, n;
