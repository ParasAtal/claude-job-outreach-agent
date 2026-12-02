#!/usr/bin/env python3
"""Check a LinkedIn connection note before you send it. Standard library only.

  python3 scripts/linkedin_note.py check "Hi Asha, I'm ... bit.ly/abc ..."
  python3 scripts/linkedin_note.py check --file note.txt --max 200

Checks: length (default 200 characters; set --max to your account's limit), leftover {placeholders},
a long raw link (shorten it first), and a Drive link that is not shortened.
Exit code 0 = fine, 1 = fix it.
"""
import argparse, re, sys


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("text", nargs="?")
    c.add_argument("--file")
    c.add_argument("--max", type=int, default=200)
    a = ap.parse_args()
    text = open(a.file).read().strip() if a.file else (a.text or "")
    if not text:
        sys.exit("Give the note text or --file.")
    problems = []
    n = len(text)
    if n > a.max:
        problems.append(f"too long: {n} characters, limit {a.max}")
    if re.search(r"\{[^}]+\}", text):
        problems.append("unfilled {placeholder} left in the note")
    for url in re.findall(r"https?://\S+|\b(?:drive|docs)\.google\.com\S*", text):
        problems.append(f"raw link ({len(url)} chars) eats the limit: shorten it first ({url[:40]}...)")
    print(f"{n}/{a.max} characters")
    if problems:
        for p in problems:
            print("FIX:", p)
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
