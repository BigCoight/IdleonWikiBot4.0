"""A bonus as a page writes it: its words, and a stat's list by the names the page lists them under.

The bonus itself is `BonusEntryRepo`'s and a stat's list `StatListRepo`'s, each bonus by its key;
the names are `BonusRows`'. What the wiki adds is ``overrides/wiki/bonus_systems.toml``'s: the
words a list writes for a target and the file a world's places are pictured by.
"""

from __future__ import annotations

import re

from idleonwikibot.core.bonuses.resolve import equipment_totals
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.exported_data import exported_dump
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.overrides.wiki.bonus_systems import BonusSystemsFile
from idleonwikibot.models.plumbing.bonus_index.bonus_entry import BonusEntry
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonusPlace
from idleonwikibot.models.plumbing.bonus_index.stat_list import StatList
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.overrides import maps_per_world
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.places import world_names
from idleonwikibot.repos._core.row_paths import field_at
from idleonwikibot.views.plumbing.bonus_index.bonus_names import BonusRows

#: The fields of a bonus that tell it apart in its repository and no module reads.
HIDDEN = ("repository", "key", "slot", "grant_text", "worn")

#: What a list writes for a rule that only stores: its rows raise another's max level.
STORED_AIM = "raises the max level of"

#: The fewest bonuses a term reads to be listed as a group.
GROUPED = bot_parameter(2, why="a term of the formula reading one bonus is no group")

#: The game's picture of a bit, drawn in its font, and the word a page writes for it.
BIT_MARK = re.compile(r"\s*₣")
BITS = " Bits"

#: A bonus's text's leading amount, cut from a group's label: "Items: % Drop Rate".
LEADING_AMOUNT = re.compile(r"^\s*[-+]?[\d.,\[\]/ ]+")


def _wiki() -> BonusSystemsFile:
    return override_file(BonusSystemsFile)


def bonus_text(rows: BonusRows, entry: BonusEntry) -> str:
    """The game's words for the bonus, a bit's picture written as the word; a worn item's, what it adds
    to the stats the game totals over what is worn."""
    if not entry.text and entry.worn:
        found = rows.item_rows.get(entry.key)
        return worn_text(exported_dump(found)) if found is not None else ""
    return BIT_MARK.sub(BITS, entry.text).strip()


def worn_text(row: dict[str, Json]) -> str:
    """What a worn item adds to the stats the game totals over what is worn: each field that has an
    amount, in the order ``bonus_terms.toml`` lists the totals."""
    said: dict[str, str] = {}
    for total in equipment_totals():
        found = field_at(row, total.field)
        if isinstance(found, int | float) and not isinstance(found, bool) and found:
            said.setdefault(total.label, f"{'+' if found > 0 else ''}{found:g} {total.label}")
    return ", ".join(said.values())


def _shown(rows: BonusRows, keys: list[str]) -> list[int]:
    """The places in ``keys`` of the bonuses a list shows, by name, each once: of two that show the same
    name and words (a trophy and its gallery replica, both read), the first. The words are those of the
    bonus the page lists under the name."""
    seen: set[tuple[str, str]] = set()
    names: set[str] = set()
    out: list[int] = []
    for at, key in enumerate(keys):
        held = rows.named[key]
        entry = rows.get(held.name)
        shown = (held.base, bonus_text(rows, entry) if entry is not None else "")
        if held.name in names or shown in seen:
            continue
        seen.add(shown)
        names.add(held.name)
        out.append(at)
    return out


def listed(rows: BonusRows, keys: list[str], among: list[str] | None = None) -> list[str]:
    """Bonuses by key as the page lists them, by name (:func:`_shown`); only those ``among`` shows,
    where the list is part of a longer one (a list's percent bonuses, its groups)."""
    if among is None:
        return [rows.named[keys[at]].name for at in _shown(rows, keys)]
    kept = {among[at] for at in _shown(rows, among)}
    return list({rows.named[key].name: None for key in keys if key in kept})


def listed_stacks(rows: BonusRows, stat: StatList) -> list[str] | None:
    """How each listed bonus stacks, in the order :func:`listed` gives them."""
    if stat.stacks is None:
        return None
    return [stat.stacks[at] for at in _shown(rows, stat.bonuses)]


def group_rows(rows: BonusRows, stat: StatList) -> list[dict[str, Json]]:
    """The stat's terms that read more than one bonus, each labelled by its system and the first bonus's
    words without their amount: "Items: % Drop Rate"."""
    shown = {stat.bonuses[at] for at in _shown(rows, stat.bonuses)}
    out: list[dict[str, Json]] = []
    for group in stat.groups:
        members = [key for key in group.bonuses if key in shown]
        if len(members) < GROUPED:
            continue
        systems = {rows.named[key].system for key in members}
        system = rows.named[members[0]].system if len(systems) == 1 else "Items"
        first = rows.entries.get(members[0])
        text = LEADING_AMOUNT.sub("", bonus_text(rows, first)).strip() if first is not None else ""
        out.append({"label": f"{system}: {text}" if text else system, "bonuses": [*listed(rows, group.bonuses, stat.bonuses)]})
    return out


def target_words(rows: BonusRows, stat: StatList) -> dict[str, str]:
    """Each bonus that counts against some monsters only, by its name, with the list's words for them;
    a stored bonus with what it raises."""
    targets = _wiki().bonus_list.targets
    raises: dict[str, list[str]] = {}
    for key, raised in stat.raises.items():
        held = raises.setdefault(rows.named[key].name, [])
        held += [one for one in raised.split(", ") if one not in held]
    return ({rows.named[key].name: targets.get(code, code) for key, code in stat.target_codes.items()}
            | {name: ", ".join(held) for name, held in raises.items()})


def stat_aim(stat: StatList) -> str:
    """What the list says its rows do where the rule only stores them."""
    return STORED_AIM if stat.stacks is None else ""


def stat_only(stat: StatList) -> str:
    """The list's words for the monsters a view counts against."""
    return _wiki().bonus_list.targets.get(stat.only_target, stat.only_target) if stat.only_target else ""


def place_icon(place: StatBonusPlace) -> str:
    """The file a single world's places are pictured by; "" for any other place."""
    world = one_world(place)
    return _wiki().bonus_list.world_icon.format(n=world) if world is not None else ""


def place_label(place: StatBonusPlace) -> str:
    """What a list calls a place: "dungeons", "The Cove (Cavern 18)", "Frostbite Tundra" (one world, `places.toml`)."""
    if place.kind == "dungeon":
        return "dungeons" if place.start is None else f"dungeon {place.start}"
    if place.kind == "cavern":
        number = f"Cavern {(place.start or 0) + 1}"
        return f"{place.name} ({number})" if place.name else number
    if place.kind == "map":
        return spaced(place.name) if place.name else f"map {place.start}"
    start, end = place.start or 0, place.end
    per_world = maps_per_world()
    if end is not None and start % per_world == 0 and end % per_world == 0:
        first, last = start // per_world + 1, end // per_world
        return world_names()[first - 1] if first == last <= len(world_names()) else f"Worlds {first}–{last}"
    return f"maps {start}–{end - 1}" if end is not None else f"maps from {start}"


def one_world(place: StatBonusPlace) -> int | None:
    """The world, from 1, a run of maps covers where it covers exactly one."""
    start, end = place.start or 0, place.end
    per_world = maps_per_world()
    if place.kind == "maps" and end is not None and end - start == per_world and start % per_world == 0:
        return start // per_world + 1
    return None
