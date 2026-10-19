"""A max level the game raises past its default, as a page shows it.

The rule's base and its sources, each with the number it is multiplied by, are
the ``max_level_rules`` code fact. Each source's name, system, page and the
game's text are the bonus flow's (`StatBonusRepo` through
:func:`subjects.bonuses.grant_entries`, named by ``bonus_systems.toml``); what
it adds is its own row's: a flat amount, or an amount a level up to the row's
most levels. A source whose row has no most (Coral Kid's upgrades) raises the
max without a top, and then so does the rule: ``most`` is None and a
calculator takes any level.

A source read by one of the game's owned-or-not calls (``OWNED``: an Event
Shop item, a super bit, an Emporium upgrade, a Menagerie unlock, a lore
chapter) counts 1 when owned, so it adds its multiplier. Any other source the
flow draws with no amount has no known top.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import needs
from idleonwikibot.facts.misc.max_level_rules import MAX_LEVEL_RULES
from idleonwikibot.repos.misc.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.published import published
from idleonwikibot.repos.registry import all_repositories

#: The fields a row holds its most levels in, as the export writes them.
MOST_FIELDS = ("maxLevel", "max_level", "bonus.most", "most")

#: The calls that answer 1 when the player owns the thing and 0 otherwise, by block and key.
OWNED = frozenset({
    ("Summoning", "EventShopOwned"), ("GamingStatType", "SuperBitType"), ("Ninja", "EmporiumBonus"),
    ("MenagerieStuff", "UnlockOwned"), ("Spelunk", "DoWeHaveLoreN1"),
})

#: ``Block('key', number, ...)``: a grant's term.
TERM = re.compile(r"^(\w+)\('([^']*)', (\d+)")


def _field(row: dict[str, Any], path: str) -> Any:
    held: Any = row
    for part in path.split("."):
        held = held.get(part) if isinstance(held, dict) else None
    return held


def _most_levels(source: Source, repository: str, key: str) -> int | None:
    """The most levels the source's row can reach, or None where it names none."""
    by_name = {one.__name__: one for one in all_repositories()}
    if repository not in by_name:
        return None
    row = source.repo(by_name[repository]).get(key)
    if row is None:
        return None
    dumped = row.model_dump(by_alias=True, mode="json")
    for path in MOST_FIELDS:
        value = _field(dumped, path)
        if isinstance(value, int | float) and not isinstance(value, bool) and value > 0:
            return int(value)
    return None


def _drawn(source: Source, entry: dict[str, Any], times: int, owned: bool) -> dict[str, Any]:
    """One source as the page lists it, with what it adds at its most (None: no top)."""
    out: dict[str, Any] = {key: entry[key] for key in ("name", "system", "page", "text", "picture") if entry.get(key)}
    out["times"] = times
    curve = entry.get("curve")
    if "fixed" in entry:
        out["fixed"] = entry["fixed"] * times
        out["most"] = out["fixed"]
    elif curve and curve.get("kind") == "add":
        out["perLevel"] = curve["per"] * times
        levels = _most_levels(source, entry["repository"], entry["key"])
        out["mostLevels"] = levels
        out["most"] = None if levels is None else out["perLevel"] * levels
    elif curve and curve.get("kind") == "decay":
        out["approaches"] = curve["x1"] * times
        out["most"] = out["approaches"]
    elif owned and not curve:
        out["fixed"] = times
        out["most"] = times
    else:
        out["most"] = None
    return out


def max_level(source: Source, rule: str) -> dict[str, Any]:
    """``{"base", "adds", "most", "sources"}`` for a ``Block.Key`` rule: ``adds`` is every source at
    its most, ``most`` the base and that; each None where a source has no top, and ``most``
    None where each row holds its own base (``exempt`` then names the rows not raised).

    A source whose row the build does not hold (code ahead of the data) is
    left out and listed in ``unread``, and reported as a problem.
    """
    rules = needs(source.repo(published(MAX_LEVEL_RULES)).row(), "the max_level_rules code fact")
    held = rules.rules[rule]
    stat = needs(source.repo(StatBonusRepo).get(rule), f"the bonus flow's {rule}")
    # Imported here: the bonuses subject imports the wiki helpers this module sits beside.
    from idleonwikibot.subjects.bonuses import grant_entries

    by_call: dict[tuple[str, str, int], dict[str, Any]] = {}
    for term, entry in grant_entries(source, stat).items():
        found = TERM.match(term)
        if found:
            by_call[(found.group(1), found.group(2), int(found.group(3)))] = entry
    sources, unread = [], []
    for one in held.sources:
        found_entry = by_call.get((one.block, one.bonus, one.number))
        if found_entry is None:
            # The code reads a row the build's data does not hold: not yet in the game.
            unread.append(f"{one.block}('{one.bonus}', {one.number})")
            continue
        sources.append(_drawn(source, found_entry, one.times, (one.block, one.bonus) in OWNED))
    if unread:
        source.version.problem(f"max level {rule}: no game row for {', '.join(unread)}; left out")
    tops = [one["most"] for one in sources]
    adds = None if None in tops else sum(tops)
    return {
        "base": held.base, "adds": adds,
        "most": None if adds is None or held.base is None else held.base + adds, "sources": sources,
        **({"exempt": [one.model_dump(exclude_none=True) for one in held.exempt]} if held.exempt else {}),
        **({"every": held.every} if held.every else {}),
        **({"unread": unread} if unread else {}),
    }
