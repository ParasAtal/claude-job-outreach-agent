#!/usr/bin/env python3
"""Outreach tracker: daily cap + duplicate check + log. Standard library only.

  python3 scripts/tracker.py check person@company.com
  python3 scripts/tracker.py add --email a@b.com --name "Asha Rao" --title "Engineering Manager" \
        --company Acme --role "SDE Intern" [--status drafted]
  python3 scripts/tracker.py check-job "Acme" "SDE Intern"
  python3 scripts/tracker.py list [--today]
  python3 scripts/tracker.py status a@b.com sent|replied|no-reply|bounced

Exit code 0 = allowed / ok, 1 = refused. The cap protects your Gmail reputation.
Change it with the OUTREACH_DAILY_CAP environment variable (default 15).
"""
import argparse, csv, os, sys
from datetime import date, datetime
from pathlib import Path

FILE = Path(os.environ.get("OUTREACH_TRACKER", Path(__file__).resolve().parent.parent / "tracker.csv"))
CAP = int(os.environ.get("OUTREACH_DAILY_CAP", "15"))
FIELDS = ["date", "time", "email", "name", "title", "company", "role", "status"]


def load():
    if not FILE.exists():
        return []
    with FILE.open(newline="") as f:
        return list(csv.DictReader(f))


def save(rows):
    with FILE.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)


def cmd_check(a):
    email = a.email.strip().lower()
    rows = load()
    today = date.today().isoformat()
    done_today = sum(1 for r in rows if r["date"] == today)
    prev = [r for r in rows if r["email"].lower() == email]
    if prev:
        p = prev[-1]
        print(f"REFUSED: already contacted {email} on {p['date']} ({p['company']}, {p['role']}, {p['status']}).")
        return 1
    if done_today >= CAP:
        print(f"REFUSED: daily cap reached ({done_today}/{CAP}). Come back tomorrow. Quality beats volume.")
        return 1
    print(f"OK: {done_today}/{CAP} drafted today. {email} not contacted before.")
    return 0


def cmd_check_job(a):
    rows = load()
    hits = [r for r in rows if r["company"].strip().lower() == a.company.strip().lower()
            and r["role"].strip().lower() == a.role.strip().lower()]
    if hits:
        print(f"SEEN: you already drafted {len(hits)} email(s) for {a.company} / {a.role} (last on {hits[-1]['date']}). Skip it in the shortlist.")
        return 1
    print(f"NEW: nothing drafted yet for {a.company} / {a.role}.")
    return 0


def cmd_add(a):
    rows = load()
    now = datetime.now()
    rows.append({"date": now.date().isoformat(), "time": now.strftime("%H:%M"), "email": a.email.strip().lower(),
                 "name": a.name, "title": a.title, "company": a.company, "role": a.role, "status": a.status})
    save(rows)
    print(f"Logged {a.email} ({a.status}).")
    return 0


def cmd_list(a):
    rows = load()
    if a.today:
        rows = [r for r in rows if r["date"] == date.today().isoformat()]
    if not rows:
        print("No entries.")
        return 0
    for r in rows:
        print(f"{r['date']} {r['time']}  {r['status']:<9} {r['name']} <{r['email']}>  {r['company']} / {r['role']}")
    print(f"-- {len(rows)} shown, cap {CAP}/day")
    return 0


def cmd_status(a):
    rows = load()
    hit = [r for r in rows if r["email"].lower() == a.email.strip().lower()]
    if not hit:
        print("Not found.")
        return 1
    hit[-1]["status"] = a.new_status
    save(rows)
    print(f"{a.email} -> {a.new_status}")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("email"); c.set_defaults(fn=cmd_check)
    d = sub.add_parser("add")
    for k in ("email", "name", "title", "company", "role"):
        d.add_argument(f"--{k}", required=True)
    d.add_argument("--status", default="drafted"); d.set_defaults(fn=cmd_add)
    j = sub.add_parser("check-job"); j.add_argument("company"); j.add_argument("role"); j.set_defaults(fn=cmd_check_job)
    l = sub.add_parser("list"); l.add_argument("--today", action="store_true"); l.set_defaults(fn=cmd_list)
    s = sub.add_parser("status"); s.add_argument("email")
    s.add_argument("new_status", choices=["drafted", "sent", "replied", "no-reply", "bounced"]); s.set_defaults(fn=cmd_status)
    a = ap.parse_args()
    sys.exit(a.fn(a))


if __name__ == "__main__":
    main()
