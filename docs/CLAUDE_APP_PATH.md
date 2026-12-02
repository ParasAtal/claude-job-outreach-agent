# Run it in the Claude app (no Claude Code)

Same workflow, done in a Claude **Project** with connectors. No terminal needed except for the optional PDF step.

## Setup (5 minutes)
1. In Claude, create a Project named "Job Outreach".
2. Paste the contents of [app-project-instructions.md](app-project-instructions.md) (the part under the line) into the Project instructions. It has the same rules as `CLAUDE.md` with no script references.
3. Upload your real resume (as text or PDF) to the Project files.
4. In Settings → Connectors, connect **Apollo**, **Indeed** (for job search) and (optional) **Gmail**.

## Each job
Paste this in a new chat inside the Project, with the job link or description under it:

```
Run the outreach chain for this job.
0. If I gave a search (title, years of experience, city or remote) instead of a link: use Indeed to find jobs from the last 14 days that match, rank them by fit with my resume, show up to 10 with links, and let me pick up to 3. Never invent a job.
1. For each picked job (or the link I pasted), pull company, role, level and the 5 key skills.
2. Use Apollo to find 3-5 people: engineering manager / team lead, technical or campus recruiter, a senior engineer. Skip VPs and above. Show name, title, why them, email found yes/no. Wait for my OK.
3. Tailor my resume to this job without inventing anything. List what you changed and the gaps.
4. For each person I approve, write a draft under 120 words with one clear ask. Create a Gmail draft if the Gmail connector is on. Do NOT send anything.
5. Finish with a review list and anything unverified.
```

## Your tracker
Import [templates/tracker_sheet_template.csv](../templates/tracker_sheet_template.csv) into a Google Sheet (File → Import). Add a row for every draft, paste the sheet into the chat at the start of a session, and the Project checks the cap and duplicates for you.

## Keep the habits
- Max 15 emails a day. Keep your own tally (a Google Sheet works): date, name, email, company, status.
- Before drafting, search your sheet so you never email the same person twice.
- Turn the resume into a PDF (Print → Save as PDF), attach it, read the email once, send it yourself.
