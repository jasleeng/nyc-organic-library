# The Fact Bank

The fact bank is NYC Organic Library's single source of truth for claims we are
willing to stand behind. It is a YAML list (`facts.yaml`) plus a controlled vocabulary
(`TAGS.md`), designed to grow by appending — never by rewriting history.

> **One check-worthy claim = one fact card.** If a sentence makes a factual promise to
> a reader and cannot resolve to a fact ID and a source, it does not ship.

## Files

| File | Purpose |
| --- | --- |
| `facts.yaml` | Canonical fact cards (`F-0001`…) — claims, tips, caveats, sources, status, review clocks |
| `TAGS.md` | Controlled vocabulary for `type`, `tags`, `borough`, `season`; coverage map and known gaps |
| `../_templates/fact.yaml` | Copy-paste card for new facts |
| `../sources/sources.yaml` | Every fact points to at least one source ID here |
| `../sources/inbox/` | Raw captures where leads first landed |

## Card anatomy

| Field | Rule |
| --- | --- |
| `id` | `F-####`, permanent, never reused |
| `claim` | One sentence in plain English, defensible from the cited source(s) |
| `plain_tip` | How a reader uses it today; one action, ≤30 words |
| `type` | From `TAGS.md` (`produce`, `label`, `market`, `habit`, `how-to`, `myth-check`, `city-life`) |
| `tags` | Lowercase keywords from `TAGS.md` |
| `scope` | `borough` and `season`; use `any` when truly universal |
| `evidence_tier` | `A`, `B`, or `C`; Tier D sources are discovery-only and never justify a fact |
| `caveats` | What the claim does **not** mean; required for Tier C and contested topics |
| `source_ids` | At least one `S-####`; the source(s) that actually support the claim |
| `status` | `candidate` → `vetted` → `ready` → `used` → `retired` |
| `verified_on` / `review_after` | Dates in `YYYY-MM-DD`; see the freshness clocks in the doctrine |
| `seen_count` | Increments when the same claim is re-sighted; merge, don't duplicate |
| `used_in` | Issue IDs, e.g. `2027-01-06--wash-it-like-you-mean-it` |
| `notes` | Contradictions, aliases, open questions, retirement reason |

## Status meanings

- `candidate` — drafted from a source but not yet independently verified; may be linked
  in idea cards, never stated as fact in a draft.
- `vetted` — claim, caveat, and wording confirmed against the cited source(s).
- `ready` — cleared for use in a starter-pack draft; freshness is current.
- `used` — has appeared in a sent issue or published tip; `used_in` is filled in.
- `retired` — no longer current (venue closed, guidance superseded, duplicate); keep it,
  write the reason in `notes`.

## Add a fact in six steps

1. **Capture first.** Log the lead in `sources/inbox/YYYY-MM-DD--surface--topic.md`.
2. **Log the source.** Add or update an `S-####` entry in `sources/sources.yaml`; dedupe
   by normalized URL and assign the evidence tier honestly.
3. **Check for an existing claim.** Search `facts.yaml` for the topic, place, or tag. If
   it exists, increment `seen_count` and append the new `source_ids` instead of adding a
   duplicate.
4. **Draft the card** from `_templates/fact.yaml` at the bottom of `facts.yaml` with the
   next ID and `status: candidate`.
5. **Vet it.** Open the source; confirm the exact claim, wording, date, and caveat. Move
   to `vetted`, then `ready` once it passes the freshness clock. Record the date and
   review window.
6. **Run `python3 scripts/audit_content.py --check`** and add a `CHANGES.md` line.

## Evidence tiers at a glance

- **A** — primary/official/peer-reviewed (FDA, USDA, eCFR, CDC, IFPS, GrowNYC, organizer
  pages, peer-reviewed studies). State directly.
- **B** — reputable secondary/expert consensus (major outlets, university extension,
  dietitian bodies). State when consistent with A.
- **C** — individual expert, practitioner, or advocacy source. Attribute only (“EWG's
  guide lists…”; “market farmers say…”).
- **D** — social/anecdotal (TikTok, Instagram, reviews). Discovery only.

Full rules: [`../INCORPORATION_DOCTRINE.md`](../INCORPORATION_DOCTRINE.md).

## Freshness clocks

| Type | Review after |
| --- | --- |
| Events | Event date (re-verify 7 days before) |
| Spots, hours, menus, prices | 90 days |
| Farmers markets | Season change, max 90 days |
| Product / label / how-to facts | 12 months |
| Nutrition / habit claims | 24 months |
| Benefit programs (SNAP, Health Bucks) | Each program year, max 12 months |
| Social discovery sources | 90 days |

## Handy searches

```bash
# All ready facts, with context
grep -n -B2 -A18 'status: ready' fact-bank/facts.yaml

# Facts due for review before a date
python3 scripts/audit_content.py --as-of 2027-03-01

# Everything tagged washing or food-safety
grep -n -B6 -A12 -E 'washing|food-safety' fact-bank/facts.yaml
```

## Coverage gaps

Tracked in `TAGS.md`. Current known gaps after batch `2026-12-26-02`:

- Staten Island has one market guide (St. George) and no eating spots or events; no
  organic vendor is confirmed on the current GrowNYC producer list.
- The Bronx has no confirmed year-round Greenmarket with verified organic vendors;
  Bronx Borough Hall is seasonal with 2027 dates not yet announced.
- Queens coverage is thin: one ready market guide (Forest Hills + Jackson Heights), one
  developing spot (Tufino), and no Queens events.
- Few free or low-cost wellness events are confirmed beyond the first week of January
  2027 (next dated idea: February 7 and 13 Bronx nature events).
- Winter produce (F-0052), cold/dry storage (F-0048, F-0049), blanching (F-0050), and
  raw-sprout safety (F-0051) now exist, but spring/summer/fall month-by-month seasonal
  produce guidance, recipe-level facts, and price signals are still missing.
- Union Square (F-0018) and citywide (F-0055) Health Bucks are covered, but the 2027
  program-year recheck and market-level EBT confirmation remain open; prices are sparse.
- The NYC DOH Farmers Market Map 2026 (S-0031) is captured only (403 via curl).

See `TAGS.md` for the full coverage map and numbered next-sourcing backlog.
