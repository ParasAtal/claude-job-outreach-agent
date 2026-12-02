---
description: Draft one personal email to one person (draft only, never sends)
argument-hint: <person name, title, company, email> | <role>
---

Draft one email for: $ARGUMENTS

1. `python3 scripts/tracker.py check <email>`. If refused, stop and say why.
2. Pick the matching template in `templates/` (intern, fresher, or referral).
3. Personalise: one specific thing about the company/team, one proof from `profile/resume.md`. Under 120 words, one clear ask.
4. Save to `output/<company>-<role>/drafts/<person>.md`. If the Gmail connector is connected, create a Gmail draft too. Never send.
5. `python3 scripts/tracker.py add ...`, then show the draft for the user to review.
