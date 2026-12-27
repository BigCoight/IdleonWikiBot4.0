"""What a page holds back of a broken read or an unread fact: a table that was not built, or the
fields a build could not read, the rest of the table drawn."""

from __future__ import annotations

import re
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, replace

from idleonwikibot.core.diff.data import (
    MISSING,
    ExportDiff,
    FieldChange,
    RepoDiff,
    RowChange,
    Side,
    missing,
)
from idleonwikibot.core.export.parts import UNBUILT
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.run_rule import REFUSED
from idleonwikibot.core.wiki.changelog_page.marking import published_in
from idleonwikibot.models._core.exported_data import ExportedRow
from idleonwikibot.repos._core.combined_captures import holding_repositories

#: A problem that means some of the repository's values are not the game's: a code fact
#: the extract stage could not read, a rule reading a value nothing binds, or
#: any refused read a repository reported for a row.
BROKEN = re.compile(rf"is not in _customblocks|is not bound|{REFUSED}|{UNBUILT}")


#: A row too short for its model: the table is there and its rows were not read.
UNPARSED = "expects a row of at least"


#: A read refused while rows were built: the rows after it are not there at all.
ROWS_REFUSED = re.compile(rf"is not bound|{REFUSED}|{UNPARSED}")


#: A code fact a build could not read, named in a repository's problem.
UNREAD_FACT = re.compile(r"(\w+) is not in _customblocks")


@dataclass(frozen=True)
class Unread:
    """The builds on which some of one table's values were not read, each with its problem."""

    old: str = ""
    new: str = ""

    def rows_unknown(self, side: str) -> bool:
        """Whether the ``old`` or ``new`` build refused to read rows, so one missing there proves nothing."""
        return bool(ROWS_REFUSED.search(self.old if side == "old" else self.new))

    def lost(self, before: Side, after: Side) -> bool:
        """Whether a value is empty on a build that could not read it."""
        return bool(self.old and _empty(before)) or bool(self.new and _empty(after))


def _empty(value: Side) -> bool:
    """No value, or the plain stand-in a reading leaves where it found none; 0 is a value."""
    return value is MISSING or value is None or value is False or value in ("", [], {})


def held(
    names: Iterable[str],
    old_problems: Mapping[str, Iterable[str]],
    new_problems: Mapping[str, Iterable[str]],
    old_rows: Mapping[str, int],
    new_rows: Mapping[str, int],
    old_label: str,
    new_label: str,
    old_lacks: Callable[[str], bool] = lambda fact: False,
) -> tuple[dict[str, str], dict[str, Unread]]:
    """Gameplay repositories held whole, each with its reason, and those with unread values.

    A table is held where the newer build gives it no rows, or a build could not build it at all.
    One whose rows were read but not every value (an unread fact, an unbound or refused rule) is
    drawn without those values (:func:`without_unread`).

    **A problem on the older build counts only where that build had rows.** A
    system the newer build brings reads code the older one lacks, so its facts
    fail there by nature, and every row it has is news (the Luminous Menagerie
    on 1.23, whose rules 1.22 does not hold).

    **A code fact the older build's code does not hold is new code, not a
    failure** (``old_lacks``: none of the fact's anchors is in that build): the
    repository is compared as each build reads it, and the fields the fact gives
    show as new. A fact whose anchor is there and that still did not read is a
    read failure.

    **A combined repository answers for its sources.** Its row holds every
    source's fields, so a source's problem on a side is the combined
    repository's too: Clamworks Upgrade joins Clamworks Fill, and a fill that
    did not read on 1.22 is not a field the game added on 1.23.

    Args:
        names: The repositories the comparison touched; only gameplay ones are asked about.
        old_problems: Each repository's problems on the older build.
        new_problems: The same on the newer.
        old_rows: Each repository's row count on the older build.
        new_rows: The same on the newer.
        old_lacks: Whether the older build's code holds none of a fact's anchors, by fact name.
    """
    joined = {repo.__name__: [one.__name__ for one in repo.sources()] for repo in holding_repositories()}
    found: dict[str, str] = {}
    unread: dict[str, Unread] = {}
    for name in sorted(set(names) & published_in({**old_rows, **new_rows})):
        if not new_rows.get(name):
            found[name] = f"builds no rows on {new_label}"
            continue
        sides = [("new", new_label, new_problems)]
        # A table the older build could not build at all has no rows there, and
        # is still not new: it is held, never drawn as arriving.
        said = [name, *joined.get(name, [])]
        before = [one for repo in said for one in old_problems.get(repo, ())]
        if old_rows.get(name) or any(UNBUILT in one for one in before):
            sides.insert(0, ("old", old_label, old_problems))
        broke: dict[str, str] = {}
        for side, label, problems in sides:
            own = [one for repo in said for one in problems.get(repo, ())]
            broken = [
                one for one in own
                if BROKEN.search(one)
                and not (side == "old" and (fact := UNREAD_FACT.search(one)) and old_lacks(fact.group(1)))
            ]
            if unbuilt := next((one for one in broken if UNBUILT in one), ""):
                found[name] = f"{label}: {unbuilt}"
                break
            if broken:
                broke[side] = f"{label}: {broken[0]}"
        if not old_rows.get(name) and (short := next((one for one in before if UNPARSED in one), "")):
            broke["old"] = f"{old_label}: {short}"
        if broke and name not in found:
            unread[name] = Unread(**broke)
    return found, unread


def rows_of(repo: RepoDiff, keys: Iterable[str]) -> list[ExportedRow]:
    """The whole rows ``repo`` holds under ``keys``."""
    rows: Mapping[str, ExportedRow] = repo.rows
    return [rows[key] for key in keys if key in rows]


def without_unread(diff: ExportDiff, unread: Mapping[str, Unread]) -> tuple[ExportDiff, dict[str, str]]:
    """``diff`` without the values a build could not read, and the tables that leaves unreadable.

    A value empty on a build that could not read it is dropped from both sides, so it never shows
    as added, removed or changed; where a build refused to read rows, none is called new or
    removed against it. A table whose row names are among the values not read is held whole.
    """
    found: dict[str, str] = {}
    repos: list[RepoDiff] = []
    for repo in diff.repos:
        if (one := unread.get(repo.name)) is None:
            repos.append(repo)
            continue
        changed: list[RowChange] = []
        lost = [*(repo.added if one.new else []), *(repo.removed if one.old else [])]
        unnamed = any("name" in row and _empty(row["name"]) for row in rows_of(repo, lost))
        for row in repo.changed:
            unnamed = unnamed or any(field.field == "name" and one.lost(field.before, field.after) for field in row.fields)
            if fields := tuple(kept for field in row.fields if (kept := _read_field(field, one)) is not None):
                changed.append(replace(row, fields=fields))
        if unnamed:
            found[repo.name] = f"row names not read: {one.old or one.new}"
        repos.append(replace(
            repo, changed=changed,
            added=[] if one.rows_unknown("old") else repo.added,
            removed=[] if one.rows_unknown("new") else repo.removed))
    return ExportDiff(diff.old_version, diff.new_version, repos), found


def _read_field(change: FieldChange, unread: Unread) -> FieldChange | None:
    """The change between what both builds read, or ``None`` where nothing is left of it."""
    if unread.lost(change.before, change.after):
        return None
    before, after = _read_parts(change.before, change.after, unread)
    return None if before == after else FieldChange(change.field, before, after)


def _read_parts(before: Side, after: Side, unread: Unread) -> tuple[Side, Side]:
    """Both values without the parts, at any depth, a build could not read."""
    if isinstance(before, dict) and isinstance(after, dict):
        old: dict[str, Json] = {}
        new: dict[str, Json] = {}
        for key in {**before, **after}:
            was, now = before.get(key, MISSING), after.get(key, MISSING)
            if was != now and unread.lost(was, now):
                continue
            was, now = _read_parts(was, now, unread)
            if not missing(was):
                old[key] = was
            if not missing(now):
                new[key] = now
        return old, new
    if isinstance(before, list) and isinstance(after, list) and len(before) == len(after):
        pairs = [_read_parts(was, now, unread) for was, now in zip(before, after, strict=True)]
        return ([was for was, _ in pairs if not missing(was)], [now for _, now in pairs if not missing(now)])
    return before, after
