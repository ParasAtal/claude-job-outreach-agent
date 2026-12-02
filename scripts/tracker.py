#!/usr/bin/env python3
"""Outreach tracker: daily caps + duplicate check + log, for email AND LinkedIn. Standard library only.

  python3 scripts/tracker.py check person@company.com
  python3 scripts/tracker.py check https://www.linkedin.com/in/someone
  python3 scripts/tracker.py add --email a@b.com --name "Asha Rao" --title "Engineering Manager" \
        --company Acme --role "SDE Intern" [--status drafted]
  python3 scripts/tracker.py add --linkedin https://www.linkedin.com/in/asha --name "Asha Rao" --title "Manager" \
        --company Acme --role "SDE Intern"
  python3 scripts/tracker.py check-job "Acme" "SDE Intern"
  python3 scripts/tracker.py list [--today]
  python3 scripts/tracker.py status <email or linkedin url> sent|accepted|replied|no-reply|bounced

Exit code 0 = allowed / ok, 1 = refused.
Caps protect your accounts: email default 15/day (OUTREACH_DAILY_CAP), LinkedIn default 5/day (OUTREACH_LINKEDIN_DAILY_CAP).
"""
import argparse, csv, os, sys
from datetime import date, datetime
from pathlib import Path

FILE = Path(os.environ.get("OUTREACH_TRACKER", Path(__file__).resolve().parent.parent / "tracker.csv"))
CAP = int(os.environ.get("OUTREACH_DAILY_CAP", "15"))
LI_CAP = int(os.environ.get("OUTREACH_LINKEDIN_DAILY_CAP", "5"))
FIELDS = ["date", "time", "channel", "email", "linkedin", "name", "title", "company", "role", "status"]
STATUSES = ["drafted", "sent", "accepted", "replied", "no-reply", "bounced"]


def load():
    if not FILE.exists():
        return []
    with FILE.open(newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:  # older files have no channel / linkedin columns
        r["channel"] = r.get("channel") or "email"
        r["linkedin"] = r.get("linkedin") or ""
        r["email"] = r.get("email") or ""
    return rows


def save(rows):
    with FILE.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows({k: r.get(k, "") for k in FIELDS} for r in rows)


def norm_li(u):
    return u.strip().lower().split("?")[0].rstrip("/")


def is_li(key):
    return "linkedin.com/" in key.lower()


def find(rows, key):
    key = key.strip().lower()
    if is_li(key):
        return [r for r in rows if r["linkedin"] and norm_li(r["linkedin"]) == norm_li(key)]
    return [r for r in rows if r["email"].lower() == key]


def cmd_check(a):
    rows = load()
    today = date.today().isoformat()
    li = is_li(a.key)
    channel, cap = ("linkedin", LI_CAP) if li else ("email", CAP)
    done_today = sum(1 for r in rows if r["date"] == today and r["channel"] == channel)
    prev = find(rows, a.key)
    if prev:
        p = prev[-1]
        print(f"REFUSED: already contacted {a.key} on {p['date']} ({p['company']}, {p['role']}, {p['status']}).")
        return 1
    if done_today >= cap:
        print(f"REFUSED: daily {channel} cap reached ({done_today}/{cap}). Come back tomorrow. Quality beats volume.")
        return 1
    print(f"OK: {done_today}/{cap} {channel} contacts today. {a.key} not contacted before.")
    return 0


def cmd_check_job(a):
    rows = load()
    hits = [r for r in rows if r["company"].strip().lower() == a.company.strip().lower()
            and r["role"].strip().lower() == a.role.strip().lower()]
    if hits:
        print(f"SEEN: you already contacted {len(hits)} person(s) for {a.company} / {a.role} (last on {hits[-1]['date']}). Skip it in the shortlist.")
        return 1
    print(f"NEW: nothing drafted yet for {a.company} / {a.role}.")
    return 0


def cmd_add(a):
    if not a.email and not a.linkedin:
        print("Give --email or --linkedin.")
        return 1
    rows = load()
    now = datetime.now()
    channel = a.channel or ("email" if a.email else "linkedin")
    rows.append({"date": now.date().isoformat(), "time": now.strftime("%H:%M"), "channel": channel,
                 "email": (a.email or "").strip().lower(), "linkedin": (a.linkedin or "").strip(),
                 "name": a.name, "title": a.title, "company": a.company, "role": a.role, "status": a.status})
    save(rows)
    print(f"Logged {a.name} via {channel} ({a.status}).")
    return 0


def cmd_list(a):
    rows = load()
    if a.today:
        rows = [r for r in rows if r["date"] == date.today().isoformat()]
    if not rows:
        print("No entries.")
        return 0
    for r in rows:
        who = r["email"] or r["linkedin"]
        print(f"{r['date']} {r['time']}  {r['channel']:<8} {r['status']:<9} {r['name']} <{who}>  {r['company']} / {r['role']}")
    print(f"-- {len(rows)} shown, caps: email {CAP}/day, linkedin {LI_CAP}/day")
    return 0


def cmd_status(a):
    rows = load()
    hit = find(rows, a.key)
    if not hit:
        print("Not found.")
        return 1
    hit[-1]["status"] = a.new_status
    save(rows)
    print(f"{a.key} -> {a.new_status}")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("key"); c.set_defaults(fn=cmd_check)
    d = sub.add_parser("add")
    for k in ("name", "title", "company", "role"):
        d.add_argument(f"--{k}", required=True)
    d.add_argument("--email"); d.add_argument("--linkedin"); d.add_argument("--channel", choices=["email", "linkedin"])
    d.add_argument("--status", default="drafted", choices=STATUSES); d.set_defaults(fn=cmd_add)
    j = sub.add_parser("check-job"); j.add_argument("company"); j.add_argument("role"); j.set_defaults(fn=cmd_check_job)
    l = sub.add_parser("list"); l.add_argument("--today", action="store_true"); l.set_defaults(fn=cmd_list)
    s = sub.add_parser("status"); s.add_argument("key"); s.add_argument("new_status", choices=STATUSES); s.set_defaults(fn=cmd_status)
    a = ap.parse_args()
    sys.exit(a.fn(a))


if __name__ == "__main__":
    main()
