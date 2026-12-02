# Claude Job Outreach Agent

Find the right people to email for a job, tailor your resume to that job, and get a personal email drafted. **You read it and press send.**

> Part 4 of the **Claude AI Series** by [@i.amparas](https://instagram.com/i.amparas). Part 1: Indeed connector. Part 2: AI roadmap. Part 3: Apify job + recruiter scraping.

```
Job link ─► People (Apollo) ─► Tailored resume (truthful) ─► Draft email ─► YOU review & send
                                         │                          │
                                  resume.pdf in output/      Gmail draft (optional)
```

![Workflow: nodes and wires](docs/workflow.png)

Open [docs/workflow.html](docs/workflow.html) in a browser to watch the chain run: data flows node to node, and the only way out is through **YOU**. It is a visual of the workflow, not a runtime (the real run happens in Claude Code via `/outreach`). Add `?layout=portrait` for the vertical version, which is [docs/workflow-vertical.png](docs/workflow-vertical.png) as a still.

## Why this exists
Job portals get hundreds of applicants per role. A short, specific email to the hiring manager or recruiter gets read by a human. This repo does the slow parts (finding the person, tailoring, first draft) and keeps the judgment with you.

## What it will NOT do (on purpose)
- It never sends email. Drafts only.
- It never invents experience: it only reorders and rewords what is already true in your resume, and lists gaps.
- It never guesses email addresses or scrapes LinkedIn. Emails come from the Apollo connector only.
- Daily cap of 15 drafts and a duplicate check, so you don't spam and don't wreck your Gmail reputation.

## Quick start (Claude Code, about 10 minutes)
```bash
git clone https://github.com/ParasAtal/claude-job-outreach-agent.git
cd claude-job-outreach-agent
cp profile/resume.example.md profile/resume.md            # put your REAL resume in it
cp profile/preferences.example.md profile/preferences.md  # roles, locations, tone
claude                                                    # start Claude Code in this folder
```
Inside Claude Code:
1. Run `/mcp` and connect **apollo** (and **gmail**, optional). Sign in when asked.
2. Run `/outreach` with **either**:
   - a job link or the job text: `/outreach https://...`
   - a search, no link needed: `/outreach search: software engineer, 1 year, Hyderabad` (add `remote` if you want remote roles). It finds matching jobs, shows a ranked shortlist, and you pick up to 3.
3. Confirm the people it finds, then read every draft in `output/<company>-<role>/`.
4. Attach `resume.pdf`, send it yourself, then run `python3 scripts/tracker.py status <email> sent`.

LinkedIn instead of email: `/linkedin-kit <job folder>` writes connection notes (with a short resume link) and after-accept messages; you send them by hand. See [docs/LINKEDIN_MODE.md](docs/LINKEDIN_MODE.md).

Other commands: `/match-jobs` (resume only: it works out what to search, finds fresh jobs, and says who to mail), `/find-jobs <title | years | city or remote>` (search only), `/find-people <company> <role>`, `/tailor-resume <job>`, `/draft-email <person | role>`, `/review`.

No Claude Code? Run the same workflow in the Claude app or claude.ai: see [docs/CLAUDE_APP_PATH.md](docs/CLAUDE_APP_PATH.md) (paste-in instructions in [docs/app-project-instructions.md](docs/app-project-instructions.md), plus a tracker sheet template). The app path has no slash commands or scripts, so the daily cap and duplicate check depend on your tracker sheet.

## What you need
| Thing | Notes |
|---|---|
| Claude account | Claude Code needs a paid Claude plan or API access. The Claude app path works on a Claude plan with connectors |
| Indeed connector | Used for job search. Check that it returns jobs for your country and city before relying on it |
| RocketReach account | Email lookup. **Free plan works through the connector** (tested 2 Dec 2026): 13 lookup credits but only **5 lookups a month**, charged only when a good work email is found. A lookup can still cost a credit when it finds only a personal address, which the agent never uses. |
| Apollo account (optional) | Company lookup works on the free plan. People search and email reveal are blocked there (`API_INACCESSIBLE`); a paid plan should unlock them (untested) |
| Gmail | Optional (draft creation). Without it, drafts are saved as files and you copy them into Gmail |
| Python 3 + Chrome/Edge | Only for `scripts/` (resume PDF). No pip installs |

## Files
```
CLAUDE.md                 rules the agent follows (read this: it is the whole safety model)
.claude/commands/         /outreach, /find-jobs, /find-people, /tailor-resume, /draft-email, /review
profile/                  your resume + preferences (git-ignored: stays on your machine)
templates/                intern / fresher / referral email templates
`.claude/agents/`         people-scout (names via Google), email-finder (work emails), linkedin-kit (LinkedIn notes)
scripts/linkedin_note.py  checks a connection note (length, leftover placeholders, raw links)
scripts/contacts.py       saved emails, so a credit is never spent twice (contacts.csv, git-ignored)
scripts/tracker.py        daily cap + duplicate check + log (tracker.csv, git-ignored)
scripts/render_resume.py  Markdown resume to PDF (no dependencies)
docs/workflow.html        animated node-and-wire diagram of the chain (+ PNG stills)
output/                   everything the agent produces (git-ignored)
```

## Rules for using this well
1. 15 good emails a day beats 150 bad ones. Change the cap only if you know why.
2. Read every draft out loud before sending. If it sounds like a template, rewrite the first line.
3. Contact the engineering manager or recruiter, not the CEO.
4. If someone says no, or doesn't reply after one polite follow-up, stop.
5. Your resume must be true. Interviews check it.

## Status
Tested end to end on 2 Dec 2026 with a fictional-recipient stand-in:
- Indeed search for Pune (India) works; the experience filter needs `get_job_details`.
- Names: the people-scout agent finds them from Google results. Emails: RocketReach works on its free plan (2 lookups tested: 1 valid work email, 1 personal-only). Apollo's free plan blocks people search and email reveal in the connector.
- Resume tailoring, one-page PDF, Gmail draft creation and the tracker all work. Nothing was sent.
- Attach `resume.pdf` to the Gmail draft yourself.

## License
MIT. Use it, fork it, improve it. If it helps you land a role, tell me.
