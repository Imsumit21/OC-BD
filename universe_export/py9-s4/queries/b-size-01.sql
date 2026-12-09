WITH c AS (
  SELECT p, 0::bigint AS n, json_build_object('t', tn, 'rows', r, 'row_bytes', coalesce(b, 0), 'max_row', coalesce(m, 0))::text AS j FROM (
    SELECT 1 AS p, 'contacts._universe_scalars'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "contacts"."_universe_scalars" t) s
    UNION ALL
    SELECT 2 AS p, 'contacts._workspace_contract'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "contacts"."_workspace_contract" t) s
    UNION ALL
    SELECT 3 AS p, 'contacts.contact_group_members'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "contacts"."contact_group_members" t) s
    UNION ALL
    SELECT 4 AS p, 'contacts.contact_groups'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "contacts"."contact_groups" t) s
    UNION ALL
    SELECT 5 AS p, 'contacts.contacts'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "contacts"."contacts" t) s
    UNION ALL
    SELECT 6 AS p, 'contacts.google_accounts'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "contacts"."google_accounts" t) s
    UNION ALL
    SELECT 7 AS p, 'gcal._universe_scalars'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gcal"."_universe_scalars" t) s
    UNION ALL
    SELECT 8 AS p, 'gcal.gcal_acl_rules'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gcal"."gcal_acl_rules" t) s
    UNION ALL
    SELECT 9 AS p, 'gcal.gcal_calendar_list'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gcal"."gcal_calendar_list" t) s
    UNION ALL
    SELECT 10 AS p, 'gcal.gcal_calendars'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gcal"."gcal_calendars" t) s
    UNION ALL
    SELECT 11 AS p, 'gcal.gcal_events'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gcal"."gcal_events" t) s
    UNION ALL
    SELECT 12 AS p, 'gcal.google_accounts'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gcal"."google_accounts" t) s
    UNION ALL
    SELECT 13 AS p, 'gdocs._universe_scalars'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gdocs"."_universe_scalars" t) s
    UNION ALL
    SELECT 14 AS p, 'gdocs._workspace_contract'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gdocs"."_workspace_contract" t) s
    UNION ALL
    SELECT 15 AS p, 'gdocs.docs_documents'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gdocs"."docs_documents" t) s
    UNION ALL
    SELECT 16 AS p, 'gdocs.google_accounts'::text AS tn, count(*) AS r, sum(l) AS b, max(l) AS m FROM (SELECT octet_length(row_to_json(t)::text) AS l FROM "gdocs"."google_accounts" t) s
  ) z
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('slice', 'py9-s4', 'chunk', 'b-size-01', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')), 'env', (SELECT count(*)::text FROM "gmail"."gmail_threads") || ':' || (SELECT count(*)::text FROM "public"."_changelog"))::text FROM c
) x
ORDER BY p, n;
