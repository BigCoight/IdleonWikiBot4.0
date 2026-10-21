"""``Module:Bonuses/data.json``: every bonus the game's stat formulas read, by name.

`StatBonusRepo` lists, for each stat, the game rows its formula reads and the
game's words for each. This page holds each of those rows once, under the name
a list calls it by, and each named stat's list of them, so
``{{BonusModifiers|bonuses=Iron Ore Card, Golden Peanut}}`` and
``{{BonusModifiers|stat=Mining Efficiency}}`` draw from the same rows.

A stat's ``percent`` lists the bonuses its formula multiplies it by as a
percentage (``1 + (…)/100``), so a list can draw the flat half or the percent
half of a stat (``% AGI`` apart from ``Base AGI``) by the game's arithmetic.

**A bonus is a row and the effect read from it**: a post office box is three
bonuses, one per slot; an item read for two misc stats is two. Where two
bonuses would share a name, the name is told apart by the box's bonus number,
then by the first named stat the bonus feeds ("Bonus Ballot (Mining
Efficiency)"), then by the row's key.

How each system's row reads on the wiki -- its name, system, page, picture and
curve -- is ``overrides/wiki/bonus_systems.toml``. The text is the game's,
marks and all; the module fills them.
"""

from __future__ import annotations

import dataclasses
import re
from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass
from functools import cache
from typing import Any

from idleonwikibot.core.bonuses.resolve import equipment_totals
from idleonwikibot.core.wiki.asset_files import asset_file
from idleonwikibot.core.wiki.curves import curve, fitted_curve, scaling_curve
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject
from idleonwikibot.models.common.level_curve import LevelCurve
from idleonwikibot.models.misc.stat_bonus import StatBonus, StatBonusGrant, StatBonusPlace
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.item.item_repo import ItemRepo
from idleonwikibot.repos.misc.stat_bonus_repo import StatBonusRepo, stat_views
from idleonwikibot.repos.overrides import load
from idleonwikibot.repos.places import place_of
from idleonwikibot.repos.registry import all_repositories
from idleonwikibot.repos.world5.hole.fountain_upgrade_fill_repo import (
    FountainUpgradeFillRepo,
)


@dataclass(frozen=True, slots=True)
class System:
    """How one repository's rows read on the wiki."""

    repository: str
    #: The category cell's words; the repository's place names it where left out.
    system: str = ""
    page: str = ""
    name: str = "{name}"
    case: str = ""
    icon: str = ""
    curve: str = ""
    counter: str = "level"
    #: Added to the level the box reads before the curve is run, where the row
    #: shows a level one past what the game counts (an RNG item's upgrades).
    offset: int = 0
    #: A fixed amount the game writes as ``[`` (a golden food's bonus).
    amount: str = ""
    #: The heading a grouped list puts the system under: the family of the
    #: place's area (World 2, Equipment) where left out.
    family: str = ""
    #: The wiki's file for a row, by the wiki's naming: ``{field}`` from the
    #: row, ``{field+1}`` its number plus one, ``{#i}`` its place from 0,
    #: ``{#n}`` from 1. ``words`` maps a field's value to the word the file
    #: name uses (a bubble's cauldron to its colour).
    picture: str = ""
    words: dict[str, dict[str, str]] = dataclasses.field(default_factory=dict)
    #: Where a curve is a number a level, the field holding what it starts from.
    base: str = ""
    #: The curve ``}`` stands for where the row has one of its own (a talent's
    #: second scaling); otherwise ``}`` is one plus ``{`` over 100.
    second: str = ""
    #: A fixed amount the row gives (no level): ``{`` is the number and ``}``
    #: one plus it over 100, as the sushi screen fills an unlock; with
    #: ``fixed_raw`` both are the number as it is (a lab jewel's).
    fixed: str = ""
    fixed_raw: bool = False
    #: Characters of the text that are display marks, not fills (an
    #: achievement's reward writes ``*``, ``{`` and ``&`` around a fixed amount).
    strip: str = ""
    #: A phrase the screen fills from a save, cut with everything after it (a
    #: shrine's "AFK Time to next Lv", whose ``}`` is the hours left).
    cut_from: str = ""
    #: The amount at each tier, where it grows by tier and not by level (a
    #: sigil's five): ``{`` reads them all, as ``Module:Alchemy`` writes them.
    tiers: str = ""
    #: The mark the curve fills as its value where it is not ``{`` (a gemstone's
    #: ``}``), and what ``{`` reads there instead (its ``+``).
    mark: str = "{"
    brace: str = ""
    #: Where ``mark``, ``brace`` and ``counter`` hold for some rows only: ``field=value``.
    mark_where: str = ""
    #: The wiki's names for the pages of a system the game shows over several
    #: (Superbits, Duperbits, Zuperbits), by page from 0; ``pages_from`` is the
    #: repository holding each row's ``page`` by the row's place. The row's
    #: system then reads "System (Page)".
    pages: tuple[str, ...] = ()
    pages_from: str = ""
    #: The row's curve for ``$`` where its screen computes one from the level
    #: (``dollar_curve``, from the system's fill repository).
    dollar: str = ""
    #: The field holding a curve for each mark of the text (a Lamp wish's
    #: ``{``, ``}`` and ``~``), each filled from its own.
    marks: str = ""
    #: The effect's words where the row holds them in pieces: ``{field}`` from
    #: the row, ``{#a}`` the amount's mark. "" takes the game's text as it is.
    text: str = ""


@cache
def bonus_systems() -> tuple[dict[str, System], dict[str, tuple[str, str]]]:
    """``overrides/wiki/bonus_systems.toml``: each repository's entry, and item types.

    Raises:
        ValueError: If a repository has two entries, or an entry names a field
            the file does not define.
    """
    raw = load("bonus_systems")
    by_name = {one.__name__: one for one in all_repositories()}
    systems: dict[str, System] = {}
    for entry in raw.get("system", []):
        placed = place_of(by_name[entry["repository"]])
        one = System(**{
            "system": placed.name,
            "family": placed.area.family,
            **entry,
            "pages": tuple(entry.get("pages", ())),
        })
        if one.repository in systems:
            raise ValueError(f"bonus_systems: {one.repository} has two entries")
        systems[one.repository] = one
    types = {str(k): (str(v[0]), str(v[1])) for k, v in raw.get("item_types", {}).items()}
    return systems, types


def _field(row: Any, path: str, slot: int | None) -> Any:
    """The value at ``path`` in an exported row; ``[]`` takes the slot's entry,
    ``[n]`` entry ``n`` (a building's ``bonusIncrement[0]``)."""
    value = row
    for part in path.split("."):
        name, _, index = part.partition("[")
        if not isinstance(value, dict) or name not in value:
            return None
        value = value[name]
        if index:
            at = slot if index == "]" else int(index.rstrip("]"))
            if not isinstance(value, list) or at is None or at >= len(value):
                return None
            value = value[at]
    return value


def _cased(text: str) -> str:
    """The game's capitals and underscores as the wiki writes a name."""
    words = text.replace("_", " ").split()
    return " ".join(word.capitalize() if word.isupper() and len(word) > 1 else word
                     for word in words)


#: The game's blank in a text column: nothing is written there.
BLANK = "_"


def _paged(source: Source, system: System, place: int | None, label: str) -> str:
    """The system's label with the page its row sits on, where the system names its pages."""
    by_name = {one.__name__: one for one in all_repositories()}
    if place is None or system.pages_from not in by_name:
        return label
    held = source.repo(by_name[system.pages_from]).get(str(place))
    page = getattr(held, "page", None)
    if not isinstance(page, int) or not 0 <= page < len(system.pages):
        return label
    return f"{label} ({system.pages[page]})"


def _filled(pattern: str, row: dict[str, Any], place: int, slot: int | None = None,
            words: dict[str, dict[str, str]] | None = None) -> str:
    """``pattern`` with ``{field}`` from the row (``[]`` the slot's entry; a
    ``words`` mapping applied; ``+1`` its number plus one), ``{#i}``/``{#n}``
    its place, and ``{#a}`` the amount's mark."""
    def fill(part: str) -> str:
        field, _, rest = part.partition("}")
        if field == "#i":
            return str(place) + rest
        if field == "#n":
            return str(place + 1) + rest
        if field == "#a":
            return "{" + rest
        plus = field.endswith("+1")
        name = field[:-2] if plus else field
        value = _field(row, name, slot)
        if value is None or value == BLANK:
            return rest
        if plus:
            return str(int(float(value)) + 1) + rest
        return (words or {}).get(name, {}).get(str(value), str(value)) + rest

    pieces = pattern.split("{")
    return pieces[0] + "".join(fill(one) for one in pieces[1:])


def _named(system: System, row: dict[str, Any], key: str, slot: int | None = None) -> str:
    name = _filled(system.name, row, 0, slot).strip() or key
    return _cased(name) if system.case == "title" else name


def picture_names(system: System, row: dict[str, Any], place: int) -> list[str]:
    """The wiki files a row's picture could be, in the order its system prefers them
    (``picture`` holds one pattern, or several joined by ``|``)."""
    names = []
    for pattern in system.picture.split("|"):
        name = _filled(pattern.strip(), row, place, words=system.words)
        stem, dot, suffix = name.rpartition(".")
        if system.case == "title":
            stem = _cased(stem)
        names.append(f"{stem}{dot}{suffix}" if dot else name)
    return [one for one in names if one]


def picture_name(system: System, row: dict[str, Any], place: int) -> str:
    """The wiki file a row's picture would be, by its system's naming; "" for none."""
    return next(iter(picture_names(system, row, place)), "")


def held_picture_of(system: System, row: dict[str, Any], place: int) -> str:
    """The first of a row's candidate pictures the wiki holds, or ""."""
    return next((found for one in picture_names(system, row, place) if (found := held_picture(one))), "")


@cache
def wiki_pictures() -> frozenset[str]:
    """The picture files ``overrides/wiki/bonus_pictures.toml`` records the wiki holds."""
    held = load("bonus_pictures")
    return frozenset(str(one) for one in [*held.get("files", []), *held.get("aliases", {}).values()])


@cache
def _aliases() -> dict[str, str]:
    """A system's name for a picture, to the wiki file that differs from it only
    in case or punctuation (``bonus_pictures.toml``'s ``aliases``)."""
    return {str(name): str(file) for name, file in load("bonus_pictures").get("aliases", {}).items()}


def held_picture(name: str) -> str:
    """The wiki file a picture name stands for: itself where the wiki holds it,
    the file it differs from only in case or punctuation, or ""."""
    if name in _aliases():
        return _aliases()[name]
    return name if name in wiki_pictures() else ""


#: Vials are rows of the bubble repository. The game draws a vial as its item
#: inside a bottle, and a list layers the same files from ``vial``, the item.
VIAL_CAULDRON = "Vials"


def _vial_item(source: Source, row: dict[str, Any]) -> str | None:
    """The item a vial row holds, by its shown name; None for any other row."""
    if row.get("cauldron") != VIAL_CAULDRON:
        return None
    for need in row.get("requirements") or []:
        if need.get("kind") == "Item":
            return source.item_name(str(need["item"]))
    return None


def _number(value: Any) -> float | None:
    return float(value) if isinstance(value, int | float) and not isinstance(value, bool) else None


@dataclass(frozen=True, slots=True)
class _Fill:
    """Where a system's screen fills are held: the fill repository, how a fill
    row is keyed, how the system's row is keyed the same way, and which of the
    fill's curves stands for which mark (``curve`` for ``{``, ``dollarCurve``
    for ``$``)."""

    repository: type[Repository[Any]]
    fill_key: Callable[[Any], tuple[int, ...]]
    row_key: Callable[[dict[str, Any], int], tuple[int, ...]]
    marks: dict[str, str]


#: The fill repositories the systems' own pages read, joined as those pages join
#: them (`subjects/windwalker.py`, `legend_talents.py`, `minehead.py`,
#: `sushi_station.py`, `caverns/workshop.py`).
FILLS: dict[str, _Fill] = {
    "FountainUpgradeRepo": _Fill(FountainUpgradeFillRepo, lambda one: (int(one.water), int(one.index)),
                                 lambda row, at: (int(row.get("group", 0)), int(row.get("index", 0))),
                                 {"dollarCurve": "curve"}),
}


def _fill_curves(source: Source, repository: str, row: dict[str, Any], at: int,
                 held: dict[str, dict[tuple[int, ...], Any]]) -> dict[str, dict[str, Any]]:
    """The row's curves from its system's fill repository, by mark."""
    fill = FILLS.get(repository)
    if fill is None:
        return {}
    if repository not in held:
        held[repository] = {fill.fill_key(one): one for one in source.repo(fill.repository).as_list}
    found = held[repository].get(fill.row_key(row, at))
    out = {}
    for mark, field in fill.marks.items():
        drawn = fitted_curve(getattr(found, field, None)) if found is not None else None
        if drawn is not None:
            out[mark] = drawn
    return out


def _counter(system: System, row: dict[str, Any], slot: int | None) -> str:
    """What the row's curve grows with: the system's counter, on the rows
    ``mark_where`` names where it names some, else the level."""
    if system.counter == "level":
        return "level"
    field, _, value = system.mark_where.partition("=")
    if system.mark_where and str(_field(row, field, slot)) != value:
        return "level"
    return system.counter


def _curve(system: System, row: dict[str, Any], slot: int | None,
           source: Source | None = None, text: str = "") -> dict[str, Any] | None:
    """The row's per-level curve: a scaling, or a number a level.

    ``a,b`` picks the path by the slot (a talent's first or second scaling).
    """
    paths = [one.strip() for one in system.curve.split(",") if one.strip()]
    if not paths:
        return None
    if all("@" in one for one in paths):
        # The curve of the mark whose text the term reads (a god's passive or blessing).
        picked = [one.split("@")[0] for one in paths if row.get(one.split("@")[1]) == text]
        if not picked:
            return None
        path = picked[0]
    else:
        path = paths[slot] if len(paths) > 1 and slot is not None and slot < len(paths) else paths[0]
    found = _field(row, path, slot)
    # The repository's own curve for the row (``BonusCurved.bonus_curve``).
    if isinstance(found, dict) and "kind" in found:
        held = fitted_curve(LevelCurve.model_validate(found))
        if held is not None and _counter(system, row, slot) != "level":
            held["counter"] = _counter(system, row, slot)
        if held is not None and system.offset:
            held["offset"] = system.offset
        return held
    if isinstance(found, int | float) and not isinstance(found, bool) and found:
        start = _field(row, system.base, slot) if system.base else None
        base = float(start) if isinstance(start, int | float) and not isinstance(start, bool) else 0
        made: dict[str, Any] | None = curve("add", per=float(found), base=base)
    elif isinstance(found, dict) and found.get("x1") is not None:
        func, x1, x2 = str(found.get("func", "")), float(found["x1"]), float(found.get("x2") or 0)
        made = scaling_curve(func, x1, x2)
        # The game's `intervalAdd` is x1 + floor(level / x2) (ArbitraryCode5Inputs),
        # which Module:PerLevel draws though the shared reading leaves it out.
        if made is None and func == "intervalAdd" and x2:
            made = curve("intervalAdd", x1=x1, x2=x2)
    else:
        return None
    if made is not None and _counter(system, row, slot) != "level":
        made["counter"] = _counter(system, row, slot)
    return made


@dataclass(frozen=True, slots=True)
class _Bonus:
    repository: str
    key: str
    slot: int | None
    text: str


def _rows(source: Source, names: set[str]) -> dict[str, dict[str, dict[str, Any]]]:
    """Each named repository's rows, as their export writes them."""
    found: dict[str, dict[str, dict[str, Any]]] = {}
    for repo_cls in all_repositories():
        if repo_cls.__name__ in names:
            repo: Repository[Any] = source.repo(repo_cls)
            found[repo_cls.__name__] = {
                key: row.model_dump(by_alias=True, mode="json") for key, row in repo.items()
            }
    return found


def _identity(grant: StatBonusGrant) -> _Bonus:
    return _Bonus(grant.repository, grant.key, grant.slot, grant.text)


def bonus_entries(source: Source, stats: list[StatBonus]) -> tuple[dict[str, dict[str, Any]], dict[_Bonus, str]]:
    """Every bonus once, by the name it is called by, and each bonus's name."""
    systems, types = bonus_systems()
    families = {one.system: one.family for one in systems.values() if one.family}
    items = place_of(ItemRepo).area.family
    families.update({label: items for label, _ in types.values()})
    feeds: dict[_Bonus, list[str]] = defaultdict(list)
    for stat in stats:
        for grant in stat.grants:
            if stat.name and stat.name not in feeds[_identity(grant)]:
                feeds[_identity(grant)].append(stat.name)
            feeds.setdefault(_identity(grant), [])
    worn = {_identity(grant) for stat in stats for grant in stat.grants if grant.equipment}
    rows = _rows(source, {one.repository for one in feeds})
    places = {repo: {key: at for at, key in enumerate(held)} for repo, held in rows.items()}
    drawn: dict[_Bonus, dict[str, Any]] = {}
    fills: dict[str, dict[tuple[int, ...], Any]] = {}
    for bonus in feeds:
        row = rows.get(bonus.repository, {}).get(bonus.key, {})
        system = systems.get(bonus.repository, System(bonus.repository, bonus.repository))
        # A system whose entries differ by row writes them as `{field}` (NamedBonusRepo).
        label, page = _filled(system.system, row, 0), _filled(system.page, row, 0)
        if system.pages_from:
            label = _paged(source, system, places.get(bonus.repository, {}).get(bonus.key), label)
        if bonus.repository == "ItemRepo":
            kind = str(_field(row, "specific.Type", None) or "")
            label, page = types.get(kind, (label, page))
        entry: dict[str, Any] = {"base": _named(system, row, bonus.key, bonus.slot), "system": label}
        family = families.get(label, _filled(system.family, row, 0))
        if family:
            entry["family"] = family
        if page:
            entry["page"] = page
        # A worn item is one of hundreds a stat's list draws: its name is plain
        # text, since a hover card for each would fill the page's include size.
        if system.icon and bonus not in worn:
            entry["icon"] = system.icon
        text = _filled(system.text, row, 0, bonus.slot).strip() if system.text else bonus.text
        if bonus in worn and not text:
            text = _worn_text(row)
        if system.cut_from and system.cut_from in text:
            text = text[:text.find(system.cut_from)].rstrip(" @")
        if system.strip:
            # `&` is the game's line break; the other marks are dropped.
            kept = "".join(" " if one == "&" else "" if one in system.strip else one for one in text)
            text = re.sub(r"\s+", " ", kept).strip()
        # `₣` is the game's picture of a bit, drawn in its font.
        text = re.sub(r"\s*₣", " Bits", text).strip()
        if text:
            entry["text"] = text
        made = _curve(system, row, bonus.slot, source, bonus.text)
        field, _, value = system.mark_where.partition("=")
        marked = not system.mark_where or str(_field(row, field, bonus.slot)) == value
        if made is not None and marked and system.mark == "}":
            entry["secondCurve"] = made
        elif made is not None:
            entry["curve"] = made
            if made.get("kind") in GROWTH:
                entry["growth"] = GROWTH[made["kind"]]
        if system.brace and marked:
            entry["brace"] = system.brace
        tiers = [_number(_field(row, one.strip(), bonus.slot)) for one in system.tiers.split(",") if one.strip()]
        if tiers and all(one is not None for one in tiers):
            entry["tiers"] = tiers
        fixed = _number(_field(row, system.fixed, bonus.slot)) if system.fixed else None
        if fixed is not None and made is None:
            entry["fixed"] = fixed
            if system.fixed_raw:
                entry["fixedRaw"] = True
        if system.second:
            other = _curve(System(system.repository, system.system, curve=system.second), row, bonus.slot)
            if other is not None:
                entry["secondCurve"] = other
        held = _field(row, system.marks, bonus.slot) if system.marks else None
        if isinstance(held, dict):
            drawn_marks = {mark: one_mark for mark, one in held.items()
                           if isinstance(one, dict) and (one_mark := fitted_curve(LevelCurve.model_validate(one)))}
            if drawn_marks:
                entry["marks"] = drawn_marks
        dollar = _field(row, system.dollar, bonus.slot) if system.dollar else None
        if isinstance(dollar, dict) and "kind" in dollar:
            drawn_dollar = fitted_curve(LevelCurve.model_validate(dollar))
            if drawn_dollar is not None:
                entry["dollarCurve"] = drawn_dollar
        entry.update(_fill_curves(source, bonus.repository, row,
                                  places.get(bonus.repository, {}).get(bonus.key, 0), fills))
        amount = _field(row, system.amount, bonus.slot) if system.amount else None
        if isinstance(amount, int | float) and not isinstance(amount, bool):
            entry["amount"] = amount
        picture = held_picture_of(system, row, places.get(bonus.repository, {}).get(bonus.key, 0))
        if picture:
            entry["picture"] = picture
        vial = _vial_item(source, row)
        if vial:
            entry["vial"] = vial
        drawn[bonus] = entry
    read = {_identity(grant) for stat in stats for grant in stat.grants if not (grant.into or grant.equipment)}
    names = _distinct(drawn, feeds, {one for one in feeds if one not in read}, worn)
    out = {}
    for bonus, entry in sorted(drawn.items(), key=lambda pair: names[pair[0]].lower()):
        base = entry.pop("base")
        if names[bonus] != base:
            entry["item"] = base
        out[names[bonus]] = entry
    return out, names


def grant_entries(source: Source, stat: StatBonus) -> dict[str, dict[str, Any]]:
    """Each of one stat's bonuses as :func:`bonus_entries` draws it, by the grant's
    term, with its ``name``, ``repository`` and ``key``."""
    entries, names = bonus_entries(source, [stat])
    return {
        grant.term: {**entries[names[_identity(grant)]], "name": names[_identity(grant)],
                     "repository": grant.repository, "key": grant.key}
        for grant in stat.grants if _identity(grant) in names
    }


def _worn_text(row: dict[str, Any]) -> str:
    """What a worn item adds to the stats the game totals over what is worn: each
    field that has an amount, in the order ``bonus_terms.toml`` lists the totals."""
    said: dict[str, str] = {}
    for total in equipment_totals():
        found = _field(row, total.field, None)
        if isinstance(found, int | float) and not isinstance(found, bool) and found:
            said.setdefault(total.label, f"{'+' if found > 0 else ''}{found:g} {total.label}")
    return ", ".join(said.values())


def _distinct(drawn: dict[_Bonus, dict[str, Any]], feeds: dict[_Bonus, list[str]],
              secondary: set[_Bonus], worn: set[_Bonus]) -> dict[_Bonus, str]:
    """Each bonus's name, told apart where a base name is shared.

    A bonus the formula reads is named among the bonuses it shares a base name
    with as it always was. One that is only stored (a talent's second effect
    that raises another talent's max level) or is a field the game sums over
    what is worn (an item's STR) is named after those: it keeps the base name
    where nothing else has it, and otherwise takes the stat it feeds as its
    qualifier, so a name an article already uses never moves.
    """
    by_base: dict[str, list[_Bonus]] = defaultdict(list)
    for bonus, entry in drawn.items():
        by_base[entry["base"]].append(bonus)
    names: dict[_Bonus, str] = {}
    for base, group in by_base.items():
        plain = [one for one in group if one not in secondary]
        names.update(_told_apart(base, plain, feeds))
        other = [one for one in group if one in secondary]
        if not other:
            continue
        if not plain and len(other) == 1:
            names[other[0]] = base
            continue
        chosen = {bonus: f"{base} ({'Stats' if bonus in worn else feeds[bonus][0] if feeds[bonus] else bonus.key})"
                  for bonus in other}
        counted: dict[str, int] = defaultdict(int)
        for name in chosen.values():
            counted[name] += 1
        taken = {names[one] for one in plain}
        for bonus in other:
            name = chosen[bonus]
            if counted[name] > 1 or name in taken:
                name = f"{name[:-1]}, {bonus.key})"
            names[bonus] = name
    return names


def _told_apart(base: str, group: list[_Bonus], feeds: dict[_Bonus, list[str]]) -> dict[_Bonus, str]:
    """The names of the bonuses of one base name, qualified where there are several."""
    if len(group) <= 1:
        return dict.fromkeys(group, base)
    chosen: dict[_Bonus, str] = {}
    for bonus in group:
        if bonus.slot is not None and len({one.key for one in group}) < len(group):
            chosen[bonus] = f"Bonus {bonus.slot + 1}"
        elif feeds[bonus]:
            chosen[bonus] = feeds[bonus][0]
        else:
            chosen[bonus] = bonus.key
    counted: dict[str, int] = defaultdict(int)
    for qualifier in chosen.values():
        counted[qualifier] += 1
    names: dict[_Bonus, str] = {}
    for bonus in group:
        qualifier = chosen[bonus]
        if counted[qualifier] > 1:
            qualifier = f"{qualifier}, {bonus.key}" if qualifier != bonus.key else qualifier
        names[bonus] = f"{base} ({qualifier})"
    return names


def picture_candidates(source: Source) -> set[str]:
    """Every file a bonus's picture could be, by its system's naming."""
    systems, _ = bonus_systems()
    wanted: dict[str, set[str]] = defaultdict(set)
    for stat in source.repo(StatBonusRepo).as_list:
        for grant in stat.grants:
            if systems.get(grant.repository, System("", "")).picture:
                wanted[grant.repository].add(grant.key)
    rows = _rows(source, set(wanted))
    found: set[str] = set()
    for repository, keys in wanted.items():
        held = rows.get(repository, {})
        for place, (key, row) in enumerate(held.items()):
            if key in keys:
                found.update(picture_names(systems[repository], row, place))
    return found - {""}


def _without_twins(
    grants: list[StatBonusGrant], bonuses: dict[str, dict[str, Any]], names: dict[_Bonus, str]
) -> list[StatBonusGrant]:
    """The grants with one of each pair that shows the same name and text.

    A trophy and its gallery replica are two items the formula both reads,
    named alike and saying the same; a list draws them once.
    """
    seen: set[tuple[str, str]] = set()
    kept = []
    for grant in grants:
        bonus = bonuses[names[_identity(grant)]]
        shown = (bonus.get("item") or names[_identity(grant)], bonus.get("text", ""))
        if shown in seen:
            continue
        seen.add(shown)
        kept.append(grant)
    return kept


_LEADING_NUMBER = re.compile(r"^\s*[-+]?[\d.,\[\]/ ]+")


def _groups(
    grants: list[StatBonusGrant], bonuses: dict[str, dict[str, Any]], names: dict[_Bonus, str]
) -> list[dict[str, Any]]:
    """The stat's terms that read more than one bonus, each with a label.

    A term is one place in the game's formula (``EtcBonuses("2")``: every item
    whose misc stat is % Drop Rate). The label is the system and the first
    bonus's text without its number: "Items: % Drop Rate".
    """
    by_term: dict[str, list[str]] = defaultdict(list)
    for grant in grants:
        name = names[_identity(grant)]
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


#: A monument reward's half level and a measurement's, from the game's
#: ``250 + level`` (``MonumentROGbonuses``) and ``100 + level``
#: (``MeasurementBaseBonus``).
MONUMENT_HALF = 250
MEASUREMENT_HALF = 100
#: A god's passive is half grown at this divinity level (``60 + level``).
DIVINITY_HALF = 60

#: The game draws its worlds in blocks of 50 map numbers
#: (``floor(CurrentMap/50)`` in the shrine rule).
MAPS_PER_WORLD = 50


def place_label(place: StatBonusPlace) -> str:
    """What a list calls a place: "dungeons", "The Cove (Cavern 18)", "World 3"."""
    if place.kind == "dungeon":
        return "dungeons" if place.start is None else f"dungeon {place.start}"
    if place.kind == "cavern":
        number = f"Cavern {(place.start or 0) + 1}"
        return f"{place.name} ({number})" if place.name else number
    if place.kind == "map":
        return place.name.replace("_", " ") if place.name else f"map {place.start}"
    start, end = place.start or 0, place.end
    if end is not None and start % MAPS_PER_WORLD == 0 and end % MAPS_PER_WORLD == 0:
        first, last = start // MAPS_PER_WORLD + 1, end // MAPS_PER_WORLD
        return f"World {first}" if first == last else f"Worlds {first}\u2013{last}"
    return f"maps {start}\u2013{end - 1}" if end is not None else f"maps from {start}"


#: What a list says of a target: "only against bosses".
TARGET_WORDS = {"boss": "bosses", "worship": "worship mobs", "bug nest": "bug nests"}


def place_icon(place: StatBonusPlace) -> str:
    """The wiki's picture for a place where it has one: a single world's quest icon."""
    start, end = place.start or 0, place.end
    if place.kind == "maps" and end is not None and end - start == MAPS_PER_WORLD and start % MAPS_PER_WORLD == 0:
        return f"Quest Icon World{start // MAPS_PER_WORLD + 1}"
    return ""


def _place_entries(
    stat: StatBonus,
    grants: list[StatBonusGrant],
    bonuses: dict[str, dict[str, Any]],
    names: dict[_Bonus, str],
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
                                 "bonuses": list(dict.fromkeys(names[_identity(one)] for one in here))}
        percent = list(dict.fromkeys(names[_identity(one)] for one in here if one.percent))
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


#: How a bonus grows with its level, by the kind of the game's scaling its curve
#: is read from (``LevelCurve.kind``); a fitted curve that matches none has none.
GROWTH = {
    "constant": "Flat", "add": "Linear", "intervalAdd": "Stepped", "ceil": "Stepped",
    "decay": "Diminishing", "decayMulti": "Diminishing", "cheaper": "Diminishing", "charm": "Diminishing",
    "addDecay": "Diminishing", "addRising": "Accelerating", "double": "Accelerating", "power": "Accelerating",
}

#: How each stacking kind (:mod:`core.bonuses.stacking`) is written in a list's
#: ``stacks``; a group's kind takes its number within the stat, and a factor that
#: divides the stat a leading ``/``.
STACK_CODES = {
    "added": "+", "percent": "%", "percent group": "%", "multiplier": "x", "multiplier group": "x",
    "cap": "cap", "floor": "floor", "power": "pow", "gate": "gate", "unclassified": "?",
}
DIVIDING = frozenset({"percent", "percent group", "multiplier", "multiplier group"})


def _stacks(kept: list[StatBonusGrant], listed: list[str], names: dict[_Bonus, str]) -> list[str]:
    """How each listed bonus stacks in the stat, in the list's order: ``%2`` is
    the second group of terms summed into one percentage factor."""
    numbers: dict[str, int] = {}
    codes: dict[str, set[str]] = defaultdict(set)
    for one in kept:
        for kind in one.stacks or ["unclassified"]:
            code = STACK_CODES.get(kind, "?")
            if kind.endswith("group") and one.group:
                code += str(numbers.setdefault(one.group, len(numbers) + 1))
            codes[names[_identity(one)]].add(("/" if one.divides and kind in DIVIDING else "") + code)
    return [" ".join(sorted(codes.get(name) or {"?"})) for name in listed]


def _stat_list(
    stat: StatBonus,
    grants: list[StatBonusGrant],
    includes: list[str],
    bonuses: dict[str, dict[str, Any]],
    names: dict[_Bonus, str],
    by_rule: dict[str, str | None],
) -> dict[str, Any]:
    """One list: the bonuses that count wherever the stat does, the named stats
    it reads, the places, and the bonuses that count against some monsters only."""
    kept = _without_twins([one for one in grants if not one.where], bonuses, names)
    out: dict[str, Any] = {
        "rule": stat.id,
        "bonuses": list(dict.fromkeys(names[_identity(one)] for one in kept)),
        "includes": [by_rule.get(one) or one for one in includes],
    }
    # What a rule only stores has no place in a formula: its rows say what they
    # raise, and the list draws no Stacks column.
    stores = [one for one in grants if one.into]
    if not stores:
        out["stacks"] = _stacks(kept, out["bonuses"], names)
    percent = list(dict.fromkeys(names[_identity(one)] for one in kept if one.percent))
    if percent:
        out["percent"] = percent
    groups = _groups(kept, bonuses, names)
    if groups:
        out["groups"] = groups
    places = _place_entries(stat, grants, bonuses, names, by_rule)
    if places:
        out["places"] = places
    aimed = {names[_identity(one)]: TARGET_WORDS.get(one.target, one.target) for one in grants if one.target}
    if stores:
        raised: dict[str, list[str]] = defaultdict(list)
        for one in stores:
            if one.into_name and one.into_name not in raised[names[_identity(one)]]:
                raised[names[_identity(one)]].append(one.into_name)
        aimed.update({name: ", ".join(raises) for name, raises in raised.items()})
        out["aim"] = "raises the max level of"
    if aimed:
        out["targets"] = aimed
    return out


def _payload(source: Source, version: str) -> dict[str, Any]:
    """Every bonus by name, each named stat's list of them, and each view's."""
    stats = source.repo(StatBonusRepo).as_list
    bonuses, names = bonus_entries(source, stats)
    by_rule = {one.id: one.name for one in stats}
    by_id = {one.id: one for one in stats}
    lists: dict[str, dict[str, Any]] = {}
    for stat in stats:
        if stat.name:
            lists[stat.name] = _stat_list(stat, stat.grants, stat.includes, bonuses, names, by_rule)
    for view in stat_views():
        viewed = by_id.get(view.rule)
        if viewed is None:
            continue
        grants = [one for one in viewed.grants if one.target == view.target]
        held = next((one.includes for one in viewed.targets if one.id == view.target), [])
        listed = _stat_list(viewed, grants, held, bonuses, names, by_rule)
        listed["only"] = TARGET_WORDS.get(view.target, view.target)
        listed.pop("targets", None)
        # A place says something of a view only where the view's own rows count
        # there; its named stats are read for every hit, not for this target's.
        listed["places"] = [place for place in listed.get("places", []) if place["bonuses"]]
        for place in listed["places"]:
            place.pop("includes", None)
        if not listed["places"]:
            del listed["places"]
        lists[view.name] = listed
    return {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "bonuses": bonuses,
        "stats": dict(sorted(lists.items())),
    }


#: The game's vial bottle and the overlay drawn over the item in it.
VIAL_BOTTLE = "assets/data/aVials1.png"
VIAL_OVERLAY = "assets/data/aVialsOverlay1.png"


class Bonuses(Subject):
    """``Module:Bonuses/data.json``'s keys as they stand: Module:Bonuses reads them by
    name, and the page has no tables."""

    def module_keys(self) -> dict[str, Any]:
        found = _payload(self.source, self.version)
        found.pop("_generated", None)
        # A vial is drawn as the game draws it: its bottle, the item, the bottle's overlay.
        found["vial"] = {"bottle": asset_file(VIAL_BOTTLE) or "", "overlay": asset_file(VIAL_OVERLAY) or ""}
        return found
