# Welcome Sequence — Pre-Opening (4 Emails)

**Status:** copy-ready drafts with placeholder timing and merge tags. Not scheduled.
**Launch date and mailing backend are not yet confirmed.**

This sequence welcomes everyone who joins the launch list before we publish Issue 1
(`02-sample-issue.md`, placeholder Monday, January 4, 2027). It runs on a simple
day-based drip: Day 0 → Day 2 → Day 4 → Day 7. All four emails use the pre-opening
footer from `03-voice-and-safety.md`.

## Timing and setup

| # | Send | Subject | Job of the email | Lead idea / facts |
| --- | --- | --- | --- | --- |
| 1 | Immediately (Day 0) | You're on the list. Here's your first small habit. | Confirm signup, set expectations, deliver one useful tip | I-0001 · F-0001 · S-0001 |
| 2 | Day 2 | One extra handful of greens (that's the whole habit) | Show how small a daily tip can be; invite a reply | I-0006 · F-0014 · S-0017 |
| 3 | Day 4 | A low-key market for your Thursday or Saturday | Make it local and concrete; gather borough requests | I-0013 · F-0022, F-0007 |
| 4 | Day 7 | Your first daily tip arrives [placeholder date] | Preview the issue format and ask for help | I-0001, I-0006 · F-0001, F-0014 |

**Before the sequence can be turned on:**

- Confirm the launch date; replace every `[placeholder date]` in Email 4.
- Connect the waiting list to a mailing backend and replace `[Unsubscribe]`,
  `[Update preferences]`, and the `mailto:` reply routing with the provider's merge
  tags or defaults. The current site form is front-end only and points at the
  placeholder address `hello@nycorganiclibrary.org`.
- Re-run the trace check below and complete `06-pre-send-checklist.md` for each email.
- When the sequence is live, update the Day counters in `CHANGES.md`. If the launch
  slips, keep the sequence running pre-opening and delay Email 4 until the date is real.
- Email 4 is written for the pre-opening phase. Once Issue 1 actually sends, stop the
  sequence or swap Email 4 for the launch announcement so readers are not told "your
  first tip arrives" after they have already received it.

**Standing pre-opening footer used in all four emails** (from
`03-voice-and-safety.md` §5; waiting-list variant). In the copy blocks below,
`[pre-opening footer]` is a placeholder for this exact block — paste it in full and
replace `[Unsubscribe]` with the provider's real unsubscribe link or merge tag:

```markdown
---
NYC Organic Library · New York City
Small habits. Nourishing food. Every day.
We're getting ready to open our doors in New York City. Until then, expect one
practical tip, one NYC thing worth knowing, and zero guilt — sent to this list only.
[Unsubscribe] · [Update preferences]
General wellness information only — not medical advice. If you have a health
condition, allergy, are pregnant, or take medication, talk with your clinician before
changing what you eat.
```

---

## Email 1 — Day 0 · Welcome + first habit

```markdown
Subject: You're on the list. Here's your first small habit.
Preheader: Thirty seconds at the sink, plus what to expect from us.

# Welcome to the library.

*You're on the list. While we get ready to open our doors in New York City, here's
one small thing you can use today.*

## Today's one tip: rinse, don't soak

Running water does most of the work. Hold your greens or fruit under the tap, rub
gently, and give firm produce — melons, cucumbers — a scrub with a clean brush. Dry
everything with a clean cloth or paper towel. Wash produce even if you plan to peel
it. And skip the soap, detergent, and commercial produce wash: they are not
recommended.

**Try it today**

1. Rinse under running water before preparing or eating.
2. Rub gently; scrub firm skins; wash before peeling.
3. Dry with a clean towel — and skip the soap.

That's the whole tip. No bowl of salt water, no special spray, no extra trip to the
store.

## What to expect from us

While we're getting ready to open, we'll send occasional notes like this one. Once
we launch, your daily tip will arrive each weekday morning: one practical tip you can
try in under ten minutes, one NYC thing worth knowing, and no guilt. We'll always
name where our information comes from.

One question before you go: what's one food habit you'd like to make easier this
year? Hit reply and tell us — we read every note.

Stay curious,
NYC Organic Library

[pre-opening footer]
```

**Internal trace (remove before send)**

```yaml
email: welcome-01
sequence_day: 0
placeholder_timing: true
idea_ids: [I-0001]
fact_ids: [F-0001]
source_ids: [S-0001]
verified_on: 2026-12-26
audience_action: "Rinse produce under running water, scrub firm skins, dry with a clean towel, skip soap."
open_questions: "Confirm launch date and backend merge tags. 'Occasional notes ... daily tip each weekday' is an editorial promise, not a fact-bank claim; keep it aligned with the final send schedule."
```

---

## Email 2 — Day 2 · One extra handful

```markdown
Subject: One extra handful of greens (that's the whole habit)
Preheader: A small fiber nudge for lunch — no meal overhaul required.

# One handful is enough.

*No new recipe, no overhaul. Just one extra handful of greens or beans at lunch.*

## Today's one tip: add a handful at lunch

Small habits are easier to keep when they're almost too small to skip. The Institute
of Medicine set the Adequate Intake for total fiber at 38 grams a day for men and
25 grams a day for women aged 19–50 (30 and 21 grams for adults 51 and older). One
extra handful of greens or beans at lunch won't hit that number on its own — and it
doesn't have to. It's a nudge in the right direction, and it stacks with whatever
you're already eating.

A few practical notes: add fiber gradually rather than all at once, and drink enough
fluids along the way. If you have a digestive condition or follow a special diet, ask
your clinician what's right for you.

**Try it at your next lunch**

1. Add one handful of spinach, arugula, or beans to whatever you're eating.
2. Notice whether it kept you full through the afternoon.
3. Repeat tomorrow if it felt easy.

Which meal would you add it to? Hit reply and tell us — and if you want, tell us the
food or health question you'd most like us to fact-check next.

Stay curious,
NYC Organic Library

[pre-opening footer]
```

**Internal trace (remove before send)**

```yaml
email: welcome-02
sequence_day: 2
placeholder_timing: true
idea_ids: [I-0006]
fact_ids: [F-0014]
source_ids: [S-0017]
verified_on: 2026-12-26
audience_action: "Add one handful of greens or beans to lunch."
open_questions: "Kept to one tip per email. The other site teaser tips (water at the desk, after-meal walk) appear in launch issues I-0007 and I-0008 instead. Confirm launch date and backend merge tags."
```

---

## Email 3 — Day 4 · One NYC thing

```markdown
Subject: A low-key market for your Thursday or Saturday
Preheader: Tucker Square is open year-round near Lincoln Center.

# A winter market worth a tote bag.

*If one of your small habits is cooking more at home, a year-round market makes it
easier — and winter is no reason to wait.*

## One NYC thing: Tucker Square Greenmarket

**Upper West Side / Lincoln Square, Manhattan**

Year-round on Thursdays and Saturdays, 8 a.m. to 4 p.m., at West 66th Street and
Columbus Avenue — a short walk from Lincoln Center.

GrowNYC's producer list includes Prospect Hill Orchards, which sells some
certified-organic fruit. "Some" is the important word: ask at the stall which
varieties qualify before you fill your bag.

[Get the market details](https://grownyc.org/locations/tucker-square-greenmarket/)

**A sticker tip while you're there:** a five-digit PLU code starting with 9 signals
organic produce, and a four-digit code is conventional. The codes are voluntary, so
it's always fair to ask the farmer.

Which borough should we feature next? Hit reply and tell us — we're mapping markets
for readers all over the city.

Stay curious,
NYC Organic Library

[pre-opening footer]
```

**Internal trace (remove before send)**

```yaml
email: welcome-03
sequence_day: 4
placeholder_timing: true
idea_ids: [I-0013, I-0003]
fact_ids: [F-0022, F-0007]
source_ids: [S-0022, S-0006]
discovery_lead_ids: [S-0050]
verified_on: 2026-12-26
event_or_venue_recheck: "Recheck GrowNYC Tucker Square page on the morning of send (producer attendance rotates; 90-day clock from 2026-12-26)."
audience_action: "Visit Tucker Square on a Thursday or Saturday; ask at Prospect Hill Orchards which fruits are certified organic."
open_questions: "Keep 'some certified-organic fruit' wording. S-0050 (TikTok) was the discovery lead only and is not in copy."
```

---

## Email 4 — Day 7 · Pre-opening preview

```markdown
Subject: Your first daily tip arrives [placeholder date]
Preheader: What to expect when our doors open — and how to help us get ready.

# We're getting the library ready.

*Our first issue is planned for [placeholder date — confirm before send]. Here's
what will land in your inbox.*

## What a daily tip will look like

- **One practical tip, every weekday morning.** Something you can use in ten minutes
  or less — like rinsing greens under running water instead of soaking them, or
  adding one extra handful of greens to lunch.
- **One NYC thing.** A market, a neighborhood spot, or a free event worth your time,
  checked before we send it. You'll always get the day, time, borough, and what it
  costs when there is a cost.
- **One clear source note.** We name where our information comes from and when we
  checked it, so you can decide for yourself.

No fads, no guilt: just small, doable choices inspired by books, real food, and New
York City life.

## Help us build the first month

Our first issue is planned for **[placeholder date — confirm before send]**. Until
then, you can find our launch page at
https://jasleeng.github.io/nyc-organic-library/.

Two quick favors — hit reply and tell us:

1. Which neighborhood or borough should we cover first?
2. What's one food or health question you'd like us to fact-check?

We read every note, and your answers shape what we source next.

Stay curious,
NYC Organic Library

[pre-opening footer]
```

**Internal trace (remove before send)**

```yaml
email: welcome-04
sequence_day: 7
placeholder_timing: true
idea_ids: [I-0001, I-0006]
fact_ids: [F-0001, F-0014]
source_ids: [S-0001, S-0017]
verified_on: 2026-12-26
audience_action: "Reply with a neighborhood to cover and a food or health question to fact-check; browse the launch page."
open_questions: "Replace both [placeholder date] slots with the confirmed launch date. The launch page and signup form live at https://jasleeng.github.io/nyc-organic-library/ and the form still uses a placeholder mailto. If Issue 1 sends before Day 7 for some subscribers, skip or rewrite this email. 'What it costs when there is a cost' and 'weekday' are editorial promises to keep consistent with calendar."
```

---

## Cross-email checks

- **Every factual sentence** above resolves to a ready fact (`F-0001`, `F-0014`,
  `F-0022`, `F-0007`) and source. No Tier D source is used as evidence. Water and the
  after-meal walk are not in these emails; they appear in the launch calendar
  (`I-0007`, `I-0008`).
- **Health safety:** no detox, cure, cleanse, or weight-loss claims. Medical caveats
  are included for fiber ("add gradually," fluids, clinician for digestive conditions
  or special diets). The footer carries the general "not medical advice" line.
- **One tip per email:** each welcome note carries a single idea, matching the issue
  template and `03-voice-and-safety.md`.
- **Organic nuance:** Tucker Square is not described as an all-organic market;
  Prospect Hill Orchards is "some certified-organic fruit." PLU codes are described as
  voluntary and not certification.
- **Links:** only `https://grownyc.org/locations/tucker-square-greenmarket/` and
  `https://jasleeng.github.io/nyc-organic-library/` appear; both were checked in this
  batch. Re-test at send.
- **Lists:** if the backend supports a welcome tag, apply it at signup and remove it
  after Email 4 or at launch, whichever comes first.
