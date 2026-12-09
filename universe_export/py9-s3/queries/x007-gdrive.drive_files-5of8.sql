WITH c AS (
  SELECT 1 AS p, n, j FROM (
    SELECT row_number() OVER (ORDER BY k0) AS n, j,
           sum(octet_length(j)) OVER (ORDER BY k0) - octet_length(j) AS start,
           sum(octet_length(j)) OVER () AS total
    FROM (SELECT t."id" AS k0, json_build_object('t', 'gdrive.drive_files', 'r', row_to_json(t))::text AS j FROM "gdrive"."drive_files" t) s
  ) b WHERE (b.start * 8) / b.total = 4
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('slice', 'py9-s3', 'chunk', 'x007-gdrive.drive_files-5of8', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')), 'env', (SELECT count(*)::text FROM "gmail"."gmail_threads") || ':' || (SELECT count(*)::text FROM "public"."_changelog"))::text FROM c
) x
ORDER BY p, n;
