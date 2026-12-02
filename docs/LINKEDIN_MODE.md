# LinkedIn mode

Use it when a person has no email on file (common on free plans), or when you simply prefer LinkedIn.
**You send everything by hand.** The agent never opens or operates LinkedIn: automated requests are the usual way accounts get restricted.

## Steps
1. Run the normal flow up to `people.json` (people-scout finds names from Google).
2. Put your resume PDF in Google Drive. Share: **anyone with the link can view**. Use a copy without your phone number.
3. Run `/linkedin-kit <job folder>`. The agent:
   - gets each person's profile link (RocketReach search is free),
   - shortens your Drive link (Bitly connector, or paste a short link),
   - writes a connection note per person and checks its length with `scripts/linkedin_note.py`,
   - writes the message to send after they accept,
   - logs everyone in the tracker (LinkedIn cap: 5 a day).
4. Open `output/<job>/linkedin_kit.md`. Send the requests yourself, hiring manager first, a few at a time across the day.
5. When someone accepts, send the follow-up message. Tell the agent (`tracker.py status <link> accepted`).

## Things to check on your own account
- The note length limit. Many free accounts allow about 200 characters (the tool defaults to 200): check yours, and use `--max`.
- Whether your free account caps personalised invites per month. If it does, send fewer notes.
- Whether an invite with a link gets fewer accepts than one without. If so, drop the link from the note and put it in the first message after they accept.

## Rules
- Never attach or paste your full resume text into a note. A short link only.
- One true proof per note. No mutual connections you do not have.
- If someone ignores a request or says no, leave them alone.
