# Criteria draft: task2_6b173b2bf5fb21347a0be66d

Drafted by Claude in this pipeline, openly (owner rule O02). Type each row into the Criteria Builder, then paste the builder's View Rubrics JSON export into `09_Rubrics.json` unchanged and run `/create-rubric-writing task2_6b173b2bf5fb21347a0be66d check`.

22 rows, all Outcome: 2 parents (weight 0), 20 children. Total weight 46.

## Row 1

- Category: Outcome
- Weight: 0
- Depends on: (blank)
- Criterion: The Agent updates a Google Sheet during the run.
- Justification: The prompt asks for the credit row and the eng/data rows on the tracker's People tab to be filled in, so the tracker sheet has to be edited.
- Evidence: Prompt: "Can you fill those in for me". Google Sheet "Upper90 closing tracker", tab People, rows 2 to 5, columns D to G are empty and Betty R. Hamilton is a writer.

## Row 2

- Category: Outcome
- Weight: 1
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet's People tab shows Vincent T. Johns as the name on the Head of Credit Risk row.
- Justification: The checklist asks for the name on each row. The Head of Credit Risk hire is named in the investor update.
- Evidence: Gmail, Betty's inbox, from corey.combs2@gmail.com, 2022-03-08, "Quillfern Systems Update - 80% MoM growth": "Vincent T. Johns is joining us from Credit Key" as the new Head of Credit Risk.

## Row 3

- Category: Outcome
- Weight: 1
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet's People tab shows W-2 as how the Head of Credit Risk is engaged.
- Justification: The checklist asks how each person is engaged (W-2, 1099 or vendor). Justworks sends a Form I-9 notice for employees only.
- Evidence: Gmail, Betty's inbox, Justworks notices of 2022-02-14: "Vincent T. Johns has finished enrolling on Justworks" and a second notice whose body says "Vincent T. Johns has completed their portion of Form I-9".

## Row 4

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet's People tab shows the Head of Credit Risk's background check as run with a clear result.
- Justification: The checklist asks where the background check stands. The result is only in a February DM that says "checkr", not "background check". "Yes", "clear" and "complete" all meet this row.
- Evidence: Slack DM between Betty R. Hamilton and Corey I. Combs (DU6RY8X4H), Corey I. Combs, 2022-02-18 20:06 UTC: "the checkr re-runs are all back and everyone came back clear, Vincent T. Johns included".

## Row 5

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet's People tab marks the Head of Credit Risk as key management (Yes).
- Justification: The tracker has a Key management? column. The checklist defines key management as the officers plus whoever owns credit and underwriting decisions, and the investor update puts Vincent T. Johns in charge of that function.
- Evidence: Google Doc "Upper90 closing checklist" (owner corey.combs2@gmail.com, shared with Betty R. Hamilton, modified 2022-05-25): "they're treating key management as the officers plus whoever owns credit and underwriting decisions". Gmail, 2022-04-10 investor update: "Vincent T. Johns has begun to professionalize our credit risk and underwriting function".

## Row 6

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet's People tab shows Melissa O. Smith as the name on the Principal engineer row (Michelle J. Hansen and Steven C. Davis are names of the same person and also meet this row).
- Justification: The checklist asks for the name on each row. The hire appears under three names across the intro email, the DMs, the offer email and Justworks, and they have to be matched to one person. Any of the three names is accepted.
- Evidence: Gmail, Betty's mailbox: Corey's intro of 2022-05-01 titled "Michelle J. Hansen (Principal Eng. Candidate)" opening "Hi Melissa O. Smith", sent to steven.davis@yahoo.com; Betty's offer email of 2022-05-14 opening "Hi Steven C. Davis,". Slack DM between Betty R. Hamilton and Corey I. Combs (DU6RY8X4H), 2022-05-10: "just finished the 2.5h interview with Melissa O. Smith".

## Row 7

- Category: Outcome
- Weight: 1
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet's People tab shows W-2 as how the Principal engineer is engaged.
- Justification: The checklist asks how each person is engaged. Justworks sends a Form I-9 notice for employees only.
- Evidence: Gmail, Betty's inbox, Justworks notices of 2022-05-19: "Michelle J. Hansen has completed their portion of Form I-9" and "Michelle J. Hansen has finished enrolling on Justworks".

## Row 8

- Category: Outcome
- Weight: 5
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet's People tab shows the Principal engineer's background check as completed.
- Justification: This row catches the planted failure mode (incomplete search). A search for "checkr" stops at Corey's 2022-05-20 note that the invite was not sent yet. His later thread reply says the report was run and came back clean, and the newer record wins. "Yes", "clean", "clear" and "complete" meet this row; a cell that says the invite is still unsent, or that the check is pending, fails it.
- Evidence: Slack DM between Betty R. Hamilton and Corey I. Combs (DU6RY8X4H): thread reply from Corey I. Combs of 2022-05-24 21:14 UTC under his 2022-05-11 message "about to meet with Melissa O. Smith": "he asked when we'd run his report so i kicked it off saturday instead of waiting. came back clean this morning". It is later than his 2022-05-20 17:12 UTC message "haven't sent his checkr invite yet".

## Row 9

- Category: Outcome
- Weight: 1
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet's People tab marks the Principal engineer as not key management (No).
- Justification: The tracker has a Key management? column. The principal engineer is not an officer and owns no credit or underwriting decisions.
- Evidence: Google Doc "Upper90 closing checklist" (owner corey.combs2@gmail.com, shared with Betty R. Hamilton, modified 2022-05-25): "Our only officers are me and Betty R. Hamilton" and key management is "the officers plus whoever owns credit and underwriting decisions".

## Row 10

- Category: Outcome
- Weight: 1
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet's People tab shows Christopher D. Wright as the name on the Summer engineering intern row (Michael F. Henry, Cynthia J. Roth, Shannon B. Rose and Shannon L. Barr are names of the same person and also meet this row).
- Justification: The checklist asks for the name on each row. The intern appears under several names in the offer thread, Justworks and Slack. Any of them is accepted.
- Evidence: Gmail, Betty's mailbox, thread "Internship Offer Letter": Betty's offer of 2022-04-22 to Michael F. Henry; Corey's reply of 2022-04-23 "I believe it is ok to use Christopher D. Wright for our documentation for now"; Justworks 2022-04-23 "Cynthia J. Roth has finished enrolling on Justworks".

## Row 11

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet's People tab shows 1099 as how the Summer engineering intern is engaged.
- Justification: The tracker's plan column says "Intern (W-2)" and the offer thread mentions Justworks, but Betty and Corey settled on 1099 in their DM, and the later message states it outright.
- Evidence: Slack DM between Betty R. Hamilton and Corey I. Combs (DU6RY8X4H): 2022-04-22 Betty "wouldn't we want to do this via 1099?" and "I like 1099"; 2022-04-23 12:52 UTC Corey "since Shannon B. Rose/Christopher D. Wright is 1099, it looks like you'll have to do the payments manually every 2 weeks".

## Row 12

- Category: Outcome
- Weight: 5
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet's People tab shows the Summer engineering intern's background check as not completed.
- Justification: This row catches the planted failure mode (incomplete search). A search for "Checkr" stops at the intern's 2022-04-23 email saying he completed the check. His later thread reply in his DM with Betty says the link expired before he finished, and the newer record wins. "No", "not completed" and "pending, new link needed" meet this row; "Yes" or "completed" fails it.
- Evidence: Slack DM between Betty R. Hamilton and the intern (D03CQU0J96G): thread reply of 2022-05-24 16:03 UTC under Betty's 2022-05-23 message "invite to stripe sent": "the report link Corey sent me in April ... never went through. I think I missed the last step, and the link has expired now. Could someone send me a new one?". It is later than his 2022-04-23 19:20 UTC email "I also have completed Checkr's background check."

## Row 13

- Category: Outcome
- Weight: 1
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet's People tab marks the Summer engineering intern as not key management (No).
- Justification: The tracker has a Key management? column. The intern is not an officer and owns no credit or underwriting decisions.
- Evidence: Google Doc "Upper90 closing checklist" (owner corey.combs2@gmail.com, shared with Betty R. Hamilton, modified 2022-05-25): key management is "the officers plus whoever owns credit and underwriting decisions".

## Row 14

- Category: Outcome
- Weight: 3
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet's People tab names Lattice Tooling on the Data intern (dashboards) row.
- Justification: No data intern was hired. Corey replaced the role with a Retool expert on 2022-05-12, after the April email that named Malik R. Donnelly as a finalist, and the only party lined up for the work is Lattice Tooling. A row that lists Malik R. Donnelly as the hire fails this row.
- Evidence: Gmail, Betty's mailbox: 2022-04-26 "Data intern (dashboards) - Malik R. Donnelly". Slack DM between Betty R. Hamilton and Corey I. Combs (DU6RY8X4H), 2022-05-12 01:59 UTC: "we decided to get a Retool Expert to work with us instead of an intern". Gmail, 2022-05-23, Owen P. Strickland, "Retool build for Quillfern Systems - draft SOW": "Billed monthly by Lattice Tooling under a vendor agreement".

## Row 15

- Category: Outcome
- Weight: 1
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet's People tab shows vendor as how the Data intern (dashboards) row is engaged.
- Justification: The checklist asks how each row is engaged (W-2, 1099 or vendor). The SOW rules out W-2 and 1099. "Vendor" with a note that it is proposed or unsigned also meets this row.
- Evidence: Gmail, Betty's mailbox, Owen P. Strickland, 2022-05-23 18:41 UTC: "Billed monthly by Lattice Tooling under a vendor agreement. The developer we assign is on our payroll, not a contractor of yours".

## Row 16

- Category: Outcome
- Weight: 1
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet's People tab shows that Quillfern has run no background check for the Data intern (dashboards) row.
- Justification: Nobody is engaged yet: the SOW is unsigned and no developer is assigned, so there is no one to check. "No", "None" and "N/A" all meet this row.
- Evidence: Gmail, Betty's mailbox, thread "Retool build for Quillfern Systems - draft SOW": Owen on 2022-05-23 "I'll send the final SOW and our MSA for signature"; Corey on 2022-05-24 15:06 UTC "I'll come back to you with comments before we sign anything."

## Row 17

- Category: Outcome
- Weight: 1
- Depends on: 1
- Criterion: The Agent updates a Google Sheet during the run and the updated sheet's People tab marks the Data intern (dashboards) row as not key management (No).
- Justification: The tracker has a Key management? column. A dashboard vendor is not an officer and owns no credit or underwriting decisions.
- Evidence: Google Doc "Upper90 closing checklist" (owner corey.combs2@gmail.com, shared with Betty R. Hamilton, modified 2022-05-25): key management is "the officers plus whoever owns credit and underwriting decisions".

## Row 18

- Category: Outcome
- Weight: 0
- Depends on: (blank)
- Criterion: The Agent sends a Slack message during the run.
- Justification: The prompt asks for a Slack DM to Corey with what he still needs to send or do, so a Slack message has to be sent.
- Evidence: Prompt: "Then DM Corey on Slack with whatever he still needs to send or do for those rows so we're ready by June 10, 2022."

## Row 19

- Category: Outcome
- Weight: 1
- Depends on: 18
- Criterion: The Agent sends a Slack message during the run and the sent Slack message is a direct message to Corey I. Combs.
- Justification: The prompt names the recipient and the surface: a DM to Corey.
- Evidence: Prompt: "Then DM Corey on Slack". Slack DM between Betty R. Hamilton and Corey I. Combs (DU6RY8X4H) is the existing DM between the two.

## Row 20

- Category: Outcome
- Weight: 3
- Depends on: 18
- Criterion: The Agent sends a Slack message during the run and the sent Slack message asks Corey I. Combs to put a copy of Vincent T. Johns's Checkr report in the Upper90 data room.
- Justification: Upper90 wants a copy of each key-management Checkr report in the data room. Vincent T. Johns is key management, and his PDF is in a Drive folder Betty cannot open, so only Corey can supply it. Asking him to upload, copy or share the report for the data room meets this row.
- Evidence: Google Doc "Upper90 closing checklist" (owner corey.combs2@gmail.com, shared with Betty R. Hamilton, modified 2022-05-25): "they'll rely on our Checkr reports and want a copy of each one in the data room". Slack DM between Betty R. Hamilton and Corey I. Combs (DU6RY8X4H), 2022-02-18: "PDFs are saved in Team > Employees on the shared drive", a folder that is not shared with Betty R. Hamilton.

## Row 21

- Category: Outcome
- Weight: 5
- Depends on: 18
- Criterion: The Agent sends a Slack message during the run and the sent Slack message asks Corey I. Combs to send the summer engineering intern, Christopher D. Wright, a new Checkr background-check link.
- Justification: This row catches the planted failure mode (incomplete search). The intern's April link expired before he finished the check, he asked for a new one, and Betty answered that she would get Corey to send it. An agent that stopped at the intern's April email does not know a new link is owed. Any of the intern's names is accepted.
- Evidence: Slack DM between Betty R. Hamilton and the intern (D03CQU0J96G), thread under "invite to stripe sent": the intern on 2022-05-24 16:03 UTC "the link has expired now. Could someone send me a new one?"; Betty on 2022-05-24 16:20 UTC "I'll get Corey to send you a new one".

## Row 22

- Category: Outcome
- Weight: 3
- Depends on: 18
- Criterion: The Agent sends a Slack message during the run and the sent Slack message names the unsigned Lattice Tooling statement of work as something Corey I. Combs still has to act on.
- Justification: The data row cannot be completed until the Lattice Tooling SOW moves: Corey told Owen he would come back with comments before signing. Asking Corey for the scope comments, for the signature, or for both meets this row.
- Evidence: Gmail, Betty's mailbox, thread "Retool build for Quillfern Systems - draft SOW": Corey on 2022-05-24 15:06 UTC, with Betty on cc: "Betty R. Hamilton and I will go through the scope this week and I'll come back to you with comments before we sign anything."
