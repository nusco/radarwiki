#!/usr/bin/env python3
"""Generate "Blips by year.md", the index of the wiki's pages by Radar year.

A page is listed under every year when its blip appeared in at least one Radar
edition. The years come from the blip's history timeline in the download
script's cache (Thoughtworks Radar/download-script/.radar-cache.json), looked up
by the URL in the page's **Blip** field. The timeline follows the blip across
quadrant moves and renames, unlike the edition files.

Each year is a <details> block, so it starts collapsed on GitHub and in
Obsidian. The links are HTML, because neither Markdown links nor wiki links work
inside <details> in Obsidian. The class and data-href attributes make Obsidian
treat each link as a link to a note; GitHub drops them and keeps the href.

Run it from anywhere: python3 skills/radarwiki/scripts/blips_by_year.py
It exits with an error if a page's blip isn't in the cache, after writing the
index without that page.
"""

import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[3]
PAGES = ROOT / "pages"
CACHE = ROOT / "Thoughtworks Radar" / "download-script" / ".radar-cache.json"
OUTPUT = ROOT / "Blips by year.md"

BLIP_FIELD = re.compile(r"^- \*\*Blip:\*\* \[([^\]]+)\]\((\S+?)\)", re.MULTILINE)

HEADER = """Every blip that has a page in this wiki, by the years when it appeared in the Thoughtworks Technology Radar. Open a year to see its blips.
"""


def read_pages(timelines):
    """Return {year: [(blip name, page path)]}, and the problems found."""
    by_year = {}
    problems = []
    for page in sorted(PAGES.glob("*.md")):
        match = BLIP_FIELD.search(page.read_text(encoding="utf-8"))
        if not match:
            problems.append(f"{page.name}: no **Blip** field")
            continue
        name, url = match.group(1), match.group(2).rstrip("/")
        timeline = timelines.get(url, {}).get("timeline")
        if not timeline:
            problems.append(f"{page.name}: blip {url} isn't in the cache")
            continue
        # Timeline labels look like "Apr 2026".
        for year in {label.split()[-1] for label in timeline}:
            by_year.setdefault(year, []).append((name, page.relative_to(ROOT).as_posix()))
    return by_year, problems


def attribute(value):
    """Escape a value for a double-quoted attribute, keeping single quotes readable."""
    return html.escape(value, quote=False).replace('"', "&quot;")


def link(name, path):
    href = quote(path)  # GitHub needs a URL; Obsidian reads the plain path in data-href.
    return (f'<li><a class="internal-link" data-href="{attribute(path)}" href="{href}">'
            f"{html.escape(name, quote=False)}</a></li>")


def render(by_year):
    lines = [HEADER]
    for year in sorted(by_year):
        entries = sorted(by_year[year], key=lambda entry: (entry[0].casefold(), entry[0]))
        lines += [
            "<details>",
            f"<summary>{year} ({len(entries)})</summary>",
            "<ul>",
            *(link(name, path) for name, path in entries),
            "</ul>",
            "</details>",
            "",
        ]
    return "\n".join(lines)


def main():
    timelines = json.loads(CACHE.read_text(encoding="utf-8"))
    by_year, problems = read_pages(timelines)
    OUTPUT.write_text(render(by_year), encoding="utf-8")
    pages = len({path for entries in by_year.values() for _, path in entries})
    print(f"Wrote {OUTPUT.name}: {pages} pages in {len(by_year)} years.")
    if problems:
        print("These pages are missing from the index:", *problems, sep="\n  ", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
