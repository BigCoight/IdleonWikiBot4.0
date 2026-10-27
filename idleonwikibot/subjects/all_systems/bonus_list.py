"""The bonus list: every stat's bonuses grouped, told apart and placed."""

from __future__ import annotations

import re
from collections import defaultdict
from typing import Any

from idleonwikibot.models.plumbing.bonus_index.stat_bonus import (
    StatBonus,
    StatBonusGrant,
    StatBonusPlace,
)
from idleonwikibot.repos._core.overrides import load, maps_per_world
from idleonwikibot.repos._core.places import world_names
from idleonwikibot.subjects.all_systems.bonus_entries import BonusKey, identity


def _without_twins(
    grants: list[StatBonusGrant], bonuses: dict[str, dict[str, Any]], names: dict[BonusKey, str]
) -> list[StatBonusGrant]:
    """The grants with one of each pair that shows the same name and text.

    A trophy and its gallery replica are two items the formula both reads,
    named alike and saying the same; a list draws them once.
    """
    seen: set[tuple[str, str]] = set()
    kept = []
    for grant in grants:
        bonus = bonuses[names[identity(grant)]]
        shown = (bonus.get("item") or names[identity(grant)], bonus.get("text", ""))
        if shown in seen:
            continue
        seen.add(shown)
        kept.append(grant)
    return kept


_LEADING_NUMBER = re.compile(r"^\s*[-+]?[\d.,\[\]/ ]+")


def _groups(
    grants: list[StatBonusGrant], bonuses: dict[str, dict[str, Any]], names: dict[BonusKey, str]
) -> list[dict[str, Any]]:
    """The stat's terms that read more than one bonus, each with a label.

    A term is one place in the game's formula (``EtcBonuses("2")``: every item
    whose misc stat is % Drop Rate). The label is the system and the first
    bonus's text without its number: "Items: % Drop Rate".
    """
    by_term: dict[str, list[str]] = defaultdict(list)
    for grant in grants:
        name = names[identity(grant)]
        if name not in by_term[grant.term]:
            by_term[grant.term].append(name)
    out = []
    for members in by_term.values():
        if len(members) < 2:
            continue
        first = bonuses[members[0]]
        text = _LEADING_NUMBER.sub("", first.get("text", "")).strip()
        systems = {bonuses[one]["system"] for one in members}
        system = first["system"] if len(systems) == 1 else "Items"
        out.append({"label": f"{system}: {text}" if text else system, "bonuses": members})
    return out


def listing() -> dict[str, Any]:
    """``bonus_systems.toml``'s ``[list]``: the wiki's words and pictures for what the game leaves to a code."""
    return dict(load("bonus_systems")["list"])


def place_label(place: StatBonusPlace) -> str:
    """What a list calls a place: "dungeons", "The Cove (Cavern 18)", "Frostbite Tundra" (one world, `places.toml`)."""
    if place.kind == "dungeon":
        return "dungeons" if place.start is None else f"dungeon {place.start}"
    if place.kind == "cavern":
        number = f"Cavern {(place.start or 0) + 1}"
        return f"{place.name} ({number})" if place.name else number
    if place.kind == "map":
        return place.name.replace("_", " ") if place.name else f"map {place.start}"
    start, end = place.start or 0, place.end
    per_world = maps_per_world()
    if end is not None and start % per_world == 0 and end % per_world == 0:
        first, last = start // per_world + 1, end // per_world
        return world_names()[first - 1] if first == last <= len(world_names()) else f"Worlds {first}\u2013{last}"
    return f"maps {start}\u2013{end - 1}" if end is not None else f"maps from {start}"


def place_icon(place: StatBonusPlace) -> str:
    """The wiki's picture for a place where it has one: a single world's quest icon."""
    start, end = place.start or 0, place.end
    per_world = maps_per_world()
    if place.kind == "maps" and end is not None and end - start == per_world and start % per_world == 0:
        return str(listing()["world_icon"]).format(n=start // per_world + 1)
    return ""


def _place_entries(
    stat: StatBonus,
    grants: list[StatBonusGrant],
    bonuses: dict[str, dict[str, Any]],
    names: dict[BonusKey, str],
    by_rule: dict[str, str | None],
) -> list[dict[str, Any]]:
    """Each place of the stat with something said there: its label, whether it
    replaces the stat there, the number it sets, and the bonuses and stats that
    count there. ``grants`` are those of the list (a view's only)."""
    out = []
    listed = {one.where for one in grants}
    for place in stat.places:
        if place.id not in listed and not place.replaces:
            continue
        here = _without_twins([one for one in grants if one.where == place.id], bonuses, names)
        entry: dict[str, Any] = {"id": place.id, "kind": place.kind, "label": place_label(place),
                                 "replaces": place.replaces,
                                 "bonuses": list(dict.fromkeys(names[identity(one)] for one in here))}
        percent = list(dict.fromkeys(names[identity(one)] for one in here if one.percent))
        if percent:
            entry["percent"] = percent
        if place.includes:
            entry["includes"] = [by_rule.get(one) or one for one in place.includes]
        if place.fixed is not None:
            entry["fixed"] = place.fixed
        icon = place_icon(place)
        if icon:
            entry["icon"] = icon
        out.append(entry)
    return out


#: How each stacking kind (:mod:`core.bonuses.stacking`) is written in a list's
#: ``stacks``; a group's kind takes its number within the stat, and a factor that
#: divides the stat a leading ``/``.
STACK_CODES = {
    "added": "+", "percent": "%", "percent group": "%", "multiplier": "x", "multiplier group": "x",
    "cap": "cap", "floor": "floor", "power": "pow", "gate": "gate", "unclassified": "?",
}


DIVIDING = frozenset({"percent", "percent group", "multiplier", "multiplier group"})


def _stacks(kept: list[StatBonusGrant], listed: list[str], names: dict[BonusKey, str]) -> list[str]:
    """How each listed bonus stacks in the stat, in the list's order: ``%2`` is
    the second group of terms summed into one percentage factor."""
    numbers: dict[str, int] = {}
    codes: dict[str, set[str]] = defaultdict(set)
    for one in kept:
        for kind in one.stacks or ["unclassified"]:
            code = STACK_CODES.get(kind, "?")
            if kind.endswith("group") and one.group:
                code += str(numbers.setdefault(one.group, len(numbers) + 1))
            codes[names[identity(one)]].add(("/" if one.divides and kind in DIVIDING else "") + code)
    return [" ".join(sorted(codes.get(name) or {"?"})) for name in listed]


def stat_list(
    stat: StatBonus,
    grants: list[StatBonusGrant],
    includes: list[str],
    bonuses: dict[str, dict[str, Any]],
    names: dict[BonusKey, str],
    by_rule: dict[str, str | None],
) -> dict[str, Any]:
    """One list: the bonuses that count wherever the stat does, the named stats
    it reads, the places, and the bonuses that count against some monsters only."""
    kept = _without_twins([one for one in grants if not one.where], bonuses, names)
    out: dict[str, Any] = {
        "rule": stat.id,
        "bonuses": list(dict.fromkeys(names[identity(one)] for one in kept)),
        "includes": [by_rule.get(one) or one for one in includes],
    }
    # What a rule only stores has no place in a formula: its rows say what they
    # raise, and the list draws no Stacks column.
    stores = [one for one in grants if one.into]
    if not stores:
        out["stacks"] = _stacks(kept, out["bonuses"], names)
    percent = list(dict.fromkeys(names[identity(one)] for one in kept if one.percent))
    if percent:
        out["percent"] = percent
    groups = _groups(kept, bonuses, names)
    if groups:
        out["groups"] = groups
    places = _place_entries(stat, grants, bonuses, names, by_rule)
    if places:
        out["places"] = places
    targets = listing()["targets"]
    aimed = {names[identity(one)]: targets.get(one.target, one.target) for one in grants if one.target}
    if stores:
        raised: dict[str, list[str]] = defaultdict(list)
        for one in stores:
            if one.into_name and one.into_name not in raised[names[identity(one)]]:
                raised[names[identity(one)]].append(one.into_name)
        aimed.update({name: ", ".join(raises) for name, raises in raised.items()})
        out["aim"] = "raises the max level of"
    if aimed:
        out["targets"] = aimed
    return out
