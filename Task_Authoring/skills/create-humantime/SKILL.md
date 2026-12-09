---
name: create-humantime
description: "Check a PY-9 task's human-time buckets: the Time lines of the Oracle Events and the work blocks in 05_Human_Time.md. Use /create-humantime <label> right after the Oracle Events are typed, and again whenever they change. Does the arithmetic the /oe review does (every OE in exactly one block, buckets A to F, the low and high sums, the stated total, the midpoint against the assigned horizon) and reports it; it never writes or tunes a bucket line."
---

# /create-humantime <label>

Step 7 of `Task_Authoring/Guide/How_To_Author_A_Task.md`, straight after `/create-oe-writing check`.
In PY-9 the human time is not a free estimate: it is the sum of the buckets on the Oracle Events,
entered on the builder's Human Time (OE Buckets) step. **The bucket lines are typed by the user.**

## Steps

1. **The user types** a `Time: Bucket <A–F>` line on every Oracle Event and the work blocks and
   totals in `05_Human_Time.md`:

   ```text
   OE <n> → Bucket <A–F>
   OE <a>–<b> → Bucket <A–F>
   Total: <low>–<high> h
   ```

2. **Check the arithmetic** from the workspace root:

   ```sh
   python3 -I Task_Authoring/tools/oe_check.py <label> --time
   ```

   It prints the number of work blocks, the low and high sums, the stated total, the midpoint and
   the horizon band, and the time findings only.
3. **Report the numbers and each finding** with its rule. The buckets are: A 0–0.25 h, B 0.25–0.5,
   C 0.5–1, D 1–2, E 2–4, F 4–6. The midpoint of the summed range has to fall inside the assigned
   horizon: normal 2–4 h, medium 4–15 h, long 20–50 h.
4. **When the sum misses the horizon**, say by how much and which blocks carry the hours. The
   user decides what is honest: regroup atomic steps into real work blocks, or accept that the
   path is shorter or longer than the horizon and change the scenario. Never tune a bucket to hit
   the band.

## Rules

- **Never write, reword or re-letter a bucket line.** Report the arithmetic; the user types.
- **Buckets are A to F.** Guideline 06 also shows a Bucket 0 and starts A at 0.1 h; the `/oe`
  review skill and the Changes notes do not (register conflict `bucket-zero`). The check follows
  the review skill, shows the other sum beside it, and says which one a stated total matches.
- **Grouping must agree in both files**: an Oracle Event whose Time line says
  `grouped with OE 3-6` sits in the block `OE 3–6` in `05_Human_Time.md`, with the same letter.
- Five or more single Bucket A steps in a row read as padding: atomic steps of one work block
  share one bucket. A plain retry after a timeout is folded into its block.
- **No em dashes.** The owner's own rule (`register.py show qc.no_em_dash`). A range is written
  with a hyphen or the en dash the format shows (`OE 3–6`), never with `—`, although the builder's
  parser would accept it.
- An edit to `05_Human_Time.md` after `/oe` passed reopens `/oe`.

## What it writes

`Working_Files/08_OE_Check.md`, `Working_Files/checks/oe.json` and a history line (the same check
record as `/create-oe-writing check`). Never `05_Human_Time.md` or `08_Oracle_Events.md`.
