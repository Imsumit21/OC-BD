WITH c AS (
  SELECT p, 0::bigint AS n, json_build_object('t', tn, 'rows', r, 'row_bytes', coalesce(b, 0), 'max_row', coalesce(m, 0))::text AS j FROM (
    SELECT 62 AS p, 'gsheets.sheets_sheets'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gsheets"."sheets_sheets" t) s
    UNION ALL
    SELECT 63 AS p, 'gsheets.sheets_spreadsheets'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gsheets"."sheets_spreadsheets" t) s
    UNION ALL
    SELECT 64 AS p, 'gslides._universe_scalars'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gslides"."_universe_scalars" t) s
    UNION ALL
    SELECT 65 AS p, 'gslides._workspace_contract'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gslides"."_workspace_contract" t) s
    UNION ALL
    SELECT 66 AS p, 'gslides.google_accounts'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gslides"."google_accounts" t) s
    UNION ALL
    SELECT 67 AS p, 'gslides.slides_page_elements'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gslides"."slides_page_elements" t) s
    UNION ALL
    SELECT 68 AS p, 'gslides.slides_pages'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gslides"."slides_pages" t) s
    UNION ALL
    SELECT 69 AS p, 'gslides.slides_presentations'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gslides"."slides_presentations" t) s
    UNION ALL
    SELECT 70 AS p, 'linear._universe_scalars'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "linear"."_universe_scalars" t) s
    UNION ALL
    SELECT 71 AS p, 'linear.linear_attachments'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "linear"."linear_attachments" t) s
    UNION ALL
    SELECT 72 AS p, 'linear.linear_comments'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "linear"."linear_comments" t) s
    UNION ALL
    SELECT 73 AS p, 'linear.linear_cycles'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "linear"."linear_cycles" t) s
    UNION ALL
    SELECT 74 AS p, 'linear.linear_documents'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "linear"."linear_documents" t) s
    UNION ALL
    SELECT 75 AS p, 'linear.linear_issue_labels'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "linear"."linear_issue_labels" t) s
    UNION ALL
    SELECT 76 AS p, 'linear.linear_issue_relations'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "linear"."linear_issue_relations" t) s
  ) z
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('slice', 'py9-s2', 'chunk', 'b-size-05', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')), 'env', (SELECT count(*)::text FROM "gmail"."gmail_threads") || ':' || (SELECT count(*)::text FROM "public"."_changelog"))::text FROM c
) x
ORDER BY p, n;
