---
description: Search for relevant jobs from your filters (title, years of experience, city, remote) and shortlist them
argument-hint: <title> | <years of experience> | <city or "remote"> [| extra filters]
---

Find jobs for: $ARGUMENTS

If a filter is missing, use the defaults in `profile/preferences.md`. If both are empty, ask for the missing one (title is required; years and city can default to "any").

1. Search with the Indeed connector (`search_jobs`), once per title variant (for example "SDE", "Software Engineer", "Backend Developer" for the title "software engineer"). Use `get_job_details` for the promising ones. Never invent a posting: every row must come from the connector with its link.
2. Keep only jobs that match ALL of these:
   - title is the same role family as asked
   - required experience is not more than the user's years + 1 (freshers: roles that accept 0-1 years or "intern/graduate")
   - city matches, or the job is remote when the user asked for remote (say which one it is)
   - posted in the last 14 days (say the date; if the connector gives none, mark "date unknown")
   - not a staffing/consulting agency repost and not already in the tracker (`python3 scripts/tracker.py check-job "<company>" "<role>"`)
3. Rank by honest fit against `profile/resume.md`. Show at most 10 rows: `#`, company, role, city/remote, posted, fit (High/Medium/Low), one line why, link. Add a "Requires but you lack" note where relevant.
4. If fewer than 3 jobs match, say so plainly. Do not pad the list. Offer one relaxation (for example +1 year, or nearby city) and wait.
5. Ask the user to pick up to 3 jobs. Stop there. The `/outreach` chain runs on the jobs they pick, never on all of them.
