# Revival docs — start here

Written 2026-11-24 after reading the local site, the live site, PPL's collection links,
the August 2025 todo list, and the freelance research notes in `~/freelance`.

Read in this order:

1. **`AUDIT-2026-11-24.md`** — 20 findings, ranked. Each has a concrete case, a fix, and
   the consequence of skipping it. Start with findings 1–6: they are wrong-person or
   dead-link bugs. Finding 10 and the hosting note cover the domain, PPL mirror, and
   Neocities Supporter decision.
2. **`PLAN-2026-11-24.md`** — the static-site plan and phases. The stack is explicitly
   open; the plan covers the parts that do not depend on it (data, content model, clip
   library, phases, archival safeguards).
3. **`STACK-OPTIONS-2026-11-24.md`** — CMS/SSG/newsletter options. No decision recorded:
   compares Eleventy + Sveltia, CollectionBuilder + Oral History as Data, Omeka S, Publii,
   Ghost, Strapi’s role, and hosting options; includes a bake-off.
4. **`HEAR-MODEL-2026-11-24.md`** — reverse-engineering of `stillsurviving.net/hear`: 311
   short clips, 32 themes, transcript excerpts, and how to adapt that model to QSP.
5. **`QUESTIONS-2026-11-24.md`** — what to ask Virginia, decisions for Alexa, safe
   defaults, and a short email draft.

## If you only do one thing

Fix findings 1–7 before showing the site to anyone. They are the ones where a visitor
clicks a card and gets the wrong person, a missing page, a fake PDF, half an interview,
or a contact form that goes nowhere.

## What changed since the August 2025 note

- The domain `queerstoriesproject.org` is bought; DNS/HTTPS still need work.
- The January 2026 image download worked: all 31 images are live on Neocities. It just
  was not wired into the pages.
- Neocities Supporter ($5/mo) is required for a custom domain, but its 100 MB per-file cap
  means 11 of 28 interviews cannot be mirrored there. Audio needs Internet Archive (or a
  paid object host) regardless of the site host.
- The stack options are in `STACK-OPTIONS-2026-11-24.md`; **no stack, output, or host
  decision is recorded yet**. Eleventy + Sveltia, CollectionBuilder/OHD, Omeka, Publii,
  Ghost, and static/dynamic/hybrid outputs are all still open.
- The Still Surviving `/hear` model is reverse-engineered in
  `HEAR-MODEL-2026-11-24.md`: short clips, transcript excerpts, themes, and curated
  collections. This is the best answer to “audio linked to text and tags.”
- The August 2025 list is reconciled item by item in the plan; nothing was dropped.

## What was actually verified

- Live HTTP status for `/`, `/archive`, `/about`, `/contact`, `/faq`, `/volunteer`, all
  27 interview pages, and the two misspelled slugs.
- `queerstoriesproject.org`: HTTP parking page; HTTPS fails. RDAP shows Porkbun,
  registered 2026-11-24, expires 2027-11-24.
- All 31 local images return 200 at `/images/...` on the live site, but no page references
  them.
- 28 metadata records vs 27 interview pages; duplicate ids, duplicate URLs, and
  metadata/page mismatches.
- 159 unique tags; 116 used once; one case-duplicate pair.
- Transcript link types: 15 PNG, 6 MP3, 7 PDF-ish; all image/audio URLs returned 200.
  The transcript PDFs that 404 are Jeff Gaudor's, Rex Labeau's, and the one Joann
  Ayuso's page opens.
- Contrast ratios for the palette.
- Local asset sizes and unused files.
- Neocities Supporter features, 100 MB per-file cap, and site-transfer limits (as of
  2026-11-24).
- Still Surviving `/hear`: public scripts + `data.json`, 311 clips, 39 narrators, 32
  themes, 5 curated collections, clip sizes and sample durations.

## What still needs a human

- Who owns the registrar, Neocities account, and payment method.
- Whether Virginia wants to stay on Neocities and pay for Supporter.
- PPL's permission and required credit line for mirroring.
- Which transcripts exist as real text/PDFs.
- Consent and naming preferences for narrators.
- Which themes/tags Virginia will stand behind, and who appears on the People page.
