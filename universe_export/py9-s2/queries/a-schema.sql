WITH c AS (
  SELECT 1 AS p, row_number() OVER (ORDER BY ns.nspname, cl.relname) AS n, json_build_object(
    'schema', ns.nspname, 'table', cl.relname, 'est_rows', cl.reltuples::bigint,
    'size', pg_size_pretty(pg_total_relation_size(cl.oid)),
    'columns', (SELECT json_agg(json_build_object('name', a.attname,
        'type', format_type(a.atttypid, a.atttypmod), 'not_null', a.attnotnull,
        'generated', a.attgenerated = 's', 'default', pg_get_expr(d.adbin, d.adrelid)) ORDER BY a.attnum)
      FROM pg_attribute a LEFT JOIN pg_attrdef d ON d.adrelid = a.attrelid AND d.adnum = a.attnum
      WHERE a.attrelid = cl.oid AND a.attnum > 0 AND NOT a.attisdropped),
    'keys', (SELECT json_agg(pg_get_constraintdef(con.oid) ORDER BY con.oid) FROM pg_constraint con
      WHERE con.conrelid = cl.oid AND con.contype IN ('p', 'u', 'f')),
    'pk', (SELECT json_agg(a.attname ORDER BY k.ord) FROM pg_constraint con
      CROSS JOIN LATERAL unnest(con.conkey) WITH ORDINALITY AS k(attnum, ord)
      JOIN pg_attribute a ON a.attrelid = con.conrelid AND a.attnum = k.attnum
      WHERE con.conrelid = cl.oid AND con.contype = 'p'))::text AS j
  FROM pg_class cl JOIN pg_namespace ns ON ns.oid = cl.relnamespace
  WHERE cl.relkind IN ('r', 'p') AND ns.nspname NOT IN ('pg_catalog', 'information_schema', 'pg_toast')
  UNION ALL
  SELECT 2, 1, json_build_object('fingerprint', json_build_object(
    'gmail_latest', (SELECT max("date") FROM "gmail"."gmail_messages"), 'server', version()))::text
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('slice', 'py9-s2', 'chunk', 'a-schema', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')), 'env', (SELECT count(*)::text FROM "gmail"."gmail_threads") || ':' || (SELECT count(*)::text FROM "public"."_changelog"))::text FROM c
) x
ORDER BY p, n;
