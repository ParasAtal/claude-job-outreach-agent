---
description: Read your resume, find matching jobs on your own (no search terms needed), and say who to mail at each
---

Build a job shortlist from `profile/resume.md` and `profile/preferences.md` only.

1. Read the resume. Work out: role families that fit (3-6 titles, including close variants), real years of experience (count months from dates; say the number), strongest skills and tools, certifications, city (from the resume or preferences).
2. Search Indeed (`search_jobs`, `country_code` for the user's country, `location` the user's city) once per title variant. Open `get_job_details` for every job posted in the last 14 days that looks relevant, to read the required experience.
3. Keep jobs where required experience is at most the user's years + 1, the title family fits, and the company is not a staffing agency or already in the tracker. Rank by honest fit. Never invent a job.
4. Show up to 8: company, role, posted date, fit, link, why it fits, what the resume lacks. Also list what you left out and why, in one line each.
5. For each shortlisted job, name the ROLES to mail (hiring manager's team lead, recruiter) taken from the posting text (team or hub names it mentions). Then try Apollo people search. If it is blocked (`API_INACCESSIBLE`), give the user LinkedIn people-search strings to run by hand, and ask them to paste 2-3 names or profile URLs back. Never guess names or emails, never scrape.
6. Stop and ask which jobs to continue with (max 3). Then continue with `/outreach` for those.
