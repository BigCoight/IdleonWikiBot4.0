"""What a ``wiki-update`` run would do with each data page, decided before it sends.

Every data page is compared with the page on the wiki, and the answer is one of
five. **Only a page that really differs is sent**, and only when the wiki's
newest revision is the bot's own: an editor's change is never overwritten by a
run that did not look.

The comparison is of parsed values, never of text, because the wiki lays JSON
out again on save (tabs, ``-1.0`` written ``-1``).
"""

from __future__ import annotations

import json
from collections import Counter
from collections.abc import Collection
from dataclasses import dataclass
from enum import Enum
from typing import Any

from idleonwikibot.core.wiki.data_page import DataPage
from idleonwikibot.core.wiki.read_client import Revision


class State(Enum):
    """What a run does with one data page."""

    NEW = "new"  # not on the wiki: created
    CHANGED = "changed"  # differs from the live page: sent
    UNCHANGED = "unchanged"  # same rows as the live page: not sent
    EDITED = "edited"  # newest revision is not the bot's: the run stops
    OTHER_BUILD = "other build"  # live page is on another build: left alone
    DROPS = "drops a key"  # live page holds a key this build lacks: left alone
    SKIPPED = "skipped"  # named in --skip: left alone
    FACT_MISSING = "fact missing"  # the page read a code fact the build lacks: left alone
    NEW_PROBLEM = "new problem"  # a repository it reads records a problem the previous build did not: left alone


#: The states a run sends.
SENDS = frozenset({State.NEW, State.CHANGED})


@dataclass(frozen=True)
class Entry:
    """One data page's place in the plan."""

    page: DataPage
    state: State
    live: Revision | None
    #: One line saying what differs, or why the page is held.
    note: str


def _plain(value: Any) -> Any:
    """The value with a whole float written as an integer.

    The wiki lays JSON out again on save, so `-1.0` comes back `-1`; a
    comparison that told the two apart would call every page changed.
    """
    if isinstance(value, float) and value.is_integer():
        return int(value)
    if isinstance(value, int) and abs(value) > 2**53:
        # PHP writes a number beyond a double's exact range as the shortest
        # digits that round-trip, and Python reads those as a different integer.
        return int(float(value))
    if isinstance(value, dict):
        return {k: _plain(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_plain(v) for v in value]
    return value


def _without_build(value: Any) -> Any:
    """The parsed page without the label of the build that wrote it.

    A page that differs from the live one only in `_generated.from` has the
    same rows, and sending it would re-store every Cargo table for nothing.
    """
    value = _plain(value)
    if isinstance(value, dict) and isinstance(value.get("_generated"), dict):
        header = {k: v for k, v in value["_generated"].items() if k != "from"}
        return {**value, "_generated": header}
    return value


def content_hash(text: str) -> str:
    """A hash of a data page's rows as the comparison sees them: the build's label and the layout left out."""
    import hashlib

    try:
        value = _without_build(json.loads(text))
    except ValueError:
        return ""
    return hashlib.sha1(_canonical(value).encode("utf-8")).hexdigest()[:16]


def live_build(value: Any) -> Any:
    """What a page says it was written from: a label, or for events a label per edition."""
    header = value.get("_generated") if isinstance(value, dict) else None
    return header.get("from", "") if isinstance(header, dict) else ""


def other_build(live: Any, new: Any) -> bool:
    """Whether the live page was written from a different build than this one.

    Events carry a label per edition; an edition the live page lacks is an
    addition, and only an edition both hold under different labels is another
    build.
    """
    if isinstance(live, dict) and isinstance(new, dict):
        return any(live[k] != new[k] for k in live if k in new)
    return bool(live != new)


def _canonical(value: Any) -> str:
    return json.dumps(value, sort_keys=True, ensure_ascii=False)


def summarise(old: Any, new: Any) -> str:
    """What differs, as `key: +added -removed rows` per list and `key` per scalar.

    Rows have no shared key across subjects, so a row counts as added or
    removed when its canonical text appears more often on one side; a row that
    changed in one field is one of each.
    """
    old, new = _without_build(old), _without_build(new)
    if not isinstance(old, dict) or not isinstance(new, dict):
        return "the page's value differs"
    parts: list[str] = []
    for key in sorted(set(old) | set(new)):
        a, b = old.get(key), new.get(key)
        if _canonical(a) == _canonical(b):
            continue
        if key not in new:
            parts.append(f"{key}: DROPPED, the build does not produce it")
            continue
        if key not in old:
            parts.append(f"{key}: added")
            continue
        if isinstance(a, list) and isinstance(b, list):
            before = Counter(_canonical(one) for one in a)
            after = Counter(_canonical(one) for one in b)
            parts.append(
                f"{key}: +{sum((after - before).values())} "
                f"-{sum((before - after).values())} rows"
            )
        elif isinstance(a, dict) and isinstance(b, dict):
            changed = sum(
                1 for one in set(a) | set(b) if _canonical(a.get(one)) != _canonical(b.get(one))
            )
            parts.append(f"{key}: {changed} entries differ")
        else:
            parts.append(key)
    return "; ".join(parts) if parts else "no row differs"


def dropped_keys(old: Any, new: Any) -> list[str]:
    """Top-level keys the live page holds and this build does not produce.

    A page published from another branch carries keys `main`'s builder has not
    got; sending it from `main` would delete them from the wiki.
    """
    if not isinstance(old, dict) or not isinstance(new, dict):
        return []
    return sorted(k for k in old if k not in new)


def classify(
    page: DataPage,
    live: Revision | None,
    label: str,
    account: str,
    skip: Collection[str] = (),
    take_over: Collection[str] = (),
    include: Collection[str] = (),
) -> Entry:
    """Decide one page.

    Args:
        page: The page the build produced.
        live: The wiki's newest revision, None if the page is missing.
        label: The build being published.
        account: The wiki account the run logs in as; empty when the run is a
            dry one that could not log in, in which case no page is called
            edited and the plan says the editor was not checked.
        skip: Titles to leave alone (``--skip``).
        take_over: Titles to overwrite although an editor saved last
            (``--take-over``).
        include: Titles to send although the live page is on another build, or
            holds a key this build lacks (``--include``).
    """
    if page.title in skip:
        return Entry(page, State.SKIPPED, live, "named in --skip")
    if live is None:
        return Entry(page, State.NEW, None, "not on the wiki")
    try:
        old = json.loads(live.text)
    except ValueError:
        old = None
    new = json.loads(page.text)
    if old is not None and _canonical(_without_build(old)) == _canonical(
        _without_build(new)
    ):
        return Entry(page, State.UNCHANGED, live, "same rows")
    note = "unreadable JSON on the wiki" if old is None else summarise(old, new)
    if account and live.user != account and page.title not in take_over:
        return Entry(
            page, State.EDITED, live, f"last saved by {live.user} (rev {live.revid}); {note}"
        )
    built = live_build(old)
    if other_build(built, live_build(new)) and page.title not in include:
        return Entry(
            page, State.OTHER_BUILD, live, f"live page is from {built or 'no build'}, this run from {label}; {note}"
        )
    gone = dropped_keys(old, new)
    if gone and page.title not in include:
        return Entry(page, State.DROPS, live, note)
    return Entry(page, State.CHANGED, live, note)
