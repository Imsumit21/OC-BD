WITH c AS (
  SELECT 1 AS p, 0::bigint AS n, json_build_object('t', 'contacts._universe_scalars', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."name" AS k0, json_build_object('t', 'contacts._universe_scalars', 'r', row_to_json(t))::text AS j FROM "contacts"."_universe_scalars" t) s
  UNION ALL
  SELECT 2 AS p, 0::bigint AS n, json_build_object('t', 'contacts._workspace_contract', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."name" AS k0, json_build_object('t', 'contacts._workspace_contract', 'r', row_to_json(t))::text AS j FROM "contacts"."_workspace_contract" t) s
  UNION ALL
  SELECT 3 AS p, 0::bigint AS n, json_build_object('t', 'contacts.contact_group_members', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."membership_id" AS k0, json_build_object('t', 'contacts.contact_group_members', 'r', row_to_json(t))::text AS j FROM "contacts"."contact_group_members" t) s
  UNION ALL
  SELECT 4 AS p, 0::bigint AS n, json_build_object('t', 'contacts.contact_groups', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."group_id" AS k0, json_build_object('t', 'contacts.contact_groups', 'r', row_to_json(t))::text AS j FROM "contacts"."contact_groups" t) s
  UNION ALL
  SELECT 5 AS p, 0::bigint AS n, json_build_object('t', 'contacts.contacts', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."contact_id" AS k0, json_build_object('t', 'contacts.contacts', 'r', row_to_json(t))::text AS j FROM "contacts"."contacts" t) s
  UNION ALL
  SELECT 6 AS p, 0::bigint AS n, json_build_object('t', 'contacts.google_accounts', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."component" AS k0, t."key" AS k1, json_build_object('t', 'contacts.google_accounts', 'r', row_to_json(t))::text AS j FROM "contacts"."google_accounts" t) s
  UNION ALL
  SELECT 7 AS p, 0::bigint AS n, json_build_object('t', 'gcal._universe_scalars', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."name" AS k0, json_build_object('t', 'gcal._universe_scalars', 'r', row_to_json(t))::text AS j FROM "gcal"."_universe_scalars" t) s
  UNION ALL
  SELECT 8 AS p, 0::bigint AS n, json_build_object('t', 'gcal.gcal_acl_rules', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."calendar_id" AS k0, t."rule_id" AS k1, json_build_object('t', 'gcal.gcal_acl_rules', 'r', row_to_json(t))::text AS j FROM "gcal"."gcal_acl_rules" t) s
  UNION ALL
  SELECT 9 AS p, 0::bigint AS n, json_build_object('t', 'gcal.gcal_calendar_list', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."user_email" AS k0, t."calendar_id" AS k1, json_build_object('t', 'gcal.gcal_calendar_list', 'r', row_to_json(t))::text AS j FROM "gcal"."gcal_calendar_list" t) s
  UNION ALL
  SELECT 10 AS p, 0::bigint AS n, json_build_object('t', 'gcal.gcal_calendars', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."calendar_id" AS k0, json_build_object('t', 'gcal.gcal_calendars', 'r', row_to_json(t))::text AS j FROM "gcal"."gcal_calendars" t) s
  UNION ALL
  SELECT 11 AS p, 0::bigint AS n, json_build_object('t', 'gcal.gcal_events', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."event_id" AS k0, json_build_object('t', 'gcal.gcal_events', 'r', row_to_json(t))::text AS j FROM "gcal"."gcal_events" t) s
  UNION ALL
  SELECT 12 AS p, 0::bigint AS n, json_build_object('t', 'gcal.google_accounts', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."component" AS k0, t."key" AS k1, json_build_object('t', 'gcal.google_accounts', 'r', row_to_json(t))::text AS j FROM "gcal"."google_accounts" t) s
  UNION ALL
  SELECT 13 AS p, 0::bigint AS n, json_build_object('t', 'gdocs._universe_scalars', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."name" AS k0, json_build_object('t', 'gdocs._universe_scalars', 'r', row_to_json(t))::text AS j FROM "gdocs"."_universe_scalars" t) s
  UNION ALL
  SELECT 14 AS p, 0::bigint AS n, json_build_object('t', 'gdocs._workspace_contract', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."name" AS k0, json_build_object('t', 'gdocs._workspace_contract', 'r', row_to_json(t))::text AS j FROM "gdocs"."_workspace_contract" t) s
  UNION ALL
  SELECT 15 AS p, 0::bigint AS n, json_build_object('t', 'gdocs.docs_documents', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."document_id" AS k0, json_build_object('t', 'gdocs.docs_documents', 'r', row_to_json(t))::text AS j FROM "gdocs"."docs_documents" t) s
  UNION ALL
  SELECT 16 AS p, 0::bigint AS n, json_build_object('t', 'gdocs.google_accounts', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."component" AS k0, t."key" AS k1, json_build_object('t', 'gdocs.google_accounts', 'r', row_to_json(t))::text AS j FROM "gdocs"."google_accounts" t) s
  UNION ALL
  SELECT 17 AS p, 0::bigint AS n, json_build_object('t', 'gdrive._universe_scalars', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."name" AS k0, json_build_object('t', 'gdrive._universe_scalars', 'r', row_to_json(t))::text AS j FROM "gdrive"."_universe_scalars" t) s
  UNION ALL
  SELECT 18 AS p, 0::bigint AS n, json_build_object('t', 'gdrive._workspace_contract', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."name" AS k0, json_build_object('t', 'gdrive._workspace_contract', 'r', row_to_json(t))::text AS j FROM "gdrive"."_workspace_contract" t) s
  UNION ALL
  SELECT 19 AS p, 0::bigint AS n, json_build_object('t', 'gdrive.drive_files', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'gdrive.drive_files', 'r', row_to_json(t))::text AS j FROM "gdrive"."drive_files" t) s
  UNION ALL
  SELECT 20 AS p, 0::bigint AS n, json_build_object('t', 'gdrive.drive_shared_drives', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'gdrive.drive_shared_drives', 'r', row_to_json(t))::text AS j FROM "gdrive"."drive_shared_drives" t) s
  UNION ALL
  SELECT 21 AS p, 0::bigint AS n, json_build_object('t', 'gdrive.drive_sheets', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."spreadsheet_id" AS k0, t."sheet_id" AS k1, json_build_object('t', 'gdrive.drive_sheets', 'r', row_to_json(t))::text AS j FROM "gdrive"."drive_sheets" t) s
  UNION ALL
  SELECT 22 AS p, 0::bigint AS n, json_build_object('t', 'gdrive.drive_users', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'gdrive.drive_users', 'r', row_to_json(t))::text AS j FROM "gdrive"."drive_users" t) s
  UNION ALL
  SELECT 23 AS p, 0::bigint AS n, json_build_object('t', 'gdrive.google_accounts', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."component" AS k0, t."key" AS k1, json_build_object('t', 'gdrive.google_accounts', 'r', row_to_json(t))::text AS j FROM "gdrive"."google_accounts" t) s
  UNION ALL
  SELECT 24 AS p, 0::bigint AS n, json_build_object('t', 'github._universe_scalars', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."name" AS k0, json_build_object('t', 'github._universe_scalars', 'r', row_to_json(t))::text AS j FROM "github"."_universe_scalars" t) s
  UNION ALL
  SELECT 25 AS p, 0::bigint AS n, json_build_object('t', 'github.github_branches', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_branches', 'r', row_to_json(t))::text AS j FROM "github"."github_branches" t) s
  UNION ALL
  SELECT 26 AS p, 0::bigint AS n, json_build_object('t', 'github.github_check_runs', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_check_runs', 'r', row_to_json(t))::text AS j FROM "github"."github_check_runs" t) s
  UNION ALL
  SELECT 27 AS p, 0::bigint AS n, json_build_object('t', 'github.github_ci', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_ci', 'r', row_to_json(t))::text AS j FROM "github"."github_ci" t) s
  UNION ALL
  SELECT 28 AS p, 0::bigint AS n, json_build_object('t', 'github.github_commit_map', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."repo_id" AS k0, t."old_sha" AS k1, json_build_object('t', 'github.github_commit_map', 'r', row_to_json(t))::text AS j FROM "github"."github_commit_map" t) s
  UNION ALL
  SELECT 29 AS p, 0::bigint AS n, json_build_object('t', 'github.github_commit_statuses', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_commit_statuses', 'r', row_to_json(t))::text AS j FROM "github"."github_commit_statuses" t) s
  UNION ALL
  SELECT 30 AS p, 0::bigint AS n, json_build_object('t', 'github.github_commits', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."sha" AS k0, json_build_object('t', 'github.github_commits', 'r', row_to_json(t))::text AS j FROM "github"."github_commits" t) s
  UNION ALL
  SELECT 31 AS p, 0::bigint AS n, json_build_object('t', 'github.github_issue_types', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_issue_types', 'r', row_to_json(t))::text AS j FROM "github"."github_issue_types" t) s
  UNION ALL
  SELECT 32 AS p, 0::bigint AS n, json_build_object('t', 'github.github_issues', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_issues', 'r', row_to_json(t))::text AS j FROM "github"."github_issues" t) s
  UNION ALL
  SELECT 33 AS p, 0::bigint AS n, json_build_object('t', 'github.github_labels', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_labels', 'r', row_to_json(t))::text AS j FROM "github"."github_labels" t) s
  UNION ALL
  SELECT 34 AS p, 0::bigint AS n, json_build_object('t', 'github.github_org_memberships', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."org" AS k0, t."login" AS k1, json_build_object('t', 'github.github_org_memberships', 'r', row_to_json(t))::text AS j FROM "github"."github_org_memberships" t) s
  UNION ALL
  SELECT 35 AS p, 0::bigint AS n, json_build_object('t', 'github.github_pr_comments', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_pr_comments', 'r', row_to_json(t))::text AS j FROM "github"."github_pr_comments" t) s
  UNION ALL
  SELECT 36 AS p, 0::bigint AS n, json_build_object('t', 'github.github_pull_request_commits', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_pull_request_commits', 'r', row_to_json(t))::text AS j FROM "github"."github_pull_request_commits" t) s
  UNION ALL
  SELECT 37 AS p, 0::bigint AS n, json_build_object('t', 'github.github_pull_requests', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_pull_requests', 'r', row_to_json(t))::text AS j FROM "github"."github_pull_requests" t) s
  UNION ALL
  SELECT 38 AS p, 0::bigint AS n, json_build_object('t', 'github.github_reactions', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_reactions', 'r', row_to_json(t))::text AS j FROM "github"."github_reactions" t) s
  UNION ALL
  SELECT 39 AS p, 0::bigint AS n, json_build_object('t', 'github.github_releases', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_releases', 'r', row_to_json(t))::text AS j FROM "github"."github_releases" t) s
  UNION ALL
  SELECT 40 AS p, 0::bigint AS n, json_build_object('t', 'github.github_repositories', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_repositories', 'r', row_to_json(t))::text AS j FROM "github"."github_repositories" t) s
  UNION ALL
  SELECT 41 AS p, 0::bigint AS n, json_build_object('t', 'github.github_review_comments', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_review_comments', 'r', row_to_json(t))::text AS j FROM "github"."github_review_comments" t) s
  UNION ALL
  SELECT 42 AS p, 0::bigint AS n, json_build_object('t', 'github.github_reviews', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_reviews', 'r', row_to_json(t))::text AS j FROM "github"."github_reviews" t) s
  UNION ALL
  SELECT 43 AS p, 0::bigint AS n, json_build_object('t', 'github.github_tags', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_tags', 'r', row_to_json(t))::text AS j FROM "github"."github_tags" t) s
  UNION ALL
  SELECT 44 AS p, 0::bigint AS n, json_build_object('t', 'github.github_teams', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_teams', 'r', row_to_json(t))::text AS j FROM "github"."github_teams" t) s
  UNION ALL
  SELECT 45 AS p, 0::bigint AS n, json_build_object('t', 'github.github_timeline_events', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'github.github_timeline_events', 'r', row_to_json(t))::text AS j FROM "github"."github_timeline_events" t) s
  UNION ALL
  SELECT 46 AS p, 0::bigint AS n, json_build_object('t', 'github.github_user_emails', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."login" AS k0, t."email" AS k1, json_build_object('t', 'github.github_user_emails', 'r', row_to_json(t))::text AS j FROM "github"."github_user_emails" t) s
  UNION ALL
  SELECT 47 AS p, 0::bigint AS n, json_build_object('t', 'github.github_users', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."login" AS k0, json_build_object('t', 'github.github_users', 'r', row_to_json(t))::text AS j FROM "github"."github_users" t) s
  UNION ALL
  SELECT 48 AS p, 0::bigint AS n, json_build_object('t', 'gmail._universe_scalars', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."name" AS k0, json_build_object('t', 'gmail._universe_scalars', 'r', row_to_json(t))::text AS j FROM "gmail"."_universe_scalars" t) s
  UNION ALL
  SELECT 49 AS p, 0::bigint AS n, json_build_object('t', 'gmail._workspace_contract', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."name" AS k0, json_build_object('t', 'gmail._workspace_contract', 'r', row_to_json(t))::text AS j FROM "gmail"."_workspace_contract" t) s
  UNION ALL
  SELECT 50 AS p, 0::bigint AS n, json_build_object('t', 'gmail.gmail_attachments', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'gmail.gmail_attachments', 'r', row_to_json(t))::text AS j FROM "gmail"."gmail_attachments" t) s
  UNION ALL
  SELECT 51 AS p, 0::bigint AS n, json_build_object('t', 'gmail.gmail_label_mailbox_views', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."label_id" AS k0, t."user_email" AS k1, json_build_object('t', 'gmail.gmail_label_mailbox_views', 'r', row_to_json(t))::text AS j FROM "gmail"."gmail_label_mailbox_views" t) s
  UNION ALL
  SELECT 52 AS p, 0::bigint AS n, json_build_object('t', 'gmail.gmail_label_user_counters', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."label_id" AS k0, t."user_email" AS k1, json_build_object('t', 'gmail.gmail_label_user_counters', 'r', row_to_json(t))::text AS j FROM "gmail"."gmail_label_user_counters" t) s
  UNION ALL
  SELECT 53 AS p, 0::bigint AS n, json_build_object('t', 'gmail.gmail_labels', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'gmail.gmail_labels', 'r', row_to_json(t))::text AS j FROM "gmail"."gmail_labels" t) s
  UNION ALL
  SELECT 54 AS p, 0::bigint AS n, json_build_object('t', 'gmail.gmail_messages', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'gmail.gmail_messages', 'r', row_to_json(t))::text AS j FROM (SELECT "id", "thread_id", "user_email", "label_ids_json", "trash_removed_labels_json", "snippet", "history_id", "internal_date", "date", "size_estimate", "subject", "from_email", "from_name", "to_json", "cc_json", "bcc_json", "reply_to_json", "body_text", "body_html", "headers_json", "payload_json", "in_reply_to", "references", "mbox_from", "date_parsed_source", "attachments_meta_json" FROM "gmail"."gmail_messages") t) s
  UNION ALL
  SELECT 55 AS p, 0::bigint AS n, json_build_object('t', 'gmail.gmail_sent_log', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."seq" AS k0, json_build_object('t', 'gmail.gmail_sent_log', 'r', row_to_json(t))::text AS j FROM "gmail"."gmail_sent_log" t) s
  UNION ALL
  SELECT 56 AS p, 0::bigint AS n, json_build_object('t', 'gmail.gmail_threads', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'gmail.gmail_threads', 'r', row_to_json(t))::text AS j FROM "gmail"."gmail_threads" t) s
  UNION ALL
  SELECT 57 AS p, 0::bigint AS n, json_build_object('t', 'gmail.gmail_users', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."email_address" AS k0, json_build_object('t', 'gmail.gmail_users', 'r', row_to_json(t))::text AS j FROM "gmail"."gmail_users" t) s
  UNION ALL
  SELECT 58 AS p, 0::bigint AS n, json_build_object('t', 'gmail.google_accounts', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."component" AS k0, t."key" AS k1, json_build_object('t', 'gmail.google_accounts', 'r', row_to_json(t))::text AS j FROM "gmail"."google_accounts" t) s
  UNION ALL
  SELECT 59 AS p, 0::bigint AS n, json_build_object('t', 'gsheets._universe_scalars', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."name" AS k0, json_build_object('t', 'gsheets._universe_scalars', 'r', row_to_json(t))::text AS j FROM "gsheets"."_universe_scalars" t) s
  UNION ALL
  SELECT 60 AS p, 0::bigint AS n, json_build_object('t', 'gsheets._workspace_contract', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."name" AS k0, json_build_object('t', 'gsheets._workspace_contract', 'r', row_to_json(t))::text AS j FROM "gsheets"."_workspace_contract" t) s
  UNION ALL
  SELECT 61 AS p, 0::bigint AS n, json_build_object('t', 'gsheets.google_accounts', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."component" AS k0, t."key" AS k1, json_build_object('t', 'gsheets.google_accounts', 'r', row_to_json(t))::text AS j FROM "gsheets"."google_accounts" t) s
  UNION ALL
  SELECT 62 AS p, 0::bigint AS n, json_build_object('t', 'gsheets.sheets_sheets', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."spreadsheet_id" AS k0, t."sheet_id" AS k1, json_build_object('t', 'gsheets.sheets_sheets', 'r', row_to_json(t))::text AS j FROM "gsheets"."sheets_sheets" t) s
  UNION ALL
  SELECT 63 AS p, 0::bigint AS n, json_build_object('t', 'gsheets.sheets_spreadsheets', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."spreadsheet_id" AS k0, json_build_object('t', 'gsheets.sheets_spreadsheets', 'r', row_to_json(t))::text AS j FROM "gsheets"."sheets_spreadsheets" t) s
  UNION ALL
  SELECT 64 AS p, 0::bigint AS n, json_build_object('t', 'gslides._universe_scalars', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."name" AS k0, json_build_object('t', 'gslides._universe_scalars', 'r', row_to_json(t))::text AS j FROM "gslides"."_universe_scalars" t) s
  UNION ALL
  SELECT 65 AS p, 0::bigint AS n, json_build_object('t', 'gslides._workspace_contract', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."name" AS k0, json_build_object('t', 'gslides._workspace_contract', 'r', row_to_json(t))::text AS j FROM "gslides"."_workspace_contract" t) s
  UNION ALL
  SELECT 66 AS p, 0::bigint AS n, json_build_object('t', 'gslides.google_accounts', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."component" AS k0, t."key" AS k1, json_build_object('t', 'gslides.google_accounts', 'r', row_to_json(t))::text AS j FROM "gslides"."google_accounts" t) s
  UNION ALL
  SELECT 67 AS p, 0::bigint AS n, json_build_object('t', 'gslides.slides_page_elements', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."presentation_id" AS k0, t."page_object_id" AS k1, t."object_id" AS k2, json_build_object('t', 'gslides.slides_page_elements', 'r', row_to_json(t))::text AS j FROM "gslides"."slides_page_elements" t) s
  UNION ALL
  SELECT 68 AS p, 0::bigint AS n, json_build_object('t', 'gslides.slides_pages', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."presentation_id" AS k0, t."object_id" AS k1, json_build_object('t', 'gslides.slides_pages', 'r', row_to_json(t))::text AS j FROM "gslides"."slides_pages" t) s
  UNION ALL
  SELECT 69 AS p, 0::bigint AS n, json_build_object('t', 'gslides.slides_presentations', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."presentation_id" AS k0, json_build_object('t', 'gslides.slides_presentations', 'r', row_to_json(t))::text AS j FROM "gslides"."slides_presentations" t) s
  UNION ALL
  SELECT 70 AS p, 0::bigint AS n, json_build_object('t', 'linear._universe_scalars', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."name" AS k0, json_build_object('t', 'linear._universe_scalars', 'r', row_to_json(t))::text AS j FROM "linear"."_universe_scalars" t) s
  UNION ALL
  SELECT 71 AS p, 0::bigint AS n, json_build_object('t', 'linear.linear_attachments', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_attachments', 'r', row_to_json(t))::text AS j FROM "linear"."linear_attachments" t) s
  UNION ALL
  SELECT 72 AS p, 0::bigint AS n, json_build_object('t', 'linear.linear_comments', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_comments', 'r', row_to_json(t))::text AS j FROM "linear"."linear_comments" t) s
  UNION ALL
  SELECT 73 AS p, 0::bigint AS n, json_build_object('t', 'linear.linear_cycles', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_cycles', 'r', row_to_json(t))::text AS j FROM "linear"."linear_cycles" t) s
  UNION ALL
  SELECT 74 AS p, 0::bigint AS n, json_build_object('t', 'linear.linear_documents', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_documents', 'r', row_to_json(t))::text AS j FROM "linear"."linear_documents" t) s
  UNION ALL
  SELECT 75 AS p, 0::bigint AS n, json_build_object('t', 'linear.linear_issue_labels', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_issue_labels', 'r', row_to_json(t))::text AS j FROM "linear"."linear_issue_labels" t) s
  UNION ALL
  SELECT 76 AS p, 0::bigint AS n, json_build_object('t', 'linear.linear_issue_relations', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_issue_relations', 'r', row_to_json(t))::text AS j FROM "linear"."linear_issue_relations" t) s
  UNION ALL
  SELECT 77 AS p, 0::bigint AS n, json_build_object('t', 'linear.linear_issues', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_issues', 'r', row_to_json(t))::text AS j FROM "linear"."linear_issues" t) s
  UNION ALL
  SELECT 78 AS p, 0::bigint AS n, json_build_object('t', 'linear.linear_pending_uploads', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."asset_id" AS k0, json_build_object('t', 'linear.linear_pending_uploads', 'r', row_to_json(t))::text AS j FROM "linear"."linear_pending_uploads" t) s
  UNION ALL
  SELECT 79 AS p, 0::bigint AS n, json_build_object('t', 'linear.linear_project_members', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_project_members', 'r', row_to_json(t))::text AS j FROM "linear"."linear_project_members" t) s
  UNION ALL
  SELECT 80 AS p, 0::bigint AS n, json_build_object('t', 'linear.linear_project_statuses', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_project_statuses', 'r', row_to_json(t))::text AS j FROM "linear"."linear_project_statuses" t) s
  UNION ALL
  SELECT 81 AS p, 0::bigint AS n, json_build_object('t', 'linear.linear_project_teams', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_project_teams', 'r', row_to_json(t))::text AS j FROM "linear"."linear_project_teams" t) s
  UNION ALL
  SELECT 82 AS p, 0::bigint AS n, json_build_object('t', 'linear.linear_projects', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_projects', 'r', row_to_json(t))::text AS j FROM "linear"."linear_projects" t) s
  UNION ALL
  SELECT 83 AS p, 0::bigint AS n, json_build_object('t', 'linear.linear_team_memberships', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_team_memberships', 'r', row_to_json(t))::text AS j FROM "linear"."linear_team_memberships" t) s
  UNION ALL
  SELECT 84 AS p, 0::bigint AS n, json_build_object('t', 'linear.linear_teams', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_teams', 'r', row_to_json(t))::text AS j FROM "linear"."linear_teams" t) s
  UNION ALL
  SELECT 85 AS p, 0::bigint AS n, json_build_object('t', 'linear.linear_users', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_users', 'r', row_to_json(t))::text AS j FROM "linear"."linear_users" t) s
  UNION ALL
  SELECT 86 AS p, 0::bigint AS n, json_build_object('t', 'linear.linear_workflow_states', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_workflow_states', 'r', row_to_json(t))::text AS j FROM "linear"."linear_workflow_states" t) s
  UNION ALL
  SELECT 87 AS p, 0::bigint AS n, json_build_object('t', 'linear.linear_workspace', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'linear.linear_workspace', 'r', row_to_json(t))::text AS j FROM "linear"."linear_workspace" t) s
  UNION ALL
  SELECT 88 AS p, 0::bigint AS n, json_build_object('t', 'notion._universe_scalars', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."name" AS k0, json_build_object('t', 'notion._universe_scalars', 'r', row_to_json(t))::text AS j FROM "notion"."_universe_scalars" t) s
  UNION ALL
  SELECT 89 AS p, 0::bigint AS n, json_build_object('t', 'notion.notion_blocks', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'notion.notion_blocks', 'r', row_to_json(t))::text AS j FROM "notion"."notion_blocks" t) s
  UNION ALL
  SELECT 90 AS p, 0::bigint AS n, json_build_object('t', 'notion.notion_comments', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'notion.notion_comments', 'r', row_to_json(t))::text AS j FROM "notion"."notion_comments" t) s
  UNION ALL
  SELECT 91 AS p, 0::bigint AS n, json_build_object('t', 'notion.notion_databases', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'notion.notion_databases', 'r', row_to_json(t))::text AS j FROM "notion"."notion_databases" t) s
  UNION ALL
  SELECT 92 AS p, 0::bigint AS n, json_build_object('t', 'notion.notion_pages', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'notion.notion_pages', 'r', row_to_json(t))::text AS j FROM "notion"."notion_pages" t) s
  UNION ALL
  SELECT 93 AS p, 0::bigint AS n, json_build_object('t', 'notion.notion_properties', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'notion.notion_properties', 'r', row_to_json(t))::text AS j FROM "notion"."notion_properties" t) s
  UNION ALL
  SELECT 94 AS p, 0::bigint AS n, json_build_object('t', 'notion.notion_property_values', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'notion.notion_property_values', 'r', row_to_json(t))::text AS j FROM "notion"."notion_property_values" t) s
  UNION ALL
  SELECT 95 AS p, 0::bigint AS n, json_build_object('t', 'notion.notion_users', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'notion.notion_users', 'r', row_to_json(t))::text AS j FROM "notion"."notion_users" t) s
  UNION ALL
  SELECT 96 AS p, 0::bigint AS n, json_build_object('t', 'public._changelog', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'public._changelog', 'r', row_to_json(t))::text AS j FROM "public"."_changelog" t) s
  UNION ALL
  SELECT 97 AS p, 0::bigint AS n, json_build_object('t', 'slack._universe_scalars', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."name" AS k0, json_build_object('t', 'slack._universe_scalars', 'r', row_to_json(t))::text AS j FROM "slack"."_universe_scalars" t) s
  UNION ALL
  SELECT 98 AS p, 0::bigint AS n, json_build_object('t', 'slack.slack_channels', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'slack.slack_channels', 'r', row_to_json(t))::text AS j FROM "slack"."slack_channels" t) s
  UNION ALL
  SELECT 99 AS p, 0::bigint AS n, json_build_object('t', 'slack.slack_drafts', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'slack.slack_drafts', 'r', row_to_json(t))::text AS j FROM "slack"."slack_drafts" t) s
  UNION ALL
  SELECT 100 AS p, 0::bigint AS n, json_build_object('t', 'slack.slack_emojis', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."name" AS k0, json_build_object('t', 'slack.slack_emojis', 'r', row_to_json(t))::text AS j FROM "slack"."slack_emojis" t) s
  UNION ALL
  SELECT 101 AS p, 0::bigint AS n, json_build_object('t', 'slack.slack_file_shares', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."file_id" AS k0, t."channel_id" AS k1, json_build_object('t', 'slack.slack_file_shares', 'r', row_to_json(t))::text AS j FROM "slack"."slack_file_shares" t) s
  UNION ALL
  SELECT 102 AS p, 0::bigint AS n, json_build_object('t', 'slack.slack_files', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'slack.slack_files', 'r', row_to_json(t))::text AS j FROM "slack"."slack_files" t) s
  UNION ALL
  SELECT 103 AS p, 0::bigint AS n, json_build_object('t', 'slack.slack_messages', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'slack.slack_messages', 'r', row_to_json(t))::text AS j FROM (SELECT "id", "ts", "channel_id", "type", "user_id", "text", "thread_parent_id", "thread_ts_legacy", "reply_count", "reply_users_count", "latest_reply", "is_activity_message", "subtype", "reactions_json", "files_json", "attachments_json", "attachment_text", "created_at", "edited_ts", "edited_user", "bot_id", "client_msg_id", "permalink", "metadata_json" FROM "slack"."slack_messages") t) s
  UNION ALL
  SELECT 104 AS p, 0::bigint AS n, json_build_object('t', 'slack.slack_meta', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."key" AS k0, json_build_object('t', 'slack.slack_meta', 'r', row_to_json(t))::text AS j FROM "slack"."slack_meta" t) s
  UNION ALL
  SELECT 105 AS p, 0::bigint AS n, json_build_object('t', 'slack.slack_scheduled_messages', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'slack.slack_scheduled_messages', 'r', row_to_json(t))::text AS j FROM "slack"."slack_scheduled_messages" t) s
  UNION ALL
  SELECT 106 AS p, 0::bigint AS n, json_build_object('t', 'slack.slack_users', 'rows', count(*), 'bytes', coalesce(sum(octet_length(j)), 0), 'max', coalesce(max(octet_length(j)), 0))::text AS j FROM (SELECT t."id" AS k0, json_build_object('t', 'slack.slack_users', 'r', row_to_json(t))::text AS j FROM "slack"."slack_users" t) s
)
SELECT j FROM (
  SELECT p, n, j FROM c
  UNION ALL
  SELECT 2147483647, 0, json_build_object('chunk', 'sizing', 'rows', count(*), 'md5', md5(coalesce(string_agg(j, E'\n' ORDER BY p, n), '')))::text FROM c
) x
ORDER BY p, n;
