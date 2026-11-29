# Merging the zine design into the live site, 29 November 2026

## Where things stand

Two working things.

The first is the live site at `queerstoriesproject.neocities.org`. It is hand-written HTML with one `style.css`, the header logo, magenta `#a52a86`, plum `#43256e`, cream paper, Courier Prime, 28 interview pages, search and an archive. It deploys with the Neocities CLI. This is the site people arrive at, and it works.

The second is the Astro prototype in `~/Documents/queerstories-astro-test`. It has 12 pages, JSON data, and a design taken from the zine *The Space Between the Stars*. It is not deployed and not final.

The question is not which design wins. It is how to add a curated, editorial layer without discarding the first thing or breaking its URLs.

## What must not break

- Every `/interview/<slug>.html` URL. These are indexed, and PPL and the narrators link to them.
- The logo and the identity work already done: palette, type, header, footer.
- Neocities as the host until a custom domain is ready.
- The two stale redirects, `anthony-meselli` and `vliet-labossier`.

## How the two visual systems can coexist

The zine and the existing theme are not variants of each other. One is navy and Garamond, the other magenta and Courier. Forcing one into the other loses whichever goes second. There are three honest options.

**A. Additive layer.** Copy the current site into `public/` unchanged. Astro generates only the new section at `/hear/`, `/themes/` and `/stories/`. One build, one deploy, no risk to existing pages. The seam between the two looks is visible and undecided.

**B. One shell.** Port the header, footer and CSS into an Astro layout, and turn the 28 interview pages into templates fed by `metadata.json`. Everything shares navigation and type. This is the most work and the most coherent result.

**C. The zine as an issue.** The current theme stays as the site. The zine design is limited to a clearly labelled edition, *Issue 01: The Space Between the Stars*, with its own masthead and an entrance from the archive and the home page. The contrast becomes intentional instead of accidental, and none of the existing identity is touched.

We recommend C, built as A. Start additive so nothing existing moves. Give the zine section its own masthead so the difference reads as editorial. Move to B later, but only if the section earns it. A zine is a separate object, and treating it as one is the cheapest honest answer. It also keeps the option to unify later.

## Architecture

```
queerstories-astro-test/
  public/            current site copied verbatim (html, style.css, images, fonts, assets)
  src/pages/         new section only: /hear, /themes, /stories
  src/data/          generated JSON (never hand-edited)
  content/           the editable source: stories.csv, clips.csv, transcripts/*.csv
  scripts/           csv -> json build step, zine extraction
```

Deploy with `npm run build`, then `neocities push dist`.

## Data model

One source per thing, and CSV wherever a person edits it.

| file | rows | edited by | generates |
|---|---|---|---|
| `content/stories.csv` | 28 | spreadsheet | `stories.json` |
| `content/clips.csv` | grows to about 150 | spreadsheet | `clips.json` |
| `content/transcripts/<slug>.csv` | per interview | transcription | `transcripts/<slug>.json` |
| `content/themes.md` | 6 to 10 | markdown | theme pages |
| `content/quotes.csv` | about 40 | spreadsheet | quote panels |

`stories.csv` comes from `metadata.json` (28 rows) plus three fields: `slug`, `short_summary` and `themes`.

`clips.csv` uses the OHD transcript shape, which is proven and exports from any spreadsheet:

```
id,story,start,end,quote,themes,collection
brian-02,brian-belovitch,0:41,1:01,"I started performing in drag...",drag|performance,pride-performance
```

That shape and click-a-timestamp-to-seek are the only things worth borrowing from OHD. The rest of what it offers is analysis we do not need.

## URLs

| page | URL | served by |
|---|---|---|
| existing interviews | `/interview/<slug>.html` | `public/`, unchanged |
| existing pages | `/`, `/archive`, `/about`, `/faq`, `/contact` | `public/`, unchanged |
| listening room | `/hear/` | Astro |
| theme | `/themes/<slug>/` | Astro |
| narrator spotlight | `/stories/<slug>/` | Astro |
| zine issue | `/issue/space-between-the-stars/` | Astro |

No redirects are needed. Neocities serves both trees from one `dist/`.

## Media

- Audio stays where it is. PPL holds the full recordings, the Internet Archive holds the preservation copies, and Neocities serves 20 second derivatives for listening (about 240 KB each).
- Portraits are hot-linked from `provlibdigital.org`. Cache them locally. Twenty-eight files at about 200 KB is 6 MB, and it removes a third-party request from every page load.
- Zine artwork needs sign-off from the contributors and PPL before publication, the same as the audio.

## Sequence

1. Copy the live site into `public/`, build it, and deploy to a Neocities test path or a second site. Check that every existing URL still resolves.
2. Add the CSV to JSON step and move the prototype onto `content/`.
3. Build the three zine-section pages against real data.
4. Port the header and footer so the section inherits the site navigation and logo. This is the first step toward B.
5. Add the transcript component to the existing interview pages. It is the one OHD feature worth having, and it needs no framework.
6. With real pages in front of people, decide whether to unify the shell.

## Open questions

- Does the zine section need its own masthead name, or does it sit under Queer StoRIes Project throughout?
- Who writes the theme intros, Dr. Thomas or the site editor?
- Do all 28 interviews get clips at launch, or only a curated subset?
- Does PPL want the curated layer to link back per clip, or per interview only?
