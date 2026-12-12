---
name: create-humantime
description: "Check a PY-9 task's OE time buckets: the Time lines of the Oracle Events and the three Human Time fields in 05_Human_Time.md (the bucket lines, the low-end total, the high-end total). Use /create-humantime <label> right after the Oracle Events are typed, and again whenever they change. Does the arithmetic the /oe review does (every OE in exactly one block, buckets A to F, the low and high sums, the two stated totals, the midpoint against the assigned horizon) and reports it. 'draft' (/create-humantime <label> draft) writes 05_Human_Time.md openly from the Oracle Events' Time lines (owner rule O02)."
---

# /create-humantime <label>

Step 7 of `Task_Authoring/Guide/How_To_Author_A_Task.md`, straight after `/create-oe-writing check`.
In PY-9 the human time is not a free estimate: it is the sum of the buckets on the Oracle Events,
entered on the builder's Human Time step in three fields: OE time buckets, Total human time, low
end (hours), and Total human time, high end (hours). **The bucket lines and the two totals are
typed by the user, or drafted openly by the `draft` form** (owner rule O02).

## Steps

1. **The user types** a `Time: Bucket <A–F>` line on every Oracle Event and the three fields in
   `05_Human_Time.md`, each under the builder's own name for it, or the `draft` form writes them:

   ```text
   OE time buckets:

   OE <n> → Bucket <A–F>
   OE <a>–<b> → Bucket <A–F>

   Total human time, low end (hours): <low>

   Total human time, high end (hours): <high>
   ```

2. **To draft it** (`draft`), write `05_Human_Time.md` from the Oracle Events' `Time:` lines and
   the bucket sizes: one line per grouped range and one per Oracle Event that states no group, the
   letter matching the OE lines, the low end the sum of the low ends and the high end the sum of
   the high ends, each a plain number of hours. Say that it is drafted. Then check the arithmetic.
3. **Check the arithmetic** from the workspace root:

   ```sh
   python3 -I Task_Authoring/tools/oe_check.py <label> --time
   ```

   It prints the number of work blocks, the low and high sums, the stated low end and high end,
   the midpoint and the horizon band, and the time findings only.
4. **Report the numbers and each finding** with its rule. The buckets are: A 0–0.25 h, B 0.25–0.5,
   C 0.5–1, D 1–2, E 2–4, F 4–6. The low end adds A 0, B 0.25, C 0.5, D 1, E 2, F 4; the high end
   adds A 0.25, B 0.5, C 1, D 2, E 4, F 6. The midpoint of the summed range has to fall inside the
   assigned horizon: normal 2–4 h, medium 4–15 h, long 20–50 h. A slight overhang at either end is
   fine.
5. **When the sum misses the horizon**, say by how much and which blocks carry the hours. The
   user decides what is honest: regroup atomic steps into real work blocks, or accept that the
   path is shorter or longer than the horizon and change the scenario. Never tune a bucket to hit
   the band.

## Rules

- **Draft openly or not at all.** The `draft` form writes bucket lines and the two totals from the
  Oracle Events and says it is drafted. Never disguise the output, and never tune a bucket to hit
  the band.
- **Three fields, three parts.** `05_Human_Time.md` holds what the builder's Human Time step asks
  for, in its order: the bucket lines, the low end, the high end. Each total is one number of
  hours on its own line. The step's own text is kept word for word in
  `Task_Authoring/references/Docs/Task_Builder/Human_Time_Fields.md`. One `Total: <low>–<high> h`
  line, the layout before the three fields, is still read, and the check says so.
- **Buckets are A to F.** Guideline 06 also shows a Bucket 0 and starts A at 0.1 h; the builder's
  fields, the `/oe` review skill and the Changes notes do not (register conflict `bucket-zero`).
  The check follows the builder, shows the other sum beside it, and says which one a stated total
  matches.
- **One line per Oracle Event or dash range**, with the word `Bucket` in that exact case on the
  same line. Never a comma list or a "to" list (`OE 1, 2, 3`, `OE 1 to 3`): the builder's parser
  reads the first number and drops the rest. Never two blocks on one line. Every Oracle Event
  from 1 to N appears once: no gap and no double count.
- **Grouping must agree in both files**: an Oracle Event whose Time line says
  `grouped with OE 3-6` sits in the block `OE 3–6` in `05_Human_Time.md`, with the same letter.
- Five or more single Bucket A steps in a row read as padding: atomic steps of one work block
  share one bucket. A UI-free API lookup or a plain retry after a timeout is folded into its
  block.
- **An LLM check in the builder reads the buckets.** A block is sized for a capable employee
  working by hand, with no AI, against the builder's anchors: A a single-source read or a
  one-line post, B a focused check of one or two sources or 5 to 10 quick writes, C a noisy
  thread audit or a cross-check of two or three sources, D an audit across three or more apps,
  E a deep cross-system reconciliation, F a multi-hour workstream. When a block's letter does not
  fit its anchor, say so and let the user decide.
- **No em dashes.** The owner's own rule (`register.py show qc.no_em_dash`). A range is written
  with a hyphen or the en dash the format shows (`OE 3–6`), never with an em dash, although the
  builder's parser would accept it.
- An edit to `05_Human_Time.md` after `/oe` passed reopens `/oe`.

## What it writes

`Working_Files/08_OE_Check.md`, `Working_Files/checks/oe.json` and a history line (the same check
record as `/create-oe-writing check`); the `draft` form also writes `05_Human_Time.md`.
