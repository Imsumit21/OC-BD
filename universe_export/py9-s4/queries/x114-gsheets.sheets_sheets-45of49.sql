WITH c AS (
  SELECT 1 AS p, n, j FROM (
    SELECT row_number() OVER (ORDER BY k0, k1) AS n, j,
           sum(octet_length(j)) OVER (ORDER BY k0, k1) - octet_length(j) AS start,
           sum(octet_length(j)) OVER () AS total
    FROM (SELECT t."spreadsheet_id" AS k0, t."sheet_id" AS k1, json_build_object('t', 'gsheets.sheets_sheets', 'r', row_to_json(t))::text AS j FROM "gsheets"."sheets_sheets" t) s
  ) b WHERE (b.start * 49) / b.total = 44
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('slice', 'py9-s4', 'chunk', 'x114-gsheets.sheets_sheets-45of49', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')), 'env', (SELECT count(*)::text FROM "gmail"."gmail_threads") || ':' || (SELECT count(*)::text FROM "public"."_changelog"))::text FROM c
) x
ORDER BY p, n;
