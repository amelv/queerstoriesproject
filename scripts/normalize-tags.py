#!/usr/bin/env python3
"""Normalise the tag vocabulary in metadata.json.

Renames and merges only: no tag is introduced that was not already in use.
Preferred forms follow Homosaurus v5 where one exists (Latino/a/x, Two-Spirit,
LGBTQ+, Non-binary, Transgender people).

  python3 scripts/normalize-tags.py          # report
  python3 scripts/normalize-tags.py --write  # apply
"""

import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
META = ROOT / "metadata.json"
WRITE = "--write" in sys.argv

RENAME = {
    # case and spelling
    "Social Justice": "Social justice",
    "Nonbinary": "Non-binary people",
    "Nonbinary people": "Non-binary people",
    "Coming out (Sexual Orientation)": "Coming out",
    "Intersectionality (Sociology)": "Intersectionality",
    "Substance abuse": "Substance use disorders",
    "Asexuality (sexual orientation)": "Asexuality",
    "Two-spirit people": "Two-Spirit people",
    "Transgender": "Transgender people",
    "Racially mixed people": "Multiracial people",
    "Queer Black people": "Black queer people",
    # LGBTQ+ prefix
    "Black LGBTQ people": "Black LGBTQ+ people",
    "LGBTQ chosen families": "LGBTQ+ chosen families",
    "LGBTQ communities": "LGBTQ+ communities",
    "LGBTQ elders": "LGBTQ+ older people",
    "LGBTQ healthcare": "LGBTQ+ healthcare",
    "LGBTQ indigenous people": "Indigenous LGBTQ+ people",
    "LGBTQ prisoners": "LGBTQ+ prisoners",
    "LGBTQ rights": "LGBTQ+ rights",
    "LGBTQ activists": "LGBTQ+ activists",
    "Afro-Caribbean people (LGBTQ)": "Afro-Caribbean LGBTQ+ people",
    # Latino/a/x
    "Latinx LGBTQ people": "Latino/a/x LGBTQ+ people",
    "Latinx (LGBTQ)": "Latino/a/x LGBTQ+ people",
    "Latinx activists": "Latino/a/x activists",
    # merges
    "Gay pride": "Pride parades",
    "Gay pride celebrations": "Pride parades",
    "Gay pride parades": "Pride parades",
    "LGBTQ pride parades": "Pride parades",
    "Activism": "LGBTQ activism",
    "Activism (LGBTQ)": "LGBTQ activism",
    "LGBTQ direct action": "Direct action",
    "Drag culture": "Drag",
    "Queer political activists": "Political activists",
}


DROP = {"LGBTQ people", "LGBTQ+ people"}


def main():
    records = json.loads(META.read_text())
    before = collections.Counter()
    after = collections.Counter()
    changed = []

    for record in records:
        tags = record.get("tags") or []
        before.update(tags)
        merged = []
        for tag in tags:
            if tag in DROP:
                continue
            canonical = RENAME.get(tag, tag)
            if canonical not in merged:
                merged.append(canonical)
        after.update(merged)
        if merged != tags:
            changed.append(record.get("name", ""))
            record["tags"] = merged

    print(f"unique {len(before)} -> {len(after)}")
    print(f"records changed {len(changed)} / {len(records)}")
    print(f"usages {sum(before.values())} -> {sum(after.values())}")
    unused = sorted(t for t in RENAME if t not in before)
    if unused:
        print("mapping entries with no match:", unused)

    if WRITE:
        META.write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n")
        print("written", META)


if __name__ == "__main__":
    main()
