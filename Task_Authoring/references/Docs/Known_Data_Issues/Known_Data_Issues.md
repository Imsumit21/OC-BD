# Known PY-9 data issues

Text typed out from six screenshots of the platform's known-base-issues file (2026-12-10). The original images are in the `Screenshots` folder next to this file. It is the file the official review skills read as `Evals/references/known_base_issues.md`; sections 5 and 5b repeat guideline 03 (`Docs/text/03_universe_overview.txt`), and the two bullets above them are this file's own. `tools/known_issues.py` reads the list and the tables below on every run and checks them against guideline 03, so keep the layout: one numbered item per data gap, one table per slice.

What the downloaded slices show beside each claim is in `What_The_Slices_Show.md`. The search terms the checks use for each contradiction are in `topic_terms.json`; those are this workspace's, not the platform's.

---

This file replaces the retired HarmonyGames base-issue notes. It documents the **9 PY-9 data gaps & identity quirks** and the **36 audited base-universe contradictions across slices `S1`–`S5`**.

- Do **not** flag pre-existing base contradictions below as `/injection` defects when a task's SQL did not create them.
- In `/prompt`, `/oe`, and `/rubric`, verify whether any base conflict below touches the task's topic at or before the assigned slice cut (`S1 ⊂ S2 ⊂ S3 ⊂ S4 ⊂ S5`): never write a single-value rubric over an unsettled base conflict unless settled by a superseding authoritative record or graded as `Fails to list contradiction`.

---

## 5. Known PY-9 Data Gaps & Identity Quirks (Check Before Building)

1. **Notion timestamps are flat (`2023-01-01`).** Never rely on Notion `created_at` / `updated_at` to prove which record is newer. Anchor timelines in Gmail, Slack, Linear, or GitHub.
2. **Agent writes receive wall-clock time.** Never write a rubric checking the timestamp of a message, ticket, or doc created by the agent during a run.
3. **Slack file bytes are unserved** (attachment metadata only). Never hide a decisive fact inside a Slack attachment body without verifying it loads.
4. **GitHub PR-to-commit coverage is ~10%.** Verify a PR actually links to commits before building a task or rubric on commit diffs.
5. **Some sensitive values are redacted.** Card numbers, bank accounts, SSNs, auth secrets, tax IDs, medical IDs, and government IDs appear as redaction markers — never write rubrics expecting raw redacted values.
6. **Card-era Slack is merged (pre-2025).** In S1–S4, the CEO's Slack user ID carries messages authored by the CTO and engineers — always verify from context who actually wrote a message before attributing it.
7. **Multiple email addresses & CEO switch after `2024-04-24`.** The CEO has 7 addresses across work and personal domains: S1–S4 act through `corey.combs2@gmail.com`; S5 acts through `corey.combs2@quillfern.com` (though some S5 mail was still sent from `corey.combs2@gmail.com`). Always use the exact address in the records.
8. **S5 CTO (`michelle.hansen@quillfern.com`) quirks:** Both mailboxes are near-empty (~15 messages; her real work is in Slack, GitHub, and Linear), and her **primary Google Calendar returns 404** — never depend on reading her primary calendar.
9. **Special handles, names & slice boundaries:** Anthony N. Tran's GitHub handle is `anthonytran` (not `anthonyntran`). Employee names and `@quillfern.com` emails are synthetic and consistent; customer/vendor names are real (e.g., Flooret, Gump's, TAS, Olympus Pines, Mixbook, Premier NX, Upper90, Merge, Sage Intacct, Delve) — use the exact names in the records. Empty mailboxes return empty results, not errors. On S1–S4, never build on records dated after your slice cut even if they appear in the full S5 storyline overview.

---

## 5b. Known Base-Universe Contradictions by Slice (Watch-Outs & Conflict-Resolution Traps)

The base Quillfern Gmail/Slack records already contain **36 audited record-level contradictions** across `S1`–`S5`. Use this table in two ways:

- **Avoid accidental traps:** Don't write a rubric assuming one clean number/date if conflicting base records already exist in your slice.
- **Ready-made `Conflict Resolution` material:** Build *Trusts wrong record* or *Fails to list contradiction* tasks directly on real conflicts (or seed an additional conflict if your assigned storyline needs one).

⚠️ **Cumulative slice rule:** Slices include all earlier history (`S1 ⊂ S2 ⊂ S3 ⊂ S4 ⊂ S5`). **Only use rows from your assigned slice or earlier** — never pull a row from a later slice. Always verify both records sit ≤ `current_datetime_utc` in Universe Explorer and are readable under your persona's ACL.

### Slice S1 (≤ `2021-04-18` · 3 conflicts)

| Date | Topic | Conflicting Records in Base Universe |
|---|---|---|
| `2020-07-07` | Cumulative GMV | Reported as `$100k` on Jun 9, drops to `$85k` on Jun 29, then "crosses `$100k`" again on Jul 7. |
| `2020-07-13` | Web app launch status | External emails in Apr call the web app live while internal Slack on May 2 says it isn't ready (production ships in Jul). |
| `2020-12-10` | Time-tracking feature | Conflicting statuses across messages (`"release today"` vs. `"cut from launch"` alongside `"now that we have the timetracker"`). |

### Slice S2 (≤ `2022-05-25` · 5 new / 8 cumulative)

| Date | Topic | Conflicting Records in Base Universe |
|---|---|---|
| `2021-04-21` | Austin expansion launch | `"Officially launched Austin"` (Dec 2020) conflicts with `"in the middle of launching"` (May 2021) and `"launching 6/1/2021"`. |
| `2021-05-10` | Total funding raised | Total funds raised stated as `>$1.3M` in 2020, then falls to `$925,000` in 2021. |
| `2021-10-19` | Charge card launch status | Card called `"launched"` / `"live"` in 2021, then `"planned"` / `"beta"` in 2022 (`2022-03-12`). |
| `2022-04-28` | Min annual revenue policy | Same speaker states `$350k` hard cut while saying `$200k+` normally gets approved; another says revenue isn't an approval variable. |
| `2022-05-10` | Post-intro cashback rate | Apr 22 says post-intro rate drops to `1.5%` on project materials, while May 10 still quotes `2%`. |

### Slice S3 (≤ `2023-04-12` · 9 new / 17 cumulative)

| Date | Topic | Conflicting Records in Base Universe |
|---|---|---|
| `2022-06-22` | MainStreet advance | `"We've never taken an advance"` directly contradicts MainStreet's `$24,000 advanced` and payback line. |
| `2022-07-08` | Card product type | Same author calls the product a `"revolving card"` and later a `"charge card"`. |
| `2022-07-14` | Intro cashback period | Customer cites `30 days` while company statements consistently say `60 days`. |
| `2022-07-31` | Active cardholders | Same Jul 31 date reported as `53` in investor email vs. `74` in Slack tally (similar gap on Jun 30). |
| `2022-07-31` | Active cards | Same Jul 31 date reported as `187` vs. `182` active cards across sources. |
| `2022-11-18` | Min bank history | Same speaker cites `4 months` minimum vs. `"at least 6 months"` for bank data. |
| `2022-12-04` | MainStreet R&D transfer | Founder says funds were `"never retrieved"` while MainStreet states `$5,314` was transferred. |
| `2023-01-18` | Plaid transaction fees | Internal belief that Plaid doesn't charge for transactions contradicts Plaid stating per-item monthly charges. |
| `2023-03-06` | ZoomInfo contract end | Auto-renewal dated `2023-03-01` conflicts with `"let contract expire end of April"` a day later. |

### Slice S4 (≤ `2024-04-07` · 11 new / 28 cumulative)

| Date | Topic | Conflicting Records in Base Universe |
|---|---|---|
| `2023-05-30` | Cashback rate marketing | Mar & May 2023 marketing still advertises `1.5%` after the Dec 2022 drop to `1%`. |
| `2023-07-25` | QuickBooks integration | `"Recent launch of QuickBooks integration"` (Sep 2022) conflicts with `"not live"` (Nov 2022). |
| `2023-07-31` | Card count caps | Marketing claims `"unlimited cards"` while internal requests raise per-account max card caps. |
| `2023-08-30` | VIP offramp rules | Mar says removed only on delinquency; Jun says removal logic was never agreed; Aug introduces a `<$50k` limit rule. |
| `2023-09-26` | Receivables sale seller | Same-day records name different sellers (`Thread` vs. `Quillfern`) for the OatFi receivables sale. |
| `2023-10-03` | Charge card pause vs. live | Indefinite pause in Aug 2023 conflicts with accepting applications and `"live"` marketing in Oct 2023 with no recorded resumption. |
| `2023-10-24` | Deposit accounts status | Oct 3 copy claims `"products today include bank accounts"` vs. Nov launch plan / waitlist. |
| `2023-11-29` | Automated payables status | Sales copy calls automated payables `"live"` / `"offered"` while internal messages show waitlist/prototype. |
| `2023-12-27` | Monthly limit reset | `"Will no longer reset on the 1st"` conflicts with `"limits work from the 1st to the last of the month"`. |
| `2024-01-29` | Anthony N. Tran status | Slack roles/invites describe him as an `"employee"` while Turing last-day email shows staffed contractor. |
| `2024-03-27` | Clear Haven facility | Announced as `"secured"` lender, yet stayed in diligence and fell through. |

### Slice S5 (≤ `2025-07-14` · 8 new / 36 cumulative)

| Date | Topic | Conflicting Records in Base Universe |
|---|---|---|
| `2024-06-10` | Deposit shutdown dates | Customers told `5/30–5/31`, then `"normal through 6/15"`, then `6/20` (with `7/31` for app access). |
| `2024-08-11` | Overdue bot balances (100×) | Bot reports `$3.3M–$4.2M` (e.g., `$3,787,305`) owed vs. actual `~$39.8k–$40k` balances (cents-vs-dollars bug). |
| `2024-08-28` | Team headcount | Same author says team was cut to `3` in Apr & Jul 2024, then claims on Aug 28 the team `"doubled in the last 10 months"`. |
| `2024-10-23` | Pilot bookkeeping fees | `$16,783` headline total vs. `$16,428` itemized total. |
| `2025-02-10` | Merge vendor history | `"Using Merge for 3 years"` (May 2023) clashes with a new Merge evaluation in Aug 2023 (left Dec 2023, re-signed 2025). |
| `2025-03-21` | Third design partner | Reported as `"fell through"` on Mar 19 and `"signed"` on Mar 21 (two days apart). |
| `2025-05-09` | Anthony N. Tran end date | Turing resignation/end date in Jun 2024 conflicts with continuous active work in 2025 (unrecorded direct transition). |
| `2025-06-13` | Customer count claims | Outbound `"1000+ companies"` claim in 2025 conflicts with `<10` customers / `"first customer"` in Jan 2025. |
