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

import json
import re
from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass
from functools import cache
from types import SimpleNamespace
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.big_fish import HALF as BIG_FISH_HALF
from idleonwikibot.core.wiki.subjects.caverns.monuments import DECAYS_FROM
from idleonwikibot.core.wiki.subjects.coral_reef import _kid_curve as kid_curve
from idleonwikibot.core.wiki.subjects.farming import exotic_curve
from idleonwikibot.core.wiki.subjects.shared import (
    JSON_MODEL,
    NOTICE,
    DataPage,
    curve,
    fitted_curve,
    scaling_curve,
)
from idleonwikibot.models.common.level_curve import LevelCurve
from idleonwikibot.models.misc.stat_bonus import StatBonus, StatBonusGrant, StatBonusPlace
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.misc.compass_upgrade_fill_repo import CompassUpgradeFillRepo
from idleonwikibot.repos.misc.stat_bonus_repo import StatBonusRepo, stat_views
from idleonwikibot.repos.overrides import load
from idleonwikibot.repos.registry import all_repositories
from idleonwikibot.repos.world5.gaming_palette_rule_repo import ONLY as PALETTE_RULE
from idleonwikibot.repos.world5.gaming_palette_rule_repo import GamingPaletteRuleRepo
from idleonwikibot.repos.world5.hole.fountain_upgrade_fill_repo import (
    FountainUpgradeFillRepo,
)
from idleonwikibot.repos.world6.sneaking_rules_repo import ONLY as SNEAKING_RULES
from idleonwikibot.repos.world6.sneaking_rules_repo import SneakingRulesRepo
from idleonwikibot.repos.world7.legend_talent_fill_repo import LegendTalentFillRepo
from idleonwikibot.repos.world7.minehead_upgrade_fill_repo import MineheadUpgradeFillRepo
from idleonwikibot.repos.world7.sushi_upgrade_fills_repo import SushiUpgradeFillsRepo


@dataclass(frozen=True, slots=True)
class System:
    """How one repository's rows read on the wiki."""

    repository: str
    system: str
    page: str = ""
    name: str = "{name}"
    case: str = ""
    icon: str = ""
    curve: str = ""
    counter: str = "level"
    #: A fixed amount the game writes as ``[`` (a golden food's bonus).
    amount: str = ""
    #: The heading a grouped list puts the system under (Equipment, World 2).
    family: str = ""
    #: The wiki's file for a row, by the wiki's naming: ``{field}`` from the
    #: row, ``{#i}`` its place from 0, ``{#n}`` from 1.
    picture: str = ""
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
    #: The amount at each tier, where it grows by tier and not by level (a
    #: sigil's five): ``{`` reads them all, as ``Module:Alchemy`` writes them.
    tiers: str = ""
    #: The mark the curve fills as its value where it is not ``{`` (a gemstone's
    #: ``}``), and what ``{`` reads there instead (its ``+``).
    mark: str = "{"
    brace: str = ""
    #: Where ``mark`` and ``brace`` hold for some rows only: ``field=value``.
    mark_where: str = ""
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
    systems: dict[str, System] = {}
    for entry in raw.get("system", []):
        one = System(**entry)
        if one.repository in systems:
            raise ValueError(f"bonus_systems: {one.repository} has two entries")
        systems[one.repository] = one
    types = {str(k): (str(v[0]), str(v[1])) for k, v in raw.get("item_types", {}).items()}
    return systems, types


def _field(row: Any, path: str, slot: int | None) -> Any:
    """The value at ``path`` in an exported row; ``[]`` takes the slot's entry."""
    value = row
    for part in path.split("."):
        listed = part.endswith("[]")
        name = part[:-2] if listed else part
        if not isinstance(value, dict) or name not in value:
            return None
        value = value[name]
        if listed:
            if not isinstance(value, list) or slot is None or slot >= len(value):
                return None
            value = value[slot]
    return value


def _cased(text: str) -> str:
    """The game's capitals and underscores as the wiki writes a name."""
    words = text.replace("_", " ").split()
    return " ".join(word.capitalize() if word.isupper() and len(word) > 1 else word
                     for word in words)


#: The game's blank in a text column: nothing is written there.
BLANK = "_"


def _filled(pattern: str, row: dict[str, Any], place: int, slot: int | None = None) -> str:
    """``pattern`` with ``{field}`` from the row (``[]`` the slot's entry),
    ``{#i}``/``{#n}`` its place, and ``{#a}`` the amount's mark."""
    def fill(part: str) -> str:
        field, _, rest = part.partition("}")
        if field == "#i":
            return str(place) + rest
        if field == "#n":
            return str(place + 1) + rest
        if field == "#a":
            return "{" + rest
        value = _field(row, field, slot)
        return ("" if value is None or value == BLANK else str(value)) + rest

    pieces = pattern.split("{")
    return pieces[0] + "".join(fill(one) for one in pieces[1:])


def _named(system: System, row: dict[str, Any], key: str, slot: int | None = None) -> str:
    name = _filled(system.name, row, 0, slot).strip() or key
    return _cased(name) if system.case == "title" else name


def picture_name(system: System, row: dict[str, Any], place: int) -> str:
    """The wiki file a row's picture would be, by its system's naming; "" for none."""
    if not system.picture:
        return ""
    name = _filled(system.picture, row, place)
    stem, dot, suffix = name.rpartition(".")
    if system.case == "title":
        stem = _cased(stem)
    return f"{stem}{dot}{suffix}" if dot else name


@cache
def wiki_pictures() -> frozenset[str]:
    """The picture files ``overrides/wiki/bonus_pictures.toml`` records the wiki holds."""
    return frozenset(str(one) for one in load("bonus_pictures").get("files", []))


def _number(value: Any) -> float | None:
    return float(value) if isinstance(value, int | float) and not isinstance(value, bool) else None


def _prayer_curve(row: dict[str, Any], slot: int | None, source: Source, text: str) -> dict[str, Any] | None:
    """A prayer's bonus (slot 0) or curse (slot 1): ``round(q × max(1, 1 + (level − 1)/10))``
    over ``PrayerInfo[i][3 + slot]`` (``prayersReal``): ``0.9q + q/10`` a level."""
    q = _number(row.get("curseQuantityPerLevel" if slot == 1 else "baseQuantity"))
    return curve("add", per=round(q / 10, 10), base=round(q * 0.9, 10)) if q else None


def _exotic_curve(row: dict[str, Any], slot: int | None, source: Source, text: str) -> dict[str, Any] | None:
    """An Exotic Market upgrade, as ``Module:Farming`` draws it (``exotic_curve``)."""
    value = _number(row.get("bonusValue"))
    return exotic_curve(value, row.get("diminishing") == 1) if value else None


def _land_rank_curve(row: dict[str, Any], slot: int | None, source: Source, text: str) -> dict[str, Any] | None:
    """A land rank upgrade: the value a level, or ``most × value × level ÷ (half + level)``
    where the game's code gives the curve (``core.extract.farming_rules``)."""
    value, most, half = (_number(row.get(key)) for key in ("value", "curveMost", "curveHalf"))
    if not value:
        return None
    if most is None or half is None:
        return curve("add", per=value)
    return curve("decay", x1=round(most * value, 10), x2=half)


def _statue_curve(row: dict[str, Any], slot: int | None, source: Source, text: str) -> dict[str, Any] | None:
    """A royal statue's ``base + per × (level − 1)``; its ``}`` is one plus that over 100."""
    base, per = _number(row.get("baseBonus")), _number(row.get("bonusPerLevel"))
    if base is None or not per:
        return None
    return curve("add", per=per, base=round(base - per, 10))


def _shrine_curve(row: dict[str, Any], slot: int | None, source: Source, text: str) -> dict[str, Any] | None:
    """A shrine's ``(level − 1) × increment + base`` (``Shrine``, over ``ShrineInfo``)."""
    base, per = _number(row.get("baseBonus")), _number(row.get("increment"))
    if base is None or not per:
        return None
    return curve("add", per=per, base=round(base - per, 10))


def _palette_curve(row: dict[str, Any], slot: int | None, source: Source, text: str) -> dict[str, Any] | None:
    """A Gaming palette colour, as ``Module:Gaming`` draws it (``palette_curve``): its
    value a level, or ``value × level ÷ (decay_half + level)`` for a decay colour."""
    value = _number(row.get("bonusValue"))
    rule = source.repo(GamingPaletteRuleRepo).by_key.get(PALETTE_RULE)
    if not value or rule is None:
        return None
    if int(row.get("usesDecay") or 0):
        return curve("decay", x1=value, x2=float(rule.decay_half))
    return curve("add", per=value)


def _big_fish_curve(row: dict[str, Any], slot: int | None, source: Source, text: str) -> dict[str, Any] | None:
    """A piece of the Big Fish's advice: ``max × level ÷ (HALF + level)``
    (``Spelunk("BigFishBonuses")``, as ``Module:BigFish`` draws it)."""
    most = _number(row.get("maxBonus"))
    return curve("decay", x1=most, x2=BIG_FISH_HALF) if most else None


def _monument_curve(row: dict[str, Any], slot: int | None, source: Source, text: str) -> dict[str, Any] | None:
    """A monument reward (``MonumentROGbonuses``): its value a level below
    ``DECAYS_FROM``, else ``0.1 × ceil(level ÷ (250 + level) × 10 × value)``,
    drawn without the tenth's rounding."""
    value = _number(row.get("value"))
    if not value:
        return None
    if value >= DECAYS_FROM:
        return curve("decay", x1=value, x2=MONUMENT_HALF)
    return curve("add", per=value)


def _measurement_curve(row: dict[str, Any], slot: int | None, source: Source, text: str) -> dict[str, Any] | None:
    """A measurement's base bonus (``Holes("MeasurementBaseBonus")``):
    ``base × level ÷ (100 + level)`` where it approaches its cap, else ``base`` a
    level. The measured stat's multiplier is the player's progress, not a level."""
    base = _number(row.get("baseBonus"))
    if not base:
        return None
    if row.get("approachesCap"):
        return curve("decay", x1=base, x2=MEASUREMENT_HALF)
    return curve("add", per=base)


def _coral_kid_curve(row: dict[str, Any], slot: int | None, source: Source, text: str) -> dict[str, Any] | None:
    """A Coral Kid upgrade, as ``Module:CoralReef`` draws it (``_kid_curve``)."""
    bonus = row.get("bonus")
    if not isinstance(bonus, dict):
        return None
    return kid_curve(SimpleNamespace(**bonus))


def _gemstone_curve(row: dict[str, Any], slot: int | None, source: Source, text: str) -> dict[str, Any] | None:
    """A gemstone: ``base + scale × n ÷ (half + n)`` for ``n`` collected
    (``Ninja("GemstoneBonus")``), as ``Module:Sneaking`` fills its ``}``."""
    base, scale = _number(row.get("baseValue")), _number(row.get("scale"))
    rules = source.repo(SneakingRulesRepo).by_key.get(SNEAKING_RULES)
    if row.get("kind") != "gemstone" or base is None or not scale or rules is None:
        return None
    return curve("decay", x1=scale, x2=float(rules.gem_half), base=base)


def _divinity_curve(row: dict[str, Any], slot: int | None, source: Source, text: str) -> dict[str, Any] | None:
    """A god's passive, ``passiveMax × level ÷ (60 + level)`` over the divinity
    level (``Divinity("DivMinorBonus")``), or its blessing, ``blessingPerLevel``
    a blessing level (``Divinity("BlesssBonus")``); told apart by the text read."""
    if text == row.get("passiveBonus"):
        most = _number(row.get("passiveMax"))
        return curve("decay", x1=most, x2=DIVINITY_HALF) if most else None
    if text == row.get("blessingBonus"):
        per = _number(row.get("blessingPerLevel"))
        return curve("add", per=per) if per else None
    return None


#: The systems whose curve is the game's rule over several fields of the row.
#: Each belongs on the repository as one field; until then it is put together
#: here, once (`.claude`-side residue lists them).
CURVE_RULES: dict[str, Callable[[dict[str, Any], int | None, Source, str], dict[str, Any] | None]] = {
    "BigFishBonusRepo": _big_fish_curve,
    "ConstructionShrineRepo": _shrine_curve,
    "DivinityGodRepo": _divinity_curve,
    "SneakingItemRepo": _gemstone_curve,
    "CoralKidUpgradeRepo": _coral_kid_curve,
    "HoleMeasurementRepo": _measurement_curve,
    "MonumentRewardRepo": _monument_curve,
    "GamingPaletteRepo": _palette_curve,
    "WorshipPrayerRepo": _prayer_curve,
    "ExoticMarketUpgradeRepo": _exotic_curve,
    "FarmingLandRankUpgradeRepo": _land_rank_curve,
    "RoyalStatueRepo": _statue_curve,
}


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
    "CompassUpgradeRepo": _Fill(CompassUpgradeFillRepo, lambda one: (int(one.index),),
                                lambda row, at: (at,), {"curve": "bonus", "dollarCurve": "dollar"}),
    "LegendTalentRepo": _Fill(LegendTalentFillRepo, lambda one: (int(one.index),),
                              lambda row, at: (at,), {"dollarCurve": "curve"}),
    "MineheadUpgradeRepo": _Fill(MineheadUpgradeFillRepo, lambda one: (int(one.row),),
                                 lambda row, at: (at,), {"dollarCurve": "curve"}),
    "SushiStationUpgradeRepo": _Fill(SushiUpgradeFillsRepo, lambda one: (int(one.row),),
                                     lambda row, at: (at,), {"dollarCurve": "curve"}),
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


def _curve(system: System, row: dict[str, Any], slot: int | None,
           source: Source | None = None, text: str = "") -> dict[str, Any] | None:
    """The row's per-level curve: a scaling, or a number a level.

    ``a,b`` picks the path by the slot (a talent's first or second scaling).
    """
    rule = CURVE_RULES.get(system.repository)
    if rule is not None and source is not None:
        ruled = rule(row, slot, source, text)
        if ruled is not None and system.counter != "level":
            ruled["counter"] = system.counter
        return ruled
    paths = [one.strip() for one in system.curve.split(",") if one.strip()]
    if not paths:
        return None
    path = paths[slot] if len(paths) > 1 and slot is not None and slot < len(paths) else paths[0]
    found = _field(row, path, slot)
    # The repository's own curve for the row (``BonusCurved.bonus_curve``).
    if isinstance(found, dict) and "kind" in found:
        held = fitted_curve(LevelCurve.model_validate(found))
        if held is not None and system.counter != "level":
            held["counter"] = system.counter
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
    if made is not None and system.counter != "level":
        made["counter"] = system.counter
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
    families.update({label: "Equipment" for label, _ in types.values()})
    feeds: dict[_Bonus, list[str]] = defaultdict(list)
    for stat in stats:
        for grant in stat.grants:
            if stat.name and stat.name not in feeds[_identity(grant)]:
                feeds[_identity(grant)].append(stat.name)
            feeds.setdefault(_identity(grant), [])
    rows = _rows(source, {one.repository for one in feeds})
    places = {repo: {key: at for at, key in enumerate(held)} for repo, held in rows.items()}
    drawn: dict[_Bonus, dict[str, Any]] = {}
    fills: dict[str, dict[tuple[int, ...], Any]] = {}
    for bonus in feeds:
        row = rows.get(bonus.repository, {}).get(bonus.key, {})
        system = systems.get(bonus.repository, System(bonus.repository, bonus.repository))
        label, page = system.system, system.page
        if bonus.repository == "ItemRepo":
            kind = str(_field(row, "specific.Type", None) or "")
            label, page = types.get(kind, (label, page))
        entry: dict[str, Any] = {"base": _named(system, row, bonus.key, bonus.slot), "system": label}
        family = families.get(label, system.family)
        if family:
            entry["family"] = family
        if page:
            entry["page"] = page
        if system.icon:
            entry["icon"] = system.icon
        text = _filled(system.text, row, 0, bonus.slot).strip() if system.text else bonus.text
        if system.strip:
            # `&` is the game's line break; the other marks are dropped.
            kept = "".join(" " if one == "&" else "" if one in system.strip else one for one in text)
            text = re.sub(r"\s+", " ", kept).strip()
        if text:
            entry["text"] = text
        made = _curve(system, row, bonus.slot, source, bonus.text)
        field, _, value = system.mark_where.partition("=")
        marked = not system.mark_where or str(_field(row, field, bonus.slot)) == value
        if made is not None and marked and system.mark == "}":
            entry["secondCurve"] = made
        elif made is not None:
            entry["curve"] = made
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
        entry.update(_fill_curves(source, bonus.repository, row,
                                  places.get(bonus.repository, {}).get(bonus.key, 0), fills))
        amount = _field(row, system.amount, bonus.slot) if system.amount else None
        if isinstance(amount, int | float) and not isinstance(amount, bool):
            entry["amount"] = amount
        picture = picture_name(system, row, places.get(bonus.repository, {}).get(bonus.key, 0))
        if picture and picture in wiki_pictures():
            entry["picture"] = picture
        drawn[bonus] = entry
    names = _distinct(drawn, feeds)
    out = {}
    for bonus, entry in sorted(drawn.items(), key=lambda pair: names[pair[0]].lower()):
        base = entry.pop("base")
        if names[bonus] != base:
            entry["item"] = base
        out[names[bonus]] = entry
    return out, names


def _distinct(drawn: dict[_Bonus, dict[str, Any]], feeds: dict[_Bonus, list[str]]) -> dict[_Bonus, str]:
    """Each bonus's name, told apart where a base name is shared."""
    by_base: dict[str, list[_Bonus]] = defaultdict(list)
    for bonus, entry in drawn.items():
        by_base[entry["base"]].append(bonus)
    names: dict[_Bonus, str] = {}
    for base, group in by_base.items():
        if len(group) == 1:
            names[group[0]] = base
            continue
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
                found.add(picture_name(systems[repository], row, place))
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
    if aimed:
        out["targets"] = aimed
    return out


def bonuses_data(source: Source, version: str) -> DataPage:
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
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "bonuses": bonuses,
        "stats": dict(sorted(lists.items())),
    }
    return DataPage(
        title="Module:Bonuses/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Bonuses-data.json",
    )
