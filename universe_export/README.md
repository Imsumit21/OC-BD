# Universe downloader (PY-9, Quillfern Systems)

Downloads every database table of one PY-9 slice from Universe Explorer to this folder and
proves the copy is complete. It works for all five slices. One slice at a time, one folder per slice.

You paste a query into the Explorer, click **CSV**, and run one command. The tool does the rest.

## The five slices

| Slice | Start command | Base universe shown in the Explorer | Frozen clock (UTC) | Folder |
|---|---|---|---|---|
| S1 | `start s1` | `py9-s1` | 2021-04-18 01:55 | `py9-s1/` |
| S2 | `start s2` | `py9-s2` | 2022-05-25 16:35 | `py9-s2/` |
| S3 | `start s3` | `py9-s3` | 2023-04-12 15:00 | `py9-s3/` |
| S4 | `start s4` | `py9-s4` | 2024-04-07 20:06 | `py9-s4/` |
| S5 | `start s5` | `py9` | 2025-07-14 14:21 | `py9-s5/` |

Each Explorer environment holds only its own slice. To download S2 you need an environment
whose base universe is `py9-s2`; an S1 environment cannot give you S2 data.

## Before you start

1. Open Universe Explorer for the slice you want. The header must show the right
   **Base universe** (see the table) and **Snapshot: None**.
2. Do this **before** you seed any data. The tool refuses a database that has edits in `_changelog`.
3. Open the **Database** tab, then **Query**.
4. Keep about three times the slice's size free on disk while downloading. S1 needed about 2 GB.

## Download a slice

Open Terminal and go to this folder. The easy way: type `cd ` (with a space), drag the
`universe_export` folder into the Terminal window, and press Return.

You need Python 3.8 or newer (`python3 --version`). Nothing else has to be installed.
On Windows, use `py -3 -I tools\grab.py ...` wherever this page says `python3 -I tools/grab.py ...`.

Start the slice (S2 in this example):

```sh
python3 -I tools/grab.py start s2
```

This puts the first query on your clipboard. Now repeat these three steps:

1. In the Explorer Query box press **Cmd+A**, then **Cmd+V** (Ctrl+A, Ctrl+V on Windows).
   The old query must be replaced.
2. Click **CSV** (top right of the results area). You do not need to press Run Query.
   A file named `pgweb-<number>.csv` downloads.
3. In Terminal run:
   ```sh
   python3 -I tools/grab.py save
   ```
   The tool checks the file, stores it, and puts the next query on your clipboard.

Keep going until the tool prints `assembled` and `Row counts match Postgres for every table`.
The slice is then finished.

What to expect along the way:

- Query 1 reads the table list and column definitions.
- The next few queries (about 8) measure each table.
- Then the tool plans the real downloads and tells you how many there are. S1 had 37 and took
  about 25 minutes. Later slices contain more history, so they have more.
- The last `save` builds the final files by itself.

You can stop at any point and continue later. Run `python3 -I tools/grab.py next` to get the
pending query back on your clipboard.

## Share it and collect every slice

One person rarely has an environment for every slice. This folder is built to be passed around:
each person downloads the slice they have access to and sends it back, and you end up with all five.
Share the data only with people who are on the project, in line with the project's own rules.

**1. Give someone the tool.**

```sh
python3 -I tools/grab.py kit
```

This writes `outbox/universe-downloader-kit.zip` (about 26 KB: this README and the two tools, no
data). Send them that file. They unzip it and follow this page for their slice.

**2. They send their slice back.** When their download is finished, they run:

```sh
python3 -I tools/grab.py pack
```

This writes `outbox/py9-s2-export.zip` (S1 is 129 MB). It holds the table files, the schema and the
manifest. They send you that one file.

**3. You add it to your copy.**

```sh
python3 -I tools/grab.py import ~/Downloads/py9-s2-export.zip
python3 -I tools/search.py build py9-s2
```

`import` checks every table file against the checksums and row counts in the manifest before it
adds anything. A damaged or altered zip is refused, and so is a zip that contains anything other
than slice data. `status` then lists the slice as complete, marked `received in …`.

If you already have that slice, add `--into py9-s2-from-asha` to keep both copies, or `--replace`
to set your existing folder aside (it is renamed, not deleted).

To see which slices you still need: `python3 -I tools/grab.py status`.

## What the tool checks

Every query ends with a check row that Postgres itself computes. `save` compares the file with it.

- **Complete:** the number of rows in the file equals the number Postgres sent.
- **Unaltered:** an md5 checksum of all rows matches.
- **Right slice:** the newest email in the database must fall inside the chosen slice's window.
  An S1 database is refused when you started `s2`.
- **Unedited:** the database must have no rows in `_changelog`.
- **Same database throughout:** every file carries a fingerprint of the database. A file taken
  from a different or changed database is refused.
- **Final count:** after the last download, each table's row count is compared with Postgres.

A file that fails a check is never saved. The tool says why and you download that query again.

## Where the data lands

```
universe_export/
  README.md
  tools/grab.py                  the downloader
  tools/search.py                the search tool
  outbox/                        zips made by `kit` and `pack`, ready to send
  py9-s2/
    raw/<schema>/<table>.jsonl   one file per table, one row per line
    manifest.json                row counts, columns, primary keys, file hashes, check results
    _schema/schema.json          every column's type, NOT NULL flag, default, and the table keys
    slice.json                   which slice this folder is, and the database fingerprint
    search.sqlite                the search database, once you build it (see below)
    queries/                     the queries that were run
    chunks/                      the verified downloads the table files were built from
```

- Each line in a `.jsonl` file is one row. The keys are the exact SQL column names
  (`to_json`, `label_ids_json`, `channel_id`), which is what injection SQL must use.
- `manifest.json` lists `values_after_clock`: columns that hold times later than the slice clock.
  Scheduled calendar events and due dates are normal there. Anything else deserves a look.

## What is not downloaded

- **Raw file bytes.** The `_files` tables hold the original Drive files and Gmail and Slack
  attachments (6.4 GB in S1). They are too large for this route. Extracted text is in the tables
  (`drive_files.content_text`, `gmail_messages.body_text`).
- **Generated search columns** (`body_text_fts`, `text_fts`). Postgres builds them by itself.
- **`_clock_binding`**, which is plumbing of one environment, not universe data.
- This is not the official `py9-s*-*` bundle layout that the `Evals/` tools read.

## Search a downloaded slice

Once a slice is finished you can search it on this computer, without the Explorer.

Build the search database once per slice (S1 takes about 15 seconds and makes a 1 GB file):

```sh
python3 -I tools/search.py build s1
```

Then search across every service at once:

```sh
python3 -I tools/search.py find "workers comp"
python3 -I tools/search.py find "workers comp" --service gmail,slack --sort newest
python3 -I tools/search.py find plumbing --who "corey.combs2@gmail.com" --after 2021-03-01
python3 -I tools/search.py find 'GMV OR "gross merchandise"' --limit 30
```

Each result shows the service, the date, where it lives (mailbox, channel, owner, repo), who wrote it,
a short excerpt, and a `get …` line. Copy that line to see the whole record:

```sh
python3 -I tools/search.py get slack_messages 600b28351fe97e97d573dd64be428fc6
```

| Option for `find` | Meaning |
|---|---|
| `--service gmail,slack` | Only these services: gmail, slack, gdrive, gdocs, gsheets, notion, github, gcal, contacts, linear. |
| `--kind slack_messages` | Only this table. |
| `--who betty` | Only results whose author or recipients match. |
| `--after 2021-01-01`, `--before 2021-04-01` | Only results dated in that range (UTC). |
| `--sort best`, `newest`, `oldest` | Order of the results. The default is best match first. |
| `--limit 30` | How many results to show. The default is 15. |
| `--json` | Machine-readable output. |

How the search text works:

- Several words must all appear: `find upper90 covenant`.
- Double quotes keep words together: `find "first draw"`.
- `OR` and `NOT` in capitals work: `find 'launched OR live'`.
- A star matches word beginnings: `find plumb*`.
- Word endings are ignored, so `worker` also finds `workers`.

For exact questions, use SQL on the tables themselves. The database is opened read-only, so nothing
can be changed by accident:

```sh
python3 -I tools/search.py tables                 # every table and its row count
python3 -I tools/search.py tables slack_channels  # one table's columns
python3 -I tools/search.py sql "SELECT user_email, count(*) FROM gmail_messages GROUP BY 1 ORDER BY 2 DESC"
```

Tables keep their Postgres names without the schema: `gmail.gmail_messages` is `gmail_messages`.
The few names that exist in several schemas get the schema in front, such as `gmail_google_accounts`.
Column names and values are unchanged; true/false are stored as 1/0.

Keep in mind when you read results:

- **It shows everything.** Like the Explorer, the search ignores who is allowed to see a record.
  Check your persona's access separately (mailbox owner, channel members, file sharing).
- **Notion dates are not reliable** for deciding which record is newer.
- **Slack authors in S1–S4** can be wrong: the CEO's Slack ID also carries other people's messages.
- **Only the slice you chose is searched.** Add `--slice s2` for another one.
- If you run `assemble` again for a slice, rebuild its search database too.

## Commands

Run all of them from the `universe_export` folder.

| Command | What it does |
|---|---|
| `python3 -I tools/grab.py start s2` | Choose a slice and get its first query. Safe to run again. |
| `python3 -I tools/grab.py save` | Check and store new downloads, then give the next query. |
| `python3 -I tools/grab.py next` | Put the pending query on the clipboard again. |
| `python3 -I tools/grab.py status` | Show the progress of every slice. |
| `python3 -I tools/grab.py assemble` | Rebuild `raw/` and `manifest.json` from the saved downloads. |
| `python3 -I tools/grab.py plan --target-mb 10 --max-rows 20000` | Make the downloads smaller (or larger). Add `--force` if some are already saved; those are discarded. |
| `python3 -I tools/grab.py start s1 --into py9-s1-again` | Download a slice a second time into another folder. |
| `python3 -I tools/grab.py kit` | Zip the tool and this README (no data) to give to someone else. |
| `python3 -I tools/grab.py pack` | Zip a finished slice so it can be sent. Add `--slice s3` to pick one. |
| `python3 -I tools/grab.py import FILE.zip` | Check a received slice zip and add it here. |

`next`, `plan` and `assemble` act on the slice marked `*` in `status`. Add `--slice s3` to pick another.

`save` looks for new `pgweb-….csv` files in your Downloads folder and in the folder above this one.
The query goes to your clipboard on macOS, Windows and Linux; if that fails, the tool names the
`.sql` file to open and copy from.
If your browser saves elsewhere, pass the file: `python3 -I tools/grab.py save /path/to/pgweb-123.csv`.

## If something goes wrong

| What you see | What it means | What to do |
|---|---|---|
| `save` says `Saved … 'a-schema'` again, or the count does not move | The Query box still held the previous query. | Cmd+A, Cmd+V in the Query box, click CSV, `save`. |
| `No new pgweb export file` | Nothing was downloaded. | Click CSV again. If the browser blocked a pop-up, allow it. |
| `NOT saved … the result is incomplete` or `rows or characters were lost` | The download was cut short. | Click CSV again for the same query, then `save`. |
| `NOT saved … this is not an S2 database` | The Explorer is on another slice. | Open an environment with the right base universe. |
| `NOT saved … recorded edits in _changelog` | Data was seeded into this environment. | Redeploy on the unedited base universe (Snapshot: None). |
| `NOT saved … a different database` | The database changed since this slice's download began. | Go back to the same unedited base universe and repeat the query. |
| Browser shows `Invalid HTTP request received.` | The query was too long for the CSV button. | It should not happen with this tool. Note which query it was (`next` shows its name) and ask for help. |
| Explorer shows `this route takes the env's control token` | The Explorer session lost its access. | Redeploy the environment, then run `next` and carry on. |
| A download takes very long or fails every time | The file is too big for the connection. | `python3 -I tools/grab.py plan --target-mb 10 --force`, then carry on. |
| The Explorer session ended mid-way | Nothing is lost. | Open a new environment on the same base universe and run `next`. |

## After a slice is finished

- Delete the `pgweb-….csv` files from your Downloads folder.
- `chunks/` can be deleted to save space. Keep it if you may want to run `assemble` again.
- Nothing in this folder is sent anywhere. Every query is a read-only `SELECT`.
