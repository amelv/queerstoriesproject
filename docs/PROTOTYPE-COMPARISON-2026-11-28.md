# Prototype comparison, 28 November 2026

Both prototypes use the same three narrators, the same ten clips and the same copy. The comparison is about the stack, not the content.

| | OHD with a custom Hear page | Astro with JSON |
|---|---|---|
| Location | `/home/alexa/Documents/queerstories-ohd-test` (branch `ohd-test`) | `/home/alexa/Documents/queerstories-astro-test` |
| Source of truth | `metadata.csv` and transcript CSVs, plus a separate `hear.json` for the Hear page | one `src/data/hear.json` |
| Build | Jekyll 4 with CollectionBuilder, 1.4 s | Astro 5, 1.6 s, 12 pages |
| Dependencies | Ruby, 296-line `Gemfile.lock` | Node 20 or later, 277 npm packages |
| Output | 44 MB `_site` (theme, Bootstrap, CollectionBuilder assets) | 3.0 MB `dist` |
| Custom Hear page | 70-line page, 302-line CSS, 218-line JS | 8 templates, 634-line CSS, 228-line JS |
| URLs | `/hear.html`, `/interview/<slug>` | `/hear/`, `/stories/<slug>` |
| Free extras | browse, subjects, locations, map, timeline, data export, topic visualisation | none, only what we write |
| Design control | the Bootstrap theme, which custom CSS has to override | full |
| Mobile nav | the standard Bootstrap menu | wraps to two rows, needs a fix |
| Editing by a non-developer | spreadsheets, but two layers to keep in sync | JSON, which is structural |
| Theme updates | come from CollectionBuilder | Astro majors, and static output cannot break at runtime |
| Hosting | any static host, including Neocities | any static host, including Neocities |

## How they read

The OHD version reads like an archive tool with a listening room added on. The Hear page itself is close to the Astro one. The frame around it, with the navigation bar, the footer and the CollectionBuilder credit, still says digital library platform. Making it feel like the zine would mean overriding more and more of the theme.

The Astro version reads as one thing. The home page, theme paths, story pages and player share a type and colour system because they come from one stylesheet and one data file.

## The trade-off

OHD's browse, subjects, locations, map, timeline and topic visualisation are useful. They are also views over metadata that Providence Public Library already publishes, and PPL publishes it more completely. The curated layer is QSP's job. A second search interface is not.

Astro's weakness is the build step. Editing CSV files and running a Node build is more machinery than a spreadsheet and a Jekyll build. One small script solves that without a framework. Keep `stories.csv` and `clips.csv` as the editing surface and generate `hear.json` at build time. The client edits a spreadsheet and the site is still Astro.

## Recommendation

Put the public site on Astro, with CSV files feeding JSON, and deploy the static output to Neocities. Keep the existing `interview/<slug>.html` pages where they are so no indexed URL breaks. Keep the OHD branch as a reference and a possible internal tool for exploring metadata. Do not make it the public face.

The differentiator is curation and presentation, and only Astro gives that without fighting a theme. Browsing the archive is PPL's job and it already does it better.

## Design from the zine

The Astro prototype now takes its design from the project's own zine, `109_07_02_13.pdf`, *The Space Between the Stars: An Oral History Record and How-To* (May 2020).

What carried over:

- The night-sky cover became the page ground: deep navy, a CSS star field, and the rainbow ribbon as a 5px rule between sections.
- The quote pages became a dark translucent panel with EB Garamond italic, a small-caps attribution and sparkles. The quotes are the ones printed in the zine, credited to their narrators.
- The two-page spreads became a `.spread` component. Two facing panels with a gutter shadow on desktop, stacked in reading order on a phone. It is used for feature moments, not for page layout.
- The painted lettering is used as a page facsimile inside a spread instead of being recreated as web type.
- Portraits are greyscale until hover, as in the print pages.

What did not carry over:

- The zine's photo backgrounds. The PDF's photo pages are flattened rasters with the quote baked in, so there is no clean background image. The quote panels use flat night instead.
- Hand lettering stays inside images. It is not a UI typeface.
- A literal spread cannot be the page layout on a scrolling screen. The component is the compromise.

This makes the stack choice easier. The design is the product, and it is the part a theme cannot give you.

## Before publishing

- Replace the placeholder transcript text with verified excerpts and timestamps.
- Get written permission from PPL for mirrored audio and portraits.
- Fix the Astro hero headline, which wraps to four lines, and the mobile navigation row.
- Decide whether the clips live on Neocities as 20 second derivatives (about 240 KB each) or stream from PPL or the Internet Archive.
