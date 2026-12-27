# Starter Issue Template

One template, reused. Target 250–400 words. The reader sees the left column; the editor
keeps the internal trace at the bottom until send.

## Copy-ready skeleton

```markdown
Subject: [see 05-subject-and-cta-bank.md — place-specific or question-form]
Preheader: [one sentence that completes the subject; 40–70 characters]
Issue ID: YYYY-MM-DD--short-slug

# [Headline — 3–8 words, warm and concrete]

*[Dek — one sentence that says what the reader will walk away with.]*

## Today's one tip

[50–90 words. One idea. Plain English. Present tense. No jargon. Name the fact(s)
this rests on in the internal trace, not in the reader-facing copy.]

**Try it in the next 10 minutes**

1. [Verb-first step, ≤15 words.]
2. [Verb-first step, ≤15 words.]
3. [Optional finishing step or way to make it stick.]

## One NYC thing

**[Name of place / market / event]** · [Neighborhood, Borough]
[What it is, when it happens, what makes it useful now — 60–100 words. For markets,
include day(s), hours, location, and one insider move. For events, include date, time,
cost, and a link. For spots, include address, what to order or ask, and a price signal.]

[One clear CTA button or link: "See the market map" / "Save your spot" / "Get the
details". Use the real URL from the source registry.]

## Why we're sure

[Reader-facing source note, e.g. "Food-safety guidance: FDA, Selecting and Serving
Produce Safely (updated March 5, 2024). Market hours: GrowNYC, checked December 26,
2026."]

[Reply prompt — one question. "Hit reply and tell us…"]

[Sign-off]
Stay curious,
NYC Organic Library

---
NYC Organic Library · New York City
Small habits. Nourishing food. Every day.
You're getting this because you joined the launch list. [Unsubscribe] · [Update preferences]
General wellness information only — not medical advice. If you have a health condition,
allergy, are pregnant, or take medication, talk with your clinician before changing what
you eat.
```

## Internal trace — keep in the draft, remove before send

```yaml
issue_id: YYYY-MM-DD--short-slug
idea_ids: [I-0000]
fact_ids: [F-0000, F-0000]
source_ids: [S-0000, S-0000]
verified_on: 2026-12-26
event_or_venue_recheck: 2026-12-26   # within freshness clock / 7 days for events
audience_action: "one action the reader can take"
open_questions: ""
```

## Editorial rules for filling it

- **Headline:** concrete noun + benefit. "Wash the greens. Then dry them." Not "The
  ultimate wellness routine."
- **Tip:** one idea only. If a second tip sneaks in, cut it or save it for another issue.
- **Steps:** start each step with a verb; no step longer than 15 words; total under 60
  seconds to read.
- **NYC thing:** must match the fact's `scope.borough` and `scope.season`; name the
  neighborhood and borough; include an access cue (subway, market day, SNAP/Health
  Bucks, price range) where relevant.
- **CTA:** one primary ask. Reply prompts build list health; link CTAs only when the link
  is live and verified.
- **Source note:** reader-friendly, names the source and checked date. No internal IDs.
- **Fact IDs:** every factual sentence in the draft maps to a vetted+ fact; event/venue
  lines are also refreshed against the source on the day of send.
- **Before sending:** delete the internal trace, run
  `python3 scripts/audit_content.py --check`, and complete
  `06-pre-send-checklist.md`.
