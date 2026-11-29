#!/usr/bin/env python3
"""Point metadata and interview pages at the real transcript PDFs.

PPL publishes the transcript next to the audio: 109_07_01_11A.mp3 has
109_07_01_11B.pdf, sometimes a C, sometimes hyphenated. The scraped metadata
recorded the thumbnail PNG instead, so probe the neighbours and repair both
metadata.json and the download link on each interview page.

  python3 scripts/fix-transcripts.py          # report only
  python3 scripts/fix-transcripts.py --write  # apply
"""

import json
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
META = ROOT / "metadata.json"
BASE = "https://provlibdigital.org/_flysystem/fedora/2024-01/"
WRITE = "--write" in sys.argv


def head(url):
    result = subprocess.run(["curl", "-sI", "--max-time", "20", url],
                            capture_output=True, text=True).stdout
    code = result.split("\n")[0].split(" ")[1] if result.startswith("HTTP") else "000"
    kind = ""
    for line in result.splitlines():
        if line.lower().startswith("content-type:"):
            kind = line.split(":", 1)[1].strip().lower()
    return code, kind


def is_pdf(url):
    code, kind = head(url)
    return code == "200" and "pdf" in kind


def candidates(record):
    audio = record.get("audio")
    audio = audio[0] if isinstance(audio, list) else audio
    stem = audio.split("/")[-1].rsplit(".", 1)[0]
    base = stem[:-1]
    out = []
    for sep in ("_", "-"):
        root = base.replace("_", sep)
        for suffix in ("B", "C", "D", "E"):
            out.append(BASE + root + suffix + ".pdf")
    out += [BASE + stem + ".pdf", BASE + base + "B.pdf"]
    return list(dict.fromkeys(out))


def resolve(record):
    current = record.get("transcript")
    current = " ".join(current) if isinstance(current, list) else (current or "")
    if current.endswith(".pdf") and is_pdf(current):
        return current
    if "viewer.html" in current:
        inner = urllib.parse.unquote(current.split("file=", 1)[1])
        if is_pdf(inner):
            return inner
    for url in candidates(record):
        if is_pdf(url):
            return url
    return None


NOTE = '<span class="transcript-note">Transcript not available at this time.</span>'
ANCHOR = '<a href="{url}" download>Download Transcript (PDF)</a>'
BLOCK = re.compile(r'(<div id="files-download-list">)(.*?)(</div>)', re.S)
LINK = re.compile(r'<a\s+[^>]*>[^<]*[Tt]ranscript[^<]*</a>')


def update_page(path, pdf):
    text = path.read_text()
    match = BLOCK.search(text)
    if not match:
        return False
    block = match.group(2)
    replacement = ANCHOR.format(url=pdf) if pdf else NOTE

    if NOTE in block or 'class="transcript-note"' in block:
        block = re.sub(r'<span class="transcript-note">.*?</span>', replacement, block, flags=re.S)
    elif LINK.search(block):
        block = LINK.sub(replacement, block)
    else:
        return False

    text = text[:match.start(2)] + block + text[match.end(2):]
    if WRITE:
        path.write_text(text)
    return True


def main():
    records = json.loads(META.read_text())
    resolved = {}

    for record in records:
        url = resolve(record)
        slug = (record.get("url") or "").rstrip("/").split("/")[-1]
        resolved[slug] = url
        if url:
            record["transcript"] = url
        elif isinstance(record.get("transcript"), str):
            record["transcript"] = ""
        print(f"{'OK  ' if url else 'MISS'} {record.get('name', '')[:28]:28} {url or '-'}")

    if WRITE:
        META.write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n")

    pages = sorted((ROOT / "interview").glob("*.html"))
    for page in pages:
        slug = page.stem
        if slug not in resolved:
            continue
        changed = update_page(page, resolved[slug])
        if changed:
            print(f"page  {page.name} -> {resolved[slug] or 'not available'}")


if __name__ == "__main__":
    main()
