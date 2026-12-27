# Fact Bank Tags & Coverage Map

Controlled vocabulary for `fact-bank/facts.yaml` and `ideas/ideas.yaml`. Add a new tag
only when no existing tag fits, and add it here in the same batch.

## `type` (fact cards)

| Value | Use for |
| --- | --- |
| `produce` | Buying, choosing, washing, storing fruits and vegetables |
| `label` | Organic labels, PLU codes, certifications, ingredient claims |
| `market` | Farmers market logistics, vendors, seasons, payment/benefit programs |
| `habit` | Daily routines with a practical evidence base |
| `how-to` | Step-by-step kitchen or shopping technique |
| `myth-check` | Claims tested against evidence (food combining, washes, “clean” labels) |
| `city-life` | NYC places, events, transit-friendly outings, city-specific logistics |

## `format` (idea cards)

`daily-tip` · `spot-guide` · `market-guide` · `event-roundup` · `how-to` · `myth-check`

## `borough` / `place.borough`

`any` · `Manhattan` · `Brooklyn` · `Queens` · `Bronx` · `Staten Island`

Use `any` only when the fact applies everywhere. For citywide programs or online
sources, use `any` and name the operator in the idea card.

## `season`

`any` · `spring` · `summer` · `fall` · `winter`

## Common `tags`

**Produce & food safety:** `washing`, `food-safety`, `storage`, `leafy-greens`, `berries`,
`herbs`, `produce-buying`, `seasonal`, `ethylene`, `food-preservation`, `blanching`, `sprouts`

**Labels & certification:** `organic-label`, `usda-organic`, `plu-codes`, `dirty-dozen`,
`pesticide-residue`, `ingredient-list`

**Markets:** `farmers-market`, `market-logistics`, `organic-vendors`, `snap-health-bucks`,
`budget`, `greenmarket`, `winter-market`

**Habits:** `food-combining`, `fiber`, `protein`, `hydration`, `walking`, `meal-prep`,
`daily-routine`, `nutrition`, `plant-based`, `vitamin-b12`, `iron`

**City life:** `organic-spot`, `plant-forward`, `farm-to-table`, `grocer`, `juice-bar`,
`wellness-event`, `compost`, `workshop`, `borough-fairness`

Add tags in lowercase with hyphens. Prefer 2–4 per record. `grocer`, `juice-bar`,
`workshop`, `leafy-greens`, `berries`, `herbs`, and `borough-fairness` remain reserved
vocabulary not yet used on a card. `storage` and `seasonal` (previously reserved) were
first used in batch `2026-12-26-02`; `ethylene`, `food-preservation`, `blanching`,
`sprouts`, `nutrition`, `plant-based`, `vitamin-b12`, and `iron` were added in that
batch. `plant-forward` and `farm-to-table` were added in batch `2026-12-26-01`.

## `kind` (source cards)

`guideline` · `journal` · `org` · `venue-site` · `event-listing` · `market-board` ·
`blog` · `tiktok`

`journal` (peer-reviewed article) was added in batch `2026-12-26-01`. `market-board`
is reserved for photographed/posted market notices; GrowNYC pages are `org`.

## Status vocabulary

| Object | Allowed values |
| --- | --- |
| Source | `captured`, `vetted`, `stale` |
| Fact | `candidate`, `vetted`, `ready`, `used`, `retired` |
| Idea | `seed`, `developing`, `ready`, `scheduled`, `sent`, `retired` |

## Evidence tiers

`A` primary/official/peer-reviewed (FDA, USDA, eCFR, IFPS, GrowNYC, organizer pages,
peer-reviewed studies) · `B` reputable secondary/expert consensus · `C` individual
expert/practitioner/advocacy (attributed only) · `D` social/anecdotal (discovery only;
not allowed as a fact's evidence tier).

## Coverage map — after batch `2026-12-26-02` (as of 2026-12-26)

Totals: **71 sources** (A 56, B 6, C 1, D 8; 59 vetted, 12 captured) · **55 facts**
(41 ready, 14 vetted; A 52, B 2, C 1) · **44 ideas** (34 ready, 6 developing, 4 seed).
Counts are descriptive, not quotas; the audit script prints live totals.

### Ideas by format and borough

| Format | Manhattan | Brooklyn | Queens | Bronx | Staten Island | Citywide (`any`) | Total |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `daily-tip` | 0 | 0 | 0 | 0 | 0 | 5 | 5 |
| `how-to` | 1 | 0 | 0 | 0 | 0 | 6 | 7 |
| `myth-check` | 0 | 0 | 0 | 0 | 0 | 5 | 5 |
| `market-guide` | 4 | 2 | 1 | 1 | 1 | 1 | 10 |
| `event-roundup` | 1 | 1 | 0 | 2 | 0 | 0 | 4 |
| `spot-guide` | 5 | 3 | 1 | 2 | 0 | 2 | 13 |
| **Total ideas** | **11** | **6** | **2** | **5** | **1** | **19** | **44** |

By status: ready 34 (Manhattan 9, Brooklyn 4, Queens 1, Bronx 2, Staten Island 1,
citywide 17); developing 6 (Manhattan 1, Brooklyn 1, Queens 1, Bronx 3); seed 4
(Manhattan 1, Brooklyn 1, citywide 2).

### Facts by borough scope

| Borough scope | Facts | Covers |
| --- | --- | --- |
| `any` | 27 | Produce/label/food-safety/storage/seasonal/nutrition and daily-habit evidence (F-0001–F-0016, F-0046–F-0055) + citywide GrowNYC food-scrap drop-off (F-0030) |
| Manhattan | 11 | Union Square 3, Tucker Square, Tompkins Square, Abingdon Square, Sound Bath, Le Botaniste, Springbone, Souen, abcV |
| Brooklyn | 6 | Grand Army Plaza, McCarren Park, Fort Greene, Lighthouse BK, Bunna Cafe, Beets and Carrots |
| Queens | 3 | Forest Hills, Jackson Heights, Tufino |
| Bronx | 7 | Wave Hill 2, NYC Parks February events 2, Bronx Borough Hall, Moss Café, Mae Mae Café |
| Staten Island | 1 | St. George Greenmarket |

Facts by status: 41 `ready`, 14 `vetted`; 0 `candidate`, 0 `used`, 0 `retired`; 0 due
for review as of 2026-12-26.

### Placeholder calendar coverage

`starter-pack/04-launch-calendar-14d.md` maps 10 placeholder weekday issues (Mon
Jan 4–Fri Jan 15, 2027) using 20 of the 34 ready ideas. NYC thing slots: Manhattan 6,
Brooklyn 2, Bronx 1, Queens 1, Staten Island 0. The 14 ready backlog ideas are I-0009,
I-0017, I-0018, I-0019, I-0023, I-0027, I-0028, and I-0038–I-0044.

### Known gaps / next sourcing backlog

1. **Staten Island:** only one idea (I-0019, St. George market, F-0027) and no eating
   spots or events. No organic vendor confirmed on GrowNYC's current producer list
   (2024 SILive coverage described Rabbits' Run Farm as certified organic — confirm).
   Source island spots, free/low-cost wellness events, and vendor certifications.
2. **Bronx:** Wave Hill and February NYC Parks events are covered, but there is no
   year-round Bronx Greenmarket with a verified organic vendor; Bronx Borough Hall
   (I-0020, F-0028) is seasonal with 2027 dates TBA. Moss Café and Mae Mae Café
   (I-0031, I-0032) are still `developing` — confirm hours by phone and advance them.
3. **Queens:** thin — one ready market guide (I-0016: Forest Hills + Jackson Heights),
   one developing spot (I-0030 Tufino), and no Queens events. Look for Queens
   organic-leaning spots and free/low-cost wellness events; verify Astoria,
   Jackson Heights, and Flushing leads.
4. **Brooklyn eating spots:** Lighthouse BK (I-0027) and Bunna Cafe (I-0028) are ready;
   Beets and Carrots (I-0029) is developing; no confirmed organic claims beyond
   operator statements. Verify hours/prices before advancing.
5. **Events beyond January 15:** only I-0023 (Feb 7 and 13, Bronx) is dated after the
   placeholder window. Sweep February–March 2027 listings in all five boroughs,
   especially Brooklyn, Queens, and Staten Island; keep events free/low-cost and
   re-verify 7 days before send.
6. **Seasonal produce, storage, and recipes:** winter produce (F-0052), cold/dry
   storage (F-0048, F-0049), blanching (F-0050), and raw-sprout safety (F-0051) are
   now covered. Still missing spring/summer/fall month-by-month NYC seasonal produce
   facts, recipe-level facts, and a "market basket, cooked tonight" format; build from
   GrowNYC, Cornell Cooperative Extension, and NYC DOH sources.
7. **Budget and access:** citywide Health Bucks (F-0055) and Union Square's rule
   (F-0018) are verified as of 2026-12-26; recheck the 2027 program year and
   market-level EBT participation before sending. Price signals remain sparse and
   mostly third-party (TikTok price anecdotes remain Tier D discovery only).
8. **Market map / citywide markets:** S-0031 (NYC DOH Farmers Market Map 2026) is
   `captured` only (403 via curl); manually capture the PDF and verify Queens/Bronx
   leads (Corona, Cunningham Park, Hunts Point, etc.) and whether they list organic
   vendors.
9. **Guide and lead refresh:** S-0047–S-0049 are captured monitors; The Infatuation
   guide still listed closed spots (Atla, Loring Place) and Eater's map was dated
   January 2025 — verify every venue's official site before creating facts. Seeds
   waiting on verification: I-0034 East Village Organic + LifeThyme, I-0035 Agavi,
   I-0036 guide refresh, I-0037 Prospect Park summer fitness.
10. **Launch blockers (not content gaps, but gating):** launch date and sending
    backend unconfirmed; site signup uses placeholder `mailto:`; every event must be
    rechecked 7 days before send and markets on send morning (see
    `starter-pack/04-launch-calendar-14d.md` and `06-pre-send-checklist.md`).

## Coverage history

- **`2026-12-26-01`:** initial population — 57 sources, 45 facts, 37 ideas; all five
  boroughs now have at least one market guide; added `journal` source kind and
  `plant-forward` / `farm-to-table` tags; coverage gaps narrowed to Staten Island
  spots/events, year-round Bronx organic market, Queens spots/events, February+
  events, seasonal/storage/recipe facts, 2027 SNAP recheck, and captured market map.
- **`2026-12-26-02`:** audit + intermediate/advanced expansion — 71 sources, 55 facts,
  44 ideas; added small-producer exemption, <70% labeling, fridge/freezer temperatures
  + two-hour rule, ethylene/dry storage, blanching, raw sprouts, winter produce,
  plant-based B12/iron, and citywide Health Bucks; activated `storage`/`seasonal` and
  added eight tags; calendar unchanged (20 used, 14 ready backlog); remaining gaps
  narrowed to spring–fall month-by-month seasonal produce, recipes/prices, 2027
  Health Bucks recheck, Staten Island/Bronx/Queens spots/events, and the market map.
