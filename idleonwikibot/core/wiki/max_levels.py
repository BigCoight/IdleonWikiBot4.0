"""A max level the game raises past its default, as a page shows it.

The rule's base and its sources, each with the number it is multiplied by, are
the ``max_level_rules`` code fact. Each source's name, system, page and the
game's text are the bonus flow's (`StatBonusRepo` through
:class:`StatFeeds`, named by `BonusRows`); what
it adds is its own row's: a flat amount, or an amount a level up to the row's
most levels; an artifact's at its last tier. A source whose row has no most (Coral Kid's upgrades) raises the
max without a top, and then so does the rule: ``most`` is None and a
calculator takes any level.

A source read by one of the game's owned-or-not calls (``OWNED``: an Event
Shop item, a super bit, an Emporium upgrade, a Menagerie unlock, a lore
chapter, an Equinox cloud) counts 1 when owned, so it adds its multiplier. A Gambit bonus adds
its row's value, and has no top where the value grows with the Gambit points. Any other source the
flow draws with no amount has no known top. An upgrade a doubler multiplies (an Organic Label's
Exotic Market upgrade, :func:`views.upgrade_caps.doubling`) reaches its most doubled, and
names its doubler (``doubledBy``).
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, NamedTuple, Protocol, TypedDict, runtime_checkable

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.row import published
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import needs
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos.plumbing.rules.max_level_rules_facts import MaxLevelRulesFacts
from idleonwikibot.repos.world_4.cooking.cooking_meal_level_cost_repo import (
    top_tier_times,
)
from idleonwikibot.repos.world_5.sailing.artifacts.sailing_artifact_repo import (
    SailingArtifactRepo,
)
from idleonwikibot.repos.world_5.the_caverns.gambit.gambit_bonus_repo import (
    GambitBonusRepo,
)
from idleonwikibot.repos.world_7.luminous_menagerie.luminous_menagerie_rules import (
    MenagerieRules,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_max_levels_facts import (
    MenagerieMaxLevelsFacts,
)
from idleonwikibot.subjects._core.bonus_shown import FeedShown
from idleonwikibot.views.plumbing.bonus_index import index as bonus_views
from idleonwikibot.views.upgrade_caps import TERM, doubled_most, doubling

#: The fields a row holds its most levels in, as the export writes them.
MOST_FIELDS = ("maxLevel", "max_level", "bonus.most", "most")

#: The calls that answer 1 when the player owns the thing and 0 otherwise, by block and key.
OWNED = frozenset({
    ("Summoning", "EventShopOwned"), ("GamingStatType", "SuperBitType"), ("Ninja", "EmporiumBonus"),
    ("MenagerieStuff", "UnlockOwned"), ("Spelunk", "DoWeHaveLoreN1"), ("Dreamstuff", "CloudBonus"),
})

#: An owned-or-not source the bonus flow names nowhere: its system, the page it lives on, and the
#: word its number follows. The game gives such a row no name, so the page names it by its system
#: and its number from 1.
UNNAMED = {
    ("MenagerieStuff", "UnlockOwned"): ("Luminous Menagerie", "Luminous Menagerie", "Unlock"),
    ("Spelunk", "DoWeHaveLoreN1"): ("Spelunking", "Spelunking", "Lore Chapter"),
}


def _field(row: dict[str, Any], path: str) -> Any:
    held: Any = row
    for part in path.split("."):
        held = held.get(part) if isinstance(held, dict) else None
    return held


@runtime_checkable
class RaisesLevels(Protocol):
    """A repository whose rows' most levels other things raise (`LegendTalentRepo`)."""

    def raised_levels(self, key: str) -> int: ...


def _most_levels(source: Source, repository: str, key: str) -> int | None:
    """The most levels the source's row can reach, or None where it names none."""
    by_name = {one.__name__: one for one in all_repositories()}
    if repository not in by_name:
        return None
    held = source.repo(by_name[repository])
    row = held.get(key)
    if row is None:
        return None
    dumped = row.model_dump(by_alias=True, mode="json")
    for path in MOST_FIELDS:
        value = _field(dumped, path)
        if isinstance(value, int | float) and not isinstance(value, bool) and value > 0:
            return int(value) + (held.raised_levels(key) if isinstance(held, RaisesLevels) else 0)
    return None


def _drawn(source: Source, entry: dict[str, Any], times: int, owned: bool) -> dict[str, Any]:
    """One source as the page lists it, with what it adds at its most (None: no top)."""
    out: dict[str, Any] = {key: entry[key] for key in ("name", "system", "page", "text", "picture") if entry.get(key)}
    out["times"] = times
    curve = entry.get("curve")
    if "fixed" in entry and entry.get("repository") == "SailingArtifactRepo":
        # An artifact's main bonus at its last tier, as the meals' own rule counts it.
        artifact = source.repo(SailingArtifactRepo).get(entry["key"])
        tier = top_tier_times(artifact) if artifact is not None else 1
        out["fixed"] = entry["fixed"] * times * tier
        out["tier"] = tier
        out["most"] = out["fixed"]
    elif "fixed" in entry:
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
    elif entry.get("repository") == "GambitBonusRepo":
        gambit = source.repo(GambitBonusRepo).get(entry["key"])
        if gambit is None or gambit.grows_with_points:
            out["grows"] = "Gambit Points"
            out["most"] = None
        else:
            out["fixed"] = gambit.value * times
            out["most"] = out["fixed"]
    elif owned and not curve:
        out["fixed"] = times
        out["most"] = times
    else:
        out["most"] = None
    return out


def drawn_calls(source: Source, rule: str, calls: list[Any]) -> tuple[list[dict[str, Any]], list[str]]:
    """Each block call (``block``, ``bonus``, ``number``, ``times``, ``cap``) as a page lists it,
    named by the bonus flow's ``rule`` stat where it lists the call, by :data:`UNNAMED` where
    the game names it nowhere; and the calls whose row the build's data does not hold."""
    # A rule with one owned-or-not source is no stat the bonus flow keeps; its source is named below.
    by_call: dict[tuple[str, str, int], dict[str, Any]] = {}
    for feed in source.repo(bonus_views.StatFeeds).of_stat(rule):
        found = TERM.match(feed.term)
        if found:
            by_call[(found.group(1), found.group(2), int(found.group(3)))] = drawn_feed(source, feed)
    sources, unread = [], []
    for one in calls:
        block, bonus, number = _get(one, "block"), _get(one, "bonus"), _get(one, "number")
        found_entry = by_call.get((block, bonus, number))
        if found_entry is None and (block, bonus) in UNNAMED:
            system, page, word = UNNAMED[(block, bonus)]
            found_entry = {"name": f"{system} {word} {number + 1}", "system": system, "page": page}
        if found_entry is None:
            # The code reads a row the build's data does not hold: not yet in the game.
            unread.append(f"{block}('{bonus}', {number})")
            continue
        drawn = _drawn(source, found_entry, _get(one, "times") or 1, (block, bonus) in OWNED)
        doubled = doubling(source, block, bonus)
        if doubled is not None:
            # An upgrade a doubler multiplies reaches the most only with it.
            drawn["doubledBy"], drawn["most"] = doubled.name, doubled_most(drawn["most"], doubled)
        cap = _get(one, "cap")
        if cap is not None:
            drawn["cap"] = cap
            drawn["most"] = cap if drawn["most"] is None else min(cap, drawn["most"])
        sources.append(drawn)
    return sources, unread


def drawn_feed(source: Source, feed: bonus_views.StatFeed) -> dict[str, Json]:
    """A feed as a max level reads it: its bonus's row through the writer (its curve, its fixed amount),
    its words (`FeedShown`), and the row it is."""
    return (published(feed.bonus, None, source) | FeedShown.of(feed.bonus, source, name=feed.name, item=feed.item).published(source.item_name)
            | {"repository": feed.bonus.repository, "key": feed.bonus.key})


def _get(one: Any, name: str) -> Any:
    """A call's field, from a model or a mapping."""
    return one.get(name) if isinstance(one, dict) else getattr(one, name, None)


def max_level(source: Source, rule: str) -> dict[str, Any]:
    """``{"base", "adds", "most", "sources"}`` for a ``Block.Key`` rule: ``adds`` is every source at
    its most, ``most`` the base and that; each None where a source has no top, and ``most``
    None where each row holds its own base (``exempt`` then names the rows not raised).

    A source whose row the build does not hold (code ahead of the data) is
    left out and listed in ``unread``, and reported as a problem.
    """
    rules = needs(source.repo(MaxLevelRulesFacts).row(), "the max_level_rules code fact")
    unlocks = source.repo(MenagerieRules).only(MenagerieMaxLevelsFacts)
    held = {**rules.rules, **(unlocks.rules if unlocks is not None else {})}[rule]
    sources, unread = drawn_calls(source, rule, held.sources)
    if unread:
        source.version.problem(f"max level {rule}: no game row for {', '.join(unread)}; left out")
    tops = [one["most"] for one in sources]
    adds = None if None in tops else sum(tops)
    return {
        "base": held.base, "adds": adds,
        "most": None if adds is None or held.base is None else held.base + adds, "sources": sources,
        **({"exempt": [one.model_dump(exclude_none=True) for one in held.exempt]} if held.exempt else {}),
        **({"every": held.every} if held.every else {}),
        **({"row": held.row} if held.row is not None else {}),
        **({"unread": unread} if unread else {}),
    }


#: The fields a counted source takes from its bonus flow entry.
NAMED = ("name", "system", "page", "text", "picture")


class CountedLevel(TypedDict):
    """A max level as ``Module:Max Level`` draws it."""

    base: float
    adds: float | None
    most: int | None
    sources: list[dict[str, object]]


class Counted(NamedTuple):
    """A source of a max level a subject counts itself: what it adds each time, the most times
    (None: no top), and what a time is: empty for its own level, or the word for it
    (``purchase``, an artifact's ``tier``); ``reached`` false for a source a player cannot have yet,
    listed and added to no total."""

    each: float
    times: int | None
    by: str = ""
    reached: bool = True


def grant_names(source: Source, rule: str, drawn_by: Mapping[str, str]) -> dict[str, Mapping[str, object]]:
    """Each source's bonus as the bonus pages list it for ``rule``, by the key a subject counts it under,
    matched by the repository the stat's formula reads it from (``drawn_by``: key to repository)."""
    by_repository: dict[str, Mapping[str, object]] = {
        feed.bonus.repository: {"name": feed.name, "system": feed.bonus.system, "page": feed.bonus.page,
                                "text": feed.bonus.text, "picture": feed.bonus.picture}
        for feed in source.repo(bonus_views.StatFeeds).of_stat(rule)}
    return {key: needs(by_repository.get(repository), f"{rule}'s grant from {repository}")
            for key, repository in drawn_by.items()}


def counted_level(named: Mapping[str, Mapping[str, object]], base: float, counted: Mapping[str, Counted],
                  total: int) -> CountedLevel:
    """A max level a subject counts itself, as ``Module:Max Level`` draws it: ``base``, each source
    named by its entry in ``named`` with what it adds at its most, ``adds`` (every source at its
    most) and ``most`` (``total``, the game's rounded sum); both None where a source has no top."""
    sources: list[dict[str, object]] = []
    tops: list[float | None] = []
    for key, one in counted.items():
        row: dict[str, object] = {name: str(named[key].get(name)) for name in NAMED if named[key].get(name)}
        top = None if one.times is None else one.each * one.times
        if one.times is None:
            row["perLevel"] = one.each
        elif one.times == 1:
            row["fixed"] = top
        else:
            row |= {"perLevel": one.each, "mostLevels": one.times}
            if one.by:
                row["per"] = one.by
        row["most"] = top
        sources.append(row)
        if one.reached:
            tops.append(top)
        else:
            row["reached"] = False
    adds = None if None in tops else sum(top for top in tops if top is not None)
    return {"base": base, "adds": adds, "most": None if adds is None else total, "sources": sources}
