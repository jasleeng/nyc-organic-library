#!/usr/bin/env python3
"""Audit the NYC Organic Library content system.

Validates cross-references, schemas, evidence tiers, freshness clocks, and prints a
coverage summary for the fact bank, idea bank, and source registry.

Usage:
    python3 scripts/audit_content.py
    python3 scripts/audit_content.py --check
    python3 scripts/audit_content.py --strict --as-of 2027-03-01
"""
from __future__ import annotations

import argparse
import sys
from collections import Counter
from datetime import date
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    print("ERROR: PyYAML is required (python3 -m pip install pyyaml)", file=sys.stderr)
    raise SystemExit(2)

ROOT = Path(__file__).resolve().parent.parent

SOURCE_KINDS = {
    "tiktok", "blog", "market-board", "org", "guideline", "journal", "venue-site",
    "event-listing",
}
SOURCE_TIERS = {"A", "B", "C", "D"}
SOURCE_TIER_RANK = {"A": 0, "B": 1, "C": 2, "D": 3}
SOURCE_RIGHTS = {"discovery-only", "quotable-short", "licensed", "public-domain"}
SOURCE_STATUSES = {"captured", "vetted", "stale"}

FACT_TYPES = {"produce", "label", "market", "habit", "how-to", "myth-check", "city-life"}
FACT_TIERS = {"A", "B", "C"}
FACT_STATUSES = {"candidate", "vetted", "ready", "used", "retired"}
FACT_PUBLISHABLE = {"vetted", "ready", "used"}

IDEA_FORMATS = {"daily-tip", "spot-guide", "market-guide", "event-roundup", "how-to", "myth-check"}
IDEA_STATUSES = {"seed", "developing", "ready", "scheduled", "sent", "retired"}
IDEA_CLEARED = {"ready", "scheduled", "sent"}

BOROUGHS = {"any", "Manhattan", "Brooklyn", "Queens", "Bronx", "Staten Island"}
SEASONS = {"any", "spring", "summer", "fall", "winter"}

ID_PREFIX = {"sources": "S", "facts": "F", "ideas": "I"}

errors: list[str] = []
warnings: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


def load_list(relpath: str) -> list[dict]:
    path = ROOT / relpath
    if not path.exists():
        err(f"{relpath}: file not found")
        return []
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        err(f"{relpath}: invalid YAML: {exc}")
        return []
    if data is None:
        return []
    if not isinstance(data, list):
        err(f"{relpath}: top level must be a YAML list")
        return []
    for i, item in enumerate(data, 1):
        if not isinstance(item, dict):
            err(f"{relpath}: item #{i} is not a mapping")
    return [x for x in data if isinstance(x, dict)]


def parse_date(value, label: str) -> date | None:
    if value is None:
        return None
    if isinstance(value, date):
        return value
    try:
        return date.fromisoformat(str(value))
    except ValueError:
        err(f"{label}: invalid date {value!r} (expected YYYY-MM-DD)")
        return None


def require_fields(record: dict, kind: str, rid: str, fields: list[str]) -> None:
    for field in fields:
        if field not in record:
            err(f"{kind} {rid}: missing required field '{field}'")


def check_ids(kind: str, records: list[dict]) -> dict[str, dict]:
    prefix = ID_PREFIX[kind]
    by_id: dict[str, dict] = {}
    expected = 1
    for idx, rec in enumerate(records, 1):
        rid = rec.get("id")
        if not isinstance(rid, str) or not rid.startswith(f"{prefix}-") or not rid[2:].isdigit():
            err(f"{kind} item #{idx}: bad or missing id {rid!r}")
            continue
        if len(rid) != len(prefix) + 5:
            warn(f"{kind} {rid}: expected four digits after '{prefix}-'")
        if rid in by_id:
            err(f"{kind}: duplicate id {rid}")
            continue
        by_id[rid] = rec
        num = int(rid[2:])
        if num != expected:
            warn(f"{kind}: id sequence gap at {rid} (expected {prefix}-{expected:04d}); IDs are never reused, so gaps are informational only")
        expected = num + 1
    return by_id


def validate_sources(sources: list[dict], as_of: date) -> dict[str, dict]:
    by_id = check_ids("sources", sources)
    required = [
        "id", "kind", "title", "creator", "url", "published_on", "accessed_on",
        "reliability", "summary", "hashtags", "place_scope", "usable_for", "rights",
        "status", "next_review", "inbox_ref",
    ]
    seen_urls: dict[str, str] = {}
    for sid, s in by_id.items():
        require_fields(s, "source", sid, required)
        if s.get("kind") not in SOURCE_KINDS:
            err(f"source {sid}: invalid kind {s.get('kind')!r}")
        if s.get("reliability") not in SOURCE_TIERS:
            err(f"source {sid}: invalid reliability {s.get('reliability')!r}")
        if s.get("rights") not in SOURCE_RIGHTS:
            err(f"source {sid}: invalid rights {s.get('rights')!r}")
        if s.get("status") not in SOURCE_STATUSES:
            err(f"source {sid}: invalid status {s.get('status')!r}")
        url = str(s.get("url") or "")
        if not (url.startswith("http://") or url.startswith("https://")):
            err(f"source {sid}: url must start with http(s)://")
        normalized = url.split("#", 1)[0].rstrip("/")
        if "?" in normalized and any(
            p in normalized.lower() for p in ("utm_", "fbclid", "gclid", "igshid", "ref=")
        ):
            warn(f"source {sid}: URL contains tracking parameters; normalize it ({url})")
        if normalized in seen_urls:
            err(f"source {sid}: duplicate normalized URL also used by {seen_urls[normalized]}")
        else:
            seen_urls[normalized] = sid
        parse_date(s.get("published_on"), f"source {sid}.published_on")
        accessed = parse_date(s.get("accessed_on"), f"source {sid}.accessed_on")
        if accessed and accessed > as_of:
            warn(f"source {sid}: accessed_on {accessed} is after audit date {as_of}")
        review = parse_date(s.get("next_review"), f"source {sid}.next_review")
        if review and review < as_of and s.get("status") != "stale":
            warn(f"source {sid}: review date {review} has passed (status: {s.get('status')})")
        ps = s.get("place_scope")
        if not isinstance(ps, dict) or ps.get("borough") not in BOROUGHS:
            err(f"source {sid}: place_scope.borough must be one of {sorted(BOROUGHS)}")
        if not isinstance(s.get("hashtags"), list):
            err(f"source {sid}: hashtags must be a list")
        if not isinstance(s.get("usable_for"), list):
            err(f"source {sid}: usable_for must be a list")
        if s.get("reliability") == "D" and s.get("rights") != "discovery-only":
            warn(f"source {sid}: Tier D source should normally be discovery-only")
        inbox_ref = s.get("inbox_ref")
        if inbox_ref and not (ROOT / str(inbox_ref)).exists():
            warn(f"source {sid}: inbox_ref file not found: {inbox_ref}")
    return by_id


def validate_facts(facts: list[dict], sources: dict[str, dict], as_of: date) -> dict[str, dict]:
    by_id = check_ids("facts", facts)
    required = [
        "id", "claim", "plain_tip", "type", "tags", "scope", "evidence_tier", "caveats",
        "source_ids", "status", "verified_on", "review_after", "seen_count", "used_in", "notes",
    ]
    seen_claims: dict[str, str] = {}
    for fid, f in by_id.items():
        require_fields(f, "fact", fid, required)
        if f.get("evidence_tier") not in FACT_TIERS:
            err(f"fact {fid}: evidence_tier must be A, B, or C (Tier D is never a fact)")
        if f.get("status") not in FACT_STATUSES:
            err(f"fact {fid}: invalid status {f.get('status')!r}")
        types = f.get("type")
        if not isinstance(types, list) or not types or any(t not in FACT_TYPES for t in types):
            err(f"fact {fid}: type must be a non-empty list from {sorted(FACT_TYPES)}")
        if not isinstance(f.get("tags"), list) or not f.get("tags"):
            err(f"fact {fid}: tags must be a non-empty list")
        scope = f.get("scope")
        if not isinstance(scope, dict):
            err(f"fact {fid}: scope must be a mapping")
        else:
            if scope.get("borough") not in BOROUGHS:
                err(f"fact {fid}: scope.borough must be one of {sorted(BOROUGHS)}")
            if scope.get("season") not in SEASONS:
                err(f"fact {fid}: scope.season must be one of {sorted(SEASONS)}")
        if f.get("evidence_tier") == "C" and not str(f.get("caveats", "")).strip():
            err(f"fact {fid}: Tier C facts require caveats")
        source_ids = f.get("source_ids")
        if not isinstance(source_ids, list) or not source_ids:
            err(f"fact {fid}: at least one source_id is required")
            source_ids = []
        supporting_tiers = []
        for sid in source_ids:
            src = sources.get(sid)
            if not src:
                err(f"fact {fid}: unknown source_id {sid}")
                continue
            supporting_tiers.append(src.get("reliability"))
            if src.get("status") == "stale" and f.get("status") in FACT_PUBLISHABLE:
                err(f"fact {fid}: relies on stale source {sid} but has status '{f.get('status')}'")
        if supporting_tiers and f.get("evidence_tier") in FACT_TIERS:
            best = min((SOURCE_TIER_RANK.get(t, 9) for t in supporting_tiers), default=9)
            if best == 3 or best > SOURCE_TIER_RANK[f["evidence_tier"]]:
                err(
                    f"fact {fid}: evidence_tier {f['evidence_tier']} is stronger than its best source "
                    f"({sorted(set(supporting_tiers))}); a fact needs at least one source at its own tier or higher"
                )
        verified = parse_date(f.get("verified_on"), f"fact {fid}.verified_on")
        review = parse_date(f.get("review_after"), f"fact {fid}.review_after")
        if verified and review and review < verified:
            err(f"fact {fid}: review_after {review} is before verified_on {verified}")
        if isinstance(f.get("seen_count"), bool) or not isinstance(f.get("seen_count"), int) or f["seen_count"] < 1:
            err(f"fact {fid}: seen_count must be an integer >= 1")
        used_in = f.get("used_in")
        if not isinstance(used_in, list):
            err(f"fact {fid}: used_in must be a list")
            used_in = []
        if f.get("status") == "used" and not used_in:
            err(f"fact {fid}: status 'used' requires at least one entry in used_in")
        if used_in and f.get("status") not in {"used", "ready"}:
            warn(f"fact {fid}: has used_in entries but status is {f.get('status')!r}")
        claim_key = " ".join(str(f.get("claim", "")).lower().split())
        if claim_key in seen_claims:
            warn(f"fact {fid}: claim duplicates {seen_claims[claim_key]} (merge rather than duplicate)")
        else:
            seen_claims[claim_key] = fid
        if f.get("status") in {"ready", "used"} and review and review < as_of:
            warn(f"fact {fid}: {f.get('status')} fact is due for review (review_after {review})")
        if f.get("status") == "ready" and not str(f.get("plain_tip", "")).strip():
            err(f"fact {fid}: ready facts need a plain_tip")
        if len(str(f.get("plain_tip", "")).split()) > 32:
            warn(f"fact {fid}: plain_tip is longer than 32 words")
    return by_id


def validate_ideas(ideas: list[dict], facts: dict[str, dict], sources: dict[str, dict], as_of: date) -> dict[str, dict]:
    by_id = check_ids("ideas", ideas)
    required = [
        "id", "title", "angle", "format", "reader_doable_in", "fact_ids", "source_ids",
        "place", "timing", "status", "priority", "cta", "updated", "notes",
    ]
    for iid, idea in by_id.items():
        require_fields(idea, "idea", iid, required)
        if idea.get("format") not in IDEA_FORMATS:
            err(f"idea {iid}: invalid format {idea.get('format')!r}")
        status = idea.get("status")
        if status not in IDEA_STATUSES:
            err(f"idea {iid}: invalid status {status!r}")
        if idea.get("priority") not in {1, 2, 3}:
            err(f"idea {iid}: priority must be 1, 2, or 3")
        parse_date(idea.get("updated"), f"idea {iid}.updated")
        place = idea.get("place")
        if not isinstance(place, dict) or place.get("borough") not in BOROUGHS:
            err(f"idea {iid}: place.borough must be one of {sorted(BOROUGHS)}")
        timing = idea.get("timing")
        if not isinstance(timing, dict) or timing.get("season") not in SEASONS:
            err(f"idea {iid}: timing.season must be one of {sorted(SEASONS)}")
        elif not str(timing.get("window", "")).strip():
            warn(f"idea {iid}: timing.window is empty")
        fact_ids = idea.get("fact_ids")
        if not isinstance(fact_ids, list):
            err(f"idea {iid}: fact_ids must be a list")
            fact_ids = []
        source_ids = idea.get("source_ids")
        if not isinstance(source_ids, list):
            err(f"idea {iid}: source_ids must be a list")
            source_ids = []
        for fid in fact_ids:
            f = facts.get(fid)
            if not f:
                err(f"idea {iid}: unknown fact_id {fid}")
            elif status in IDEA_CLEARED and f.get("status") not in FACT_PUBLISHABLE:
                err(f"idea {iid}: status '{status}' uses fact {fid} with status '{f.get('status')}' (needs vetted/ready/used)")
        for sid in source_ids:
            if sid not in sources:
                err(f"idea {iid}: unknown source_id {sid}")
        if status in IDEA_CLEARED:
            if not fact_ids:
                err(f"idea {iid}: ready/scheduled/sent ideas need at least one fact_id (ideas earn facts, not vibes)")
            if not source_ids:
                err(f"idea {iid}: ready/scheduled/sent ideas need at least one source_id")
            for fid in fact_ids:
                f = facts.get(fid)
                if f and f.get("status") in {"ready", "used"}:
                    rev = parse_date(f.get("review_after"), f"fact {fid}.review_after")
                    if rev and rev < as_of:
                        warn(f"idea {iid}: linked fact {fid} is overdue for review ({rev})")
        if status == "sent" and not fact_ids:
            warn(f"idea {iid}: sent idea has no linked facts")
    return by_id


def check_cross_refs(sources: dict[str, dict], facts: dict[str, dict], ideas: dict[str, dict]) -> None:
    for sid, s in sources.items():
        for iid in s.get("usable_for") or []:
            if iid not in ideas:
                err(f"source {sid}: usable_for references unknown idea {iid}")
    # Ideas need not repeat every source behind their facts; only their own
    # discovery/lead sources belong in idea.source_ids. Fact -> source edges are
    # validated here and idea -> fact edges in check_ideas().
    for fid, fact in facts.items():
        for sid in fact.get("source_ids") or []:
            s = sources.get(sid)
            if s and s.get("reliability") == "D":
                warn(f"fact {fid}: cites Tier D source {sid} (allowed as extra provenance only if a stronger source is also cited)")
            if s and s.get("status") == "stale":
                warn(f"fact {fid}: cites stale source {sid}")


def print_summary(sources: dict[str, dict], facts: dict[str, dict], ideas: dict[str, dict], as_of: date) -> None:
    print(f"Content audit · as of {as_of.isoformat()} · root: {ROOT}")
    print()
    print(f"Sources: {len(sources)}")
    print("  by tier:   ", dict(sorted(Counter(s.get("reliability") for s in sources.values()).items())))
    print("  by kind:   ", dict(sorted(Counter(s.get("kind") for s in sources.values()).items())))
    print("  by status: ", dict(sorted(Counter(s.get("status") for s in sources.values()).items())))
    print()
    print(f"Facts: {len(facts)}")
    print("  by status: ", dict(sorted(Counter(f.get("status") for f in facts.values()).items())))
    print("  by tier:   ", dict(sorted(Counter(f.get("evidence_tier") for f in facts.values()).items())))
    type_counts = Counter(t for f in facts.values() for t in (f.get("type") or []))
    print("  by type:   ", dict(sorted(type_counts.items())))
    due = []
    for fid, f in facts.items():
        if f.get("status") in {"candidate", "vetted", "ready", "used"}:
            rev = f.get("review_after")
            if isinstance(rev, date) and rev < as_of:
                due.append(f"{fid} ({rev})")
    print(f"  due for review: {len(due)}" + (f" — {', '.join(due)}" if due else ""))
    print()
    print(f"Ideas: {len(ideas)}")
    print("  by status: ", dict(sorted(Counter(i.get("status") for i in ideas.values()).items())))
    print("  by format: ", dict(sorted(Counter(i.get("format") for i in ideas.values()).items())))
    print("  by borough:", dict(sorted(Counter((i.get("place") or {}).get("borough") for i in ideas.values()).items())))
    print()
    if errors:
        print(f"ERRORS ({len(errors)}):")
        for e in errors:
            print(f"  ✗ {e}")
    if warnings:
        print(f"WARNINGS ({len(warnings)}):")
        for w in warnings:
            print(f"  ! {w}")
    if not errors and not warnings:
        print("All checks passed with no warnings.")
    elif not errors:
        print("All integrity checks passed (warnings are advisory).")
    else:
        print("Audit FAILED due to errors above.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit the NYC Organic Library content system")
    parser.add_argument("--as-of", help="Audit date (YYYY-MM-DD); defaults to today")
    parser.add_argument("--check", action="store_true", help="Exit non-zero when errors are found")
    parser.add_argument("--strict", action="store_true", help="With --check, also fail on warnings")
    args = parser.parse_args()

    if args.as_of:
        try:
            as_of = date.fromisoformat(args.as_of)
        except ValueError:
            print(f"Invalid --as-of date: {args.as_of}", file=sys.stderr)
            return 2
    else:
        as_of = date.today()

    raw_sources = load_list("sources/sources.yaml")
    raw_facts = load_list("fact-bank/facts.yaml")
    raw_ideas = load_list("ideas/ideas.yaml")

    sources = validate_sources(raw_sources, as_of) if raw_sources else {}
    facts = validate_facts(raw_facts, sources, as_of)
    ideas = validate_ideas(raw_ideas, facts, sources, as_of)
    check_cross_refs(sources, facts, ideas)
    print_summary(sources, facts, ideas, as_of)

    if args.check:
        if errors:
            return 1
        if args.strict and warnings:
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
