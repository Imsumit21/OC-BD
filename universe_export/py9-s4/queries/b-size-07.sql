WITH c AS (
  SELECT p, 0::bigint AS n, json_build_object('t', tn, 'rows', r, 'row_bytes', coalesce(b, 0), 'max_row', coalesce(m, 0))::text AS j FROM (
    SELECT 92 AS p, 'notion.notion_pages'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "notion"."notion_pages" t) s
    UNION ALL
    SELECT 93 AS p, 'notion.notion_properties'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "notion"."notion_properties" t) s
    UNION ALL
    SELECT 94 AS p, 'notion.notion_property_values'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "notion"."notion_property_values" t) s
    UNION ALL
    SELECT 95 AS p, 'notion.notion_users'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "notion"."notion_users" t) s
    UNION ALL
    SELECT 96 AS p, 'public._changelog'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "public"."_changelog" t) s
    UNION ALL
    SELECT 97 AS p, 'slack._universe_scalars'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "slack"."_universe_scalars" t) s
    UNION ALL
    SELECT 98 AS p, 'slack.slack_channels'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "slack"."slack_channels" t) s
    UNION ALL
    SELECT 99 AS p, 'slack.slack_drafts'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "slack"."slack_drafts" t) s
    UNION ALL
    SELECT 100 AS p, 'slack.slack_emojis'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "slack"."slack_emojis" t) s
    UNION ALL
    SELECT 101 AS p, 'slack.slack_file_shares'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "slack"."slack_file_shares" t) s
    UNION ALL
    SELECT 102 AS p, 'slack.slack_files'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "slack"."slack_files" t) s
    UNION ALL
    SELECT 103 AS p, 'slack.slack_messages'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM (SELECT "id", "ts", "channel_id", "type", "user_id", "text", "thread_parent_id", "thread_ts_legacy", "reply_count", "reply_users_count", "latest_reply", "is_activity_message", "subtype", "reactions_json", "files_json", "attachments_json", "attachment_text", "created_at", "edited_ts", "edited_user", "bot_id", "client_msg_id", "permalink", "metadata_json" FROM "slack"."slack_messages") t) s
    UNION ALL
    SELECT 104 AS p, 'slack.slack_meta'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "slack"."slack_meta" t) s
    UNION ALL
    SELECT 105 AS p, 'slack.slack_scheduled_messages'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "slack"."slack_scheduled_messages" t) s
  ) z
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('slice', 'py9-s4', 'chunk', 'b-size-07', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')), 'env', (SELECT count(*)::text FROM "gmail"."gmail_threads") || ':' || (SELECT count(*)::text FROM "public"."_changelog"))::text FROM c
) x
ORDER BY p, n;
