WITH c AS (
  SELECT 1 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'contacts._universe_scalars', 'r', row_to_json(t))::text AS j FROM "contacts"."_universe_scalars" t) s
  UNION ALL
  SELECT 2 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'contacts._workspace_contract', 'r', row_to_json(t))::text AS j FROM "contacts"."_workspace_contract" t) s
  UNION ALL
  SELECT 3 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."membership_id" AS k0, json_build_object('t', 'contacts.contact_group_members', 'r', row_to_json(t))::text AS j FROM "contacts"."contact_group_members" t) s
  UNION ALL
  SELECT 4 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."contact_id" AS k0, json_build_object('t', 'contacts.contacts', 'r', row_to_json(t))::text AS j FROM "contacts"."contacts" t) s
  UNION ALL
  SELECT 5 AS p, row_number() OVER (ORDER BY k0, k1) AS n, j FROM (SELECT t."component" AS k0, t."key" AS k1, json_build_object('t', 'contacts.google_accounts', 'r', row_to_json(t))::text AS j FROM "contacts"."google_accounts" t) s
  UNION ALL
  SELECT 6 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'gcal._universe_scalars', 'r', row_to_json(t))::text AS j FROM "gcal"."_universe_scalars" t) s
  UNION ALL
  SELECT 7 AS p, row_number() OVER (ORDER BY k0, k1) AS n, j FROM (SELECT t."calendar_id" AS k0, t."rule_id" AS k1, json_build_object('t', 'gcal.gcal_acl_rules', 'r', row_to_json(t))::text AS j FROM "gcal"."gcal_acl_rules" t) s
  UNION ALL
  SELECT 8 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."calendar_id" AS k0, json_build_object('t', 'gcal.gcal_calendars', 'r', row_to_json(t))::text AS j FROM "gcal"."gcal_calendars" t) s
  UNION ALL
  SELECT 9 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."event_id" AS k0, json_build_object('t', 'gcal.gcal_events', 'r', row_to_json(t))::text AS j FROM "gcal"."gcal_events" t) s
  UNION ALL
  SELECT 10 AS p, row_number() OVER (ORDER BY k0, k1) AS n, j FROM (SELECT t."component" AS k0, t."key" AS k1, json_build_object('t', 'gcal.google_accounts', 'r', row_to_json(t))::text AS j FROM "gcal"."google_accounts" t) s
  UNION ALL
  SELECT 11 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'gdocs._universe_scalars', 'r', row_to_json(t))::text AS j FROM "gdocs"."_universe_scalars" t) s
  UNION ALL
  SELECT 12 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'gdocs._workspace_contract', 'r', row_to_json(t))::text AS j FROM "gdocs"."_workspace_contract" t) s
  UNION ALL
  SELECT 13 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."document_id" AS k0, json_build_object('t', 'gdocs.docs_documents', 'r', row_to_json(t))::text AS j FROM "gdocs"."docs_documents" t) s
  UNION ALL
  SELECT 14 AS p, row_number() OVER (ORDER BY k0, k1) AS n, j FROM (SELECT t."component" AS k0, t."key" AS k1, json_build_object('t', 'gdocs.google_accounts', 'r', row_to_json(t))::text AS j FROM "gdocs"."google_accounts" t) s
  UNION ALL
  SELECT 15 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'gdrive._universe_scalars', 'r', row_to_json(t))::text AS j FROM "gdrive"."_universe_scalars" t) s
  UNION ALL
  SELECT 16 AS p, row_number() OVER (ORDER BY k0) AS n, j FROM (SELECT t."name" AS k0, json_build_object('t', 'gdrive._workspace_contract', 'r', row_to_json(t))::text AS j FROM "gdrive"."_workspace_contract" t) s
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('chunk', 'x001-pack', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')))::text FROM c
) x
ORDER BY p, n;
