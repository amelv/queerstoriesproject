# Queer StoRIes Project

Static oral-history site for queer Rhode Islanders, currently hosted at
[queerstoriesproject.neocities.org](https://queerstoriesproject.neocities.org).

## Status (2026-11-24)

Dormant since the 2022 build. The collection is real; the site has drifted. There is no
build step and no git history yet. `queerstoriesproject.org` was bought today but still
points at a parking page; DNS and HTTPS are not set up. The January 2026 work uploaded all
31 images to Neocities, but the pages still hotlink PPL, so the mirror is not wired in.
There is no local audio or transcript copy.

Read the revival docs before editing anything:

- [`docs/AUDIT-2026-11-24.md`](docs/AUDIT-2026-11-24.md) — what is broken and why.
- [`docs/PLAN-2026-11-24.md`](docs/PLAN-2026-11-24.md) — the static-site plan, content
  model, phase list, and archival constraints. The stack is still open.
- [`docs/STACK-OPTIONS-2026-11-24.md`](docs/STACK-OPTIONS-2026-11-24.md) — CMS/SSG/
  newsletter options, including Ghost, CollectionBuilder, Omeka, and Sveltia.
- [`docs/HEAR-MODEL-2026-11-24.md`](docs/HEAR-MODEL-2026-11-24.md) — the Still Surviving
  clip library, reverse-engineered, and how to adapt it.
- [`docs/QUESTIONS-2026-11-24.md`](docs/QUESTIONS-2026-11-24.md) — what to ask Virginia
  and which decisions are still open.
- [`docs/README.md`](docs/README.md) — reading order and what was verified.

## Current structure

```
index.html            home
archive.html          archive shell; cards come from metadata.json via search.js
about.html            404/contact/volunteer links are partly dead
interview/*.html      one hand-written page per narrator
metadata.json         archive data used by search.js
search.js             jQuery search/filter
style.css             all styles
images/               31 local images (all uploaded live, mostly unreferenced)
assets/vendor/        MediaElement.js
fonts/                local fonts (currently unused)
pages/archive/        stale older archive page
scripts/gallery.js    unused
```

## Preview locally

No server-side code. From this directory:

```sh
python3 -m http.server 8000
```

Then open <http://localhost:8000/>. Note that `/archive` (extensionless) does not resolve
with Python's server; use `/archive.html` locally.

## Before changing content

- Read the audit. The archive data is inconsistent; do not trust `metadata.json` alone.
- Do not change a narrator's slug without a redirect.
- Audio, images, and most transcripts are still hotlinked from Providence Public Library.
  The local portraits are uploaded but unwired; do not link them or mirror audio until
  PPL's permission is confirmed in writing.
- Do not label a PNG or MP3 as a PDF transcript.
- Neocities free blocks MP3, but even Supporter caps files at 100 MB; 11 of 28 interviews
  are larger. Plan on Internet Archive for audio. A custom domain still needs Supporter
  ($5/mo). The host decision is separate and still open.

## Next step

Phase 0 in the plan: git, domain/DNS/account decisions, fix the wrong-person/dead-link
issues, correct the transcript labels, and make contact work. Then a small prototype
bake-off, with the output model (static, dynamic, managed, or hybrid) still open.
