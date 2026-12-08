WITH c AS (
  SELECT p, 0::bigint AS n, json_build_object('t', tn, 'rows', r, 'row_bytes', coalesce(b, 0), 'max_row', coalesce(m, 0))::text AS j FROM (
    SELECT 48 AS p, 'gmail._universe_scalars'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gmail"."_universe_scalars" t) s
    UNION ALL
    SELECT 49 AS p, 'gmail._workspace_contract'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gmail"."_workspace_contract" t) s
    UNION ALL
    SELECT 50 AS p, 'gmail.gmail_attachments'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gmail"."gmail_attachments" t) s
    UNION ALL
    SELECT 51 AS p, 'gmail.gmail_label_mailbox_views'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gmail"."gmail_label_mailbox_views" t) s
    UNION ALL
    SELECT 52 AS p, 'gmail.gmail_label_user_counters'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gmail"."gmail_label_user_counters" t) s
    UNION ALL
    SELECT 53 AS p, 'gmail.gmail_labels'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gmail"."gmail_labels" t) s
    UNION ALL
    SELECT 54 AS p, 'gmail.gmail_messages'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM (SELECT "id", "thread_id", "user_email", "label_ids_json", "trash_removed_labels_json", "snippet", "history_id", "internal_date", "date", "size_estimate", "subject", "from_email", "from_name", "to_json", "cc_json", "bcc_json", "reply_to_json", "body_text", "body_html", "headers_json", "payload_json", "in_reply_to", "references", "mbox_from", "date_parsed_source", "attachments_meta_json" FROM "gmail"."gmail_messages") t) s
    UNION ALL
    SELECT 55 AS p, 'gmail.gmail_sent_log'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gmail"."gmail_sent_log" t) s
    UNION ALL
    SELECT 56 AS p, 'gmail.gmail_threads'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gmail"."gmail_threads" t) s
    UNION ALL
    SELECT 57 AS p, 'gmail.gmail_users'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gmail"."gmail_users" t) s
    UNION ALL
    SELECT 58 AS p, 'gmail.google_accounts'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gmail"."google_accounts" t) s
    UNION ALL
    SELECT 59 AS p, 'gsheets._universe_scalars'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gsheets"."_universe_scalars" t) s
    UNION ALL
    SELECT 60 AS p, 'gsheets._workspace_contract'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gsheets"."_workspace_contract" t) s
    UNION ALL
    SELECT 61 AS p, 'gsheets.google_accounts'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gsheets"."google_accounts" t) s
  ) z
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('slice', 'py9-s2', 'chunk', 'b-size-04', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')), 'env', (SELECT count(*)::text FROM "gmail"."gmail_threads") || ':' || (SELECT count(*)::text FROM "public"."_changelog"))::text FROM c
) x
ORDER BY p, n;
