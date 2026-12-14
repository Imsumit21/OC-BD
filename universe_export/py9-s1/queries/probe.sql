WITH c AS (
  SELECT 1 AS p, row_number() OVER (ORDER BY octet_length(j) DESC, j) AS n, j FROM (
    SELECT j FROM (SELECT t."id" AS k0, json_build_object('t', 'gmail.gmail_messages', 'r', row_to_json(t))::text AS j FROM (SELECT "id", "thread_id", "user_email", "label_ids_json", "trash_removed_labels_json", "snippet", "history_id", "internal_date", "date", "size_estimate", "subject", "from_email", "from_name", "to_json", "cc_json", "bcc_json", "reply_to_json", "body_text", "body_html", "headers_json", "payload_json", "in_reply_to", "references", "mbox_from", "date_parsed_source", "attachments_meta_json" FROM "gmail"."gmail_messages") t) s ORDER BY octet_length(j) DESC, j LIMIT 3) big
  UNION ALL
  SELECT 2, row_number() OVER (ORDER BY k0), j FROM (
    SELECT k0, j FROM (SELECT t."id" AS k0, json_build_object('t', 'gmail.gmail_threads', 'r', row_to_json(t))::text AS j FROM "gmail"."gmail_threads" t) s ORDER BY k0 LIMIT 10000) many
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('chunk', 'probe', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')))::text FROM c
) x
ORDER BY p, n;
