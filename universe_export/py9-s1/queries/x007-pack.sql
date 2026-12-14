WITH c AS (
  SELECT 1 AS p, row_number() OVER (ORDER BY k0, k1) AS n, j FROM (SELECT t."login" AS k0, t."email" AS k1, json_build_object('t', 'github.github_user_emails', 'r', row_to_json(t))::text AS j FROM "github"."github_user_emails" t) s
  UNION ALL
  SELECT 2 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."login" AS k0, json_build_object('t', 'github.github_users', 'r', row_to_json(t))::text AS j FROM "github"."github_users" t) s
  UNION ALL
  SELECT 3 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'gmail._universe_scalars', 'r', row_to_json(t))::text AS j FROM "gmail"."_universe_scalars" t) s
  UNION ALL
  SELECT 4 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'gmail._workspace_contract', 'r', row_to_json(t))::text AS j FROM "gmail"."_workspace_contract" t) s
  UNION ALL
  SELECT 5 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'gmail.gmail_attachments', 'r', row_to_json(t))::text AS j FROM "gmail"."gmail_attachments" t) s
  UNION ALL
  SELECT 6 AS p, row_number() OVER (ORDER BY k0, k1) AS n, j FROM (SELECT t."label_id" AS k0, t."user_email" AS k1, json_build_object('t', 'gmail.gmail_label_user_counters', 'r', row_to_json(t))::text AS j FROM "gmail"."gmail_label_user_counters" t) s
  UNION ALL
  SELECT 7 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."id" AS k0, json_build_object('t', 'gmail.gmail_labels', 'r', row_to_json(t))::text AS j FROM "gmail"."gmail_labels" t) s
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('chunk', 'x007-pack', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')))::text FROM c
) x
ORDER BY p, n;
