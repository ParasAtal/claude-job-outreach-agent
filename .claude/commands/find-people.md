---
description: Find the right people to email at a company for a role (Apollo only)
argument-hint: <company> <role>
---

Find who to email for: $ARGUMENTS

Use only the Apollo connector. Return 3-5 people in this order: engineering manager / team lead, technical or campus recruiter, senior engineer on the team. Skip VPs and above unless the company is under 50 people.
For each person give: name, title, why they fit, email (only if Apollo returned one, else "not found"), and `python3 scripts/tracker.py check <email>` result.
If Apollo people search is blocked on the user's plan (`API_INACCESSIBLE`), run the `people-scout` agent for this company and role (4 names plus 2 in reserve from Google, saved to `people.json`), then the `email-finder` agent (on the free plan the user reveals emails by hand in Apollo's web app and pastes them back).
Do not draft anything yet. Do not guess emails.
