# Starter Pack

The launch kit for NYC Organic Library's daily-tip email. Every draft here is
assembled from the fact bank (`../fact-bank/facts.yaml`), the idea bank
(`../ideas/ideas.yaml`), and the source registry (`../sources/sources.yaml`) using the
rules in `../INCORPORATION_DOCTRINE.md`.

> **Placeholders, not promises.** No launch date has been confirmed and no mailing
> backend is connected. All dates, issue IDs, and the planned January 4, 2027 launch
> are placeholders. The site's signup form is front-end only (`mailto:` placeholder).
> Do not send or schedule anything from this pack until those are replaced and
> `06-pre-send-checklist.md` is complete.

## What is in the pack

| File | What it is | Use it when |
| --- | --- | --- |
| `00-welcome-sequence.md` | Four pre-opening welcome emails (Day 0, 2, 4, 7) with subject/preheader, copy, footer, and internal traces | Connecting a new subscriber to the launch list before Issue 1 |
| `01-issue-template.md` | The reusable daily-issue skeleton and internal-trace schema | Drafting any new issue |
| `02-sample-issue.md` | Fully drafted first issue (`2027-01-04--rinse-dont-soak`) with claim map and editorial notes | Seeing the template filled; first issue draft |
| `03-voice-and-safety.md` | Voice guide, word watch, health-claims safety, standing footer, reply prompts, accessibility | Every draft; review before send |
| `04-launch-calendar-14d.md` | Placeholder 10-issue calendar (Mon Jan 4–Fri Jan 15, 2027), backlog, exclusions, recheck rules | Planning sends after launch date confirmation |
| `05-subject-and-cta-bank.md` | Subject lines, preheaders, link CTAs, and reply prompts tied to idea IDs | Writing subject lines and CTAs |
| `06-pre-send-checklist.md` | Sign-off checklist from gating through post-send bookkeeping | Before **every** send |

## The launch month at a glance (all dates placeholders)

- **Cadence:** one issue on each weekday, Monday–Friday.
- **Placeholder window:** Monday, January 4 – Friday, January 15, 2027 (10 issues;
  weekends skipped; MLK Day is January 18, after the window).
- **Format:** one tip-led idea (`daily-tip`, `how-to`, or `myth-check`) + one NYC
  thing idea (`market-guide`, `spot-guide`, or `event-roundup`), 250–400 words.
- **Ready ideas:** 34 ready, 6 developing, 4 seed in `ideas/ideas.yaml` after batch
  `2026-12-26-02`. The calendar uses 20 of the 34 ready ideas; the remaining 14 sit in
  the backlog in `04-launch-calendar-14d.md` (including new I-0038–I-0044).
- **Facts behind the pack:** 55 fact cards (41 ready, 14 vetted) and 71 sources
  (59 vetted, 12 captured guides/leads; 8 of the captured sources are TikTok Tier D
  discovery leads). Verified by `python3 scripts/audit_content.py` on 2026-12-26.
  Batch `2026-12-26-02` added intermediate/advanced facts F-0046–F-0055 (all ready,
  Tier A) but did not change the placeholder calendar or sample issue.

## Traceability model

```
issue draft (starter-pack)
  -> idea I-####   (angle, format, place, timing)
    -> fact F-#### (claim, plain_tip, caveats, review_after)
      -> source S-#### (URL, creator, dates, tier, rights)
```

Each draft carries an **internal trace** YAML block until send. Remove it from the
reader-facing email, but keep the trace in the issue archive. The sample issue's claim
map (`02-sample-issue.md`) shows how every line maps to a fact and source.

IDs are permanent and append-only. New discoveries go into `sources/inbox/` first,
then get `S-####`, `F-####`, and `I-####` records per `INCORPORATION_DOCTRINE.md`.
Starter-pack files reference IDs; if a fact changes, update the fact card first, then
rebuild the affected draft rather than editing the claim in two places.

## What is ready vs. what is still blocked

**Ready to use as drafts**

- Four welcome emails, one full sample issue, one issue template, voice/safety guide,
  checklist, calendar, and subject/CTA bank.
- Verified Tier A sources behind the launch-window tips, markets, and events:
  FDA produce guidance and Food Code Annex 3; USDA AMS labeling and eCFR organic rules;
  IFPS PLU codes and AFP fact-check; grown-up nutrition evidence (IOM fiber and
  hydration, Tufts protein Q&A, Golay food-combining trial, Reynolds after-meal-walk
  crossover, Aragon/ISSN protein timing); GrowNYC market pages; organizer pages for
  the January 8–10 and February 7/13 events; official venue pages for ten spots.
- All GrowNYC and event details were checked on 2026-12-26; spot pages and prices
  were checked on official sites the same day. Every fact has a `review_after` date.
- The expanded fact bank adds intermediate/advanced guidance on label exemptions,
  cold/dry storage, blanching, sprout safety, winter produce, plant-based B12/iron,
  and citywide Health Bucks, behind ready backlog ideas I-0038–I-0044 (not yet in the
  calendar).

**Not ready — do not ship without resolving**

- **Launch date and sending backend.** Placeholder dates; the site form uses
  `mailto:hello@nycorganiclibrary.org`. Connect a provider and replace merge tags.
- **Event and market rechecks.** Every event must be re-verified 7 days before send
  and on send morning; every market page must be rechecked on send morning (producer
  lists rotate, holiday cancellations happen). `04-launch-calendar-14d.md` lists the
  specific rechecks per issue.
- **SNAP/Health Bucks rule.** Verified on the Union Square GrowNYC page (F-0018) and
  the NYC DOH citywide Health Bucks page (F-0055) on 2026-12-26; recheck the program
  year before the January 14 issue and keep the Union Square-specific rule separate
  from citywide guidance. Confirm market-level EBT participation before generalizing.
- **Restaurant hours/prices and operator claims.** Several venues have conflicting
  third-party hours (Souen, Moss Café, Mae Mae Café; Beets and Carrots has no dated
  official prices). Keep the "call ahead" caveats and recheck official pages before
  sending spot issues. Bunna Cafe is not verified organic; Mae Mae and abcV are
  group-owned; Lighthouse BK's organic sourcing is partial.
- **Staten Island and Bronx coverage.** St. George (I-0019) is the only Staten Island
  idea and has no confirmed organic vendor; the Bronx has Wave Hill, two February
  events, Moss Café, Mae Mae, and seasonal Bronx Borough Hall — no confirmed
  year-round Bronx Greenmarket with organic vendors yet. This is a sourcing gap.
- **NYC DOH Farmers Market Map 2026 (S-0031).** `captured` only; PDF returned 403.
  Manually capture before using the Queens/Bronx market leads.
- **Excluded leads.** Abracadabra Magic Diner (site 403, indexed-only details) and
  Nature's Grill Cafe (403, 2018 coverage, 2021 federal indictment of a co-founder;
  restaurant not charged; outcome unverified) are not in the fact bank. Do not add them
  without fresh verification and an editorial risk review.
- **TikTok sources (S-0050–S-0057).** Tier D discovery leads only; never cite as
  evidence. Ideas I-0034–I-0037 are seeds waiting on official-site verification or
  live dates.

## Rebuilding and maintaining the pack

The pack is not generated automatically; it is assembled by hand from IDs, and the
audit script checks the banks (not Markdown prose). After any change to facts, ideas,
or sources:

1. Run `python3 scripts/audit_content.py --check --as-of <today>` and fix errors.
2. Search the starter pack for affected IDs (`grep -rn 'F-00' starter-pack/`), update
   drafts, and check word counts/subjects.
3. Update `05-subject-and-cta-bank.md` if a subject or CTA rested on the changed fact.
4. Re-run the content audit and all pre-send checks before send.
5. Log the batch in `../CHANGES.md`; bump the coverage map in
   `../fact-bank/TAGS.md` if a theme or borough changed materially.

**Useful commands**

```bash
python3 scripts/audit_content.py --check --as-of 2026-12-26
python3 scripts/audit_content.py --strict --as-of 2027-03-01
grep -n 'status: ready' ideas/ideas.yaml
grep -rn 'I-00' starter-pack/04-launch-calendar-14d.md
```

## Voice in one line

Warm, literary, grounded, local, modern — like a well-read neighbor who shops the
Saturday market, keeps a calm kitchen, and never makes you feel behind. Full guide:
`03-voice-and-safety.md`.

*Small habits. Nourishing food. Every day.*
