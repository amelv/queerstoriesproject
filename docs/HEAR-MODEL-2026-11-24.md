# Reverse-engineering I'm Still Surviving `/hear` (2026-11-24)

Public-page analysis only. This is a description of how the site works, not a copy of its
code or content. The site is a Webflow shell with custom JavaScript and a JSON data file
served from GitHub Pages.

## What it actually is

`stillsurviving.net/hear` is not a set of full interview pages with audio attached. It is
a **clip library**:

- **39 narrators**
- **311 unique short audio clips**
- **32 themes**
- **5 curated “collections”** (questions that combine 5 themes each)
- Each clip averages **529 characters** of transcript text and **2.65 themes**
- Sample clips are **4–11 seconds**; one 11-second clip is 160 KB

The clip, not the interview, is the unit of the experience. That is why the audio, text,
and tags fit together so cleanly.

The model is output-agnostic: it can be a static JSON file, a CMS collection, or an API.
The important part is the clip schema and the curation, not the framework.

## The pieces

| Piece | What it does |
|---|---|
| Webflow page | Layout, nav, intro copy, empty player shell |
| `script.js` | Fetches data, builds the theme picker, reads `?<index>` to play a curated collection |
| `player.js` | Builds the playlist, sets the `<audio>` source, shows transcript text, handles next/related/progress |
| `data.json` | All themes and clips (about 953 KB) |
| `audio/*.mp3` | Short clip files on GitHub Pages |
| `style.css` / `player.css` | The player and theme-picker styling |

The scripts and data are hosted at `antitheos.github.io/TellMeAStory/...`, not inside
Webflow. The Webflow page is mostly a shell. That is a useful pattern: a friendly page
builder for layout, a static data app for the interactive part.

## The data model

`data.json` is an object keyed by theme. Each theme has a `text` and a `list` of clips:

```json
{
  "healing": {
    "text": "Healing",
    "list": [
      {
        "subject": "Redell",
        "city": "Brooklyn",
        "key": "BroRed1",
        "row": 1,
        "audio": "audio/brored1.mp3",
        "extract": "I grew up in Harlem, Lincoln Projects ...",
        "image": "",
        "themes": [
          { "text": "I grew up (in)...", "key": "i grew up (in)..." },
          { "text": "Addiction & Recovery", "key": "addiction & recovery" },
          { "text": "Migrations", "key": "migrations" },
          { "text": "Trauma", "key": "trauma" },
          { "text": "In the streets", "key": "in the streets" },
          { "text": "Families", "key": "families" }
        ]
      }
    ]
  }
}
```

The same clip appears under every theme it belongs to. There is no separate “tag” table;
the themes array on the clip and the theme keys in the object are the two directions of
the same many-to-many relationship.

### What each field means

- `subject` — narrator’s display name.
- `city` — Brooklyn / Chicago / NC; used as a second facet.
- `key` — unique clip id (also the audio filename stem).
- `row` — position in the source transcript; used for ordering.
- `audio` — relative path to the clip.
- `extract` — the transcript text for this clip.
- `image` — unused in the current data; visual material lives in the separate Visual
  Archives.
- `themes` — every theme this clip belongs to.

There are no start/end timestamps in the data because **the clip is already cut**. The
transcript text is the text of the clip, not a timed caption track. That is the key
simplification: no word-level alignment, no sync engine, no WebVTT.

## How the interaction works

1. The theme picker lists all 32 themes.
2. Choosing a theme plays all clips tagged with that theme.
3. A curated collection combines five themes into a bigger question, e.g. “How does
   family matter in the history of HIV/AIDS?” It filters clips that match all five themes.
4. The player shows the transcript excerpt for the current clip, the narrator’s name and
   city, and a progress bar.
5. When a clip ends, the next clip in the queue plays automatically.
6. At the end, “related themes” are computed from the themes shared by the clips just
   played; choosing one starts a new queue.
7. A “Tell me about…” prompt and a random-theme button offer low-effort entry.
8. A query parameter (`?3`) lets a curated collection be linked directly.

The “related” logic is simple and effective: find themes shared by the current queue,
show them as next paths. It is a graph walk over tags, not a recommendation model.

## Why it works

- **Small units.** A 10–40 second clip is easy to try. A 90-minute interview is not.
- **Text next to audio.** The transcript excerpt is the clip. Accessibility and
  comprehension come for free.
- **Tags are curated, not an afterthought.** 32 themes, 2.65 per clip, 5 collections.
  Someone made editorial choices.
- **Curation is a first-class page.** The five questions are the “chapters” of the audio
  experience.
- **No backend.** A JSON file and MP3s. It can be hosted anywhere.
- **The full interviews live elsewhere.** The clip library is a public face, not the
  preservation master.

## How to adapt this to Queer StoRIes

### The content unit

Create short excerpts from the 28 interviews:

- 3–6 clips per interview at launch, 30–90 seconds each.
- 100–150 clips total is a strong first edition.
- Each clip needs: speaker, place, start/end in the master, audio file, transcript text,
  themes, and rights/credit.
- Full interviews stay at PPL (and optionally a preservation copy on Internet Archive).
  The clip library is a derivative, not a replacement.

### Suggested schema

Use one CSV or one Markdown file per clip. CSV is easier for bulk editing; Markdown is
easier for a Git CMS.

```csv
clip_id,interview_slug,speaker,place,start,end,audio,transcript,themes,collection,order,content_note,rights
brian-01,brian-belovitch,Brian Belovitch,Providence,00:12:30,00:13:15,audio/clips/brian-01.mp3,"I came out...",drag;hiv-aids;nightlife,pride-and-performance,1,,
```

- `themes` is semicolon-separated and uses a controlled vocabulary.
- `collection` is optional; a clip can appear in more than one curated path via its themes.
- `start`/`end` are for generating the clip, not for the public page.
- `transcript` is the verified text of the clip. Do not publish raw ASR without review.
- `rights` carries the PPL/narrator credit line for that clip.

### Build pipeline

1. Keep a master audio file per interview (PPL URL or local preservation copy).
2. Put the start/end in the CSV.
3. A small script cuts clips with `ffmpeg`:

   ```sh
   ffmpeg -ss "$start" -to "$end" -i "$master" \
     -codec:a libmp3lame -b:a 96k -af loudnorm \
     "audio/clips/$clip_id.mp3"
   ```

4. A build step groups clips by theme into `clips.json` and generates theme/collection
   pages.
5. The Hear page loads `clips.json` and plays the queue. Core theme pages and transcript
   text should also exist as static HTML so the content is readable without JS.
6. Verify each clip’s transcript by ear or against the transcript; note “excerpt” and the
   full-interview link.

### The Hear page

- Theme picker and 4–6 curated questions (“Start here”).
- Play/pause, progress, next, previous, volume; no autoplay on load.
- Transcript panel beside the audio; speaker and place; a link to the full interview.
- “Related themes” and “Continue listening” from shared themes.
- Deep links: `/hear?theme=drag` and `/hear/<clip-id>`; each clip should have a stable URL.
- Content note near the top, not buried in About.
- Mobile: transcript below the player, large tap targets, no hover-only controls.

### Themes for QSP (draft)

Keep it to 10–16 themes, not 159 tags:

- Pride & civil rights
- Drag & performance
- HIV/AIDS & survival
- Art & making
- Health & care
- Faith & belonging
- Bars & nightlife
- Chosen family
- Coming out
- Work & class
- Race & racism
- Migration & belonging
- Gender & transition
- Disability & neurodivergence
- Aging & elders
- Beyond Providence

Each clip gets 1–4 themes. Curated questions can combine 4–5, e.g. “How did people build
community before marriage equality?”, “What did care look like during AIDS?”, “How does
drag hold a family together?”

### Effort

- 20–30 clips: 10–15 hours of listening/cutting/transcript checking, 8–12 hours of page
  and player work.
- 100+ clips: a student worker or a paid editorial pass; the code does not change much.
- The expensive part is **curation and rights**, not software.

## Hosting the clips

Because clips are short, the hosting problem mostly disappears:

- Each clip is well under 100 MB; Neocities Supporter can host the clips (not the full
  interviews).
- Codeberg Pages can host them if the repo stays small; check repo limits.
- Internet Archive is the best preservation copy and can serve direct MP3s.
- SoundCloud is optional for reach, not preservation: compression, ads on free listening,
  API/ToS changes, and no archival guarantee. Use it as a mirror, never the master.
- Keep a local/NAS master, an Internet Archive copy, and PPL as the authoritative record.
  Put SHA-256 checksums and a file manifest in the repo. That is a 3-2-1 backup.

## What not to copy

- Webflow + jQuery + a single 953 KB JSON is fine at 311 clips, but it is not a model of
  maintainability. Build the same experience with a static generator and vanilla JS.
- No deep links to individual clips in the original; add them.
- No content warning on the Hear page itself; put one there.
- Random-only discovery is a fallback, not the main path. Curation first.
- Don’t cut excerpts without narrator consent and editorial review; an excerpt can change
  what someone meant.

## The strategic point

This model is the answer to the “audio linked to text and tags” goal:

- It does not require full transcripts or word-level timestamps.
- It does not require mirroring 2.3 GB of full audio.
- It makes the archive feel alive and curated without a database.
- It creates a natural place for student workers: listen, clip, transcribe, tag, review.

It also gives the project a much better grant story: “we produced a curated, accessible
clip library from the collection, with transcripts and thematic paths,” not “we rebuilt a
website.”

## Rights checklist for clips

Get written permission for:

- making excerpts/derivatives from the full recordings;
- hosting the clips on the project site and Internet Archive;
- displaying transcript text for the excerpts;
- using portraits and names;
- downloading vs streaming;
- credit wording and takedown process;
- narrator review of excerpts, if they want it.

Re-confirm with PPL and the narrators. “We had permission back in the day” is a good start,
not a license for a new use.
