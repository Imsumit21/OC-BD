WITH c AS (
  SELECT p, 0::bigint AS n, json_build_object('t', tn, 'rows', r, 'row_bytes', coalesce(b, 0), 'max_row', coalesce(m, 0))::text AS j FROM (
    SELECT 17 AS p, 'gdrive._universe_scalars'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gdrive"."_universe_scalars" t) s
    UNION ALL
    SELECT 18 AS p, 'gdrive._workspace_contract'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gdrive"."_workspace_contract" t) s
    UNION ALL
    SELECT 19 AS p, 'gdrive.drive_files'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gdrive"."drive_files" t) s
    UNION ALL
    SELECT 20 AS p, 'gdrive.drive_shared_drives'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gdrive"."drive_shared_drives" t) s
    UNION ALL
    SELECT 21 AS p, 'gdrive.drive_sheets'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gdrive"."drive_sheets" t) s
    UNION ALL
    SELECT 22 AS p, 'gdrive.drive_users'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gdrive"."drive_users" t) s
    UNION ALL
    SELECT 23 AS p, 'gdrive.google_accounts'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gdrive"."google_accounts" t) s
    UNION ALL
    SELECT 24 AS p, 'github._universe_scalars'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."_universe_scalars" t) s
    UNION ALL
    SELECT 25 AS p, 'github.github_branches'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_branches" t) s
    UNION ALL
    SELECT 26 AS p, 'github.github_check_runs'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_check_runs" t) s
    UNION ALL
    SELECT 27 AS p, 'github.github_ci'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_ci" t) s
    UNION ALL
    SELECT 28 AS p, 'github.github_commit_map'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_commit_map" t) s
    UNION ALL
    SELECT 29 AS p, 'github.github_commit_statuses'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_commit_statuses" t) s
    UNION ALL
    SELECT 30 AS p, 'github.github_commits'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_commits" t) s
    UNION ALL
    SELECT 31 AS p, 'github.github_issue_types'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_issue_types" t) s
    UNION ALL
    SELECT 32 AS p, 'github.github_issues'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_issues" t) s
  ) z
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('slice', 'py9-s5', 'chunk', 'b-size-02', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')), 'env', (SELECT count(*)::text FROM "gmail"."gmail_threads") || ':' || (SELECT count(*)::text FROM "public"."_changelog"))::text FROM c
) x
ORDER BY p, n;
