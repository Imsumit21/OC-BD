WITH c AS (
  SELECT 1 AS p, n, j FROM (
    SELECT row_number() OVER (ORDER BY k0) AS n, j,
           sum(octet_length(j)) OVER (ORDER BY k0) - octet_length(j) AS start,
           sum(octet_length(j)) OVER () AS total
    FROM (SELECT t."id" AS k0, json_build_object('t', 'slack.slack_messages', 'r', row_to_json(t))::text AS j FROM (SELECT "id", "ts", "channel_id", "type", "user_id", "text", "thread_parent_id", "thread_ts_legacy", "reply_count", "reply_users_count", "latest_reply", "is_activity_message", "subtype", "reactions_json", "files_json", "attachments_json", "attachment_text", "created_at", "edited_ts", "edited_user", "bot_id", "client_msg_id", "permalink", "metadata_json" FROM "slack"."slack_messages") t) s
  ) b WHERE (b.start * 34) / b.total = 28
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('slice', 'py9-s4', 'chunk', 'x155-slack.slack_messages-29of34', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')), 'env', (SELECT count(*)::text FROM "gmail"."gmail_threads") || ':' || (SELECT count(*)::text FROM "public"."_changelog"))::text FROM c
) x
ORDER BY p, n;
