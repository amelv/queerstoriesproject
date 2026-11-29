#!/usr/bin/env python3
"""Propose topic tags for each interview from its transcript.

Identity tags are never inferred here; this only adds evidence for the topics
already in the vocabulary. Reads the transcript PDFs, counts phrase hits and
prints a proposal table with a snippet per tag.

  python3 scripts/tag-scan.py            # report
  python3 scripts/tag-scan.py --apply FILE
"""

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
META = ROOT / "metadata.json"
CACHE = Path("/tmp/opencode/transcripts")
MIN_HITS = 6

RULES = {
    "Coming out": r"\bcoming out\b|\bcame out\b|\bcloseted\b|\bcloset\b",
    "Family": r"\bmother\b|\bfather\b|\bparents?\b|\bfamily\b|\bsister\b|\bbrother\b|\bgrandmother\b|\bgrandfather\b|\bchosen family\b",
    "Drag": r"\bdrag\b|\bpageant\b",
    "Gay bars": r"\bgay bar\b|\bgay club\b|\bbartender\b|\bthe bar\b|\bat the bars?\b",
    "HIV/AIDS": r"\bhiv\b|\baids\b",
    "Activism": r"\bactivist\w*\b|\borganiz(?:ed|ing|ation)\b|\bprotest\w*\b|\bdemonstrat\w*\b|\bmarch(?:ed|ing|es)?\b|\badvocacy\b",
    "Racism": r"\bracis[mt]\w*\b|\bracial\b|\bpolice brutality\b",
    "Transphobia": r"\btransphob\w*\b|\banti-trans\w*\b",
    "Homophobia": r"\bhomophob\w*\b|\bfaggot\w*\b",
    "Health": r"\bdoctor\w*\b|\btherap\w*\b|\bmental health\b|\baddict\w*\b|\bsober\b|\bhospital\b|\bclinic\b|\bdiagnos\w*\b",
    "Religion": r"\bchurch\b|\bcatholic\b|\bchristian\b|\bfaith\b|\bspiritual\b|\bpastor\b|\bpray\w*\b",
    "Arts and culture": r"\bartist\w*\b|\bpaint\w*\b|\bmusic\w*\b|\bmusician\w*\b|\bpoem\w*\b|\bpoet\w*\b|\bfilm\w*\b|\btheat(?:er|re)\b|\bnovel\w*\b|\bbook\w*\b|\bsculpt\w*\b|\bphotograph\w*\b",
    "Work": r"\bmy job\b|\bat work\b|\bworked at\b|\bcareer\b|\bfarm\w*\b|\bteacher\b|\bsocial worker\b|\bnurse\b",
    "Education": r"\bhigh school\b|\bcollege\b|\buniversity\b|\bclassroom\b|\bteacher\b|\bstudent\w*\b|\bschool\b",
    "Sex work": r"\bsex work\b|\bprostitut\w*\b|\bescort\w*\b",
    "Incarceration": r"\bprison\b|\bjail\b|\bincarcerat\w*\b|\blocked up\b",
    "Aging": r"\bgetting older\b|\belder\w*\b|\baging\b|\bretire\w*\b",
}


def transcript_text(record):
    slug = (record.get("url") or "").rstrip("/").split("/")[-1]
    url = str(record.get("transcript") or "")
    if not url.endswith(".pdf"):
        return ""
    pdf = CACHE / f"{slug}.pdf"
    text_file = CACHE / f"{slug}.txt"
    if text_file.exists():
        return text_file.read_text()
    if not pdf.exists():
        subprocess.run(["curl", "-sL", "-o", str(pdf), url], check=True)
    text = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True).stdout
    if len(text) < 200:
        text = ocr(pdf)
    text_file.write_text(text)
    return text


def ocr(pdf):
    pages = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    count = int(re.search(r"Pages:\s+(\d+)", pages).group(1))
    chunks = []
    for page in range(1, count + 1):
        png = CACHE / f"{pdf.stem}-{page}.png"
        subprocess.run(["pdftoppm", "-f", str(page), "-l", str(page), "-r", "200", "-png",
                        str(pdf), str(png.with_suffix(""))], check=True)
        image = png if png.exists() else next(CACHE.glob(f"{pdf.stem}-{page}-*.png"))
        chunks.append(subprocess.run(["tesseract", str(image), "stdout", "-l", "eng"],
                                     capture_output=True, text=True).stdout)
    return "\n".join(chunks)


def snippet(text, match):
    start = max(0, match.start() - 60)
    return " ".join(text[start:match.end() + 60].split())


def main():
    records = json.loads(META.read_text())
    proposals = {}

    for record in records:
        text = transcript_text(record)
        if not text:
            continue
        lower = text.lower()
        existing = set(record["tags"])
        found = []
        for tag, pattern in RULES.items():
            if tag in existing:
                continue
            matches = list(re.finditer(pattern, lower))
            if len(matches) >= MIN_HITS:
                found.append({
                    "tag": tag,
                    "hits": len(matches),
                    "snippet": snippet(lower, matches[len(matches) // 2]),
                })
        if found:
            proposals[(record.get("url") or "").rstrip("/").split("/")[-1]] = sorted(
                found, key=lambda x: -x["hits"])

    for slug, found in proposals.items():
        print(f"\n{slug}")
        for item in found:
            print(f"  {item['hits']:4}  {item['tag']:18} {item['snippet'][:90]}")

    out = ROOT / "tag-proposals.json"
    out.write_text(json.dumps(proposals, indent=2) + "\n")
    print(f"\n{sum(len(v) for v in proposals.values())} proposals for {len(proposals)} records -> {out}")


if __name__ == "__main__":
    main()
