#!/usr/bin/env python3
"""Local cache of emails you already found, so you never spend an Apollo credit twice. Standard library only.

  python3 scripts/contacts.py get "Amol Kalamkar" "Dassault Systemes"
  python3 scripts/contacts.py put --name "Amol Kalamkar" --company "Dassault Systemes" --title "O2C Manager" --email a@b.com
  python3 scripts/contacts.py list

Stored in contacts.csv (git-ignored). Exit code 0 = found / saved, 1 = not found.
Set OUTREACH_CONTACTS to use another file.
"""
import argparse, csv, os, sys, unicodedata
from datetime import date
from pathlib import Path

FILE = Path(os.environ.get("OUTREACH_CONTACTS", Path(__file__).resolve().parent.parent / "contacts.csv"))
FIELDS = ["name", "company", "title", "email", "found_on"]


def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return " ".join(s.split())


def load():
    if not FILE.exists():
        return []
    with FILE.open(newline="") as f:
        return list(csv.DictReader(f))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("get"); g.add_argument("name"); g.add_argument("company")
    p = sub.add_parser("put")
    for k in ("name", "company", "title", "email"):
        p.add_argument(f"--{k}", required=True)
    sub.add_parser("list")
    a = ap.parse_args()
    rows = load()
    if a.cmd == "get":
        for r in rows:
            if norm(r["name"]) == norm(a.name) and norm(r["company"]) == norm(a.company):
                print(f"CACHED: {r['email']} ({r['title']}, found {r['found_on']}). No credit needed.")
                sys.exit(0)
        print("NONE: not in cache. Enriching costs 1 credit.")
        sys.exit(1)
    if a.cmd == "put":
        rows = [r for r in rows if not (norm(r["name"]) == norm(a.name) and norm(r["company"]) == norm(a.company))]
        rows.append({"name": a.name, "company": a.company, "title": a.title, "email": a.email.strip().lower(), "found_on": date.today().isoformat()})
        with FILE.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
        print(f"Saved {a.name} <{a.email}>.")
        return
    for r in rows:
        print(f"{r['found_on']}  {r['name']} <{r['email']}>  {r['company']} / {r['title']}")
    print(f"-- {len(rows)} saved")


if __name__ == "__main__":
    main()
