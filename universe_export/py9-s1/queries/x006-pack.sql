WITH c AS (
  SELECT 1 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'gdrive.drive_shared_drives', 'r', row_to_json(t))::text AS j FROM "gdrive"."drive_shared_drives" t) s
  UNION ALL
  SELECT 2 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'gdrive.drive_users', 'r', row_to_json(t))::text AS j FROM "gdrive"."drive_users" t) s
  UNION ALL
  SELECT 3 AS p, row_number() OVER (ORDER BY k0, k1) AS n, j FROM (SELECT t."component" AS k0, t."key" AS k1, json_build_object('t', 'gdrive.google_accounts', 'r', row_to_json(t))::text AS j FROM "gdrive"."google_accounts" t) s
  UNION ALL
  SELECT 4 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'github._universe_scalars', 'r', row_to_json(t))::text AS j FROM "github"."_universe_scalars" t) s
  UNION ALL
  SELECT 5 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_branches', 'r', row_to_json(t))::text AS j FROM "github"."github_branches" t) s
  UNION ALL
  SELECT 6 AS p, row_number() OVER (ORDER BY k0, k1) AS n, j FROM (SELECT t."repo_id" AS k0, t."old_sha" AS k1, json_build_object('t', 'github.github_commit_map', 'r', row_to_json(t))::text AS j FROM "github"."github_commit_map" t) s
  UNION ALL
  SELECT 7 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."sha" AS k0, json_build_object('t', 'github.github_commits', 'r', row_to_json(t))::text AS j FROM "github"."github_commits" t) s
  UNION ALL
  SELECT 8 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_labels', 'r', row_to_json(t))::text AS j FROM "github"."github_labels" t) s
  UNION ALL
  SELECT 9 AS p, row_number() OVER (ORDER BY k0, k1) AS n, j FROM (SELECT t."org" AS k0, t."login" AS k1, json_build_object('t', 'github.github_org_memberships', 'r', row_to_json(t))::text AS j FROM "github"."github_org_memberships" t) s
  UNION ALL
  SELECT 10 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_pr_comments', 'r', row_to_json(t))::text AS j FROM "github"."github_pr_comments" t) s
  UNION ALL
  SELECT 11 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_pull_request_commits', 'r', row_to_json(t))::text AS j FROM "github"."github_pull_request_commits" t) s
  UNION ALL
  SELECT 12 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_pull_requests', 'r', row_to_json(t))::text AS j FROM "github"."github_pull_requests" t) s
  UNION ALL
  SELECT 13 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_repositories', 'r', row_to_json(t))::text AS j FROM "github"."github_repositories" t) s
  UNION ALL
  SELECT 14 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_review_comments', 'r', row_to_json(t))::text AS j FROM "github"."github_review_comments" t) s
  UNION ALL
  SELECT 15 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_reviews', 'r', row_to_json(t))::text AS j FROM "github"."github_reviews" t) s
  UNION ALL
  SELECT 16 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_timeline_events', 'r', row_to_json(t))::text AS j FROM "github"."github_timeline_events" t) s
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('chunk', 'x006-pack', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')))::text FROM c
) x
ORDER BY p, n;
