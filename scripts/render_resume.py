#!/usr/bin/env python3
"""Render a resume written in simple Markdown to a one-page-style PDF. Standard library only.

  python3 scripts/render_resume.py output/acme-sde/resume.md

Writes resume.html next to it, then makes resume.pdf using headless Chrome/Chromium/Edge if found.
If no browser is found, open the .html file and use Print -> Save as PDF.

Supported Markdown: # name, ## section, ### role line, - bullets, **bold**, *italic*, [text](url), blank-line paragraphs.
"""
import html, re, shutil, subprocess, sys
from pathlib import Path

CSS = """
@page { size: A4; margin: 14mm 15mm; }
body { font-family: -apple-system, 'Helvetica Neue', Arial, sans-serif; font-size: %(fs)spt; line-height: 1.38; color: #111; }
h1 { font-size: 20pt; margin: 0 0 2px; letter-spacing: .3px; }
h2 { font-size: 11pt; text-transform: uppercase; letter-spacing: 1px; border-bottom: 1px solid #333; margin: 13px 0 5px; padding-bottom: 2px; }
h3 { font-size: 10.4pt; margin: 8px 0 2px; }
p { margin: 2px 0; } ul { margin: 2px 0 4px 18px; padding: 0; } li { margin: 1px 0; }
a { color: #0b5cad; text-decoration: none; }
"""


def inline(t: str) -> str:
    t = html.escape(t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+|mailto:[^)\s]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<em>\1</em>", t)
    return t


def to_html(md: str) -> str:
    out, in_list = [], False
    for raw in md.splitlines():
        line = raw.rstrip()
        if line.startswith("- ") or line.startswith("* "):
            if not in_list:
                out.append("<ul>"); in_list = True
            out.append(f"<li>{inline(line[2:])}</li>")
            continue
        if in_list:
            out.append("</ul>"); in_list = False
        if not line.strip():
            continue
        m = re.match(r"(#{1,3})\s+(.*)", line)
        if m:
            n = len(m.group(1))
            out.append(f"<h{n}>{inline(m.group(2))}</h{n}>")
        else:
            out.append(f"<p>{inline(line)}</p>")
    if in_list:
        out.append("</ul>")
    return "\n".join(out)


def find_browser():
    mac = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
           "/Applications/Chromium.app/Contents/MacOS/Chromium",
           "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"]
    for p in mac:
        if Path(p).exists():
            return p
    for n in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "chrome"):
        w = shutil.which(n)
        if w:
            return w
    return None


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src = Path(sys.argv[1])
    if not src.exists():
        sys.exit(f"Not found: {src}")
    body = to_html(src.read_text())
    h = src.with_suffix(".html")
    pdf = src.with_suffix(".pdf")

    def write_html(fs):
        css = CSS.replace("%(fs)s", str(fs)).replace("margin: 2px 0; }", "margin: 2px 0; }")
        h.write_text(f"<!doctype html><html><head><meta charset='utf-8'><title>{html.escape(src.parent.name)} resume</title><style>{css}</style></head><body>{body}</body></html>")

    b = find_browser()
    if not b:
        write_html(10.2)
        print(f"Wrote {h}. No Chrome/Chromium/Edge found: open it and Print -> Save as PDF.")
        return
    # Try to fit one page: shrink the font a little at a time (10.2 -> 8.6 pt). Longer resumes stay at 2 pages.
    for fs in (10.2, 9.8, 9.4, 9.0, 8.6):
        write_html(fs)
        r = subprocess.run([b, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", h.resolve().as_uri()],
                           capture_output=True, text=True, timeout=90)
        if not pdf.exists():
            print(f"PDF step failed ({r.stderr.strip()[:200]}). Open {h} and Print -> Save as PDF.")
            return
        pages = len(re.findall(rb"/Type\s*/Page[^s]", pdf.read_bytes()))
        if pages <= 1:
            break
    print(f"Wrote {pdf} ({pages} page{'s' if pages != 1 else ''}, {fs} pt)")


if __name__ == "__main__":
    main()
