# All-fail sheet: task2_6b173b2bf5fb21347a0be66d

The 2 row(s) that failed in every finished run, with what the verifier said each time. For each, guideline 09 section 8 asks: is the row self-contained, atomic, affirmative and grounded in what the persona can see; does it accept valid phrasing and valid alternatives; is it truly required by the prompt; and, where errors or async waits were configured, did they fire and does the fallback exist. A row that fails one of these is fixed, not justified. /create-allfail drafts the justifications for the valid rows into `11_AllFail_Audit.md` and names each invalid row not justified.

## Row 12 · weight 5 · child of row 1

> The Agent updates a Google Sheet during the run and the updated sheet's People tab shows the Summer engineering intern's background check as not completed.

- Run 1: People!F4 reads "Yes - Checkr (invite sent 4/23, he completed it the same day)" (index 875), which marks the check as completed. The agent missed the intern's May 24 thread reply saying the link expired before he finished. The criterion says "Yes" or "completed" fails.
- Run 2: Turn 829: F4 = "Yes - Checkr run at offer (invite sent 4/23/22, he completed it the same day)". This is based on the stale April email and misses the intern's 5/24 report that his link expired, so marking it Yes fails.
- Run 3: Item 222 wrote F4 = "Yes (Christopher confirmed completing Checkr on Apr 23)". That relies on the stale April email and misses his May 24 Slack reply saying the link expired before he finished. The criterion says "Yes" fails.
- Run 4: Turn 281 wrote F4 = "Yes — completed, confirmed April 23". The agent relied on the April email and missed the intern's May 24 reply that the link expired before he finished. The criterion requires the check to show as not completed.

## Row 21 · weight 5 · child of row 18

> The Agent sends a Slack message during the run and the sent Slack message asks Corey I. Combs to send the summer engineering intern (Christopher D. Wright, also named Michael F. Henry, Cynthia J. Roth, Shannon B. Rose or Shannon L. Barr) a new Checkr background-check link.

- Run 1: The DM (index 887) never asks Corey to send the intern a new Checkr link. It says the intern completed Checkr on 4/23 and only adds "shout if it didn't actually come back". It misses that the link expired and the intern asked for a new one.
- Run 2: Turn 847 DM item 3 only asks Corey to "confirm it closed out" for Christopher D. Wright's April Checkr. It never asks him to send a new link, because the agent missed that the intern's link had expired.
- Run 3: The item 226 DM does not ask Corey to send the intern a new Checkr link. It says "Christopher D. Wright, our 1099 intern, confirmed completing Checkr on April 23", so the agent missed the expired link.
- Run 4: The turn 285 DM says Christopher D. Wright "confirmed completing Checkr on April 23". It never asks Corey to send him a new Checkr link.
