#!/usr/bin/env python3
"""List studies added to the catalog between the October and November snapshots."""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "reports" / "design-lab" / "november-additions.json"
HTML_OUT = ROOT / "reports" / "design-lab" / "november-index.html"

ENTRY = re.compile(r"^- \(\*(.*?)\*\)\s+\*\*(.+?)\*\*")
PAPER = re.compile(r"\[[^\]]*Paper[^\]]*\]\(([^)]+)\)")


def git_text(revision: str) -> str:
    return subprocess.check_output(
        ["git", "show", f"{revision}:README.md"], cwd=ROOT
    ).decode("utf-8")


def parse(text: str) -> dict[str, dict]:
    start = text.find("## 📝 World Model Papers")
    end = text.find("## 🧭 By Topic")
    section = text[start:end]
    entries: dict[str, dict] = {}
    current = None
    for line in section.splitlines():
        match = ENTRY.match(line)
        if match:
            current = match.group(2).strip()
            entries[current] = {"venue": match.group(1), "lines": [line]}
        elif current:
            entries[current]["lines"].append(line)
    return entries


def main() -> None:
    before = parse(git_text("cab0f9e^"))
    november = parse(git_text("92ff758"))
    added = [title for title in november if title not in before]

    rows = []
    for index, title in enumerate(added, 1):
        links = []
        for line in november[title]["lines"]:
            links.extend(PAPER.findall(line))
        rows.append(
            {
                "n": index,
                "title": title,
                "venue": november[title]["venue"],
                "paper": links[0] if links else "",
            }
        )

    OUT.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    for row in rows:
        print(f"{row['n']:02d}\t{row['venue']}\t{row['title']}\t{row['paper']}")

    def esc(value: str) -> str:
        return (
            value.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;")
        )

    def short_title(title: str) -> str:
        if ":" in title:
            title = title.split(":", 1)[0]
        if ". " in title:
            title = title.split(". ", 1)[0]
        return title.strip()

    cards = "\n".join(
        (
            '<li class="entry">'
            f'<span class="idx">{row["n"]:02d}</span>'
            f'<span class="ttl"><a href="{esc(row["paper"])}" title="{esc(row["title"])}">'
            f'{esc(short_title(row["title"]))}</a></span>'
            f'<span class="venue">{esc(row["venue"])}</span>'
            "</li>"
        )
        for row in rows
    )
    HTML_OUT.write_text(
        f"""<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>November 2026 additions</title>
<style>
:root{{--ink:#20272c;--muted:#6c767d;--rule:#d8dfe2;--sage:#476b5f}}
*{{box-sizing:border-box}}
body{{margin:0;padding:16mm 14mm;background:#fff;color:var(--ink);
font-family:"Helvetica Neue",Arial,sans-serif}}
h1{{font-size:22pt;margin:0 0 2mm;letter-spacing:-.02em}}
p{{font-size:8pt;line-height:1.6;color:var(--muted);margin:0 0 5mm}}
ol{{list-style:none;margin:0;padding:0;border-top:1px solid var(--ink)}}
.entry{{display:grid;grid-template-columns:9mm 1fr 22mm;gap:3mm;
align-items:baseline;padding:2.1mm 0;border-bottom:1px solid var(--rule);
font-size:7.2pt;line-height:1.45}}
.idx{{font-family:"Cascadia Mono",Consolas,monospace;color:var(--sage);font-size:6.4pt}}
.ttl a{{color:inherit;text-decoration:none}}
.ttl a:hover{{text-decoration:underline}}
.venue{{font-family:"Cascadia Mono",Consolas,monospace;font-size:5.9pt;
color:var(--muted);text-align:right}}
</style></head>
<body>
<h1>November 2026 additions</h1>
<p>All {len(rows)} studies added to the catalog during November 2026, in repository order. Titles link to the paper when one is available.</p>
<ol>
{cards}
</ol>
</body></html>
""",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
