# Stack options — CMS, SSG, and hosting (2026-11-24)

Companion to `PLAN-2026-11-24.md` and `AUDIT-2026-11-24.md`. This is the “what should we
actually build on” conversation, not the immediate bug list.

**No stack, output, or host decision is recorded here.** This document compares options
and proposes a bake-off; it does not choose static, dynamic, Eleventy, Sveltia,
CollectionBuilder, Omeka, Ghost, or a host.

## The reframe

“CMS or static site generator” is mostly a false choice.

- An **SSG** turns content files into static HTML. It produces a durable archive, but it
  is one output model, not the only one.
- A **CMS** is the editing surface. It can write to files in Git or to a database.
- A **Git-based CMS** gives non-developers forms and media uploads while keeping static
  output, version history, and portability.
- A **dynamic CMS** (Ghost, Omeka, WordPress) gives staff an admin, forms, members, and
  server-side features, at the cost of hosting, updates, and backups.

For 28 interviews, a Git CMS + SSG is one plausible low-maintenance option. A managed
dynamic CMS is also plausible if staff need a familiar admin or transcript/newsletter
features and there is a maintainer or support contract. Both are on the table.

The host matters less than the maintenance model. With static output, the host is just a
file target. With a dynamic CMS, the host is part of the product and its backups/updates
matter. Pick it for culture, cost, and who will operate it — not architecture alone.

## The two-layer model (one pattern, not a rule)

There are two different jobs here, and one tool can do both but often at a cost:

| Job | Typical tool | Why |
|---|---|---|
| **Archive** — interviews, clips, transcripts, themes | SSG + Git CMS (or CollectionBuilder/OHD/Omeka if transcript-heavy) | Structured metadata, durable output, curated paths |
| **News / newsletter** — posts, updates, zine news, email | **Ghost** on a subdomain (managed or self-hosted) | Staff-friendly editor, members, email, RSS; does not touch the archive |

A static archive plus `news.queerstoriesproject.org` on Ghost is one possible hybrid. The
archive stays portable; staff get a familiar publishing screen for updates and email.
The two systems link to each other but do not share a database. This is an option, not a
decision.

## Ghost vs Strapi vs Omeka (they are not the same category)

- **Ghost** is an open-source publishing platform and newsletter. It gives staff a real
  editor, scheduled posts, email newsletters, members, themes, SEO, RSS. It is dynamic
  (Node + MySQL) but can be managed (Ghost Pro) so nobody patches a server. It is a
  candidate if “easy for staff to put posts on a subdomain” is the requirement.
- **Strapi** is a headless CMS/backend for developers. It gives you content APIs and an
  admin schema, but no public site, no newsletter, and no staff-friendly publishing
  workflow until someone builds the front end. It solves a different layer of the problem.
- **Omeka S** is a digital-collections platform. It gives you cataloging, metadata
  standards, resource templates, exhibits, and (with OHMS/Oral Archivist) transcript
  search/sync. It is a real archive back office, not a newsletter. It becomes relevant if
  the project turns into an institutional catalog; it is heavy for 28 interviews.
- **WordPress** does all three jobs, which is why people reach for it — and why it brings
  plugins, updates, security, and a database into a project whose main asset is that it
  needs no maintenance.

If “staff can post news and send an email without calling me” is the requirement, Ghost is
a strong candidate. Do not ask Strapi to be Ghost; do not ask Omeka to be a newsletter.
Those are different tools for different jobs.

## User-friendliness, ranked for this project

1. **Ghost** — for news/newsletter. Familiar editor, media, scheduling, email. Dynamic,
   but managed hosting removes the server work.
2. **Pages CMS** — for the archive, if the repo is on GitHub. Hosted editor; collaborators
   can be invited without a GitHub account; forms for fields; no preview/PR workflow.
3. **Sveltia CMS** — for the archive, if Codeberg/GitLab matters. Better UX than Decap,
   supports Codeberg, needs a Git account and OAuth setup. Still pre-1.0.
4. **Publii** — desktop app; very friendly, but one editor at a time and a blog/page model,
   not a structured interview catalog.
5. **Omeka S** — friendly for cataloging once configured, but the concepts (resource
   templates, items, media) are heavier than “add an interview.”
6. **CollectionBuilder/OHD** — CSV + GitHub; excellent for a DH project, not the easiest
   for a non-technical editor.
7. **Custom Node + CSV** — developer-only. Do not ask staff to use it.

The archive CMS and the news CMS can be different tools. That is normal.

## The Endings Project, and why it matters here

If “project endings stuff” means the Endings Project at the University of Victoria: it is
the best available argument for the static side of this plan. Its principles are data in
open formats, version control, relentless validation, complete documentation, static
products with no server scripting or database, periodic releases, persistent URLs, and a
deliberate handoff to a library/archive.

That does **not** forbid a dynamic editor during the active life of the project. It says
the archived product must be able to survive without it. Ghost or Omeka can be the working
editor; the archive should still export to plain files/HTML and be deposit-ready for PPL
or Internet Archive. The clip library, the CSV/Markdown source, and the generated site fit
Endings well. A live WordPress/Omeka database alone does not.

The practical version: **dynamic now, static deposit later** is a legitimate path, as long
as the export actually happens on a schedule and is tested. The failure mode is a dynamic
site that never produces its archival package.

## Maintenance and backups, by model

This is the part that decides whether any of it survives. The technology is secondary.

| Model | Routine work | Backup/recovery | If nobody is involved |
|---|---|---|---|
| Static + Git | Add content, build, publish, quarterly link check | Git remote + release artifact + yearly snapshot + IA; restore by rebuild | Still decays, but the site and data remain readable/portable |
| Static + Git CMS | Same, but editors use forms; someone still merges/builds if CI is not automatic | Same; CMS commits are in Git | Same, with a friendlier editing surface |
| Dynamic self-hosted | Updates, security, backups, staging, plugin/module upgrades | DB + media dumps offsite, tested restore, export to static/CSV | High risk; never choose without a named maintainer |
| Managed dynamic | Content, account ownership, export testing; host handles servers | Host backups + your own export; verify restore | Lower risk, but the vendor/account can still be lost |
| Hybrid | Two systems, two update paths, one recovery sheet | Both sets of backups; one owner | Only worth it if the two jobs are genuinely separate |

A small support contract (2–4 hours/month) can cover updates, backups, and link checks on
any model. If the project has a grant, that is a line item. If it does not, the static
option with an annual snapshot is the lowest-risk option, but still name a person.



## What the stack must do, whichever model wins

- Let Virginia or a student add an interview, portrait, tags, and a transcript without
  editing HTML.
- Keep a durable, exportable output. Plain HTML is one option; a dynamic CMS needs an
  export/backup path that is not “the database is the archive.”
- Keep the source in a portable form (Git, CSV/JSON, or an exportable database), not only
  in a live CMS.
- Support the zine design, not force a corporate template.
- Handle 28 interviews now, and maybe 100 later.
- Make audio clear and accessible, with transcripts where they exist.
- Have a named maintenance and backup owner. “Nobody” is not a maintenance model.
- Stay as cheap and boring as the editor needs allow.

## Shortlist

| Option | Type | Editor experience | Output | Transcript sync | Maintenance | Notes |
|---|---|---|---|---|---|---|
| **Eleventy/Astro + Sveltia CMS** | SSG + Git CMS | Browser forms, media, drafts | Static | Custom / via components | Low | A candidate if a browser editor is the priority |
| **CollectionBuilder + Oral History as Data** | SSG + CSV/DH framework | CSV + GitHub; less CMS-like | Static | **Built in** (coded transcripts) | Low–medium (Jekyll/Ruby) | A candidate if transcripts are the core |
| **Omeka S + Oral Archivist / OHMS** | Dynamic CMS + catalog | Real admin, review workflow | Dynamic | **Built in** (AI-assisted or OHMS) | High (PHP/MySQL, updates, backups) | A later-stage option if this becomes a catalog |
| **Publii** | Desktop static CMS | Visual desktop app | Static | No | Low | A fit for one desktop editor, not a team |
| **Custom Node + CSV** | SSG only | Spreadsheet + developer | Static | Custom | Low | Lean, but editing still hurts |
| **WordPress** | Dynamic CMS | Familiar admin | Dynamic | Plugins | High | Different trade-offs; not static. Ghost is news/newsletter, not an archive. |

## The options in detail

### 1. Eleventy or Astro + Sveltia CMS — one candidate

**What it is:** Eleventy (11ty) builds the site from Markdown/Nunjucks/Liquid. Sveltia CMS
is a static admin page at `/admin/` that edits the same Markdown files through a Git
provider. The CMS commits to the repo; CI builds and deploys the static site.

**Why it fits:**

- Non-devs get a real editor: collections, fields, image upload, drafts, preview.
- Content stays as one Markdown file per interview with YAML frontmatter — readable,
  diffable, archival.
- Sveltia supports GitHub, GitLab, and **Gitea/Forgejo, including Codeberg**. That makes
  an all-open-source, nonprofit stack possible.
- Framework-agnostic: works with Eleventy, Astro, Hugo, Jekyll, or plain HTML.
- The site can deploy to Neocities, Codeberg Pages, Cloudflare Pages, or anywhere static.
- No database, no public admin server to patch.

**Trade-offs:**

- Editors need a Git provider account and repo write access. Sveltia has no accounts of
  its own; permissions follow the repo.
- OAuth setup is the fiddly part. For Codeberg/Forgejo, Sveltia supports PKCE; for GitHub,
  you need a small OAuth client (the project provides a Cloudflare Worker).
- Sveltia is still pre-1.0 (v0.27x as of Nov 2026), MIT, with one primary maintainer.
  Pin the version; do not load the unpinned CDN script in production.
- A build pipeline is still required. That is the price of static output.

**Eleventy vs Astro:**

- **Eleventy** is content-first, simple, and produces almost no client JS by default.
  Better for a long-lived archive and a custom zine design.
- **Astro** is better if you want components, image optimization, and a modern JS
  ecosystem; it adds more framework surface.
- **Hugo** is fastest and a single binary, but its templating is less friendly for a
  designer/developer handoff.
- **Jekyll** only if you choose CollectionBuilder/OHD.

**Also worth knowing:**

- **Pages CMS** is the simplest hosted editor for GitHub-only repos; collaborators do not
  need GitHub accounts. No preview, no PR workflow, GitHub only. Good quick win, wrong
  fit for Codeberg.
- **Keystatic** is a strong typed CMS for Astro/Next; GitHub/local only, pre-1.0.
- **Decap CMS** is the mature predecessor to Sveltia; Sveltia is the better editor now.
- **TinaCMS** gives visual on-page editing but wants a Node backend or Tina Cloud; more
  moving parts and cost.

### 2. CollectionBuilder + Oral History as Data — the oral-history-first option

**What it is:** CollectionBuilder is an open-source, metadata-driven static framework from
the University of Idaho Library (IMLS/NEH funded). You edit a CSV, add objects, and it
builds browse/search, subjects, maps, timelines, and item pages with Jekyll. **Oral History
as Data (OHD)** is a CollectionBuilder “Built On” for coded oral history transcripts:
speaker IDs, thematic tags, timestamps, synchronized audio/video, and filtering.

**Why it is exciting:**

- It is purpose-built for exactly this: libraries, archives, oral history, metadata.
- **Idaho Queered** is an LGBTQ+ oral history collection built with CollectionBuilder/OHD;
  **Voices of Gay Rodeo** is another LGBTQ oral history project on OHD.
- **CB-Essay** adds long-form multimedia essays with collection items — the Still
  Surviving-style curated layer, but static.
- The metadata model is sane and exportable; the output is static and hostable anywhere.
- It has a real community, documentation, and grant-friendly provenance.

**Trade-offs:**

- The editor experience is a CSV plus GitHub, not a form-based CMS. Non-devs can edit a
  spreadsheet, but they still need a build/publish step.
- Jekyll/Ruby is another runtime to maintain; CollectionBuilder’s themes are academic,
  and making it look like the current zine site is real design/customization work.
- OHD’s killer features need **coded transcripts with timestamps**. You do not have those
  yet. Without transcripts, you are using a heavy framework for a plain catalog.
- It is less flexible for a fully custom design than Eleventy + a CMS.
- Codeberg support is possible via Forgejo Actions, but the ecosystem is GitHub-centric.

**When to choose it:** if transcript coding, synchronized playback, thematic filtering,
and “collection as data” are the heart of the project. Then the bake-off is worth it.

### 3. Omeka S + Oral Archivist / OHMS — the catalog-first option

**What it is:** Omeka S is an open-source web publishing platform for digital collections,
used widely by libraries and museums. It uses resource templates, Dublin Core/Linked Data,
and a real admin. **OHMS** (University of Kentucky) is the long-standing oral history
metadata synchronizer. A new **Oral Archivist** module (August 2026) adds AI-assisted
transcription with word-level timing, chapters, summaries, transcript review, search-to-
the-spoken-moment, and shareable citations.

**Why it fits:**

- A real CMS/catalog with metadata standards, roles, review queues, and transcript search.
- Best option if the site becomes an institutional archive rather than a public exhibit.
- PPL and university partners will recognize the stack.
- Oral Archivist’s “AI proposes, staff review” workflow is exactly how transcript work
  should be handled.

**Trade-offs:**

- Dynamic PHP/MySQL hosting, updates, backups, security, and a public admin login.
- Hosting cost (Reclaim or similar) and more setup than a static site.
- Theming it to the zine look is work; default Omeka themes are institutional.
- The AI transcription module needs review time and a clear provenance note.
- Overkill for 28 interviews unless transcripts and cataloging are the point.

**When to choose it:** if the project gets a grant for a real oral history platform, wants
transcript search/sync and a review workflow, and has someone to maintain a server. In that
case, the public site can still be a static front end over an Omeka API, but that is a
bigger project.

### 4. Publii — the desktop-only fallback

**What it is:** A free, open-source desktop CMS (Windows/macOS/Linux) that edits content
locally and publishes static files via SFTP, GitHub, GitLab, S3, or manual export. It has a
visual block editor, custom fields, and no server-side CMS.

**Why it fits:** truly non-dev, offline, no database, no admin panel to break into. It can
publish to Neocities via SFTP (Supporter) or to a Git host.

**Trade-offs:**

- It is a desktop app, not a multi-user browser CMS. Two editors = two local databases.
- It is blog/page-centric; custom post types do not exist. You can approximate an
  interview with custom fields and post templates, but it is not a clean catalog.
- The design is theme-based; matching the zine site is custom theme work.
- Collaboration and review are weak.

**When to choose it:** if Virginia is the only editor, wants a desktop app, and will not
use a browser CMS. It is not a fit for multi-editor collaboration.

### 5. Custom Node + CSV — the lean option

This was the earlier plan. It is the smallest possible build: one script, one CSV,
templates, generated HTML. It is durable and has almost no dependencies.

It is also the option that just failed the real test: editing is still a developer task.
Keep it as a fallback or as the build core under a CMS, but do not pretend it solves the
editor problem.

### 6. WordPress / Ghost — rejected

WordPress is the obvious choice and the wrong one here: database, plugins, security
updates, hosting, and a public admin for a 28-page archive. Ghost is better if the goal is
a blog/newsletter/membership business, but it is still dynamic and not an oral-history
catalog. Neither preserves the “no maintenance, still working” property you already have.

## Hosting options

| Host | Cost | Custom domain | Audio | Values / trade-off |
|---|---|---|---|---|
| **Neocities Supporter** | $5/mo | Yes | No: 100 MB/file cap; 11/28 files are bigger; use Internet Archive | Independent, queer-web community; small team; transfer limits |
| **Codeberg Pages** | Free | Yes | No: static; use Internet Archive | Nonprofit, open source, Git-native; newer Pages migration; less community |
| **Cloudflare Pages** | Free | Yes | 25 MiB/file; use Internet Archive | Corporate, robust, fast; values mismatch if that matters |
| **GitHub Pages** | Free | Yes | 1 GB site; use Internet Archive | Corporate, public repo; good CI/source mirror |
| **Internet Archive** | Free | Not a site host | **Best free audio/transcript mirror** | Nonprofit; strong preservation story; second account |

**Audio reality check:** 11 of 28 interview files are over 100 MB (largest 232 MB). That
rules out Neocities (100 MB/file), Cloudflare Pages (25 MiB/file), and GitHub Pages (1 GB
total). Internet Archive is the realistic free host for the **full interviews**. The site
should stream from IA and link to PPL as the authoritative record, not pretend the full
audio lives in the repo.

**But the clip model changes the hosting math.** The `/hear` experience in
`HEAR-MODEL-2026-11-24.md` uses 10–40 second excerpts, not full interviews. Those clips
are tiny (well under 100 MB) and can live on Neocities, Codeberg Pages, or Internet
Archive. So:

- Full interviews: PPL (authoritative) + Internet Archive (preservation copy).
- Curated clips: project host or Internet Archive; SoundCloud optional for reach.
- Never make SoundCloud the only copy. It is a streamer, not an archive: compression,
  ads on free listening, API/ToS changes, and no preservation guarantee.
- Keep a master on local/NAS, a copy on IA, and a checksum manifest in the repo. That is
  the 3-2-1 backup for audio.

## Possible combinations (illustrative, undecided)

These are ways the pieces could fit together. None is selected.

### A. Community-host combination

- Repo: Codeberg or GitHub.
- Edit: Sveltia CMS at `/admin/`.
- Build: Eleventy.
- Host: Neocities Supporter (custom domain, community).
- Audio/transcripts: Internet Archive.
- Cost: $5/mo + domain.

This keeps the public face on Neocities, gives non-devs a browser editor, and moves the
heavy audio off the host that cannot hold it.

### B. All-open-source combination

- Repo: Codeberg.
- Edit: Sveltia CMS (Codeberg backend).
- Build: Eleventy via Forgejo Actions.
- Host: Codeberg Pages (custom domain).
- Audio/transcripts: Internet Archive.
- Cost: domain only.

This is a values-aligned combination. It is slightly more setup (Codeberg OAuth + Pages)
and Codeberg Pages is a newer service. Neocities can remain a mirror if the community
matters.

### C. Oral-history-first combination

- Framework: CollectionBuilder-CSV + OHD (+ CB-Essay for themes).
- Repo/host: Codeberg Pages or GitHub Pages.
- Edit: CSV + GitHub; transcripts coded.
- Audio: Internet Archive.
- Cost: domain only.

Relevant if transcripts are coming and the synchronized/coded experience is the point.
Otherwise it is a heavier Jekyll site with an academic theme.

### D. Catalog-first combination

- Platform: Omeka S + Oral Archivist/OHMS on Reclaim or institutional hosting.
- Cost: ~$10–30/mo + setup.
- Relevant if the project becomes a real archive with cataloging, roles, transcript
  review, and institutional partners. It is a later-stage option for a 28-interview site.

### E. Archive + Ghost news

- Archive: A or B above.
- News/newsletter: Ghost on `news.queerstoriesproject.org` (Ghost Pro managed, or
  self-hosted).
- Cost: archive $0–5/mo + Ghost $9–25/mo managed, or ~$5–10/mo VPS self-hosted.
- Relevant if “staff can publish an update and send a newsletter without calling a
  developer” is a real requirement. Keep the archive and the newsroom separate.

Strapi is a different layer: it is a backend and does not give staff a post editor,
newsletter, or public site without more building.

### F. Managed dynamic all-in-one

- Platform: Ghost (news + simple pages), WordPress.com, or a hosted Omeka S.
- Host: the vendor’s managed service.
- Backups/export: vendor backups + a monthly export you own.
- Cost: ~$10–30/mo + setup.
- Relevant if staff want one familiar admin and nobody wants to run a server. The trade-off
  is recurring cost, vendor dependence, and a weaker static/archival story unless the
  export is real.

### G. Dynamic now, static deposit later

- Live system: a CMS (Omeka, Ghost, WordPress) that staff actually use.
- Preservation: scheduled export of records/media/HTML + WARC/CSV to PPL and Internet
  Archive; a tested restore.
- Relevant if the editor experience matters more than a fully static site, but the project
  still wants an Endings-compatible archive. The risk is that “later” never happens; put it
  on a calendar and fund it.

## The bake-off (one week, before committing)

Do not choose from a document. Build the same three interviews in two stacks and let
Virginia or a student try to add a fourth.

**Sample set:**

1. A straightforward interview (e.g. Brian Belovitch).
2. A drag/persona interview with careful naming (e.g. Julian Vargas / Ally P Sha).
3. A two-spirit/Indigenous interview with a content note (e.g. Sherenté Harris).

**Build:**

- A: Eleventy + Sveltia CMS, deployed to Codeberg Pages or Neocities.
- B: CollectionBuilder-CSV + OHD, deployed to Codeberg Pages or GitHub Pages.
- C (optional): an Omeka S or managed Ghost/WordPress demo, if a familiar staff admin is
  the priority. Test the export/backup path, not just the editor.

**Test tasks:**

- Add a new interview with a portrait, audio URL, tags, and transcript link.
- Fix a misspelled name.
- Create a theme/collection page.
- Preview and publish.
- Break something, then restore it from Git.

**Score:** time to add an interview, number of errors, design control, transcript support,
build/deploy friction, monthly cost, and “would Virginia do this alone?”

Then commit. The losing prototype is not wasted; it clarifies the content model.

## Cool open-source pieces worth borrowing, even if not the platform

- **Pagefind** — static full-text search; Rust, no server, builds an index from HTML.
- **Wavesurfer.js** — audio waveform and region/annotation UI; good for “read while you
  listen” if you build custom.
- **Whisper / WhisperX / Aeneas** — open-source transcription and forced alignment if you
  need timestamps for transcripts. Always review the output; never publish raw ASR as a
  community transcript.
- **IIIF / Mirador / Universal Viewer** — if you ever add deep-zoom images, ephemera, or
  zine pages.
- **ArchiveBox / Conifer / WARC tools** — snapshot PPL pages and the site itself; pair with
  yearly `wget --mirror`.
- **Mukurtu CMS** — community-controlled cultural heritage with cultural protocols and
  access levels. Worth knowing if Indigenous/two-spirit material needs community-defined
  access; probably heavier than this project needs, and should be led with the community,
  not adopted unilaterally.
- **Scalar** — open-source multimedia scholarly narratives; a dynamic alternative to
  CB-Essay for curated themes. CB-Essay is static and likely a better fit here.
- **Wax** — minimal IIIF exhibits; only if visual exhibits become central.

## A sequence that does not choose a stack yet

1. **Fix the existing site’s wrong-person/dead-link/transcript bugs now.** They are
   independent of the platform.
2. **Define the content model once**: interview, clips, themes, people, rights, PPL link,
   transcript fields. Keep it tool-neutral so any option can use it.
3. **Build two tiny prototypes, not one**: Eleventy + Sveltia and CollectionBuilder/OHD.
   Use the same three interviews. Let Virginia or a student try to add a fourth. Do not
   choose before the test.
4. **Prototype the Hear clip library** from `HEAR-MODEL-2026-11-24.md` with 10–20 clips.
   This is the feature that makes the archive feel alive, and it changes the audio hosting
   problem into a small-file problem.
5. **Treat Ghost as a separate question**: only if staff will actually post news. It does
   not decide the archive stack.
6. **Choose the host last**, on culture and cost. Full interviews go to Internet Archive;
   clips can live with the site.
7. **Avoid building a custom CMS** unless the prototypes show that Sveltia/Pages and
   CollectionBuilder both fail the editor test. The build tool is still open.

## Open questions

1. Who edits after Alexa: Virginia, a student worker, both, or a developer on call?
2. Are transcripts coming as text/PDF, or only audio? This decides whether OHD/Omeka is
   worth considering.
3. Is the goal a **public archive/exhibit**, or a **community hub** with events, a
   directory, and news? The second is a different product with ongoing labor.
4. Does the project want a browser CMS (Sveltia/Pages) or a desktop app (Publii)?
5. Is Codeberg acceptable for the repo/host, or does the editor need GitHub?
6. Who pays for the domain and, if Neocities, Supporter?
7. How much design control matters? If the answer is “a lot,” Eleventy + custom templates
   beats CollectionBuilder’s academic theme.
8. Is there a grant line for the build, transcripts, and training, or is this volunteer?
9. Who will write and send the newsletter, and how often? If nobody, skip Ghost.
10. Who will listen to, cut, transcribe, and tag the clips? This is the real cost of the
    Hear experience.
11. Do narrators want to review excerpts before publication? Build that into the workflow.
12. Is the goal Endings-compliant (static, no database, archivable) or “whatever is easiest
    for staff now”? The answer decides how much dynamic tooling is acceptable.
