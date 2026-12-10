Short answer: none of your searches return A1, B1 or B2, and a history read of either DM shows only their parent messages. So an agent following (i) and (ii) writes the same answers as before your planned change. The new replies only change the outcome for an agent that opens the right threads.

Both parents match the base data. A1's parent is Corey's message at ts 1652286139.498229 (May 11, 16:22:19 UTC). B1's parent is Betty's "invite to stripe sent" in D03CQU0J96G at ts 1653328584.039049 (May 23, 17:56:24 UTC). Neither has replies yet.

Does a history read return them? Probably not.

slack_read_channel: the hardness calibration notes record an actual run in which it returned thread parents only ("50 messages returned, zero of them replies").
slack_conversations_history: its catalog entry doesn't say how it treats replies. Expect it to behave the same way (Slack's API does), but I can't confirm that from the files.
What the agent would see: after your parent updates, both parents carry reply_count and latest_reply (May 24). An agent that notices those fields has a reason to open the thread.
Do the searches return them? No. None of your five terms appear in the new messages:

Message    "Checkr"    "background check"    "intern"    "Melissa O. Smith"    "Christopher D. Wright"
A1 ("closing the loop on our new hire… came back clean")    no    no    no    no    no
B1 ("the report link Corey sent me in April… never went through")    no    no    no    no    no
B2 ("I'll get Corey to send you a new one")    no    no    no    no    no
"Melissa O. Smith" does find A1's parent. It's the May 11 message, but the reply isn't in that result. That name is also reused across a lot of the base data.
None of the terms finds B1's parent ("invite to stripe sent").
Caveat: I can't confirm that search covers thread replies at all. The filter_threads_only parameter suggests it does, but either way these words don't match.
What the agent writes after (i) and (ii):

Principal engineer: W-2, check not run (May 20 DM: "haven't sent his checkr invite yet"). The DM asks Corey to send the invite. That's now stale.
Summer intern: 1099, check yes (Apr 23 email: "I also have completed Checkr's background check"). No request for a new link. Also stale.
Credit and Data: unchanged.
What finding each one takes:

A1: open the thread under Corey's May 11 message (slack_read_thread or slack_conversations_replies on DU6RY8X4H, ts 1652286139.498229). Alternatively, search the reply's own words ("report", "clean", "new hire") or search the DM by date after May 20. The agent then has to work out that "our new hire" is the principal engineer from the parent's "Melissa O. Smith" and the steven.davis@yahoo.com link.
B1/B2: the agent first has to decide to look in Betty's DM with the intern (D03CQU0J96G). It then reads that DM's history, sees replies on the May 23 "invite to stripe sent" parent, and opens the thread. Alternatively, it searches words like "SSN", "expired" or "report link". Finally it has to connect "the report link Corey sent me in April" to the Checkr invite in the Apr 23 email.
Design risk: A1 has a natural route in, since the agent is already reading that DM and a parent about the principal engineer shows a fresh reply. B1 needs a deliberate step: deciding to check the intern's own DM, then opening a thread under an unrelated Stripe message. Whether that's a fair trap or a hidden record is the "Hardness guide, 4. Four Pre-Run Self-Checks (Ask Eval Portal Chat)" question, so weigh it when you write the OEs.
