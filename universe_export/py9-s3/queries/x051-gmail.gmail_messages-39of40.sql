WITH c AS (
  SELECT 1 AS p, n, j FROM (
    SELECT row_number() OVER (ORDER BY k0) AS n, j,
           sum(octet_length(j)) OVER (ORDER BY k0) - octet_length(j) AS start,
           sum(octet_length(j)) OVER () AS total
    FROM (SELECT t."id" AS k0, json_build_object('t', 'gmail.gmail_messages', 'r', row_to_json(t))::text AS j FROM (SELECT "id", "thread_id", "user_email", "label_ids_json", "trash_removed_labels_json", "snippet", "history_id", "internal_date", "date", "size_estimate", "subject", "from_email", "from_name", "to_json", "cc_json", "bcc_json", "reply_to_json", "body_text", "body_html", "headers_json", "payload_json", "in_reply_to", "references", "mbox_from", "date_parsed_source", "attachments_meta_json" FROM "gmail"."gmail_messages") t) s
  ) b WHERE (b.start * 40) / b.total = 38
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('slice', 'py9-s3', 'chunk', 'x051-gmail.gmail_messages-39of40', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')), 'env', (SELECT count(*)::text FROM "gmail"."gmail_threads") || ':' || (SELECT count(*)::text FROM "public"."_changelog"))::text FROM c
) x
ORDER BY p, n;
