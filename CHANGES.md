# Changes Log

Append-only record of every incorporation batch. Newest entries go at the top; never
edit or delete an older entry. One batch = one sourcing session worked through the
loop in `INCORPORATION_DOCTRINE.md` §Rule 9.

---

## Batch `2026-12-26-01` — Launch foundation: fact bank, idea bank, starter pack

- **Date:** 2026-12-26
- **Collector / editor:** OpenCode (with research threads and Muse Ember 1.1 architecture memo)
- **Surfaces swept:** TikTok hashtags (#nycfarmersmarket, #organic, #nycwellnessevents,
  #nyceats, etc.), GrowNYC market pages and holiday-schedule blog, FDA produce and Food
  Code guidance, USDA AMS organic labeling, eCFR organic rules, IFPS PLU codes, AFP
  Fact Check, EWG 2026 Shopper's Guide, PubMed/journal literature (produce washing,
  food combining, protein timing, after-meal walking, fiber, hydration), Tufts Health
  & Nutrition Letter, University of Queensland, National Academies, Wave Hill, NYC
  Parks, Eventbrite, official venue sites, and healthy-eating guides (The Infatuation,
  Eater NY, Edible Manhattan/Brooklyn).
- **Raw captures:**
  - `sources/inbox/2026-12-26--tiktok--nyc-organic-wellness-sweep.md` (23 hashtag/post
    sightings; 8 with exact URLs promoted to S-0050–S-0057; entry #23 had no exact URL
    and was not logged)
  - `sources/inbox/2026-12-26--web--guidelines-markets-events-and-spots.md` (FDA, USDA,
    eCFR, IFPS, AFP, EWG, journals, GrowNYC markets and holiday schedule, events,
    venues, guides, exclusions)
- **System files created:** `INCORPORATION_DOCTRINE.md` (12 rules, freshness clocks,
  loop, traceability, quick reference); `_templates/` (`source.yaml`, `fact.yaml`,
  `idea.yaml`, `inbox-capture.md`); `fact-bank/README.md`; `fact-bank/TAGS.md`;
  `scripts/audit_content.py` (validator + coverage summary; `--check`, `--strict`,
  `--as-of`); `starter-pack/` (README, 00–06); this log; root `README.md` updated.

### Counts after this batch (audit as of 2026-12-26)

| Object | Total | Breakdown |
| --- | --- | --- |
| Sources | **57** (`S-0001`–`S-0057`) | Tiers: A 42, B 6, C 1, D 8 · Status: vetted 45, captured 12 · Kinds: guideline 5, journal 6, org 17, blog 6, event-listing 5, venue-site 10, tiktok 8 |
| Facts | **45** (`F-0001`–`F-0045`) | Tiers: A 42, B 2, C 1 · Status: ready 31, vetted 14 · Types: city-life 29, market 13, habit 12, myth-check 9, label 6, produce 6, how-to 2 |
| Ideas | **37** (`I-0001`–`I-0037`) | Status: ready 27, developing 6, seed 4 · Formats: spot-guide 13, market-guide 9, daily-tip 4, myth-check 4, event-roundup 4, how-to 3 |

**Audit result:** `python3 scripts/audit_content.py --as-of 2026-12-26` —
**PASS**, 0 errors, 0 warnings, 0 records due for review.

### Sources added (57)

- **S-0001–S-0018 — guidance, labels, and wellness evidence**
  - S-0001 FDA Selecting and Serving Produce Safely (A, public-domain)
  - S-0002 FDA Food Code 2022 incl. Annex 3 (A, public-domain)
  - S-0003 USDA AMS Organic Labeling (A)
  - S-0004 eCFR 7 CFR 205.301 product composition (A)
  - S-0005 eCFR 7 CFR 205.105 allowed/prohibited substances (A)
  - S-0006 IFPS PLU codes (A)
  - S-0007 AFP Fact Check "8 prefix = GMO" myth (B)
  - S-0008 EWG 2026 Shopper's Guide / Dirty Dozen (C, published date null)
  - S-0009 Jacobs et al. 2024 Crit Rev Toxicol screening risk assessment, PMID 38626048 (A)
  - S-0010 de Montagnac et al. 2026 Frontiers in Environmental Health washing-methods
    scoping review, doi 10.3389/fenvh.2026.1768399 (A; EWG-affiliated authors, lab
    concentrations)
  - S-0011 Golay et al. 2000 Int J Obes food-combining RCT, PMID 10805507 (A)
  - S-0012 University of Queensland food-combining article (B)
  - S-0013 Tufts Health & Nutrition Letter vegetarian protein Q&A (B)
  - S-0014 Aragon & Schoenfeld 2013 nutrient timing review, PMID 23360586 (A)
  - S-0015 Jäger et al. 2017 ISSN protein and exercise position stand, PMID 28642676 (A)
  - S-0016 Institute of Medicine 2004 water/salt/potassium news release (A)
  - S-0017 IOM DRI macronutrients ch. 7 Total Fiber, 2005 (A)
  - S-0018 Reynolds et al. 2016 Diabetologia after-meal-walking crossover, PMID 27747394 (A)
- **S-0019–S-0031 — GrowNYC markets and market map**
  - S-0019 Union Square; S-0020 Grand Army Plaza; S-0021 Tompkins Square;
    S-0022 Tucker Square; S-0023 McCarren Park; S-0024 Forest Hills;
    S-0025 Jackson Heights; S-0026 Fort Greene; S-0027 St. George;
    S-0028 Bronx Borough Hall; S-0029 Abingdon Square (all A, vetted)
  - S-0030 GrowNYC Greenmarket Holiday Schedule blog, 2026-12-10 (A, vetted)
  - S-0031 NYC DOH Farmers Market Map 2026 (A, `captured`; PDF 403)
- **S-0032–S-0036 — events (A, vetted)**
  - S-0032 Sound Bath w/ Sara Auster, Eventbrite (2027-01-08)
  - S-0033 Wave Hill Forest Bathing (2027-01-09)
  - S-0034 Wave Hill Community Winter Yoga (2027-01-10)
  - S-0035 NYC Parks Birding: Owls (2027-02-07)
  - S-0036 NYC Parks Hibernation Staycation (2027-02-13)
- **S-0037–S-0046 — eating spots (A, vetted; official venue pages)**
  - S-0037 Le Botaniste SoHo; S-0038 Springbone; S-0039 Souen; S-0040 Lighthouse BK;
    S-0041 Bunna Cafe; S-0042 Beets and Carrots; S-0043 Tufino; S-0044 Moss Café;
    S-0045 Mae Mae Café + Plant Shop; S-0046 abcV
- **S-0047–S-0049 — guides/monitors (B, `captured`; not fact evidence)**
  - S-0047 The Infatuation healthy-ish guide; S-0048 Eater NY vegetarian/vegan map;
    S-0049 Edible Manhattan/Brooklyn
- **S-0050–S-0057 — TikTok discovery leads (D, `captured`, discovery-only)**
  - S-0050 Tucker Square walk (@tribebyalina); S-0051 Union Square weekday
    (@thelocavorenyc); S-0052 Fort Greene Saturday markets (@thekatieromero);
    S-0053 affordable market how-to (@brickitybrick.cooks); S-0054 East Village Organic
    (@lifeandlindsey); S-0055 LifeThyme Market (@emtosta); S-0056 Agavi
    (@iamkinganthony); S-0057 Prospect Park free pilates format lead (@prettywithlee)

### Facts promoted (45)

- **Produce, labels, myth-checks (F-0001–F-0010, ready unless noted):**
  - F-0001 rinse produce under running water, scrub firm skins, dry, no soap; wash even
    if peeling (FDA; A).
  - F-0002 Food Code Annex 3 advises against soaking/submerging produce (food-service
    guidance; A).
  - F-0003 2026 washing-methods scoping review medians: 30.2% rinse, 33.7% water soak,
    50.9% baking soda soak, 54.2% vinegar soak; lab-concentration and EWG-affiliation
    caveats (A).
  - F-0004 organic is a production standard, not pesticide-free (A).
  - F-0005 "USDA Organic" = at least 95% organic ingredients excluding salt/water (A).
  - F-0006 "made with organic" = at least 70% and no USDA seal (A).
  - F-0007 PLU 9-prefix organic; 4-digit conventional (A).
  - F-0008 PLU 8-prefix does not mean GMO (B).
  - F-0009 EWG 2026 Dirty Dozen top items (Tier C, attributed, caveats).
  - F-0010 Jacobs et al. 2024 screening risk assessment found estimated exposure below
    EPA guidance values (A; chronic-only, consulting-firm caveat).
- **Daily-habit evidence F-0011–F-0016 (all ready):**
  - F-0011 food-combining trial: no significant extra weight loss vs balanced
    isocaloric diet (A; small 6-week inpatient trial).
  - F-0012 vegetarians do not need to combine complementary proteins at every meal
    (B, Tufts).
  - F-0013 total protein matters more than a narrow post-workout window (A; status
    `vetted`, backlog idea I-0009).
  - F-0014 IOM total fiber AI 38 g/day men, 25 g/day women 19–50; 30/21 for 51+ (A).
  - F-0015 IOM hydration: thirst guides most healthy adults; total water ~3.7/2.7 L/day
    including food and beverages (A).
  - F-0016 10-minute post-meal walking vs same 30 min/day at other times in 41 adults
    with type 2 diabetes; iAUC ratio 0.88, evening meal 0.78 (A).
- **GrowNYC markets F-0017–F-0030:**
  - F-0017 Union Square year-round Mon/Wed/Fri/Sat 8–6 + compost 8–5 (ready).
  - F-0018 Union Square SNAP/EBT $2 → $2 Health Buck, up to $10/day (ready; scoped to
    Union Square; program-year clock 2027-12-26).
  - F-0019 Union Square Saturday certified-organic producers: Norwich Meadows, Hudson
    Valley Organic, Hawthorne Valley, Lucky Dog (ready).
  - F-0020 Grand Army Plaza Sat 8–4; Evolutionary Organics is Certified Naturally Grown,
    not USDA Organic (ready).
  - F-0021 Tompkins Square Sun 9–4 + compost 9–5 + Norwich Meadows (`vetted`, I-0017).
  - F-0022 Tucker Square Thu/Sat 8–4; Prospect Hill Orchards "some certified organic"
    (ready).
  - F-0023 McCarren Park Sat 8–3 + compost to 1:30 + Garden of Eve/Lucky Dog (ready).
  - F-0024 Forest Hills Sun 8–2 + compost 8–2 + Garden of Eve; Dec 27, 2026 scrap
    cancellation noted (ready).
  - F-0025 Jackson Heights Sun 8–3 + Hawthorne Valley Farm (ready).
  - F-0026 Fort Greene Sat 8–3 + compost to 1:30 + Lucky Dog (ready).
  - F-0027 St. George Sat 8–1, closed 2026-12-26, returns 2027-01-02; organic vendor
    unconfirmed (`vetted`, I-0019).
  - F-0028 Bronx Borough Hall seasonal Tue 8–4; 2026 Jun 2–Nov 24, closed winter, 2027
    TBA; Liberty Farms (`vetted`, I-0020).
  - F-0029 Abingdon Square Sat 8–2 + Norwich Meadows + Prospect Hill some organic
    (`vetted`, I-0018).
  - F-0030 GrowNYC food-scrap drop-off hours across five markets + holiday cancellation
    caveat (ready).
- **Events F-0031–F-0035 (statuses as listed; review_after = event date):**
  - F-0031 Sound Bath Fri 2027-01-08 5:30–6:30 p.m., free, RSVP, no entry after 5:35
    (ready).
  - F-0032 Wave Hill Forest Bathing Sat 2027-01-09 noon–2, free, registration
    required, adults only (ready).
  - F-0033 Wave Hill Winter Yoga Sun 2027-01-10 11:30 a.m.–12:30 p.m., free, no
    registration (ready).
  - F-0034 Birding: Owls Sun 2027-02-07 11 a.m.–noon, free, no registration (`vetted`,
    I-0023).
  - F-0035 Hibernation Staycation Sat 2027-02-13 1–2 p.m., free, no registration
    (`vetted`, I-0023).
- **Eating spots F-0036–F-0045 (operator claims caveated; 90-day clock):**
  - F-0036 Le Botaniste SoHo (ready; small chain; "100% Organic" current menu vs
    earlier "99% organic" coverage).
  - F-0037 Springbone Greenwich Village (ready; local chain; operator claim; bowls
    ~$14–$19).
  - F-0038 Souen (ready; operator claim; hours conflict — call ahead; macrobiotic ≠
    medical treatment).
  - F-0039 Lighthouse BK (`vetted`; independent; operator claim; partial sourcing).
  - F-0040 Bunna Cafe (`vetted`; plant-based; organic NOT verified).
  - F-0041 Beets and Carrots (`vetted`; farm-to-table ≠ certified organic; no dated
    official prices).
  - F-0042 Tufino (`vetted`; broad, non-itemized organic claim; vegan/GF swap ~+$3).
  - F-0043 Moss Café (`vetted`; kosher dairy; operator-stated sourcing; hours conflict).
  - F-0044 Mae Mae Café (`vetted`; group-owned by Great Performances; some meat;
    partial organic sourcing; hours conflict).
  - F-0045 abcV (`vetted`; Jean-Georges group; plant-forward; partial organic sourcing;
    not certified organic).

### Ideas advanced (37)

- **Ready and scheduled in the placeholder calendar (20):**
  - Tips: I-0001 rinse-don't-soak (Jan 4); I-0002 organic label decoder (Jan 5);
    I-0008 after-meal walk (Jan 6); I-0003 PLU sticker myth-check (Jan 7); I-0006 fiber
    handful (Jan 8); I-0007 thirst guide (Jan 11); I-0005 food-combining myth-check
    (Jan 12); I-0004 eat-the-spinach Dirty Dozen myth-check (Jan 13); I-0010 SNAP
    Health Bucks at Union Square (Jan 14); I-0011 compost habit (Jan 15).
  - NYC things: I-0013 Tucker Square (Jan 4); I-0021 Sound Bath (Jan 5); I-0022 Wave
    Hill weekend (Jan 6); I-0015 Grand Army Plaza (Jan 7); I-0014 Fort Greene +
    McCarren (Jan 8); I-0024 Le Botaniste SoHo (Jan 11); I-0026 Souen (Jan 12);
    I-0025 Springbone (Jan 13); I-0012 Union Square weekday (Jan 14); I-0016 Queens
    Sunday markets (Jan 15).
  - Note: "scheduled in the placeholder calendar" means assigned a placeholder date in
    `04-launch-calendar-14d.md`; idea statuses remain `ready` until a real launch date
    is confirmed.
- **Ready backlog (7):** I-0009 protein timing myth-check; I-0017 Tompkins Square;
  I-0018 Abingdon Square; I-0019 St. George; I-0023 February Bronx nature events;
  I-0027 Lighthouse BK; I-0028 Bunna Cafe.
- **Developing (6):** I-0020 Bronx Borough Hall (2027 dates TBA); I-0029 Beets and
  Carrots; I-0030 Tufino; I-0031 Moss Café; I-0032 Mae Mae Café; I-0033 abcV.
- **Seeds (4):** I-0034 East Village Organic + LifeThyme (TikTok-only); I-0035 Agavi
  (TikTok-only, location unconfirmed); I-0036 healthy-ish guide refresh (guides
  captured); I-0037 Prospect Park free summer fitness (Tier D format lead).
- **Startup assets:** `starter-pack/00-welcome-sequence.md` (4 pre-opening emails),
  `01-issue-template.md`, `02-sample-issue.md` (full first issue with claim map and
  editorial notes), `03-voice-and-safety.md`, `04-launch-calendar-14d.md`,
  `05-subject-and-cta-bank.md`, `06-pre-send-checklist.md`, `README.md`.

### Exclusions, flags, and decisions

- **Excluded from facts:** New Year's Day Super Hike (Jan 1, 2027, Prospect Park) and
  the Jan 1, 2027 DUMBO/Abhaya $10 restorative yoga listing — both fall before the
  placeholder launch week; the yoga class was also not confirmed on the studio's own
  schedule. Recorded as notes in the web inbox and the calendar's exclusion list, not
  as S/F records; revisit for 2028.
- **Excluded from facts:** Abracadabra Magic Diner (site 403; only indexed official
  page/snippets, hours uncertain) and Nature's Grill Cafe (site 403; best coverage
  2018; 2021 federal indictment of co-founder Anastasios "Taso" Verteouris with case
  outcome unverified — restaurant not charged; excluded for recency/access/legal
  flags). Neither is in `sources.yaml`.
- **Excluded:** NYRR Open Run Shore Road (location/entrance inconsistency); Soundawn
  private sound baths ($135+); World Trade Center Winter Wellness (stale 2026 dates).
- **Organic/ownership flags kept in caveats:** Bunna Cafe is plant-based only, organic
  unverified; Mae Mae (Great Performances) and abcV (Jean-Georges group) are
  group-owned, not independent, and not certified organic; Le Botaniste and Springbone
  are small chains; Lighthouse BK sourcing is operator-stated and partial; Grand Army
  Plaza's Evolutionary Organics is Certified Naturally Grown, not USDA Organic; Tucker
  Square's Prospect Hill Orchards is "some certified organic"; St. George has no
  confirmed organic vendor; Union Square Health Bucks rule scoped to Union Square only.
- **EWG (Tier C):** 2026 Dirty Dozen page was verified earlier in Chrome; automated
  curl returned 403. Published date left `null`. Always attributed; paired with the
  2024 peer-reviewed screening risk assessment (S-0009) and with FDA washing guidance.
- **Washing review (S-0010):** all authors affiliated with EWG and lab studies used
  high solution concentrations; kept as Tier A background with caveats, not as a
  soaking recommendation. FDA/Food Code stay primary.
- **Journal kind added:** `journal` added to `SOURCE_KINDS` in `scripts/audit_content.py`
  and the source template comment (peer-reviewed articles previously had no fitting
  kind).
- **Rights:** all TikTok entries `discovery-only`; organization/venue/event pages
  `quotable-short`; US government/eCFR pages `public-domain`; open-access review
  (`licensed`, CC BY 4.0). No third-party text copied beyond short attributed
  paraphrases in the inbox captures.
- **Launch date:** none confirmed. Placeholder 14-day calendar begins Monday,
  January 4, 2027: 10 weekday issues Mon Jan 4–Fri Jan 15, 2027 (weekends skipped; MLK
  Day Jan 18 is after the window). All dates/issue IDs in starter-pack drafts are
  marked placeholders. This batch is committed locally only; nothing is pushed to
  GitHub until the user confirms.

### Audit

- Command: `python3 scripts/audit_content.py --check --as-of 2026-12-26` (and full
  summary run without `--check`).
- Result: **PASS** — 0 errors, 0 warnings, 0 due for review. First run failed on 6
  `invalid kind 'journal'` errors; fixed by adding `journal` to the validator's allowed
  kinds and template (see above).
- Live counts after fix: 57 sources, 45 facts, 37 ideas.

### Gaps found / next sourcing backlog

1. **Staten Island:** only one idea (St. George market) and zero eating spots or
   events; no confirmed organic vendor at St. George. Confirm Rabbits' Run Farm and
   current vendor certifications with GrowNYC or the market manager; find Staten
   Island organic-minded spots and free/low-cost wellness events.
2. **Bronx:** no year-round Greenmarket with verified organic vendors; Bronx Borough
   Hall is seasonal and 2027 dates are TBA. Find a year-round Bronx market with
   certified organic stalls; verify Moss Café and Mae Mae hours by phone; convert
   Moss Café/Mae Mae to `ready`.
3. **Queens:** Tufino is the only spot lead and not yet `ready`; search Astoria,
   Jackson Heights, and Flushing for organic-leaning spots and Queens wellness events.
4. **Spots:** confirm hours/menus/prices for I-0029–I-0033; verify East Village Organic
   and LifeThyme official sites (addresses, hours, ownership, price signals, organic
   claims) for I-0034; locate Agavi for I-0035; recheck The Infatuation/Eater guides
   and remove closed venues.
5. **Events:** calendar coverage beyond January 15 is thin; the only February ideas
   are I-0023 (Feb 7 & 13). Sweep February–March 2027 wellness events in all five
   boroughs, especially free/low-cost and no-registration options; add Brooklyn and
   Queens events.
6. **Seasonal produce:** build a month-by-month NYC seasonal produce fact set
   (GrowNYC, Cornell Cooperative Extension, NYC DOH) and a "what's in season now"
   idea format.
7. **Market map:** manually capture the NYC DOH Farmers Market Map 2026 (S-0031, 403
   via curl) so Queens/Bronx markets (Corona, Cunningham Park, Hunts Point, etc.) can
   be verified; check whether any list organic vendors.
8. **Prices & budgets:** add verified price signals and budget guidance from official
   pages; keep TikTok price anecdotes as discovery only. Recheck SNAP/Health Bucks for
   the 2027 program year and whether other GrowNYC markets double SNAP.
9. **Launch blockers:** confirm launch date and sending backend; replace the site's
   `mailto:` form; recheck every event 7 days before send (Jan 1 for Jan 8 events) and
   every market page on send morning; then set calendar ideas to `scheduled`.
10. **Recipes/cooking:** recipe-level facts and storage/how-to facts are not yet in the
    bank; consider a "market basket, cooked tonight" idea format once food-safety
    storage facts are sourced.
11. **Ownership/legal checks:** for any new venue lead, record ownership group and
    check recent news/legal flags before logging (lesson from Nature's Grill).

---

*Next batch ID: `2027-01-XX-01` (use the actual capture date).*
