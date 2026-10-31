"""A bonus as a page writes it: its words, and a stat's list by the names the page lists them under
(`StatListing`: its bonuses, groups and places by name).

The bonus itself is `BonusEntryRepo`'s and a stat's list `StatListRepo`'s, each bonus by its key;
the names are `BonusRows`'. What the wiki adds is ``overrides/wiki/bonus_systems.toml``'s: the
words a list writes for a target and the file a world's places are pictured by.
"""

from __future__ import annotations

import re

from pydantic import Field

from idleonwikibot.core.bonuses.resolve import equipment_totals
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.exported_data import exported_dump
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.overrides.wiki.bonus_systems import BonusSystemsFile
from idleonwikibot.models.plumbing.bonus_index.bonus_entry import BonusEntry
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonusPlace
from idleonwikibot.models.plumbing.bonus_index.stat_list import StatList, StatListPlace
from idleonwikibot.models.world_5.the_caverns.monuments.made_monument import (
    MonumentRewardLine,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.overrides import maps_per_world
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.places import Place, world_names
from idleonwikibot.repos._core.row_paths import field_at
from idleonwikibot.repos._core.view import View
from idleonwikibot.repos.plumbing.bonus_index.stat_list_repo import StatListRepo
from idleonwikibot.views.plumbing.bonus_index.bonus_listing import (
    BonusListing,
    BonusListingRow,
)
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



def _wiki() -> BonusSystemsFile:
    return override_file(BonusSystemsFile)


def bonus_text(entry: BonusEntry) -> str:
    """The game's words for the bonus, a bit's picture written as the word; "" for a worn item's, which
    a page writes from the stats it adds (`core/wiki/bonus_grants.py`)."""
    return BIT_MARK.sub(BITS, entry.text).strip()


def worn_stats(rows: BonusRows, entry: BonusEntry) -> tuple[str, ...]:
    """A worn item's amounts of the stats the game totals over what is worn, as the export writes
    them (its words are these); none for any other bonus."""
    found = rows.item_rows.get(entry.key) if entry.worn and not entry.text else None
    if found is None:
        return ()
    row = exported_dump(found)
    return tuple(str(field_at(row, total.field)) for total in equipment_totals())


def shown_at(rows: BonusRows, keys: list[str]) -> list[int]:
    """The places in ``keys`` of the bonuses a list shows, by name, each once: of two that show the same
    name and words (a trophy and its gallery replica, both read), the first. The words are those of the
    bonus the page lists under the name."""
    seen: set[tuple[str, str, tuple[str, ...]]] = set()
    names: set[str] = set()
    out: list[int] = []
    for at, key in enumerate(keys):
        held = rows.named(key)
        entry = rows.under.get(held.name)
        shown = (held.base, bonus_text(entry), worn_stats(rows, entry)) if entry is not None else (held.base, "", ())
        if held.name in names or shown in seen:
            continue
        seen.add(shown)
        names.add(held.name)
        out.append(at)
    return out


def listed(rows: BonusRows, keys: list[str], among: list[str] | None = None) -> list[str]:
    """Bonuses by key as the page lists them, by name (:func:`shown_at`); only those ``among`` shows,
    where the list is part of a longer one (a list's percent bonuses, its groups)."""
    if among is None:
        return [rows.named(keys[at]).name for at in shown_at(rows, keys)]
    kept = {among[at] for at in shown_at(rows, among)}
    return list({rows.named(key).name: None for key in keys if key in kept})


def listed_stacks(rows: BonusRows, stat: StatList) -> list[str] | None:
    """How each listed bonus stacks, in the order :func:`listed` gives them."""
    if stat.stacks is None:
        return None
    return [stat.stacks[at] for at in shown_at(rows, stat.bonuses)]


def target_words(rows: BonusRows, stat: StatList) -> dict[str, str]:
    """Each bonus that counts against some monsters only, by its name, with the list's words for them;
    a stored bonus with what it raises."""
    targets = _wiki().bonus_list.targets
    raises: dict[str, list[str]] = {}
    for key, raised in stat.raises.items():
        held = raises.setdefault(rows.named(key).name, [])
        held += [one for one in raised.split(", ") if one not in held]
    return ({rows.named(key).name: targets.get(code, code) for key, code in stat.target_codes.items()}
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


#: How a stat formula's kind of term reads on a reward card: summed with others, or a factor of its own.
STACKING_WORDS = {"added": "Additive", "percent group": "Additive", "multiplier group": "Additive",
                  "percent": "Multiplicative", "multiplier": "Multiplicative"}
#: What a reward the monument's own rule reads is said to do.
MULTIPLIES_REWARDS = "its sum multiplies the other rewards"


def stacking_words(line: MonumentRewardLine) -> str:
    """How a reward stacks as its card says it: each way and the stat it feeds ("Additive (Mining
    Efficiency)"); for the reward the monument's own rule reads, the way it multiplies the others."""
    ways = sorted({(STACKING_WORDS[one.kind], one.stat) for one in line.stacking if one.kind in STACKING_WORDS},
                  key=_way_order)
    if ways:
        return "; ".join(f"{word} ({stat})" if stat else word for word, stat in ways)
    own = sorted({STACKING_WORDS[kind] for kind in line.multiplies_rewards if kind in STACKING_WORDS})
    return f"{' / '.join(own)} ({MULTIPLIES_REWARDS})" if own else ""


def _way_order(way: tuple[str, str | None]) -> tuple[str, bool, str | None]:
    """A way's place among a reward's: by its word, an unnamed stat's first, then by the stat."""
    return way[0], way[1] is not None, way[1]

class StatGroup(Model):
    """A term of a stat's formula reading several of the bonuses its list shows, by name; its system and
    first bonus (whose words label it) are the label's, not the page's."""

    bonuses: list[str]
    system: str = Field(exclude=True)
    first: BonusListingRow | None = Field(default=None, exclude=True)


class StatPlace(Model):
    """A place of a stat as a list draws it: the game's, its words and picture, its bonuses by name."""

    id: str
    kind: str
    label: str
    replaces: bool
    bonuses: list[str]
    percent: list[str] = []
    includes: list[str] = []
    fixed: float | None = None
    icon: str = ""


class StatListed(Model):
    """One named stat's list by the names the page lists its bonuses under, with its groups and places."""

    name: str
    rule: str
    includes: list[str]
    bonuses: list[str]
    stacks: list[str] | None = None
    percent: list[str] = []
    groups: list[StatGroup] = []
    places: list[StatPlace] = []
    aim: str = ""
    targets: dict[str, str] = {}
    only: str = ""


class StatListing(View[StatListed]):
    """Each stat `StatListRepo` holds, by its name, as the page lists it."""

    sections = ()
    place = Place("Bonus Index")
    source = "derived"

    stats: StatListRepo
    rows: BonusRows
    listing: BonusListing

    def build(self) -> None:
        for stat in self.stats.as_list:
            self.add(stat.name, stat_listed(self.rows, self.listing, stat))


def stat_listed(rows: BonusRows, listing: BonusListing, stat: StatList) -> StatListed:
    """A stat's list by name (:func:`listed`): its bonuses, how each stacks, its percent bonuses, its groups,
    its places and its words for what its rows count against."""
    return StatListed(name=stat.name, rule=stat.rule, includes=stat.includes, bonuses=listed(rows, stat.bonuses),
                      stacks=listed_stacks(rows, stat), percent=listed(rows, stat.percent, stat.bonuses),
                      groups=stat_groups(rows, listing, stat), places=[stat_place(rows, one) for one in stat.place_rows],
                      aim=stat_aim(stat), targets=target_words(rows, stat), only=stat_only(stat))


def stat_groups(rows: BonusRows, listing: BonusListing, stat: StatList) -> list[StatGroup]:
    """The stat's terms that read more than one of the bonuses its list shows, each with its system (one
    system's, else ``Items``) and its first bonus."""
    shown = {stat.bonuses[at] for at in shown_at(rows, stat.bonuses)}
    out: list[StatGroup] = []
    for group in stat.groups:
        members = [key for key in group.bonuses if key in shown]
        if len(members) < GROUPED:
            continue
        systems = {rows.named(key).system for key in members}
        system = rows.named(members[0]).system if len(systems) == 1 else "Items"
        out.append(StatGroup(bonuses=listed(rows, group.bonuses, stat.bonuses), system=system, first=listing.get(members[0])))
    return out


def stat_place(rows: BonusRows, one: StatListPlace) -> StatPlace:
    """A place of the stat as its list draws it."""
    place = one.place
    return StatPlace(id=place.id, kind=place.kind, label=place_label(place), replaces=place.replaces,
                     bonuses=listed(rows, one.bonuses), percent=listed(rows, one.percent, one.bonuses),
                     includes=one.includes, fixed=place.fixed, icon=place_icon(place))
