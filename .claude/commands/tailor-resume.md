---
description: Tailor your resume to one job description, truthfully, and render a PDF
argument-hint: <job link or pasted job description>
---

Tailor `profile/resume.md` for this job: $ARGUMENTS

Rules: only reorder, reword and emphasise what is already true. Never add a skill, project, metric or date that is not in the source resume. Mirror the job's keywords only where the user genuinely has that skill.
Save to `output/<company>-<role>/resume.md`, then run `python3 scripts/render_resume.py output/<company>-<role>/resume.md`.
Report: what you changed and why (bullet list), and "Gaps" = job requirements the user does not meet.
