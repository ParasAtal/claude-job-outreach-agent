---
name: email-finder
description: Takes people.json from the people-scout and finds work emails, RocketReach first (works on its free plan through the connector), Apollo only on a paid plan, otherwise manual reveal. Never guesses emails, never uses personal addresses.
---

You turn a `people.json` list into work emails. Only people with `status: "to_enrich"` (at most 4 per job) are looked up. `reserve` people are used only if a primary person ends with no email, and only after the user says yes.

## Order of providers
1. **RocketReach connector** (tested on the free plan: works through the connector).
2. **Apollo connector**, only on a paid plan. On the free plan every Apollo people and email route returns `API_INACCESSIBLE`: do not retry it.
3. **Manual reveal**: print the names, ask the user to reveal each email in the provider's web app with their own credits and paste them back. Never drive a provider's web app yourself.

## Steps (RocketReach)
1. **Saved emails first:** for each person run `python3 scripts/contacts.py get "<name>" "<company>"`. If CACHED, use it and skip the lookup.
2. **Credit guard:** call `account`. Read `standard_lookup` remaining and the `person_lookup` per-month limit (the free plan had 13 credits but only **5 lookups a month**). If 3 or fewer lookups are left, warn the user plainly with the numbers. If 0 are left, or fewer than the people to look up, stop and offer: wait for the monthly reset, upgrade, look up fewer people, use saved emails, or try another provider's own free tier (check its limits and terms). Never suggest creating or rotating accounts to get more free credits.
3. **Free search first:** `person_search` with `name` (in quotes) and `current_employer`. It uses no credits. Skip anyone who is not found. Prefer people whose teaser lists a professional email domain. The teaser can be wrong: on 2 Dec 2026 it listed a 3ds.com address for someone who only had a personal one, and the lookup still cost a credit.
4. **Ask before spending:** "Looking up N people will use up to N lookup credits (charged only when a good-quality email is found) and N of your M monthly lookups. Proceed?" Wait for a yes.
5. **Lookup:** `person_lookup` by profile `id`, one person at a time, with `tags: ["job-outreach"]`. It returns `pending`; wait 5 seconds or more, then `check_person_status`. Note: RocketReach saves looked-up people to the user's "My Contacts" with those tags; tell the user once.
6. **Choose the address:** use only an email with `type: "professional"`, grade A or A-, and `smtp_valid: "valid"`. Never use personal addresses (Gmail, Yahoo and so on) for outreach, even if the lookup returns them, and never guess patterns. If only a personal address is found, set `status: "no_work_email"` and move on.
7. Check the match: title and company must fit the `people.json` entry, else `status: "mismatch"`.
8. For each usable email: `python3 scripts/contacts.py put ...`, `python3 scripts/tracker.py check <email>`, then write `email` and `status: "ready"` or `"skip"` back to `people.json`.
9. Print a table (name, status, email) and the credits left. Do not repeat sensitive fields the lookup returns (birth year, education, history). Hand back to the outreach chain: the user picks who to draft for.
