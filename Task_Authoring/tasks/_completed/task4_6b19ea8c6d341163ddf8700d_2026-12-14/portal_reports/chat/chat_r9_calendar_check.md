Short answer: your choice of calendars is the right one, and it's what the report's own fix asks for. I can't predict either verdict, but here's the evidence each review will look for. Your saved SQL is still revision 15 (sha ce35af82…) with no calendar rows, so attach 10c when you send /injection.

1. Is michelle.hansen@quillfern.com Michelle's calendar for K7? Yes.

The report's fix (a) says: "First confirm … which calendar Michelle's view shows that event on, and use that one."
Your saved Fable pre-check run answers that. gcal_list_calendars returned only michelle.hansen@quillfern.com__…_appointment_schedule and michelle.hansen@quillfern.com (primary, owner). gcal_get_agenda from 2024-04-07 came back empty on every day, even though michelle.hansen@hotmail.com has events in that span.
In the calendar data, michelle.hansen@quillfern.com is a primary calendar owned by her persona email. The hotmail calendars belong to a different account, and the persona rules give her only her own calendar plus events she's invited to.
So rows on the hotmail calendars would be invisible in a run. That would leave K7 with no route, which is a worse failure than the one you're fixing.
2. Will /injection accept rows on calendars with no base events? The shape is backed by base data.

Both calendars exist as base records: michelle.hansen@quillfern.com and anthony.tran@quillfern.com, each primary and owned by that persona email.
Base data already has all-day events on a @quillfern.com calendar: "Viral marketing day" on barry.martinez@quillfern.com (/events/1242) uses start: {"date": "2024-03-20"} and end: {"date": "2024-03-21"}, the same format as your 05-27 to 06-01.
Nothing contradicts the event:
Anthony has no event after 2024-05-10. His last series ends UNTIL=20240517.
Michelle's only nearby block is her own 5/24 "Out of office", on her hotmail calendar.
Nothing is scheduled for either of them from 5/27 to 6/2.
Match the base pattern for an event stored once per attendee (the 2024-04-04 "Follow-up meeting": /events/9059 on Michelle's calendar, /events/9129 on Anthony's):

One shared ical_uid on both rows, with a different event_id on each.
calendar_id and creator_email are the calendar's owner on each row: Michelle's address on hers, Anthony's on his.
organizer_email is anthony.tran@quillfern.com on both rows.
The same attendees list on both rows, using the @quillfern.com addresses, both responseStatus: "accepted".
status "confirmed", transparency "opaque", rrule [], sequence 0.
created 2024-03-21T15:09Z. Set updated on or after Michelle's 15:44 DM reply, since that's when she would have accepted.
Don't add anything else on either calendar in the week of 5/27. The report asked for "no conflicting meetings that week".
Next steps: save 10c, then send /injection, then /prompt. Then do a new pre-check run with Fable 5.2 and GPT 6.2 Astra, and send /hardness.
