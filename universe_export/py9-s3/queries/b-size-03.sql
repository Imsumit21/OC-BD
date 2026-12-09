WITH c AS (
  SELECT p, 0::bigint AS n, json_build_object('t', tn, 'rows', r, 'row_bytes', coalesce(b, 0), 'max_row', coalesce(m, 0))::text AS j FROM (
    SELECT 33 AS p, 'github.github_labels'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_labels" t) s
    UNION ALL
    SELECT 34 AS p, 'github.github_org_memberships'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_org_memberships" t) s
    UNION ALL
    SELECT 35 AS p, 'github.github_pr_comments'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_pr_comments" t) s
    UNION ALL
    SELECT 36 AS p, 'github.github_pull_request_commits'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_pull_request_commits" t) s
    UNION ALL
    SELECT 37 AS p, 'github.github_pull_requests'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_pull_requests" t) s
    UNION ALL
    SELECT 38 AS p, 'github.github_reactions'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_reactions" t) s
    UNION ALL
    SELECT 39 AS p, 'github.github_releases'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_releases" t) s
    UNION ALL
    SELECT 40 AS p, 'github.github_repositories'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_repositories" t) s
    UNION ALL
    SELECT 41 AS p, 'github.github_review_comments'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_review_comments" t) s
    UNION ALL
    SELECT 42 AS p, 'github.github_reviews'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_reviews" t) s
    UNION ALL
    SELECT 43 AS p, 'github.github_tags'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_tags" t) s
    UNION ALL
    SELECT 44 AS p, 'github.github_teams'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_teams" t) s
    UNION ALL
    SELECT 45 AS p, 'github.github_timeline_events'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_timeline_events" t) s
    UNION ALL
    SELECT 46 AS p, 'github.github_user_emails'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_user_emails" t) s
    UNION ALL
    SELECT 47 AS p, 'github.github_users'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "github"."github_users" t) s
  ) z
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('slice', 'py9-s3', 'chunk', 'b-size-03', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')), 'env', (SELECT count(*)::text FROM "gmail"."gmail_threads") || ':' || (SELECT count(*)::text FROM "public"."_changelog"))::text FROM c
) x
ORDER BY p, n;
