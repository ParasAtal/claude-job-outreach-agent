---
description: Full chain for one job: find people, tailor resume, draft emails (never sends)
argument-hint: <job link | job text | search: title, years, city/remote>
---

Run the full outreach chain for: $ARGUMENTS

If the input is a job link or pasted job text, use it as the job. If it is a search (title, years of experience, city or remote), run the steps of `/find-jobs` first, show the shortlist, and wait for the user to pick up to 3 jobs. Then run steps 2-6 below once per picked job.

Follow CLAUDE.md exactly. Steps:
1. Read `profile/resume.md` and `profile/preferences.md`. If missing, stop and tell the user to copy the `.example.md` files.
2. Extract company, role, level, location and the 5 most important skills from the job.
3. Use the Apollo connector to find 3-5 people in the order given in CLAUDE.md. Show a table: name, title, why them, email found (yes/no). Ask the user to confirm the people before drafting.
4. Tailor the resume truthfully, save to `output/<company>-<role>/resume.md`, run `python3 scripts/render_resume.py` on it.
5. For each confirmed person: run `python3 scripts/tracker.py check <email>`. If allowed, write the draft from `templates/`, save it, and (if the Gmail connector is connected) create a Gmail draft. Then `python3 scripts/tracker.py add ...`.
6. End with the review list: people, subject lines, resume changes made, Gaps, anything unverified. Remind the user: read every draft, attach the PDF, then send yourself.
