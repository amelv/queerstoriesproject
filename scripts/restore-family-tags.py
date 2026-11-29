#!/usr/bin/env python3
"""Un-collapse the Family bucket back into its specific tags.

Family was created during the tag reduction by merging ten original tags. It is
too vague to browse, so the originals are restored where the interview had them.
Family survives only where the transcript scan found family as a theme and no
specific tag applies.

  python3 scripts/restore-family-tags.py          # report
  python3 scripts/restore-family-tags.py --write  # apply
"""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
META = ROOT / "metadata.json"
BASELINE = "371545e^"
WRITE = "--write" in sys.argv

FAMILY = [
    "Gay parents", "Lesbian families", "Queer parents", "Same-sex parents",
    "Same-sex marriage", "LGBTQ+ chosen families", "Foster home care",
    "Mexican-American families", "Drag families", "Drag fathers",
]

ETHNIC = {
    "Puerto Ricans": "Puerto Ricans",
    "Dominican Americans": "Dominican Americans",
    "Cape Verdean Americans": "Cape Verdean Americans",
    "Narragansett Indian Tribe": "Narragansett people",
    "Taino people": "Taino people",
}


def main():
    before = json.loads(subprocess.run(
        ["git", "-C", str(ROOT), "show", f"{BASELINE}:metadata.json"],
        capture_output=True, text=True, check=True).stdout)
    original = {
        (r.get("url") or "").rstrip("/").split("/")[-1]: r["tags"] for r in before
    }

    records = json.loads(META.read_text())
    changed = 0

    for record in records:
        slug = (record.get("url") or "").rstrip("/").split("/")[-1]
        source = original.get(slug, [])
        family = [t for t in source if t in FAMILY]
        ethnic = [ETHNIC[t] for t in source if t in ETHNIC]
        if not family and not ethnic:
            continue
        tags = []
        for tag in record["tags"]:
            if tag == "Family" and family:
                tags.extend(t for t in family if t not in tags)
            else:
                tags.append(tag)
        for tag in ethnic:
            if tag not in tags:
                tags.append(tag)
        if tags != record["tags"]:
            record["tags"] = tags
            changed += 1
            print(f"{slug}: {' + '.join(dict.fromkeys(family + ethnic))}")

    print(f"records changed {changed} / {len(records)}")
    if WRITE:
        META.write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n")
        print("written", META)


if __name__ == "__main__":
    main()
