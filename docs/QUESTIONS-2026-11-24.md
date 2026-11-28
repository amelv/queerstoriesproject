# Questions to resolve — Queer StoRIes revival (2026-11-24)

Three sets: questions for Dr. Virginia Thomas, open decisions for Alexa, and safe defaults so
Phase 0 can proceed before anyone answers.

**No stack, output, or host decision is recorded here.** The build model, CMS, host,
newsletter tool, and maintenance arrangement remain open until the prototypes and the
questions below are answered.

Do not send all of this as one wall of questions. Use the short email at the end, then
ask the rest in a call or a shared doc.

## Ask Virginia first (blocking for anything beyond fixes)

### Access, ownership, and hosting

1. **Who owns the Neocities account, and who pays for it?** Do you have the password,
   recovery email, and any two-factor method? Is there a project email that outlives
   individual students?
   *Why:* a revival that cannot publish is not a revival. This is the first practical
   blocker. The site is on a free account; a custom domain needs Neocities Supporter
   ($5/month). Audio cannot be fully mirrored on Neocities anyway: every file is capped at
   100 MB and 11 of 28 interviews are larger, so audio goes to Internet Archive. Since
   September 2026, Neocities can transfer a child site to another Supporter account, but
   splitting a main site into its own account is still on their TODO. We may need to move
   the files rather than transfer the site. Would you rather stay on Neocities or move to
   Codeberg Pages (nonprofit, free) with the domain?
2. **`queerstoriesproject.org` was bought on 2026-11-24. Who is the registrant, where is
   it registered, and who controls DNS and renewal?** Public registration data shows
   Porkbun, registered today, expiring 2027-11-24, still on Porkbun's parking
   nameservers. It has no HTTPS. Is `queerstoriesproject.com` also wanted, or is `.org`
   enough?
   *Why:* the domain is now the stable address. We need registrar/DNS access to point it
   at the host and to set up project email.
3. **Who should be able to update the site after this project?** You, a student worker,
   a Providence College group, or a developer on call?
   *Why:* determines whether we need local build commands, a GitHub Action, or a
   browser CMS. Changes the cost a lot.
4. **Is there any budget or grant line for the site** (developer time, domain, Neocities
   Supporter, audio mirror, transcription, training), or is this volunteer / in-kind for
   now?
   *Why:* scopes the rebuild and whether we write it into a LORI/RI Humanities/RIF
   application. The domain is bought; the recurring cost is small but needs an owner.

### Rights, PPL, and consent

5. **What is the current agreement with Providence Public Library about the website?**
   May this site serve the portraits, audio, and transcripts from its own host, and may we
   cut and publish short excerpts for a curated “Hear” page, or only link to the PPL
   collection?
   *Why:* all 31 portraits are already uploaded to Neocities but every page still points
   at PPL; audio and transcripts are PPL-only. We need a written answer before wiring the
   mirror, cutting excerpts, or uploading preservation copies. This is fragile and
   potentially a rights problem as it stands.
6. **Which rights statement and credit line should appear on every interview page?**
   (e.g. "Audio and images courtesy of Providence Public Library, RI LGBTQ+ Community
   Archives. Copyright PPL.") Is there a preferred wording from PPL?
7. **Do narrators' consent forms cover a public website, streaming, downloadable audio,
   portraits, transcripts, and short excerpts?** Are there any narrators who asked to be
   unlisted, use a different name, restrict a topic, or review excerpts before they go
   public?
   *Why:* an oral history site is not only a copyright question; it is a consent
   question. This needs to be explicit before we feature, excerpt, or promote anyone.
8. **How should people be named?** Please confirm the display names and pronouns for:
   - Anthony Maselli (the file is misspelled "Meselli")
   - Vilet Labossier (the file is misspelled "Vliet")
   - Julian Vargas / Ally P Sha
   - Jeff Gaudor / Kira Stone
   - Sherenté Harris
   *Why:* names are the one thing we must not get wrong. The current data already
   disagrees with itself in places.

### Content and transcripts

9. **What is the current, complete list of interviews?** The site has 28 records; PPL's
   finding aid and the 2021 grant suggest different counts. Are there interviews after
   2020 that are not on PPL? Are all 28 public?
10. **Which transcripts actually exist as text or PDF?** The current site labels 21 links
    as "Download Transcript (PDF)" but they are PNG thumbnails or MP3 files. Do you have
    the PDFs, Word files, or text? If not, can PPL supply them?
    *Why:* transcripts are the biggest accessibility win and the basis for search and
    "read while you listen". Without them, we should link to PPL honestly instead of
    pretending.
11. **May we display full transcripts on this site, or only link to PPL?** If yes, may we
    correct OCR/transcription errors, and who approves corrections?
12. **May we use short audio excerpts** (30–60 seconds) on a curated "Listen" page, or
    only full interviews?
13. **Are there interviews or topics that need a content note?** Still Surviving has a
    "Difficult Content" statement. This collection includes HIV/AIDS, racism,
    transphobia, substance use, child abuse, and police violence. What wording do you
    want, and should any interview carry a stronger note?
14. **What should the site call itself?** "Queer StoRIes Project" with the capital RI is
    intentional; confirm we keep that styling everywhere (titles, alt text, social
    cards).

### Curation and editorial

15. **Which four to six themes would you actually stand behind?** The plan has a draft
    list. You are the curator; we should not publish a theme you would not defend.
16. **Who writes the short intros and pull quotes** for themes and the home page? Can a
    student worker do a first draft for your approval?
17. **Which story should be featured first on the home page, and why?** One narrator,
    one quote, one reason to press play.
18. **Is the project active right now?** Is the Providence College IEC/zine continuing,
    and should the site show updates, events, or student work? Or is this phase purely
    "make the archive usable"?
19. **What is the one action you want a visitor to take?** Listen to a story, nominate a
    narrator, volunteer, bring the archive into a classroom, or contact you?
    *Why:* the home page can only have one primary action.

### Design and access

20. **Is the current zine/cassette look intentional and worth keeping?** The plan assumes
    yes: keep the identity, fix readability. If you want a more polished editorial look
    like Still Surviving, say so now, because it changes the design work.
21. **Who is the audience** — Rhode Islanders, students, researchers, queer young
    people, funders, all of the above? Which one first?
22. **Do you need Spanish or bilingual content, large-print versions, or other access
    features?** Any community partners who should be credited or consulted?
23. **Do you want analytics?** If yes, one option is a privacy-friendly counter
    (GoatCounter/Plausible), not Google Analytics. If no, we ship with none.
24. **Who monitors nominations and volunteer messages, and how quickly should people
    expect a reply?** Is there a student worker or a shared inbox, or does it fall to you?
    *Why:* a form that nobody answers is worse than no form.

### Forms, people, and the August 2025 list

25. **What project email should receive contact, feedback, and volunteer messages?**
    May we set up `hello@queerstoriesproject.org` (or similar) forwarding to you and/or a
    student worker? Who reads it, and how often?
26. **What should the volunteer application ask for?** Suggested: name, email, roles
    (interviewing, transcribing, research, design, events, social), availability,
    accessibility needs, and consent to be contacted. Who reviews applications?
27. **What feedback categories should the contact form offer?** (story correction,
    nomination, volunteering, press/research, accessibility, other) Where should each
    go?
28. **Who should appear on a People/credits page?** Narrators, interviewers, student
    workers, project team, PPL staff/advisory board, funders, website credits? Please
    give the preferred names, roles, and order.
29. **Do you have the original cassette/logo artwork for a proper favicon and social
    card?** The current `star.ico` is a generic star, not the project mark.
30. **Do you approve the draft tag/theme list** (Pride & civil rights, drag & performance,
    HIV/AIDS & survival, art & making, health & care, faith & belonging, bars & chosen
    family, beyond Providence), or should some be merged, renamed, or dropped?
31. **May we cut 30–90 second excerpts from the interviews** for a curated “Hear” page,
    and may those clips live on the project site and Internet Archive? Should narrators
    review their excerpts before publication?
    *Why:* the Still Surviving-style experience depends on clips, not full interviews.
    Excerpting changes context, so it needs explicit permission and a review path.
32. **Who will listen to, cut, transcribe, and tag the clips?** A student worker, you, or a
    contractor? How many clips per interview feels respectful and useful?
33. **Do you want a news/newsletter subdomain** (e.g. `news.queerstoriesproject.org`)? Who
    writes it, how often, and would you accept Ghost as the tool? Or is a static updates
    page enough?
    *Why:* Ghost is one of the most staff-friendly open-source publishing tools, but it is
    a second system and only worth it if someone will post.
34. **Should the project aim for an Endings-style final state** — static, no database,
    documented, deposited with PPL or Internet Archive — or is a dynamic CMS acceptable
    indefinitely? If dynamic, who maintains it after the grant/person leaves?
35. **Is the goal a public archive/exhibit, or a community hub** with events, a directory,
    and news? The second is a different product with ongoing labor; the first is what the
    current collection supports.
36. **Is static output a requirement, a preference, or just the current state?** Would a
    dynamic CMS be acceptable if hosting, updates, and backups are covered by a managed
    service or a support contract?
37. **Who is the named maintenance owner after launch**, and how many hours per month can
    they give? Is a small support contract (2–4 hours/month) or a managed host an option?
38. **What backup and restore standard do you want?** Who tests a restore, where are the
    masters (PPL, Internet Archive, local/NAS), and how often is fixity checked?
39. **Would you rather pay for managed hosting** (Ghost Pro, Omeka host, WordPress.com) or
    keep a self-hosted system with a maintainer? Both are legitimate; they fail
    differently.
40. **Is a hybrid acceptable** — static archive plus a dynamic news/newsletter subdomain —
    or do you want one system for everything, even if that means a database CMS?

## Decisions for Alexa (open)

No stack, output, or host decision is recorded here. These are the questions to answer
after the prototypes, not choices already made.

1. **Scope for this pass:** Phase 0 only (fix what is broken), or Phase 0 + a prototype
   bake-off? Phase 2 needs Virginia's curation.
2. **Editing surface:** Sveltia CMS (browser, Git account, Codeberg/GitHub), Pages CMS
   (GitHub-only, no Git account for collaborators), Publii (desktop, one editor), or CSV +
   a developer. This is the main open question; do not pick before the editor test.
3. **Hosting:** Neocities Supporter ($5/mo for the custom domain; audio still goes to
   Internet Archive), Codeberg Pages (free, nonprofit, Git-native), Cloudflare/GitHub
   (corporate), or something else. Trade-offs only; no choice yet. The domain makes any
   host reversible.
4. **Do we mirror PPL assets?** Blocked on written permission. The 31 portraits are
   already uploaded but unwired; wire them only after permission. Full audio is ~2.3 GB
   with 11 files over 100 MB, so Neocities/Cloudflare/GitHub cannot hold it; Internet
   Archive is one practical host, and any host without the cap is an option. Curated clips
   are small enough for the site host. Until then, keep hotlinks, add credit, and make the
   validator report broken links.
5. **Build tool:** Eleventy + Sveltia, Astro, CollectionBuilder/OHD, Omeka S, Publii, or a
   dependency-free build. Each is in `STACK-OPTIONS-2026-11-24.md`; no choice yet.
6. **Is generated `site/` committed to git?** Open. Committing it helps archival but makes
   diffs noisy; a dated release archive is the alternative.
7. **Do we keep the old `metadata.json` URL** for compatibility, or replace it with
   `search-index.json`? Open; can be decided when the content model is built.
8. **What is the time budget and deadline?** Is this a paid revival, a case study, a
   grant line, or weekend work? The phase estimates are 10–16h, 20–30h, 15–25h, 4–6h.
9. **Who pays for the domain and any host/newsletter subscription, and whose card/account
   owns them?** The project should own these, not a personal account that outlives the
   relationship.
10. **Do you want the outreach email sent now, or after Phase 0 gives you something
    concrete to show?** A short note now, mentioning the domain, then a fixed archive in
    the call is one option.
11. **Output model:** static, dynamic self-hosted, managed dynamic, or hybrid. Open. It
    depends on the editor, maintenance owner, and budget more than on the content.
12. **Maintenance owner and budget:** who does the monthly work, and is there money for a
    support contract or managed host? Open.
13. **Backup standard:** who owns the masters, where the offsite copies live, who tests a
    restore, and how often. Open, but required for every model.

## Defaults if nobody answers

These let Phase 0 proceed without choosing a stack:

- **No stack, output, or host decision.** Fix the data, links, forms, and domain
  ownership first. The existing site can be patched without committing to Eleventy,
  CollectionBuilder, Omeka, Ghost, a database, or a host.

- **Domain:** it is bought; do not point DNS or promise it as live until the host and
  account ownership are settled. Once settled, make it canonical and redirect the
  Neocities address.
- **Mirror:** do **not** wire the already-uploaded portraits or upload audio/transcripts
  until PPL permission is in writing. Keep the current hotlinks, add a visible PPL credit
  and a "source: PPL" link, and flag the rights question.
- **Hosting:** do not commit to a host yet. If the current site must stay live, leave it
  on the existing Neocities site; do not point the new domain until the host and account
  ownership are agreed. Audio is not part of this decision; full files go to Internet
  Archive eventually because of the 100 MB cap.
- Do **not** create new theme pages or feature anyone. Fix the archive only.
- Contact: use a plain `mailto:` to the project's real address, or a temporary
  Tally/Google Form, clearly marked "pilot"; do not ship `example.com`.
- Naming: use the spellings already used on the PPL item pages, not the filenames.
  Hide the Julian/Vanessa rows if the record cannot be verified rather than showing the
  wrong person.
- Transcripts: link to the PPL item page for anything that is not a real PDF. Label it
  "View at PPL", not "Download Transcript (PDF)".
- Design: keep the current palette and type; change only contrast, focus, mobile layout,
  and the favicon in Phase 0/1.
- Accounts: keep the current owner until a transfer or new account is agreed, but write
  down the recovery path now.

## Short email to Virginia (draft)

Subject: Queer StoRIes site — a small revival, and three questions

> Hi Dr. Thomas,
>
> I built the Queer StoRIes site in 2022 and it is still up, but it has drifted: two
> story cards lead to missing pages, most "transcript" links are not PDFs, and the
> archive is invisible without JavaScript. I would like to fix it and make it easier for
> you or a student to update without touching HTML. The good news is that
> queerstoriesproject.org is now bought, so we can make the domain the stable address.
>
> Before I change anything, three questions:
>
> 1. Who should own the Neocities account and pay for it? A custom domain needs
>    Neocities Supporter ($5/month), and I want the account in your name or a project
>    account, not mine. The audio itself will live on Internet Archive because some
>    interview files are too large for Neocities.
> 2. Does PPL permit the site to serve the audio, portraits, and transcripts itself, and
>    what credit/rights line should appear?
> 3. Which transcripts actually exist as PDFs or text, and may we display them?
>
> I can fix the broken links and the mislabeled transcripts first, at no cost, so you
> have something concrete to look at. After that I would like to show you a short plan
> for curated theme pages (Pride/civil rights, drag, HIV/AIDS, art) in the spirit of
> stillsurviving.net, while keeping the site static and archivable.
>
> Would a 30-minute call in the next couple of weeks work?
>
> Best,
> Alexa

Adjust the tone to your actual relationship; do not send the "at no cost" line if this
is a paid engagement.
