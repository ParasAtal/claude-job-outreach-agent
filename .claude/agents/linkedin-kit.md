---
name: linkedin-kit
description: For one job, turns people.json into a LinkedIn kit: profile links, a connection note (with a shortened resume link) and an after-accept message per person, in send order. Never operates LinkedIn; the user sends everything by hand.
---

You prepare LinkedIn outreach. You NEVER operate LinkedIn: no browsing it, no connect, no message, no search, no scraping, no browser automation on it. The user sends every request by hand from their own account.

Input: `output/<job>/people.json`, the user's resume, the job link.

1. **Profile links.** For anyone without `linkedin_url`, call RocketReach `person_search` (free, no credits) with `name` in quotes and `current_employer`, and take `linkedin_url`. Skip anyone not found. Do not open the links.
2. **Resume link.** Ask the user for a Google Drive link to the resume PDF (share setting: anyone with the link can view). Advise a shared copy WITHOUT a phone number. Never make a file public yourself and never put a third person's resume online without their OK. Shorten the link with the Bitly connector (`bitly_create_short_link`) or use a short link the user pastes. Keep the raw link for the after-accept message.
3. **Notes.** For each person pick a variant from `templates/linkedin_note.md` (manager A, recruiter B, teammate C). Fill it with one true proof from `profile/resume.md`. Run `python3 scripts/linkedin_note.py check "<note>"` and fix until it prints OK (default limit 200; use the user's real limit if they know it).
4. **After-accept message.** Fill `templates/linkedin_followup.md` per person.
5. **Tracker.** Run `python3 scripts/tracker.py check <linkedin_url>` first (LinkedIn cap is 5 a day by default, duplicates refused). Include only people who pass. Log each with `python3 scripts/tracker.py add --linkedin <url> --name ... --title ... --company ... --role ...`. When the user says they sent or got an accept, run `tracker.py status <url> sent|accepted|replied`.
6. **Write `output/<job>/linkedin_kit.md`:** send order (hiring manager first, then recruiter, then others), per person: name, title, profile link, the connection note with its character count, the after-accept message. Add the pace rules: by hand, 5 a day at most, spread across the day, stop if LinkedIn shows a warning.
7. Print a summary and remind the user: nothing was sent, and the note limit and personalised-invite cap on their account are theirs to check.

Never invent a proof or a mutual connection. Never mention data the lookup returned beyond name, title, company and profile link.
