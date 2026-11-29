# Merging the zine design into the live site — plan, 2026-11-29

## Where things stand

Two working things:

1. **The live site** — `queerstoriesproject.neocities.org`, hand-written HTML, one `style.css`, the established identity: header logo, magenta `#a52a86`, plum `#43256e`, cream paper, Courier Prime, 28 interview pages, search, archive. Deployed with the Neocities CLI. This is the site people arrive at, and it works.
2. **The Astro prototype** — `~/Documents/queerstories-astro-test`, 12 pages, JSON data, design taken from the zine *The Space Between the Stars*. Not deployed, not final.

The question is not "which design wins". It is how a curated, editorial layer gets added without throwing away the first thing or breaking its URLs.

## What must not break

- Every `/interview/<slug>.html` URL. These are indexed and linked from PPL and from the narrators themselves.
- The logo, and the identity work already done: palette, type, header, footer.
- Neocities as the host, until a custom domain is ready.
- The two stale redirects (`anthony-meselli`, `vliet-labossier`).

## How the two visual systems can coexist

The zine and the existing theme are not variants of each other. Navy and Garamond versus magenta and Courier. Forcing one into the other loses whichever goes second. Three honest options:

**A. Additive layer.** The current site is copied into `public/` unchanged; Astro generates only the new section (`/hear/`, `/themes/`, `/stories/`). One build, one deploy, zero risk to existing pages. The seam between the two looks is visible and undecided.

**B. One shell.** The header, footer and CSS are ported into an Astro layout; the 28 interview pages become templates fed by `metadata.json`. Everything shares navigation and type. Most work, most coherent.

**C. The zine as an issue.** The current theme remains the site. The zine design is scoped to a clearly-labelled edition — *Issue 01: The Space Between the Stars* — with its own masthead, entered from the archive and the home page. The contrast is intentional rather than accidental, and none of the existing identity is touched.

**Recommendation: C, built as A.** Start additive so nothing existing moves, give the zine section its own masthead so the difference reads as editorial, and converge on B later only if the section earns it. A zine *is* a separate object; treating it as one is the cheapest honest answer, and it keeps the option to unify.

## Architecture

```
queerstories-astro-test/
  public/            current site copied verbatim (html, style.css, images, fonts, assets)
  src/pages/         new section only: /hear, /themes, /stories
  src/data/          generated JSON (never hand-edited)
  content/           the editable source: stories.csv, clips.csv, transcripts/*.csv
  scripts/           csv -> json build step, zine extraction
```

Deploy: `npm run build` → `neocities push dist`.

## Data model

One source per thing, CSV where a person edits it.

| file | rows | edited by | generates |
|---|---|---|---|
| `content/stories.csv` | 28 | spreadsheet | `stories.json` |
| `content/clips.csv` | grows to ~150 | spreadsheet | `clips.json` |
| `content/transcripts/<slug>.csv` | per interview | transcription | `transcripts/<slug>.json` |
| `content/themes.md` | 6–10 | markdown | theme pages |
| `content/quotes.csv` | ~40 | spreadsheet | quote panels |

`stories.csv` comes straight out of `metadata.json` (28 rows) plus three fields: `slug`, `short_summary`, `themes`.

`clips.csv` uses the OHD transcript shape, which is already proven and exports from any spreadsheet:

```
id,story,start,end,quote,themes,collection
brian-02,brian-belovitch,0:41,1:01,"I started performing in drag...",drag|performance,pride-performance
```

The only thing genuinely borrowed from OHD is this shape plus click-a-timestamp-to-seek. Everything else it offers is analysis we do not need.

## URLs

| page | URL | served by |
|---|---|---|
| existing interviews | `/interview/<slug>.html` | `public/`, unchanged |
| existing pages | `/`, `/archive`, `/about`, `/faq`, `/contact` | `public/`, unchanged |
| listening room | `/hear/` | Astro |
| theme | `/themes/<slug>/` | Astro |
| narrator spotlight | `/stories/<slug>/` | Astro |
| zine issue | `/issue/space-between-the-stars/` | Astro |

No redirects needed. Neocities serves both trees from one `dist/`.

## Media

- Audio stays where it is: PPL for the full recordings, Internet Archive for preservation, 20-second derivatives on Neocities for listening (~240 KB each).
- Portraits are currently hot-linked from `provlibdigital.org`. Cache them locally: 28 × ~200 KB is 6 MB, and it removes a third-party dependency from every page load.
- Zine artwork: contributor and PPL sign-off before publication, same as the audio.

## Sequence

1. Copy the live site into `public/`, build, deploy to a Neocities test path or a second site. Confirm every existing URL still resolves.
2. Add the CSV → JSON step and move the prototype onto `content/`.
3. Build the three zine-section pages against real data.
4. Port the header and footer so the section inherits the site nav and logo. (This is the first step toward B.)
5. Add the transcript component to existing interview pages — the one OHD feature worth having, no framework required.
6. Decide, with real pages in front of people, whether to unify the shell.

## Open questions

- Does the zine section need its own masthead name, or does it sit under Queer StoRIes Project throughout?
- Who writes the theme intros — Dr. Thomas, or the site editor?
- Do the 28 existing interviews get clips at launch, or only a curated subset?
- Does PPL want the curated layer to link back per-clip, or per-interview only?
