#!/usr/bin/env python3
"""Replace the static tag list on each interview page with links.

Tags come from metadata.json, so the page always matches the archive index,
and each one links to /archive?tag=... which search.js already understands.

  python3 scripts/link-tags.py          # report
  python3 scripts/link-tags.py --write  # apply
"""

import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
META = ROOT / "metadata.json"
WRITE = "--write" in sys.argv
TAGS = re.compile(r"<li><strong>Tags:</strong>.*?</li>", re.S)


def render(tags):
    links = [
        f'<a href="/archive?tag={quote(tag, safe="")}">{html.escape(tag)}</a>'
        for tag in tags
    ]
    return "<li><strong>Tags:</strong> " + ", ".join(links) + "</li>"


def main():
    records = json.loads(META.read_text())
    updated = 0

    for record in records:
        slug = (record.get("url") or "").rstrip("/").split("/")[-1]
        page = ROOT / "interview" / f"{slug}.html"
        if not page.exists():
            print("missing page", slug)
            continue
        text = page.read_text()
        if not TAGS.search(text):
            print("no tag line", slug)
            continue
        new = TAGS.sub(render(record["tags"]), text, count=1)
        if new != text:
            updated += 1
            if WRITE:
                page.write_text(new)

    print(f"pages updated {updated} / {len(records)}")


if __name__ == "__main__":
    main()
