# Queer StoRIes Project — prototype comparison, 2026-11-28

Two prototypes, same three narrators, same ten clips, same copy, so the comparison is about the stack, not the content.

| | A. OHD + custom Hear layer | B. Astro + JSON |
|---|---|---|
| Location | `/home/alexa/Documents/queerstories-ohd-test` (branch `ohd-test`) | `/home/alexa/Documents/queerstories-astro-test` |
| Source of truth | `metadata.csv` + transcript CSVs, plus a separate `hear.json` for the Hear page | one `src/data/hear.json` |
| Build | Jekyll 4 + CollectionBuilder, 1.4 s | Astro 5, 1.6 s, 12 pages |
| Dependencies | Ruby, 296-line `Gemfile.lock` | Node 20+, 277 npm packages |
| Output | 44 MB `_site` (theme, Bootstrap, CB assets) | 3.0 MB `dist` |
| Custom Hear layer | 70-line page + 302-line CSS + 218-line JS | 8 page templates + 634-line CSS + 228-line JS |
| URLs | `/hear.html`, `/interview/<slug>` | `/hear/`, `/stories/<slug>` |
| Free extras | browse, subjects, locations, map, timeline, data export, topic visualisation | none — build only what is written |
| Design control | Bootstrap/OHD chrome; custom CSS has to override it | total |
| Mobile nav | collapses to the standard Bootstrap hamburger | wraps to two rows (needs a fix) |
| Editing by a non-dev | spreadsheets, but two layers to keep in sync | JSON only, structural |
| Theme updates | pulls from CollectionBuilder upstream | Astro majors, static output so nothing breaks at runtime |
| Hosting | any static host; works on Neocities | any static host; works on Neocities |

## What each looks like

- **OHD** reads like an archive tool with a listening room bolted on. The Hear page itself is close to the Astro version, but the surrounding chrome (nav bar, footer, "built with CollectionBuilder") still says "digital library platform". Getting the zine feel would mean overriding more and more of the theme.
- **Astro** reads as one thing. The stillsurviving-style home, theme paths, story pages and player share a single type and colour system, because they are one stylesheet and one data file.

## The real trade-off

OHD's built-in browse, subjects, locations, map, timeline and topic visualisation are genuinely useful — but they are all views over metadata that Providence Public Library already publishes, more completely. QSP's job is the curated layer, not a second search interface.

Astro's weakness is the build step: Jason/CSV editing plus a Node build is more machinery than a spreadsheet and a Jekyll build. That is solvable with one small script rather than a framework: keep `stories.csv` and `clips.csv` as the editing surface, generate `hear.json` at build time. The client edits a spreadsheet; the site is still Astro.

## Recommendation

Ship the public site on **Astro + CSV → JSON**, deployed as static files to Neocities, keeping the existing `interview/<slug>.html` pages in place so no indexed URL breaks. Keep the OHD branch as a reference and a possible internal tool for exploring metadata; do not make it the public face.

Rationale: the differentiator is curation and presentation, and only Astro gives that without fighting a theme. The archive-browsing features are PPL's job and are already better there.

## Design direction: the zine as the visual system (added 2026-11-28)

The Astro prototype now takes its design from the project's own zine, `109_07_02_13.pdf` — *The Space Between the Stars: An Oral History Record and How-To* (May 2020).

What translated:

- **Night-sky cover** → page ground: deep navy, CSS star field, rainbow ribbon as a 5px rule between sections.
- **Quote pages** → a dark translucent panel, EB Garamond italic, small-caps attribution, sparkles. The quotes are the real ones printed in the zine, credited to their narrators.
- **Two-page spreads** → a `.spread` component: two facing panels with a gutter shadow on desktop, stacked in reading order on a phone. Used for feature moments only, not page layout.
- **Painted lettering** → used as an actual page facsimile inside a spread rather than recreated as web type.
- **Portraits** → greyscale until hover, as in the print pages.

What did not translate, and why:

- The zine's photo backgrounds can't be reused: the PDF's photo pages are flattened rasters with the quote baked in, so there is no clean background image. Quote panels use flat night instead.
- Hand lettering stays in images; it isn't a UI typeface.
- A literal spread cannot be the page layout on a scrolling screen. The component is the compromise.

This makes the stack choice easier: the design is the product, and it is the part a theme cannot give you.

## Before either goes public

- Replace placeholder transcript text with verified excerpts and timestamps.
- Get written PPL permission for mirrored audio and portraits.
- Fix the Astro hero headline wrap (monospace at 6 rem breaks to four lines) and the mobile nav row.
- Decide whether clips are hosted on Neocities (20 s derivatives are ~240 KB each) or streamed from PPL/Internet Archive.
