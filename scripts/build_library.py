#!/usr/bin/env python3
"""Build the static /library/ catalog view for NYC Organic Library.

Reads the canonical YAML banks (sources, facts, ideas) and the starter-pack /
method markdown documents, then writes a self-contained browsable catalog to
`library/` (index.html, data.json, library.css, library.js). The deploy workflow
runs this before staging GitHub Pages, so the library stays in step with the banks.

Usage:
    python3 scripts/build_library.py
    python3 scripts/build_library.py --as-of 2026-12-26
    python3 scripts/build_library.py --out /tmp/opencode/library-preview

Requires PyYAML and Markdown (python3 -m pip install pyyaml markdown).
"""
from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import sys
from collections import Counter
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlsplit

try:
    import yaml
except ImportError:  # pragma: no cover
    print("ERROR: PyYAML is required (python3 -m pip install pyyaml markdown)", file=sys.stderr)
    raise SystemExit(2)

try:
    import markdown as md_lib
except ImportError:  # pragma: no cover
    print("ERROR: Markdown is required (python3 -m pip install pyyaml markdown)", file=sys.stderr)
    raise SystemExit(2)

ROOT_DEFAULT = Path(__file__).resolve().parent.parent
REPO_URL = "https://github.com/jasleeng/nyc-organic-library"
SITE_URL = "https://jasleeng.github.io/nyc-organic-library/"
BATCH_LABEL = "2026-12-26-02"

# ── Controlled vocabulary & display order ──────────────────────────────────────

BOROUGH_ORDER = ["any", "Manhattan", "Brooklyn", "Queens", "Bronx", "Staten Island"]
SOURCE_TIER_ORDER = ["A", "B", "C", "D"]
FACT_TIER_ORDER = ["A", "B", "C"]
SOURCE_STATUS_ORDER = ["vetted", "captured", "stale"]
FACT_STATUS_ORDER = ["ready", "vetted", "candidate", "used", "retired"]
IDEA_STATUS_ORDER = ["ready", "developing", "seed", "scheduled", "sent", "retired"]
KIND_ORDER = ["guideline", "journal", "org", "venue-site", "event-listing", "market-board", "blog", "tiktok"]
RIGHTS_ORDER = ["public-domain", "quotable-short", "licensed", "discovery-only"]
TYPE_ORDER = ["produce", "label", "market", "habit", "how-to", "myth-check", "city-life"]
FORMAT_ORDER = ["daily-tip", "how-to", "myth-check", "market-guide", "spot-guide", "event-roundup"]

TIER_TEXT = {
    "A": "Tier A — primary, official, or peer-reviewed source.",
    "B": "Tier B — reputable secondary source or expert consensus.",
    "C": "Tier C — individual expert, practitioner, or advocacy group; attributed only.",
    "D": "Tier D — social or anecdotal lead; discovery only, never used as fact evidence.",
}

STATUS_CLASS = {
    "ready": "badge--ok",
    "vetted": "badge--okline",
    "captured": "badge--warm",
    "developing": "badge--warm",
    "candidate": "badge--warm",
    "seed": "badge--muted",
    "scheduled": "badge--solid",
    "sent": "badge--solid",
    "used": "badge--solid",
    "stale": "badge--muted",
    "retired": "badge--muted",
}

RIGHTS_TEXT = {
    "public-domain": "Public domain",
    "quotable-short": "Short attributed quotations only",
    "licensed": "Licensed (check the license before quoting)",
    "discovery-only": "Discovery only — never quote as evidence",
}

DOC_GROUPS = [
    {
        "key": "starter",
        "title": "Starter Pack",
        "docs": [
            ("starter-pack/README.md", "Starter Pack — overview", "Index, status, and traceability model"),
            ("starter-pack/00-welcome-sequence.md", "00 · Welcome sequence", "Four pre-opening emails with internal traces"),
            ("starter-pack/01-issue-template.md", "01 · Issue template", "Reusable daily-issue skeleton and trace schema"),
            ("starter-pack/02-sample-issue.md", "02 · Sample issue", "Fully drafted first issue with claim map and notes"),
            ("starter-pack/03-voice-and-safety.md", "03 · Voice & safety", "Voice guide, word watch, claims safety, footer"),
            ("starter-pack/04-launch-calendar-14d.md", "04 · Launch calendar", "Placeholder 10-issue calendar, backlog, recheck rules"),
            ("starter-pack/05-subject-and-cta-bank.md", "05 · Subject & CTA bank", "Subjects, preheaders, link CTAs, reply prompts"),
            ("starter-pack/06-pre-send-checklist.md", "06 · Pre-send checklist", "The gate before every send"),
        ],
    },
    {
        "key": "method",
        "title": "Method & log",
        "docs": [
            ("INCORPORATION_DOCTRINE.md", "Incorporation doctrine", "The 12 rules for growing the banks without drift"),
            ("CHANGES.md", "Changes log", "Batch 2026-12-26-02: audit findings, deeper facts, gaps"),
            ("fact-bank/README.md", "Fact bank — guide", "How the fact bank is organized and maintained"),
            ("fact-bank/TAGS.md", "Tags & coverage map", "Controlled vocabulary, coverage counts, known gaps"),
            ("sources/inbox/2026-12-26--web--guidelines-markets-events-and-spots.md", "Inbox · Web sweep", "Raw capture: guidelines, markets, events, spots"),
            ("sources/inbox/2026-12-26--web--intermediate-advanced-facts.md", "Inbox · Intermediate facts", "Raw capture: labels, storage, food safety, seasonal, nutrition"),
            ("sources/inbox/2026-12-26--tiktok--nyc-organic-wellness-sweep.md", "Inbox · TikTok sweep", "Raw capture: 23 hashtag sightings, Tier D leads"),
        ],
    },
]

SEARCH_ICON = (
    '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="11" cy="11" r="7"></circle><path d="m20 20-3.5-3.5"></path></svg>'
)


# ── Small helpers ──────────────────────────────────────────────────────────────


def esc(value: object) -> str:
    return html.escape("" if value is None else str(value), quote=True)


def iso_date(value: object) -> str:
    if isinstance(value, datetime):
        return value.date().isoformat()
    if isinstance(value, date):
        return value.isoformat()
    if value in (None, ""):
        return ""
    return str(value)


def parse_date(value: object) -> date | None:
    text = iso_date(value)
    try:
        return date.fromisoformat(text)
    except ValueError:
        return None


def is_due(value: object, as_of: date) -> bool:
    parsed = parse_date(value)
    return bool(parsed and parsed < as_of)


def short_borough(value: str | None) -> str:
    if not value or value == "any":
        return "Citywide"
    return value


def full_borough(value: str | None) -> str:
    if not value or value == "any":
        return "Citywide / any"
    return value


def ordered_values(counter: Counter, order: list[str]) -> list[str]:
    values = [v for v in order if counter.get(v)]
    values += sorted(str(v) for v in counter if v and str(v) not in order)
    return values


def counts_text(counter: Counter, order: list[str], labels: dict[str, str] | None = None) -> str:
    labels = labels or {}
    parts = []
    for value in ordered_values(counter, order):
        label = labels.get(value, value)
        parts.append(f"{counter[value]} {label}")
    return " · ".join(parts)


def badge(text: str, extra_class: str, title: str = "") -> str:
    title_attr = f' title="{esc(title)}"' if title else ""
    return f'<span class="badge {extra_class}"{title_attr}>{esc(text)}</span>'


def status_badge(status: str) -> str:
    return badge(status, STATUS_CLASS.get(status, "badge--muted"), f"Status: {status}")


def tier_badge(tier: str) -> str:
    return badge(f"Tier {tier}", f"badge--tier-{str(tier).lower()}", TIER_TEXT.get(tier, ""))


def plain_badge(text: str, title: str = "") -> str:
    return badge(text, "badge--plain", title)


def xref(record_id: str) -> str:
    prefix = record_id[:1]
    label = {"F": "fact", "I": "idea", "S": "source"}.get(prefix, "record")
    return (
        f'<a class="xref xref--{esc(prefix)}" href="#{esc(record_id)}" '
        f'title="Jump to {label} {esc(record_id)}">{esc(record_id)}</a>'
    )


def search_attr(parts: list[object]) -> str:
    return esc(" ".join(str(p) for p in parts if p).lower())


def count_noun(n: int, singular: str, plural: str | None = None) -> str:
    return singular if n == 1 else (plural or singular + "s")


# ── Loading ────────────────────────────────────────────────────────────────────


def load_yaml_list(path: Path) -> list[dict]:
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except Exception as exc:  # pragma: no cover
        raise SystemExit(f"ERROR: could not read {path}: {exc}")
    if not isinstance(data, list):
        raise SystemExit(f"ERROR: {path} did not contain a YAML list")
    return data


def jsonable(value: object) -> object:
    if isinstance(value, dict):
        return {str(k): jsonable(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [jsonable(v) for v in value]
    if isinstance(value, (date, datetime)):
        return iso_date(value)
    return value


# ── Markdown documents ─────────────────────────────────────────────────────────


def rewrite_links(html_text: str, root: Path, doc_path: str, known_docs: set[str]) -> str:
    href_re = re.compile(r'href="([^"]*)"')

    def repl(match: re.Match[str]) -> str:
        href = html.unescape(match.group(1))
        if href.startswith(("http://", "https://")):
            return f'href="{esc(href)}" target="_blank" rel="noopener noreferrer"'
        if not href or href.startswith(("mailto:", "#")):
            return match.group(0)
        path_part, _, fragment = href.partition("#")
        if not path_part:
            return match.group(0)
        target = (root / doc_path).parent / path_part
        try:
            rel = target.resolve().relative_to(root.resolve()).as_posix()
        except ValueError:
            return match.group(0)
        if rel in known_docs:
            return f'href="#doc={esc(rel)}"'
        if target.exists():
            suffix = f"#{fragment}" if fragment else ""
            url = f"{REPO_URL}/blob/main/{rel}{suffix}"
            return f'href="{esc(url)}" target="_blank" rel="noopener noreferrer"'
        return match.group(0)

    return href_re.sub(repl, html_text)


def demote_headings(html_text: str) -> str:
    """Doc markdown H1 becomes page H2 so each page keeps one H1 (the hero)."""
    heading_re = re.compile(r"<(/?)(h[1-6])([^>]*)>")

    def repl(match: re.Match[str]) -> str:
        slash, tag, attrs = match.group(1), match.group(2), match.group(3)
        level = min(int(tag[1]) + 1, 6)
        return f"<{slash}h{level}{attrs}>"

    return heading_re.sub(repl, html_text)


def convert_tasks(html_text: str) -> str:
    html_text = html_text.replace(
        "<li>[ ] ", '<li class="task"><span class="task__box" aria-hidden="true"></span> '
    )
    html_text = re.sub(
        r"<li>\[[xX]\] ",
        '<li class="task"><span class="task__box task__box--done" aria-hidden="true"></span> ',
        html_text,
    )
    return html_text


def render_doc_pane(
    root: Path, doc: tuple[str, str, str], group_key: str, known_docs: set[str], visible: bool
) -> str:
    path, label, _description = doc
    source_file = root / path
    if not source_file.exists():
        raise SystemExit(f"ERROR: missing document {source_file}")
    raw = source_file.read_text(encoding="utf-8")
    converter = md_lib.Markdown(extensions=["extra", "sane_lists"])
    body = converter.convert(raw)
    body = rewrite_links(body, root, path, known_docs)
    body = demote_headings(body)
    body = convert_tasks(body)
    hidden_attr = "" if visible else " hidden"
    source_url = f"{REPO_URL}/blob/main/{path}"
    return f"""<article class="doc-pane" data-doc="{esc(path)}" data-doc-group="{esc(group_key)}" aria-label="{esc(label)}"{hidden_attr}>
  <div class="doc-pane__bar">
    <code>{esc(path)}</code>
    <a href="{esc(source_url)}" target="_blank" rel="noopener noreferrer">View source on GitHub <span aria-hidden="true">↗</span></a>
  </div>
  <div class="doc" data-doc-body>
{body}
  </div>
</article>"""


# ── Shared card pieces ─────────────────────────────────────────────────────────


def render_source_list(source_records: list[dict]) -> str:
    if not source_records:
        return '<p class="muted">No sources linked yet.</p>'
    items = []
    for source in source_records:
        sid = source["id"]
        url = source.get("url") or ""
        title = esc(source.get("title", ""))
        if url:
            title_html = (
                f'<a class="ext" href="{esc(url)}" target="_blank" rel="noopener noreferrer">'
                f'{title} <span aria-hidden="true">↗</span></a>'
            )
        else:
            title_html = title
        creator = source.get("creator") or ""
        creator_html = f' <span class="src-creator">· {esc(creator)}</span>' if creator else ""
        items.append(
            f"<li>{xref(sid)} {tier_badge(source.get('reliability', ''))} "
            f"<span>{title_html}{creator_html}</span></li>"
        )
    return '<ul class="src-list">' + "".join(items) + "</ul>"


def render_meta_grid(items: list[tuple[str, str]]) -> str:
    rows = "".join(f"<div><dt>{esc(label)}</dt><dd>{value}</dd></div>" for label, value in items)
    return f'<dl class="meta">{rows}</dl>'


def render_option_select(
    filter_key: str,
    all_label: str,
    aria_label: str,
    order: list[str],
    counter: Counter,
    value_labels: dict[str, str] | None = None,
    suffix: str = "",
) -> str:
    value_labels = value_labels or {}
    options = [f'<option value="">{esc(all_label)}</option>']
    for value in ordered_values(counter, order):
        label = value_labels.get(value, value)
        count = counter[value]
        options.append(f'<option value="{esc(value)}">{esc(label)} ({count}){esc(suffix)}</option>')
    return (
        f'<select data-filter="{esc(filter_key)}" aria-label="{esc(aria_label)}">'
        + "".join(options)
        + "</select>"
    )


def render_toolbar(noun: str, placeholder: str, selects: list[str], total: int) -> str:
    return f"""<div class="toolbar" role="search" aria-label="Filter {esc(noun)}">
  <label class="toolbar__search">
    <span class="visually-hidden">Search {esc(noun)}</span>
    {SEARCH_ICON}
    <input type="search" placeholder="{esc(placeholder)}" data-search-input autocomplete="off" />
  </label>
  {"".join(selects)}
  <button type="button" class="toolbar__clear" data-clear>Clear</button>
  <span class="toolbar__count" data-count data-total="{total}" data-label="{esc(noun)}" aria-live="polite">Showing {total} of {total} {esc(noun)}</span>
</div>"""


# ── Fact cards ─────────────────────────────────────────────────────────────────


def render_fact_card(fact: dict, ctx: dict) -> str:
    fid = fact["id"]
    scope = fact.get("scope") or {}
    borough = scope.get("borough", "any")
    season = scope.get("season", "any")
    types = fact.get("type") or []
    tags = fact.get("tags") or []
    status = fact.get("status", "")
    tier = fact.get("evidence_tier", "")
    source_ids = fact.get("source_ids") or []
    sources = [ctx["sources"][sid] for sid in source_ids if sid in ctx["sources"]]
    back_ideas = [idea for idea in ctx["ideas_list"] if fid in (idea.get("fact_ids") or [])]
    due = is_due(fact.get("review_after"), ctx["as_of"]) and status in {"vetted", "ready", "used"}
    used_in = fact.get("used_in") or []

    search = search_attr(
        [
            fid, fact.get("claim"), fact.get("plain_tip"), fact.get("caveats"), fact.get("notes"),
            " ".join(types), " ".join(tags), borough, season, status, tier, " ".join(used_in),
            " ".join(f"{s['id']} {s.get('title', '')} {s.get('creator', '')}" for s in sources),
            " ".join(f"{i['id']} {i.get('title', '')}" for i in back_ideas),
        ]
    )

    badges = [status_badge(status), tier_badge(tier)]
    badges += [plain_badge(t) for t in types]
    badges.append(badge(short_borough(borough), "badge--plain", "Borough scope"))
    if season and season != "any":
        badges.append(plain_badge(season, "Season"))
    if due:
        badges.append(badge("review due", "badge--warm", "Past its review date — re-verify before use"))

    tags_html = ""
    if tags:
        tags_html = '<ul class="tags" aria-label="Tags">' + "".join(f'<li class="tag">{esc(t)}</li>' for t in tags) + "</ul>"

    meta_items = [
        ("Verified", esc(iso_date(fact.get("verified_on")) or "—")),
        ("Review by", esc(iso_date(fact.get("review_after")) or "—") + (' <span class="badge badge--warm">due</span>' if due else "")),
        ("Seen", esc(fact.get("seen_count", "—"))),
        ("Season", esc(season or "any")),
        ("Sent in", esc(", ".join(used_in)) if used_in else "Not sent yet"),
    ]

    caveats = fact.get("caveats") or ""
    notes = fact.get("notes") or ""
    sections = []
    if caveats:
        sections.append(f"<section><h4>Caveats</h4><p>{esc(caveats)}</p></section>")
    sections.append(f"<section><h4>Sources</h4>{render_source_list(sources)}</section>")
    if back_ideas:
        idea_items = "".join(
            f'<li>{xref(i["id"])} <span><strong>{esc(i.get("title", ""))}</strong> '
            f'<span class="src-creator">· {esc(i.get("format", ""))} · {esc(i.get("status", ""))}</span></span></li>'
            for i in back_ideas
        )
        ideas_html = f'<ul class="ref-list">{idea_items}</ul>'
    else:
        ideas_html = '<p class="muted">Not linked to an idea yet.</p>'
    sections.append(f"<section><h4>Used in ideas</h4>{ideas_html}</section>")
    if notes:
        sections.append(f"<section><h4>Editor notes</h4><p>{esc(notes)}</p></section>")

    return f"""<article class="card" id="card-{esc(fid)}" data-record="fact" data-id="{esc(fid)}"
  data-f-type="{esc('|'.join(types))}" data-f-status="{esc(status)}" data-f-tier="{esc(tier)}"
  data-f-borough="{esc(borough)}" data-search="{search}">
  <div class="card__top">
    <span class="callnum">{esc(fid)}</span>
    <span class="badges">{"".join(badges)}</span>
  </div>
  <p class="card__claim">{esc(fact.get("claim", ""))}</p>
  <p class="tipbox"><span class="tipbox__label">Do it today</span>{esc(fact.get("plain_tip", ""))}</p>
  {tags_html}
  <details>
    <summary>Caveats, sources &amp; notes</summary>
    <div class="more__body">
      {render_meta_grid(meta_items)}
      {"".join(sections)}
    </div>
  </details>
</article>"""


def render_facts_panel(facts: list[dict], ctx: dict) -> str:
    type_counter: Counter = Counter()
    status_counter: Counter = Counter()
    tier_counter: Counter = Counter()
    borough_counter: Counter = Counter()
    for fact in facts:
        type_counter.update(fact.get("type") or [])
        status_counter[fact.get("status", "")] += 1
        tier_counter[fact.get("evidence_tier", "")] += 1
        borough_counter[(fact.get("scope") or {}).get("borough", "any")] += 1

    selects = [
        render_option_select("f-type", "All types", "Filter facts by type", TYPE_ORDER, type_counter),
        render_option_select("f-status", "All statuses", "Filter facts by status", FACT_STATUS_ORDER, status_counter),
        render_option_select("f-tier", "All tiers", "Filter facts by evidence tier", FACT_TIER_ORDER, tier_counter,
                             {t: f"Tier {t}" for t in FACT_TIER_ORDER}),
        render_option_select("f-borough", "All boroughs", "Filter facts by borough", BOROUGH_ORDER, borough_counter,
                             {b: full_borough(b) for b in BOROUGH_ORDER}),
    ]
    toolbar = render_toolbar(
        "facts",
        "Search claims, tips, caveats, tags, source titles…",
        selects,
        len(facts),
    )
    cards = "\n".join(render_fact_card(f, ctx) for f in facts)
    return f"""<section class="lib-panel" id="panel-facts" role="tabpanel" aria-labelledby="tab-facts" tabindex="0" hidden>
  <header class="panel-head">
    <h2>Fact bank</h2>
    <p>Defensible claims with plain-English tips, caveats, evidence tiers, and review clocks. Only vetted-or-better facts can back a draft. Click any fact chip, like {xref("F-0001")}, to jump straight to its card.</p>
  </header>
  {toolbar}
  <div class="card-list" data-list>
{cards}
  </div>
  <div class="empty" data-empty hidden>No facts match these filters. Try a broader search or press Clear.</div>
  <p class="list-foot">IDs are permanent and append-only. To add a fact, start with a dated capture in <code>sources/inbox/</code> and follow the <a href="#doc=INCORPORATION_DOCTRINE.md">incorporation doctrine</a>.</p>
</section>"""


# ── Idea cards ─────────────────────────────────────────────────────────────────


def render_idea_card(idea: dict, ctx: dict) -> str:
    iid = idea["id"]
    status = idea.get("status", "")
    fmt = idea.get("format", "")
    place = idea.get("place") or {}
    timing = idea.get("timing") or {}
    borough = place.get("borough", "any")
    fact_ids = idea.get("fact_ids") or []
    source_ids = idea.get("source_ids") or []
    facts = [ctx["facts"][fid] for fid in fact_ids if fid in ctx["facts"]]
    sources = [ctx["sources"][sid] for sid in source_ids if sid in ctx["sources"]]
    notes = idea.get("notes") or ""
    cta = idea.get("cta") or ""

    place_bits = [place.get("name")]
    if place.get("neighborhood"):
        place_bits.append(place["neighborhood"])
    place_bits.append(short_borough(borough))
    place_text = ", ".join(str(p) for p in place_bits if p)

    search = search_attr(
        [
            iid, idea.get("title"), idea.get("angle"), fmt, status, borough, place_text,
            timing.get("window"), timing.get("season"), idea.get("reader_doable_in"),
            cta, notes, f"priority {idea.get('priority', '')}",
            " ".join(fact_ids), " ".join(source_ids),
            " ".join(f"{f['id']} {f.get('claim', '')}" for f in facts),
            " ".join(f"{s['id']} {s.get('title', '')} {s.get('creator', '')}" for s in sources),
        ]
    )

    badges = [status_badge(status), plain_badge(fmt), badge(short_borough(borough), "badge--plain", "Borough")]
    if place.get("name"):
        badges.append(plain_badge(place["name"]))

    meta_bits = []
    if idea.get("reader_doable_in"):
        meta_bits.append(f'<span>Doable in {esc(idea["reader_doable_in"])}</span>')
    if timing.get("window"):
        meta_bits.append(f'<span>{esc(timing["window"])}</span>')
    if timing.get("season") and timing.get("season") != "any":
        meta_bits.append(f'<span>Season: {esc(timing["season"])}</span>')
    meta_line = f'<p class="meta-line">{"".join(meta_bits)}</p>' if meta_bits else ""

    if fact_ids:
        facts_trace = "".join(xref(fid) for fid in fact_ids)
    else:
        facts_trace = '<span class="muted">No facts linked yet — still a lead.</span>'
    if source_ids:
        sources_trace = "".join(xref(sid) for sid in source_ids)
    else:
        sources_trace = '<span class="muted">None yet.</span>'

    meta_items = [
        ("Priority", esc(idea.get("priority", "—"))),
        ("Doable in", esc(idea.get("reader_doable_in") or "—")),
        ("Place", esc(place_text or "—")),
        ("Season", esc(timing.get("season") or "any")),
        ("Updated", esc(iso_date(idea.get("updated")) or "—")),
        ("Timing", esc(timing.get("window") or "—")),
    ]

    sections = []
    if cta:
        sections.append(f"<section><h4>Call to action</h4><p>{esc(cta)}</p></section>")
    if facts:
        fact_items = "".join(
            f'<li>{xref(f["id"])} {tier_badge(f.get("evidence_tier", ""))} '
            f'<span>{esc(f.get("claim", ""))}</span></li>'
            for f in facts
        )
        sections.append(f'<section><h4>Facts behind this idea</h4><ul class="ref-list">{fact_items}</ul></section>')
    else:
        sections.append('<section><h4>Facts behind this idea</h4><p class="muted">None yet — this idea is waiting on verified facts.</p></section>')
    sections.append(f"<section><h4>Sources</h4>{render_source_list(sources)}</section>")
    if notes:
        sections.append(f"<section><h4>Editor notes</h4><p>{esc(notes)}</p></section>")

    return f"""<article class="card" id="card-{esc(iid)}" data-record="idea" data-id="{esc(iid)}"
  data-f-format="{esc(fmt)}" data-f-status="{esc(status)}" data-f-borough="{esc(borough)}" data-search="{search}">
  <div class="card__top">
    <span class="callnum">{esc(iid)}</span>
    <span class="badges">{"".join(badges)}</span>
  </div>
  <h3 class="card__title">{esc(idea.get("title", ""))}</h3>
  <p class="card__angle">{esc(idea.get("angle", ""))}</p>
  {meta_line}
  <div class="trace"><span class="trace__label">Facts</span>{facts_trace}</div>
  <div class="trace"><span class="trace__label">Sources</span>{sources_trace}</div>
  <details>
    <summary>Facts, sources, CTA &amp; notes</summary>
    <div class="more__body">
      {render_meta_grid(meta_items)}
      {"".join(sections)}
    </div>
  </details>
</article>"""


def render_ideas_panel(ideas: list[dict], ctx: dict) -> str:
    format_counter: Counter = Counter()
    status_counter: Counter = Counter()
    borough_counter: Counter = Counter()
    for idea in ideas:
        format_counter[idea.get("format", "")] += 1
        status_counter[idea.get("status", "")] += 1
        borough_counter[(idea.get("place") or {}).get("borough", "any")] += 1

    selects = [
        render_option_select("f-format", "All formats", "Filter ideas by format", FORMAT_ORDER, format_counter),
        render_option_select("f-status", "All statuses", "Filter ideas by status", IDEA_STATUS_ORDER, status_counter),
        render_option_select("f-borough", "All boroughs", "Filter ideas by borough", BOROUGH_ORDER, borough_counter,
                             {b: full_borough(b) for b in BOROUGH_ORDER}),
    ]
    toolbar = render_toolbar(
        "ideas",
        "Search titles, angles, places, notes, IDs…",
        selects,
        len(ideas),
    )
    cards = "\n".join(render_idea_card(i, ctx) for i in ideas)
    return f"""<section class="lib-panel" id="panel-ideas" role="tabpanel" aria-labelledby="tab-ideas" tabindex="0" hidden>
  <header class="panel-head">
    <h2>Idea bank</h2>
    <p>Editorial angles, not facts. Each idea pairs one tip or NYC thing with the facts and sources behind it; ready ideas feed the placeholder launch calendar. Follow the chips to trace an idea back to its evidence.</p>
  </header>
  {toolbar}
  <div class="card-list" data-list>
{cards}
  </div>
  <div class="empty" data-empty hidden>No ideas match these filters. Try a broader search or press Clear.</div>
  <p class="list-foot">Ready ideas are eligible for drafts; seed and developing ideas are leads waiting on verification. See the <a href="#doc=starter-pack/04-launch-calendar-14d.md">placeholder launch calendar</a> for how ready ideas pair up.</p>
</section>"""


# ── Source cards ───────────────────────────────────────────────────────────────


def render_source_card(source: dict, ctx: dict) -> str:
    sid = source["id"]
    tier = source.get("reliability", "")
    kind = source.get("kind", "")
    status = source.get("status", "")
    rights = source.get("rights", "")
    url = source.get("url") or ""
    scope = source.get("place_scope") or {}
    borough = scope.get("borough", "any")
    neighborhood = scope.get("neighborhood")
    hashtags = source.get("hashtags") or []
    usable_for = source.get("usable_for") or []
    linked_ideas = [ctx["ideas"][iid] for iid in usable_for if iid in ctx["ideas"]]
    inbox_ref = source.get("inbox_ref") or ""
    known_docs = ctx["known_docs"]
    due = is_due(source.get("next_review"), ctx["as_of"]) and status != "stale"

    host = ""
    if url:
        try:
            host = urlsplit(url).netloc.replace("www.", "")
        except ValueError:
            host = ""

    search = search_attr(
        [
            sid, source.get("title"), source.get("creator"), source.get("summary"), kind, tier,
            status, rights, " ".join(hashtags), borough, neighborhood, url, inbox_ref,
            " ".join(f"{i['id']} {i.get('title', '')}" for i in linked_ideas),
        ]
    )

    badges = [tier_badge(tier), plain_badge(kind), status_badge(status)]
    badges.append(plain_badge(rights, "Rights: " + RIGHTS_TEXT.get(rights, rights)))
    if due:
        badges.append(badge("review due", "badge--warm", "Past its next-review date — re-verify before use"))

    title = esc(source.get("title", ""))
    if url:
        title_html = (
            f'<a href="{esc(url)}" target="_blank" rel="noopener noreferrer">{title} '
            f'<span aria-hidden="true">↗</span></a>'
        )
    else:
        title_html = title

    tags_html = ""
    if hashtags:
        tags_html = '<ul class="tags" aria-label="Hashtags">' + "".join(f'<li class="tag">{esc(t)}</li>' for t in hashtags) + "</ul>"

    meta_bits = []
    if host:
        meta_bits.append(f"<span>{esc(host)}</span>")
    published = iso_date(source.get("published_on"))
    meta_bits.append(f"<span>{'Published ' + esc(published) if published else 'Publish date not stated'}</span>")
    if source.get("accessed_on"):
        meta_bits.append(f"<span>Accessed {esc(iso_date(source.get('accessed_on')))}</span>")
    meta_line = f'<p class="meta-line">{"".join(meta_bits)}</p>'

    if inbox_ref and inbox_ref in known_docs:
        inbox_html = f'<a href="#doc={esc(inbox_ref)}">{esc(inbox_ref)}</a>'
    elif inbox_ref:
        inbox_html = f'<a class="ext" href="{esc(REPO_URL + "/blob/main/" + inbox_ref)}" target="_blank" rel="noopener noreferrer">{esc(inbox_ref)}</a>'
    else:
        inbox_html = "—"

    scope_text = full_borough(borough)
    if neighborhood:
        scope_text = f"{neighborhood}, {scope_text}"

    meta_items = [
        ("Published", esc(published) if published else "Not stated"),
        ("Accessed", esc(iso_date(source.get("accessed_on")) or "—")),
        ("Next review", esc(iso_date(source.get("next_review")) or "—") + (' <span class="badge badge--warm">due</span>' if due else "")),
        ("Kind", esc(kind)),
        ("Rights", esc(rights) + f' <span class="muted">— {esc(RIGHTS_TEXT.get(rights, ""))}</span>'),
        ("Scope", esc(scope_text)),
        ("Inbox capture", inbox_html),
    ]

    sections = []
    if source.get("summary"):
        sections.append(f"<section><h4>Summary</h4><p>{esc(source['summary'])}</p></section>")
    if tags_html:
        sections.append(f"<section><h4>Hashtags</h4>{tags_html}</section>")
    if linked_ideas:
        idea_items = "".join(
            f'<li>{xref(i["id"])} <span><strong>{esc(i.get("title", ""))}</strong> '
            f'<span class="src-creator">· {esc(i.get("format", ""))} · {esc(i.get("status", ""))}</span></span></li>'
            for i in linked_ideas
        )
        ideas_html = f'<ul class="ref-list">{idea_items}</ul>'
    else:
        ideas_html = '<p class="muted">Not linked to an idea yet.</p>'
    sections.append(f"<section><h4>Listed for ideas</h4>{ideas_html}</section>")
    if url:
        sections.append(
            f'<section><h4>URL</h4><p class="url"><a class="ext" href="{esc(url)}" target="_blank" '
            f'rel="noopener noreferrer">{esc(url)}</a></p></section>'
        )

    return f"""<article class="card" id="card-{esc(sid)}" data-record="source" data-id="{esc(sid)}"
  data-f-kind="{esc(kind)}" data-f-tier="{esc(tier)}" data-f-status="{esc(status)}"
  data-f-rights="{esc(rights)}" data-search="{search}">
  <div class="card__top">
    <span class="callnum">{esc(sid)}</span>
    <span class="badges">{"".join(badges)}</span>
  </div>
  <h3 class="card__title">{title_html}</h3>
  <p class="card__creator">{esc(source.get("creator", ""))}</p>
  <p class="card__summary">{esc(source.get("summary", ""))}</p>
  {meta_line}
  {tags_html}
  <details>
    <summary>Record details, links &amp; usage</summary>
    <div class="more__body">
      {render_meta_grid(meta_items)}
      {"".join(sections)}
    </div>
  </details>
</article>"""


def render_sources_panel(sources: list[dict], ctx: dict) -> str:
    kind_counter: Counter = Counter()
    tier_counter: Counter = Counter()
    status_counter: Counter = Counter()
    rights_counter: Counter = Counter()
    for source in sources:
        kind_counter[source.get("kind", "")] += 1
        tier_counter[source.get("reliability", "")] += 1
        status_counter[source.get("status", "")] += 1
        rights_counter[source.get("rights", "")] += 1

    selects = [
        render_option_select("f-kind", "All kinds", "Filter sources by kind", KIND_ORDER, kind_counter),
        render_option_select("f-tier", "All tiers", "Filter sources by evidence tier", SOURCE_TIER_ORDER, tier_counter,
                             {t: f"Tier {t}" for t in SOURCE_TIER_ORDER}),
        render_option_select("f-status", "All statuses", "Filter sources by status", SOURCE_STATUS_ORDER, status_counter),
        render_option_select("f-rights", "All rights", "Filter sources by rights", RIGHTS_ORDER, rights_counter),
    ]
    toolbar = render_toolbar(
        "sources",
        "Search titles, creators, summaries, URLs…",
        selects,
        len(sources),
    )
    cards = "\n".join(render_source_card(s, ctx) for s in sources)
    registry_url = f"{REPO_URL}/blob/main/sources/sources.yaml"
    return f"""<section class="lib-panel" id="panel-sources" role="tabpanel" aria-labelledby="tab-sources" tabindex="0" hidden>
  <header class="panel-head">
    <h2>Source registry</h2>
    <p>The evidence base behind the fact bank, plus captured guides and Tier D social leads kept for discovery only. TikTok and other social sources are never used as fact evidence.</p>
  </header>
  {toolbar}
  <div class="card-list" data-list>
{cards}
  </div>
  <div class="empty" data-empty hidden>No sources match these filters. Try a broader search or press Clear.</div>
  <p class="list-foot">Every fact links to vetted sources here; captured Tier D leads stay marked discovery-only. Canonical registry: <a href="{esc(registry_url)}" target="_blank" rel="noopener noreferrer">sources/sources.yaml <span aria-hidden="true">↗</span></a>.</p>
</section>"""


# ── Overview ───────────────────────────────────────────────────────────────────


def render_overview(stats: dict) -> str:
    source_status = stats["source_status"]
    fact_status = stats["fact_status"]
    idea_status = stats["idea_status"]
    source_tier = stats["source_tier"]
    fact_tier = stats["fact_tier"]
    idea_borough = stats["idea_borough"]
    ready_borough = stats["ready_borough"]
    fact_borough = stats["fact_borough"]
    idea_format = stats["idea_format"]
    as_of = stats["as_of"]
    due_facts = stats["due_facts"]
    due_sources = stats["due_sources"]

    chain_steps = [
        ("Starter Pack", "Issue draft", "Every published line starts in a draft with an internal trace."),
        (f"Idea bank · {len(stats['ideas'])}", "Idea I-####", "The editorial angle: format, place, timing, reader action."),
        (f"Fact bank · {len(stats['facts'])}", "Fact F-####", "One defensible claim with caveats, tier, and review clock."),
        (f"Source registry · {len(stats['sources'])}", "Source S-####", "The primary record or official page behind the claim."),
    ]
    chain_html = "".join(
        f'<div class="chain__step"><em>{esc(kicker)}</em><strong>{esc(title)}</strong><span>{esc(text)}</span></div>'
        for kicker, title, text in chain_steps
    )

    quicklinks = [
        ("starter-pack/02-sample-issue.md", "starter", "Starter Pack", "Sample issue", "The fully drafted Jan 4 issue with its claim map and editorial notes."),
        ("starter-pack/04-launch-calendar-14d.md", "starter", "Starter Pack", "Placeholder calendar", "Ten weekday issues, Jan 4–15, 2027, with backlog and recheck rules."),
        ("starter-pack/00-welcome-sequence.md", "starter", "Starter Pack", "Welcome sequence", "Four pre-opening emails with copy, footer, and traces."),
        ("starter-pack/06-pre-send-checklist.md", "starter", "Starter Pack", "Pre-send checklist", "The gate before any issue goes out — gating through bookkeeping."),
        ("INCORPORATION_DOCTRINE.md", "method", "Method & log", "Incorporation doctrine", "How new captures become sources, facts, and ideas without drift."),
        ("CHANGES.md", "method", "Method & log", "Changes log",
         f"Batch {BATCH_LABEL}: {len(stats['sources'])} sources, {len(stats['facts'])} facts, "
         f"{len(stats['ideas'])} ideas, exclusions, and gaps."),
    ]
    quicklinks_html = "".join(
        f'<a class="quicklink" href="#doc={esc(path)}"><em>{esc(group_label)}</em>'
        f'<strong>{esc(title)}</strong><span>{esc(text)}</span></a>'
        for path, _group, group_label, title, text in quicklinks
    )

    max_ideas = max(idea_borough.values()) if idea_borough else 1
    borough_rows = []
    for b in BOROUGH_ORDER:
        total = idea_borough.get(b, 0)
        readyish = ready_borough.get(b, 0)
        facts_n = fact_borough.get(b, 0)
        ready_pct = (readyish / max_ideas * 100) if max_ideas else 0
        rest_pct = ((total - readyish) / max_ideas * 100) if max_ideas else 0
        bars = ""
        if ready_pct > 0:
            bars += f'<i style="width:{ready_pct:.2f}%"></i>'
        if rest_pct > 0:
            bars += f'<i class="cov__bar--rest" style="width:{rest_pct:.2f}%"></i>'
        borough_rows.append(
            f'<div class="cov__row"><span class="cov__name">{esc(short_borough(b))}</span>'
            f'<span class="cov__bar" aria-hidden="true">{bars}</span>'
            f'<span class="cov__num">{total} {count_noun(total, "idea")} ({readyish} ready) · {facts_n} {count_noun(facts_n, "fact")}</span></div>'
        )

    max_formats = max(idea_format.values()) if idea_format else 1
    format_rows = []
    for fmt in ordered_values(idea_format, FORMAT_ORDER):
        n = idea_format[fmt]
        pct = n / max_formats * 100
        format_rows.append(
            f'<div class="cov__row"><span class="cov__name">{esc(fmt)}</span>'
            f'<span class="cov__bar" aria-hidden="true"><i style="width:{pct:.2f}%"></i></span>'
            f'<span class="cov__num">{n} {count_noun(n, "idea")}</span></div>'
        )

    tier_legend = "".join(
        f"<li>{tier_badge(t)}<span>{esc(TIER_TEXT[t].split('— ', 1)[1])}</span></li>" for t in ["A", "B", "C", "D"]
    )

    def chain_badges(statuses: list[str]) -> str:
        arrow = '<span class="arrow" aria-hidden="true">→</span>'
        return arrow.join(status_badge(s) for s in statuses)

    review_note = (
        f"Freshness clocks as of {as_of.isoformat()}: {due_facts} "
        f"{count_noun(due_facts, 'fact')} and {due_sources} {count_noun(due_sources, 'source')} past their review date. "
        "Events are rechecked 7 days before send; markets on send morning."
    )

    return f"""<section class="lib-panel" id="panel-overview" role="tabpanel" aria-labelledby="tab-overview" tabindex="0">
  <div class="overview">
    <section class="ov-card" aria-labelledby="ov-trace">
      <h2 id="ov-trace">How the catalog works</h2>
      <p>Every claim travels one direction — from a source to a fact, from a fact to an idea, from an idea into an issue. IDs are permanent, so a draft can always be traced back to its evidence.</p>
      <div class="chain">{chain_html}</div>
    </section>

    <section class="ov-card" aria-labelledby="ov-start">
      <h2 id="ov-start">Start here</h2>
      <p>The most useful pages for reviewing the launch kit and the rules behind it.</p>
      <div class="quicklinks">{quicklinks_html}</div>
    </section>

    <div class="ov-grid">
      <section class="ov-card" aria-labelledby="ov-coverage">
        <h2 id="ov-coverage">Where the coverage is</h2>
        <p>Ideas by borough scope, with ready ideas shown in solid sage and leads in terracotta. Facts scoped <code>any</code> apply citywide (produce, labels, storage, food safety, nutrition, habits, and the citywide Health Bucks program).</p>
        <div class="cov">{"".join(borough_rows)}</div>
        <p class="ov-note">Placeholder calendar NYC-thing slots: Manhattan 6 · Brooklyn 2 · Bronx 1 · Queens 1 · Staten Island 0.</p>
      </section>
      <section class="ov-card" aria-labelledby="ov-formats">
        <h2 id="ov-formats">Ideas by format</h2>
        <p>Daily tips, how-tos, and myth-checks pair with NYC things: market guides, spot guides, and event roundups.</p>
        <div class="cov">{"".join(format_rows)}</div>
        <p class="ov-note">All {len(stats["ideas"])} ideas are in the Ideas tab; {idea_status.get("ready", 0)} are ready and {stats["scheduled_ready"]} of those have placeholder calendar dates.</p>
      </section>
    </div>

    <section class="ov-card" aria-labelledby="ov-legend">
      <h2 id="ov-legend">How to read a card</h2>
      <p>Every card wears its evidence tier and status. Tier D never backs a fact; captured sources stay leads until vetted.</p>
      <div class="legend">
        <div>
          <h3>Evidence tiers</h3>
          <ul>{tier_legend}</ul>
        </div>
        <div>
          <h3>Statuses</h3>
          <ul class="lifecycle">
            <li><strong>Sources</strong> {chain_badges(["captured", "vetted"])} <span class="muted">(stale when out of date)</span></li>
            <li><strong>Facts</strong> {chain_badges(["candidate", "vetted", "ready", "used"])}</li>
            <li><strong>Ideas</strong> {chain_badges(["seed", "developing", "ready", "scheduled", "sent"])}</li>
          </ul>
        </div>
      </div>
      <p class="ov-note">{esc(review_note)}</p>
    </section>

    <section class="ov-card" aria-labelledby="ov-gaps">
      <h2 id="ov-gaps">Still to source</h2>
      <p>What batch {esc(BATCH_LABEL)} did not cover yet — the next sourcing passes, in brief.</p>
      <ul class="gap-list">
        <li><strong>Staten Island:</strong> only one idea (St. George market); no spots or events yet, and no organic vendor confirmed.</li>
        <li><strong>Bronx:</strong> no confirmed year-round Greenmarket with a verified organic vendor; Borough Hall is seasonal (2027 dates TBA).</li>
        <li><strong>Queens:</strong> one ready market guide, one developing spot (Tufino), and no Queens events yet.</li>
        <li><strong>Events after Jan 15:</strong> only the two February Bronx nature events are dated; sweep Feb–Mar 2027 across all five boroughs.</li>
        <li><strong>Seasonal produce, storage, recipes, prices:</strong> winter produce, storage, blanching, raw-sprout safety, organic-exemption labels, plant-based B12/iron, and citywide Health Bucks now have facts; spring–fall month-by-month produce, recipes, and price signals remain open. Recheck Health Bucks for the 2027 program year.</li>
        <li><strong>Launch blockers:</strong> launch date and sending backend unconfirmed; the site signup form is still a <code>mailto:</code> placeholder.</li>
      </ul>
      <a class="ov-link" href="#doc=fact-bank/TAGS.md">Full coverage map &amp; numbered backlog <span aria-hidden="true">→</span></a>
    </section>
  </div>
</section>"""


# ── Page assembly ──────────────────────────────────────────────────────────────


def build_docs(root: Path, known_docs: set[str]) -> tuple[str, str]:
    result = {}
    for group in DOC_GROUPS:
        key = group["key"]
        nav_links = []
        panes = []
        for index, doc in enumerate(group["docs"]):
            path, label, description = doc
            is_first = index == 0
            panes.append(render_doc_pane(root, doc, key, known_docs, visible=is_first))
            current = ' aria-current="true"' if is_first else ""
            nav_links.append(
                f'<a class="doc-nav__link" href="#doc={esc(path)}" data-doc-link="{esc(path)}" '
                f'data-doc-group="{esc(key)}"{current}><strong>{esc(label)}</strong><span>{esc(description)}</span></a>'
            )
        intro = {
            "starter": "Everything needed to draft and ship the daily-tip email: welcome sequence, issue template, sample issue, voice and safety rules, placeholder calendar, subject/CTA bank, and pre-send checklist. Every date is a placeholder until a launch date and backend are confirmed.",
            "method": "How the library grows: the incorporation doctrine, the batch change log, the fact-bank guide and coverage map, and the raw inbox captures from batches 2026-12-26-01 and 2026-12-26-02. Read the doctrine before adding sources, facts, or ideas.",
        }[key]
        result[key] = f"""<section class="lib-panel" id="panel-{esc(key)}" role="tabpanel" aria-labelledby="tab-{esc(key)}" tabindex="0" hidden>
  <header class="panel-head">
    <h2>{esc(group["title"])}</h2>
    <p>{esc(intro)}</p>
  </header>
  <div class="doc-layout" id="doc-layout-{esc(key)}">
    <nav class="doc-nav" aria-label="{esc(group["title"])} documents">
      <div class="doc-nav__group">{esc(group["title"])} · {len(group["docs"])} items</div>
      {"".join(nav_links)}
    </nav>
    <div class="doc-stack">
      {"".join(panes)}
    </div>
  </div>
</section>"""
    return result["starter"], result["method"]


def calendar_placeholder_idea_count(root: Path, ideas: list[dict]) -> int:
    """Count ready ideas that have a placeholder date in the launch calendar."""
    calendar = root / "starter-pack" / "04-launch-calendar-14d.md"
    if not calendar.exists():
        return 0
    text = calendar.read_text(encoding="utf-8")
    scheduled: set[str] = set()
    for line in text.splitlines():
        if re.match(r"^\|\s*(Mon|Tue|Wed|Thu|Fri)\s+Jan\s+\d+", line):
            scheduled.update(re.findall(r"\bI-\d{4}\b", line))
    ready = {i["id"] for i in ideas if i.get("status") == "ready"}
    return len(scheduled & ready)


def build_site(root: Path, out: Path, src: Path, as_of: date) -> dict:
    sources = load_yaml_list(root / "sources" / "sources.yaml")
    facts = load_yaml_list(root / "fact-bank" / "facts.yaml")
    ideas = load_yaml_list(root / "ideas" / "ideas.yaml")

    sources_by_id = {s["id"]: s for s in sources}
    facts_by_id = {f["id"]: f for f in facts}
    ideas_by_id = {i["id"]: i for i in ideas}

    known_docs: set[str] = set()
    for group in DOC_GROUPS:
        for path, _label, _desc in group["docs"]:
            known_docs.add(path)

    ctx = {
        "sources": sources_by_id,
        "facts": facts_by_id,
        "ideas": ideas_by_id,
        "ideas_list": ideas,
        "as_of": as_of,
        "known_docs": known_docs,
    }

    today = date.today()
    source_status = Counter(s.get("status", "") for s in sources)
    source_tier = Counter(s.get("reliability", "") for s in sources)
    source_kind = Counter(s.get("kind", "") for s in sources)
    source_rights = Counter(s.get("rights", "") for s in sources)
    fact_status = Counter(f.get("status", "") for f in facts)
    fact_tier = Counter(f.get("evidence_tier", "") for f in facts)
    fact_type: Counter = Counter()
    fact_borough: Counter = Counter()
    for fact in facts:
        fact_type.update(fact.get("type") or [])
        fact_borough[(fact.get("scope") or {}).get("borough", "any")] += 1
    idea_status = Counter(i.get("status", "") for i in ideas)
    idea_format = Counter(i.get("format", "") for i in ideas)
    idea_borough = Counter((i.get("place") or {}).get("borough", "any") for i in ideas)
    ready_borough = Counter(
        (i.get("place") or {}).get("borough", "any")
        for i in ideas
        if i.get("status") in {"ready", "scheduled", "sent"}
    )

    due_facts = [
        f["id"] for f in facts
        if f.get("status") in {"vetted", "ready", "used"} and is_due(f.get("review_after"), as_of)
    ]
    due_sources = [s["id"] for s in sources if is_due(s.get("next_review"), as_of) and s.get("status") != "stale"]

    starter_docs = len(DOC_GROUPS[0]["docs"])
    method_docs = len(DOC_GROUPS[1]["docs"])
    total_records = len(sources) + len(facts) + len(ideas)

    stats = {
        "sources": sources, "facts": facts, "ideas": ideas,
        "source_status": source_status, "source_tier": source_tier, "source_kind": source_kind,
        "source_rights": source_rights,
        "fact_status": fact_status, "fact_tier": fact_tier, "fact_type": fact_type, "fact_borough": fact_borough,
        "idea_status": idea_status, "idea_format": idea_format, "idea_borough": idea_borough,
        "ready_borough": ready_borough,
        "as_of": as_of, "due_facts": due_facts, "due_sources": due_sources,
        "doc_total": starter_docs + method_docs, "starter_docs": starter_docs, "method_docs": method_docs,
        "scheduled_ready": calendar_placeholder_idea_count(root, ideas),
    }

    overview_html = render_overview(stats)
    facts_panel = render_facts_panel(facts, ctx)
    ideas_panel = render_ideas_panel(ideas, ctx)
    sources_panel = render_sources_panel(sources, ctx)
    starter_panel, method_panel = build_docs(root, known_docs)

    source_meta = counts_text(source_status, SOURCE_STATUS_ORDER)
    fact_meta = counts_text(fact_status, FACT_STATUS_ORDER)
    idea_meta = counts_text(idea_status, IDEA_STATUS_ORDER)

    tabs = [
        ("overview", "Overview", None),
        ("facts", "Facts", len(facts)),
        ("ideas", "Ideas", len(ideas)),
        ("sources", "Sources", len(sources)),
        ("starter", "Starter Pack", starter_docs),
        ("method", "Method & log", method_docs),
    ]
    tabs_html = "".join(
        f'<button class="lib-tab" id="tab-{key}" role="tab" type="button" data-tab="{key}" '
        f'aria-controls="panel-{key}" aria-selected="{"true" if key == "overview" else "false"}" '
        f'tabindex="{"0" if key == "overview" else "-1"}">{esc(label)}'
        + (f' <span class="lib-tab__count">{count}</span>' if count is not None else "")
        + "</button>"
        for key, label, count in tabs
    )

    stat_cards = [
        ("#tab=sources", len(sources), "Sources", source_meta),
        ("#tab=facts", len(facts), "Facts", fact_meta),
        ("#tab=ideas", len(ideas), "Ideas", idea_meta),
        ("#tab=starter", starter_docs + method_docs, "Pages &amp; docs", f"{starter_docs} starter pack · {method_docs} method &amp; log"),
    ]
    stats_html = "".join(
        f'<a class="stat" href="{href}"><span class="stat__num">{num}</span>'
        f'<span class="stat__label">{label}</span><span class="stat__meta">{meta}</span></a>'
        for href, num, label, meta in stat_cards
    )

    data_json_url = "data.json"
    full_html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>The Library — NYC Organic Library</title>
  <meta name="description" content="The working editorial library behind NYC Organic Library: fact bank, idea bank, source registry, and starter pack." />
  <meta name="robots" content="noindex, nofollow" />
  <meta name="theme-color" content="#F7F0DF" />
  <link rel="icon" href="../assets/favicon.svg" type="image/svg+xml" />
  <link rel="icon" href="../assets/favicon.ico" sizes="any" />
  <link rel="icon" href="../assets/favicon-32.png" type="image/png" sizes="32x32" />
  <link rel="apple-touch-icon" href="../assets/apple-touch-icon.png" />
  <link rel="stylesheet" href="library.css" />
</head>
<body class="lib" id="top">
  <a class="skip-link" href="#catalog">Skip to catalog</a>

  <header class="lib-masthead lib-shell">
    <a class="lib-brand" href="../">
      <img src="../assets/logo.svg" width="40" height="40" alt="" />
      <span>
        <span class="lib-brand__name">NYC Organic Library</span>
        <span class="lib-brand__sub">The Library · Content Catalog</span>
      </span>
    </a>
    <div class="lib-masthead__links">
      <span class="lib-pill">Pre-launch · working catalog</span>
      <a href="{esc(REPO_URL)}" target="_blank" rel="noopener noreferrer">GitHub <span aria-hidden="true">↗</span></a>
      <a href="{esc(data_json_url)}" download>Data JSON <span aria-hidden="true">↓</span></a>
      <a href="../">Coming soon site <span aria-hidden="true">↗</span></a>
    </div>
  </header>

  <main class="lib-shell" id="catalog">
    <section class="lib-hero" aria-labelledby="library-title">
      <p class="lib-eyebrow">Editorial card catalog · Batch {esc(BATCH_LABEL)}</p>
      <h1 id="library-title">Everything we've gathered, <em>ready to browse.</em></h1>
      <p class="lib-hero__lede">The working library behind NYC Organic Library: {len(facts)} fact cards, {len(ideas)} editorial ideas, and {len(sources)} sources — {total_records} catalog records in all, traced from claim back to source, with the starter pack and launch drafts alongside.</p>
      <div class="lib-notice" role="note">
        <strong>Working pre-launch catalog.</strong> Every launch date, issue ID, and calendar slot is a placeholder. Drafts, editor notes, and internal traces are shown so you can review everything; nothing here is reader-ready until the pre-send checklist is complete. Search engine indexing is turned off.
      </div>
    </section>

    <nav class="lib-stats" aria-label="Catalog shortcuts">
      {stats_html}
    </nav>

    <div class="lib-tabs" role="tablist" aria-label="Library sections">
      {tabs_html}
    </div>

    {overview_html}
    {facts_panel}
    {ideas_panel}
    {sources_panel}
    {starter_panel}
    {method_panel}
  </main>

  <footer class="lib-footer lib-shell">
    <p>NYC Organic Library · The Library view · Built {today.isoformat()} from the canonical YAML banks · Review clock as of {as_of.isoformat()}</p>
    <p><a href="{esc(REPO_URL)}" target="_blank" rel="noopener noreferrer">Source on GitHub</a> · <a href="../">Coming soon page</a></p>
  </footer>

  <script src="library.js" defer></script>
</body>
</html>
"""

    payload = {
        "generated_on": today.isoformat(),
        "as_of": as_of.isoformat(),
        "batch": BATCH_LABEL,
        "site": SITE_URL,
        "repo": REPO_URL,
        "counts": {
            "sources": len(sources),
            "facts": len(facts),
            "ideas": len(ideas),
            "sources_by_tier": dict(source_tier),
            "sources_by_kind": dict(source_kind),
            "sources_by_status": dict(source_status),
            "sources_by_rights": dict(source_rights),
            "facts_by_status": dict(fact_status),
            "facts_by_tier": dict(fact_tier),
            "facts_by_type": dict(fact_type),
            "facts_by_borough": dict(fact_borough),
            "ideas_by_status": dict(idea_status),
            "ideas_by_format": dict(idea_format),
            "ideas_by_borough": dict(idea_borough),
            "due_for_review": {"facts": due_facts, "sources": due_sources},
        },
        "docs": [
            {"path": path, "label": label, "description": desc, "group": group["key"]}
            for group in DOC_GROUPS
            for path, label, desc in group["docs"]
        ],
        "sources": jsonable(sources),
        "facts": jsonable(facts),
        "ideas": jsonable(ideas),
    }

    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src / "library.css", out / "library.css")
    shutil.copyfile(src / "library.js", out / "library.js")
    (out / "index.html").write_text(full_html, encoding="utf-8")
    (out / "data.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    return {
        "out": out,
        "html_bytes": len(full_html.encode("utf-8")),
        "data_bytes": (out / "data.json").stat().st_size,
        "sources": len(sources),
        "facts": len(facts),
        "ideas": len(ideas),
        "docs": starter_docs + method_docs,
        "due_facts": len(due_facts),
        "due_sources": len(due_sources),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the /library/ catalog view.")
    parser.add_argument("--root", type=Path, default=ROOT_DEFAULT, help="Repository root")
    parser.add_argument("--out", type=Path, default=None, help="Output directory (default: <root>/library)")
    parser.add_argument("--src", type=Path, default=None, help="Template assets directory (default: <root>/library-src)")
    parser.add_argument("--as-of", type=str, default=None, help="Review-clock date (YYYY-MM-DD)")
    args = parser.parse_args()

    root = args.root.resolve()
    src = (args.src or (root / "library-src")).resolve()
    out = (args.out or (root / "library")).resolve()

    if args.as_of:
        try:
            as_of = date.fromisoformat(args.as_of)
        except ValueError:
            print(f"ERROR: --as-of must be YYYY-MM-DD, got {args.as_of!r}", file=sys.stderr)
            return 2
    else:
        as_of = date.today()

    required = [
        root / "sources" / "sources.yaml",
        root / "fact-bank" / "facts.yaml",
        root / "ideas" / "ideas.yaml",
        src / "library.css",
        src / "library.js",
    ]
    for path in required:
        if not path.exists():
            print(f"ERROR: missing {path}", file=sys.stderr)
            return 2

    result = build_site(root, out, src, as_of)
    print(
        "Built library: "
        f"{result['out']}/index.html ({result['html_bytes'] / 1024:.0f} KB), "
        f"data.json ({result['data_bytes'] / 1024:.0f} KB) · "
        f"{result['sources']} sources, {result['facts']} facts, {result['ideas']} ideas, {result['docs']} docs · "
        f"{result['due_facts']} facts and {result['due_sources']} sources past review as of {as_of.isoformat()}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
