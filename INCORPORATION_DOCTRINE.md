# The Incorporation Doctrine

**How NYC Organic Library sources, checks, records, and centralizes ideas — so the
library grows every week without turning into a junk drawer.**

> One practical tip. Nourishing food. No fads, no guilt. Everything traceable.

---

## 1. Why this exists

We want an expanding fact bank and idea bank that can absorb any new input — a TikTok
hashtag sweep, an NYC blog post, a farmers market board, a wellness event listing, a
conversation with a farmer — **without losing provenance, inflating claims, or
repeating ourselves.**

The rule is simple: **capture widely, publish narrowly, link everything.**

## 2. The map

| Path | What it holds | Who edits it |
| --- | --- | --- |
| `sources/inbox/` | Raw, dated capture notes. One file per sweep. Never published, never edited into "facts" in place. | Anyone sourcing |
| `sources/sources.yaml` | Canonical source registry: URL, creator, dates, reliability tier, rights, review date | Sourcer, in the same batch |
| `fact-bank/facts.yaml` | Canonical fact cards: one defensible claim + practical framing + caveats + sources | Editor after vetting |
| `fact-bank/TAGS.md` | Controlled vocabulary, coverage map, and known gaps | Editor |
| `ideas/ideas.yaml` | Canonical idea cards: editorial angles that connect facts to a place, moment, and CTA | Editor |
| `starter-pack/` | Launch kit assembled from the banks: welcome sequence, templates, calendar, CTA bank, checklist | Editor |
| `_templates/` | Copy-paste record templates for inbox, source, fact, idea | Anyone |
| `CHANGES.md` | Immutable log of every incorporation batch: what came in, what changed, what was retired | Editor, end of batch |
| `INCORPORATION_DOCTRINE.md` | This document: the operating rules | Editor |

Rules of the road:

- **Append, don't overwrite.** IDs are sequential and permanent (`S-0001`, `F-0001`,
  `I-0001`). Never renumber, recycle, or delete a record; retire it with a reason.
- **One list per entity.** Facts, ideas, and sources are YAML lists so they are
  git-diffable, greppable, and machine-auditable.
- **The starter pack references IDs.** It does not paste fact text into a second
  location where it can drift. A starter-pack draft cites `F-0003` and shows the copy
  at the time of assembly; if the fact changes, the pack is reassembled.
- **The system is proudly non-exhaustive.** A gap is a backlog item, not a failure.
  Each batch makes the map a little more complete.

## 3. The twelve rules

### Rule 1 — Inbox first, always

Every sweep lands in `sources/inbox/` as a dated capture file before anything is
promoted. Captures contain links, handles, observed captions, and the collector's
notes. They are evidence of discovery, not publishable text. Nothing moves from inbox
to fact bank without a `sources.yaml` entry.

### Rule 2 — Provenance is non-negotiable

Every source records a normalized URL, creator or organization, publication date (or
`null`), accessed date, kind, and reliability tier. **No URL, no entry.** "Saw it on
TikTok" without a link is a dead end: re-find it or leave it out. Log what the source
actually says in our own words — 1–2 sentences — not what we wish it said.

### Rule 3 — Source ≠ Fact ≠ Idea

- A **source** is where we saw something.
- A **fact** is a vetted, one-sentence claim we can defend and cite.
- An **idea** is an editorial angle ("market basket, cooked tonight") that may use
  facts but is not itself true or false.

Never let an idea masquerade as a fact. Never let a source's claim skip vetting and
become a fact. A fact card must point to at least one source; an idea card must point
to the facts it leans on (or explicitly say it is a pure angle/place lead).

### Rule 4 — Evidence tiers gate publication

| Tier | What it is | Examples | How it may be used |
| --- | --- | --- | --- |
| **A** | Primary / official / peer-reviewed | FDA, USDA, CDC, NIH, eCFR, IFPS, GrowNYC market pages, an organizer's own event page, peer-reviewed studies | State directly; still add caveats where needed |
| **B** | Reputable secondary / expert consensus | Major NYC outlets, university extension, dietitian associations, established city guides | State directly when consistent with A sources; link it |
| **C** | Individual expert, practitioner, or advocacy source | Chef, farmer, dietitian blog, EWG guide, community organizer | **Attribute only:** "market farmers say…", "EWG's guide lists…"; never as a bare health claim |
| **D** | Social / anecdotal | TikTok, Instagram, Reddit, reviews, word of mouth | **Discovery only.** Never publish as a fact; trace it to A/B/C first |

If a claim is contested, downgrade it or drop it. When higher-tier and lower-tier
sources disagree, the higher tier wins — and the disagreement goes in `caveats`.

### Rule 5 — Health safety and honest hedging

- No disease, cure, detox, cleanse, "miracle," or weight-loss promises. No diagnosing.
- No shaming, fear-mongering, or "clean" / "dirty" moral language around food.
- Organic is a production and certification standard — not a guarantee of zero
  pesticide residue, and not a reason to skip vegetables. Say both parts when relevant.
- Contested traditions (for example strict food-combining rules) are labeled
  `traditional practice — evidence contested`, never sold as settled fact.
- Food-safety advice follows current FDA / USDA consumer guidance (for example: rinse
  under running water; do not use soap, detergent, bleach, or commercial produce wash;
  dry with a clean towel; wash before peeling or cutting).
- Every issue carries the standing disclaimer in `starter-pack/03-voice-and-safety.md`.
  If a tip could affect someone with a medical condition, allergy, pregnancy, or
  medication, add "ask your clinician" and a caveat.

### Rule 6 — Deduplicate by canonical key; merge, don't duplicate

- **Source key:** normalized URL — strip tracking params (`utm_*`, `fbclid`, etc.),
  fragments, and trailing slashes (except the root).
- **Fact key:** the normalized claim (lowercase, entity + action + qualifier). Before
  adding, search the bank for the same claim. Re-sightings increment `seen_count` and
  append the new `source_ids`; they do not create a second fact.
- **Idea key:** normalized title/angle + place + timing window. A new angle on an old
  place is a new idea; the same angle re-found is a merge.
- Aliases go in `tags`/`notes`, not new records.

### Rule 7 — Lifecycle is explicit

| Object | Statuses (in order) | Meaning |
| --- | --- | --- |
| Source | `captured → vetted` (or `stale`) | Logged and usable for discovery; `stale` when the page/event is dead or moved |
| Fact | `candidate → vetted → ready → used → retired` | Draft claim → checked against source → cleared for a starter-pack draft → published → no longer current |
| Idea | `seed → developing → ready → scheduled → sent → retired` | Spark → gathering facts/place details → cleared for a draft → assigned a date → published → no longer planned |

Only `vetted` or `ready` facts and `ready` ideas may enter a starter-pack draft. Facts
below `ready` may be linked in an idea card with a `notes` flag, but the draft must not
state them as fact until they are cleared. `used` facts record `used_in` issue IDs so a
tip is never silently recycled. `retired` records keep the reason (venue closed, event
passed, guidance superseded, duplicate).

### Rule 8 — Freshness clocks by type

| Record type | Review-after | Notes |
| --- | --- | --- |
| Events / one-off happenings | Event date; re-verify **7 days** before sending | `next_review` = event date (or earlier); retire after it passes |
| Eating spots, hours, menus, prices | **90 days** | Verify with the venue's own current page or a call |
| Farmers markets | Each season change, **max 90 days** | Recheck GrowNYC / operator pages before holiday weeks and market-day changes |
| Product / label / how-to facts | **12 months** | Sooner if FDA/USDA/IFPS changes guidance |
| Nutrition / habit claims | **24 months** | Sooner if a major guideline changes |
| Benefit programs (SNAP, Health Bucks, etc.) | **12 months** or each program year | Recheck official program page |
| TikTok / social discovery sources | **90 days** | Treat as leads, not standing sources |

When today is past `review_after`, the record is **due** and must be re-verified before
use. Re-checking updates `verified_on` and `review_after` and is noted in `CHANGES.md`.
If it cannot be re-verified, move it to `candidate` or `retired` with a reason. The
audit script flags overdue records.

### Rule 9 — Blend back in, in batches (the incorporation loop)

Every sourcing session becomes one **incorporation batch** with an ID like
`2026-12-26-01`. Work the loop in order:

1. **Capture** — sweep the surfaces (TikTok hashtags/posts, NYC blogs, farmers market
   boards, event listings, venue pages, guidelines). Write one raw inbox file. Copy
   captions only as observed; note truncated or inaccessible pages honestly.
2. **Log sources** — add each promising lead to `sources/sources.yaml` (dedupe URL first,
   assign `S-####`, tier, rights, `next_review`, `inbox_ref`).
3. **Extract facts** — for each check-worthy claim, draft a `candidate` fact (`F-####`)
   with `plain_tip`, caveats, and at least one `source_ids` entry. Purely local/venue
   facts (market day, event time) get short review clocks.
4. **Vet** — open the cited source; confirm the claim, caveat, and wording. Only then
   set `status: vetted`. A Tier D source alone can never clear a fact: find Tier A/B/C
   or leave it as a candidate/idea lead.
5. **Create or advance ideas** — write `I-####` cards that put facts to work: one
   format, one place/season, one CTA. Link `fact_ids` and `source_ids`. Move ideas to
   `developing` or `ready` only when their factual claims are cleared and any event or
   venue detail is verified.
6. **Assemble** — refresh the relevant starter-pack files and drafts. Check every
   inserted fact ID resolves to `vetted`+; re-date any time-sensitive line.
7. **Audit** — run `python3 scripts/audit_content.py` (and `--check` in CI/pre-commit).
   Fix errors; note warnings.
8. **Log** — add one entry to `CHANGES.md`: batch ID, sources added, facts promoted,
   ideas advanced, gaps found, what to source next. Append only.

**Blending back in is deliberate:** a TikTok about a $100 market haul becomes an inbox
capture → a Tier D source → a budget-market idea anchored in Tier A market facts
(days, location, SNAP/Health Bucks) → a starter-pack issue draft → an idea marked
`sent` and facts marked `used`. The source stays in the registry, the fact stays
citable, the issue stays traceable.

### Rule 10 — Traceability in seconds

Every published line can be traced in both directions:

```
issue / starter-pack draft
  → idea I-####  (why this angle, who it serves)
    → fact F-####  (what we claim, caveats, review date)
      → source S-####  (URL, creator, dates, tier, rights)
```

IDs are referenced, never renumbered. When in doubt, follow the chain. If a claim has
no fact card and no source, it does not ship.

### Rule 11 — Voice, rights, and credit

- **Voice:** warm, literary, grounded; one practical tip per issue; NYC-specific and
  doable in under 10 minutes; no fad language, guilt, miracle claims, or stock-leaf
  clichés. Name the farm, stall, market, neighborhood, or organizer — avoid vague "local
  farms."
- **Rights:** TikTok, blog, and board content is *inspiration for discovery*. Paraphrase
  in our own voice, credit and link the original, and quote only short attributed
  phrases. Never lift captions, photos, or video wholesale. Default source rights are
  `discovery-only`; anything else must be recorded explicitly.
- **No invented experience.** We do not claim to have visited, tasted, or tested
  something unless the issue says how we know. First-person reporting must be real.
- **Corrections:** if we get something wrong, fix the fact card, add a `CHANGES.md`
  line, and add a visible correction note to the next issue. Do not silently rewrite.

### Rule 12 — Non-exhaustive by design

- The fact bank and idea bank are never "done." Every batch appends new sources, facts,
  and ideas; retirement is a status change, not a delete.
- `fact-bank/TAGS.md` tracks the **coverage map** — categories, boroughs, seasons — and
  names thin areas (for example, "Staten Island: thin") as the next sourcing backlog.
- Prefer adding the missing borough, the missing format, or the contrary source over
  polishing what is already covered.
- Starter pack dates are placeholders until a launch date is confirmed; label them as
  such.

## 4. Quick reference

**Can this go in an issue?** Only if:

- [ ] The idea is `ready` (or `scheduled`) and placed in the calendar.
- [ ] Every factual claim resolves to a `vetted`+ fact with a non-D source.
- [ ] Any venue, market, event, or price was re-verified within its freshness clock.
- [ ] Caveats and health disclaimer are present where relevant.
- [ ] Copy is in our voice, with credit and links for borrowed leads.
- [ ] `python3 scripts/audit_content.py --check` passes.

**Where does a new discovery go?**

| Discovery | First stop | Then |
| --- | --- | --- |
| TikTok/Instagram post about an organic spot | inbox capture | source (Tier D) → verify official site → idea → venue fact |
| NYC blog roundup | inbox capture | source (B/C) → verify each venue/official claim → facts/ideas |
| Market board or GrowNYC page | inbox capture | source (A) → market fact + market idea |
| Wellness event listing | inbox capture | source (event listing) → event idea + short-lived facts |
| FDA/USDA/guideline update | inbox capture | source (A) → add/refresh facts → myth-check idea if useful |
| Reader reply / question | inbox capture | source or idea seed → check whether a fact is missing |

**Review cadence**

- **Per batch:** run the audit; update `CHANGES.md`.
- **Weekly:** advance at least one idea from `seed`/`developing` toward `ready`; clear
  overdue event entries.
- **Monthly:** check freshness warnings, fill one coverage gap, retire dead venues or
  past events.
- **Quarterly:** refresh the coverage map; review starter-pack drafts against current
  facts.

---

*Adopted 2026-12-26. Change this doctrine only by editing this file and noting the
change in `CHANGES.md`.*
