# Pre-Send Checklist

Copy this checklist into the issue's working doc (or the PR/commit message) and tick
every line before pressing send. An issue does not ship with an unchecked box unless
the editor writes why in `open_questions` and records it in `CHANGES.md`.

**Issue ID:** `YYYY-MM-DD--short-slug` (placeholder date? yes / no)
**Editor:** ____________  **Send date:** ____________  **Checklist run on:** ____________

---

## 1. Schedule and gating

- [ ] The launch date and sending backend are confirmed (not placeholder). If either
      is still unconfirmed, **do not send**.
- [ ] The issue is on the launch calendar (`04-launch-calendar-14d.md`) or a later
      dated plan, and its tip idea + NYC thing idea are both `ready` (or `scheduled`).
- [ ] The issue ID in the draft matches the calendar and the internal trace.
- [ ] Holiday/market-day alignment checked (for example MLK Day, GrowNYC holiday
      closures, Jewish holidays for kosher venues, market weekdays).
- [ ] Recipient segment/list is correct; welcome sequence is not duplicating this send.

## 2. Traceability — chain from every factual sentence

- [ ] Every factual sentence in "Today's one tip" and "One NYC thing" maps to a
      `vetted`, `ready`, or `used` fact card (never `candidate`, never a Tier D source
      as evidence).
- [ ] Each fact's `source_ids` are all real `S-####` records; each source URL is live
      and matches the registry (no un-registered pages, no tracker parameters).
- [ ] The internal trace lists `idea_ids`, `fact_ids`, and `source_ids`; the copy
      does not contain internal IDs or the trace block.
- [ ] `discovery_lead_ids` (TikTok, blogs, guides) are separated from evidence and
      are not described as proof in copy.
- [ ] Facts marked `used` in a prior issue were not recycled without a new angle; if
      a fact ran before, the idea still feels fresh.
- [ ] Idea, fact, and source cards are updated to match what actually went out
      (including `used_in`, `seen_count`, status) **after** send.

Run the audit before final proof (requires PyYAML):

```bash
python3 scripts/audit_content.py --check --as-of YYYY-MM-DD
```

- [ ] Audit passes with zero errors and zero warnings.
- [ ] Any record due for review on the send date has been re-verified or replaced;
      one-off event facts/ideas whose date has passed (including from earlier sends)
      are retired with a reason, never deleted, so they do not sit as overdue.

## 3. Freshness and live rechecks

- [ ] **Events:** listing re-verified **7 days before** the send date and again on
      send morning — date, time, time zone, venue, address, cost/optional donation,
      RSVP/registration requirement, age restrictions, weather/cancellation note, and
      live event URL.
- [ ] **Markets:** GrowNYC (or operator) page rechecked within 90 days and on market
      morning — day(s), hours, address/corner, season status, producer list, compost
      hours, SNAP/Health Bucks rule, holiday or weather closure. "Producer list
      rotates; confirm before you go" caveat is in copy where relevant.
- [ ] **Spots:** venue's own current site/menu/hours checked within 90 days and on
      send day; price signal matches the official page or is clearly marked as
      changing/third-party; ownership/chain/group status is stated accurately.
- [ ] **Labels/food safety/habits:** source pages or studies unchanged since
      `verified_on`; no new FDA/USDA/IFPS/guideline update that changes the advice.
- [ ] **Benefit programs:** SNAP/EBT/Health Bucks rule checked against the current
      program year and scoped to the specific market where verified.
- [ ] **Placeholder dates removed** from copy, subject, preheader, CTA links, and
      footer. No "TODO", "[placeholder", or "TBD" remains in the sent version.

## 4. Claims, caveats, and health safety

- [ ] No disease, cure, detox, cleanse, "miracle," "superfood," "fat-burning," or
      weight-loss promises; no "guilt-free" / "clean eating" moralizing.
- [ ] **Produce washing:** running water, gentle rub, scrub firm skins, dry with a
      clean cloth/paper towel; wash even if peeling; no soap, detergent, bleach, or
      commercial produce wash; no promise to remove all bacteria or pesticides.
- [ ] **Organic labels:** "100% organic" = 100%; "organic" = at least 95% organic
      ingredients excluding salt/water; "made with organic" = at least 70% and no USDA
      seal; organic is not pesticide-free; PLU codes are voluntary and not
      certification; "8" does not mean GMO.
- [ ] **EWG / Dirty Dozen (Tier C):** EWG is named as an advocacy group and
      attributed; the 2024 peer-reviewed screening risk assessment counterpoint is in
      the copy; no instruction to avoid greens or any produce.
- [ ] **Food combining:** labeled as a traditional practice with limited evidence;
      no "detox" framing, no blanket medical claims.
- [ ] **Habits:** exact study population/qualifier kept (for example, the after-meal
      walk study was 41 adults with type 2 diabetes; it measured post-meal glucose,
      not weight loss). The "ask your clinician" caveat is present for pregnancy,
      medication, diabetes, fluid-restricted diets, digestive conditions, or allergies
      where relevant.
- [ ] **Operator claims:** "organic" at a restaurant or market stall is described as
      the venue's own claim unless third-party certified; partial/menu-specific claims
      are not written as whole-menu or whole-market promises. Bunna Cafe is not called
      organic; Mae Mae and abcV are not called independent/certified organic; Le
      Botaniste and Springbone are identified as small chains if relevant.
- [ ] **Tier C attribution:** any advocacy or individual expert claim is attributed
      in the sentence ("EWG's guide lists…").
- [ ] Standing disclaimer and pre-opening/launch-list footer lines are present and
      correctly worded (`03-voice-and-safety.md` §5).
- [ ] No invented first-person experience ("we visited", "we tasted") unless a real
      team member did and the copy notes when.

## 5. Copy, voice, and format

- [ ] One tip idea only; one NYC thing only; one primary CTA only.
- [ ] Body copy 250–400 words (headline through sign-off, excluding footer); one idea
      per screen; short paragraphs.
- [ ] Headline is concrete (no stock wellness clichés); dek says what the reader
      walks away with.
- [ ] Steps start with verbs and stay short; NYC thing includes neighborhood, borough,
      day/time (or date/time for events), cost/access cue, and link where useful.
- [ ] Voice pass against `03-voice-and-safety.md` §1 word watch (no "detox," "clean
      eating," "toxin-free," "pesticide-free" for organic, "studies show" without a
      named source, or vague "local farms").
- [ ] Names, addresses, boroughs, dates, times, prices, and URLs proofread against the
      source cards and checked by a second reader.
- [ ] "Why we're sure" note names the source(s) and checked date in reader-friendly
      language, with no internal IDs.

## 6. Links, rendering, and accessibility

- [ ] Every link clicked and live in the send-day browser/device; primary CTA and
      "Why we're sure" links go to the intended page (not a homepage or 404).
- [ ] Subject ≤60 characters; preheader 40–70 characters and adds information.
- [ ] Preview text does not repeat the subject; no broken merge tags
      (`*|FNAME|*`-style or provider equivalent); fallback rendering checked with
      missing first name.
- [ ] `[Unsubscribe]` and `[Update preferences]` links resolve to the provider's real
      pages; `mailto:` reply address is live and monitored.
- [ ] Plain-text version reads cleanly; links are descriptive; images (if any) have
      alt text; color is not the only signal; headings/bullets are semantic.
- [ ] Test send to at least one desktop and one mobile client (Gmail web, Apple Mail
      or iOS, Outlook if the list includes it); check dark mode if supported.
- [ ] Sender name, reply-to, and physical/organizational footer line are correct;
      spam score / authentication (SPF/DKIM/DMARC via provider) is green.

## 7. Final sign-off and bookkeeping

- [ ] Internal trace removed from the email body; the trace is saved in the issue
      archive or CMS notes.
- [ ] Second-reader sign-off: ____________ (initials / date).
- [ ] Test send approved: ____________.
- [ ] After send: mark idea `scheduled` → `sent`; add issue ID to `used_in` on the
      facts and ideas used; log the send and any changes in `CHANGES.md`
      (append-only), including subject line and send date.
- [ ] After send: capture replies worth keeping in `sources/inbox/` and add any new
      questions to the ideas backlog.
- [ ] If a correction is needed after send: fix the fact/idea card, log it in
      `CHANGES.md`, and add a visible correction note to the next issue.

---

## Copy-paste checks for the editor

```bash
# 1. Validate the banks as of the intended send date
python3 scripts/audit_content.py --check --as-of 2027-01-04

# 2. Find every card connected to an issue's ideas/facts (example: sample issue)
grep -n -E 'I-0001|I-0013' ideas/ideas.yaml
grep -n -E 'F-0001|F-0002|F-0022' fact-bank/facts.yaml
grep -n -E 'S-0001|S-0002|S-0022' sources/sources.yaml

# 3. Confirm no stale/placeholder markers survived in a draft
grep -n -i -E 'placeholder|TODO|TBD|\[confirm' starter-pack/02-sample-issue.md
# (expected hits only in the "do not send" notes until the launch date is real)
```

## Short version for low-risk evergreen issues

For a no-event, no-venue issue (for example a habits-only email):
audit passes → all facts vetted+ and not due → no unsupported health claims → word
watch pass → footer/disclaimer/links checked → trace removed → second reader → send
→ `used_in` + `CHANGES.md`.
