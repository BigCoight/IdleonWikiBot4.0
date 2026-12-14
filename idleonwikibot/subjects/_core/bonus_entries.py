"""Every system's bonuses as entries: the curves, the fills and the grants."""

from __future__ import annotations

import re
from collections import defaultdict
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.bonuses.resolve import equipment_totals, keeps_where
from idleonwikibot.core.extract.game_values import is_entry
from idleonwikibot.core.wiki.bonus_wording import reads_save, worded
from idleonwikibot.core.wiki.curves import Figure, fitted_curve
from idleonwikibot.core.wiki.factor_notes import add_total_notes
from idleonwikibot.core.wiki.picture_index import PictureIndex
from idleonwikibot.core.wiki.row_names import row_name, told_apart
from idleonwikibot.core.wiki.row_patterns import field_at as _field
from idleonwikibot.core.wiki.row_patterns import filled as _filled
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonus, StatBonusGrant
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.places import place_of
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.world_2.alchemy.alchemy_bubbles.alchemy_bubble_repo import (
    VIALS,
    AlchemyBubbleRepo,
)
from idleonwikibot.subjects._core.bonus_curves import GROWTH, fill_curves, row_curve
from idleonwikibot.subjects._core.bonus_systems import (
    System,
    bonus_systems,
    named,
    paged,
)


#: Vials are rows of the bubble repository. The game draws a vial as its item
#: inside a bottle, and a list layers the same files from ``vial``, the item.
def _vial_item(source: Source, row: dict[str, Any], vials: str | None) -> str | None:
    """The item a vial row holds, by its shown name; None for any other row (``vials`` is their group)."""
    if vials is None or row.get("cauldron") != vials:
        return None
    for need in row.get("requirements") or []:
        if need.get("kind") == "Item":
            return source.item_name(str(need["item"]))
    return None


def _number(value: Any) -> float | None:
    return float(value) if isinstance(value, int | float) and not isinstance(value, bool) else None


@dataclass(frozen=True, slots=True)
class BonusKey:
    repository: str
    key: str
    slot: int | None
    text: str


def _rows(source: Source, names: set[str]) -> dict[str, dict[str, dict[str, Any]]]:
    """Each named repository's rows, as their export writes them."""
    found: dict[str, dict[str, dict[str, Any]]] = {}
    for repo_cls in all_repositories():
        if repo_cls.__name__ in names:
            repo: AnyRepository = source.repo(repo_cls)
            found[repo_cls.__name__] = {
                key: row.model_dump(by_alias=True, mode="json") for key, row in repo.items()
            }
    return found


def identity(grant: StatBonusGrant) -> BonusKey:
    return BonusKey(grant.repository, grant.key, grant.slot, grant.text)


def bonus_entries(
    source: Source, stats: list[StatBonus], notes: Mapping[tuple[str, str], str] | None = None
) -> tuple[dict[str, dict[str, Any]], dict[BonusKey, str]]:
    """Every bonus once, by the name it is called by, and each bonus's name.

    ``notes`` is the generated note of each bonus, by its repository and key, whose text and effect
    disagree (:func:`core.wiki.effect_notes.summed_notes`); it is published as ``effectNote``."""
    systems, types = bonus_systems()
    families = {one.system: one.family for one in systems.values() if one.family}
    items = place_of(ItemRepo).area.family
    families.update({label: items for label, _ in types.values()})
    feeds: dict[BonusKey, list[str]] = defaultdict(list)
    for stat in stats:
        for grant in stat.grants:
            if stat.name and stat.name not in feeds[identity(grant)]:
                feeds[identity(grant)].append(stat.name)
            feeds.setdefault(identity(grant), [])
    worn = {identity(grant) for stat in stats for grant in stat.grants if grant.equipment}
    rows = _rows(source, {one.repository for one in feeds})
    pictures = PictureIndex.for_version(source.version)
    places: dict[str, dict[str, int]] = {repo: {key: at for at, key in enumerate(held)} for repo, held in rows.items()}
    groups = source.repo(AlchemyBubbleRepo).groups()
    vials = groups[VIALS] if len(groups) > VIALS else None
    drawn: dict[BonusKey, dict[str, Any]] = {}
    fills: dict[str, dict[tuple[int, ...], Any]] = {}
    for bonus in feeds:
        row = rows.get(bonus.repository, {}).get(bonus.key, {})
        system = systems.get(bonus.repository, System(bonus.repository, bonus.repository))
        # A system whose entries differ by row writes them as `{field}` (NamedBonusRepo).
        label, page = _filled(system.system, row, 0), _filled(system.page, row, 0)
        if system.pages_from:
            label = paged(source, system, places.get(bonus.repository, {}).get(bonus.key), label)
        if bonus.repository == "ItemRepo":
            kind = str(_field(row, "specific.Type", None) or "")
            label, page = types.get(kind, (label, page))
        # An item is named by its wiki page: two items may ship one name ([wiki_names]).
        place = places.get(bonus.repository, {}).get(bonus.key, 0)
        base = source.item_name(bonus.key) if bonus.repository == "ItemRepo" else row_name(bonus.repository, place) or named(system, row, bonus.key, bonus.slot)
        entry: dict[str, Any] = {"base": base, "system": label}
        family = families.get(label, _filled(system.family, row, 0))
        if family:
            entry["family"] = family
        if page:
            entry["page"] = page
        # A worn item is one of hundreds a stat's list draws: its name is plain
        # text, since a hover card for each would fill the page's include size.
        picture = pictures.of(bonus.repository, bonus.key)
        if not picture and row_name(bonus.repository, place):
            # A row the system names is pictured by that name, where the wiki holds the file.
            picture = pictures.named(bonus.repository, base)
        if picture.item and bonus not in worn:
            entry["icon"] = "item"
        text = _filled(system.text, row, 0, bonus.slot).strip() if system.text else bonus.text
        if bonus in worn:  # what a worn total's row adds, whatever its system's text template
            text = _worn_text(row)
        if system.strip:
            # `&` is the game's line break; the other marks are dropped.
            kept = "".join(" " if one == "&" else "" if one in system.strip else one for one in text)
            text = re.sub(r"\s+", " ", kept).strip()
        # `₣` is the game's picture of a bit, drawn in its font.
        text = re.sub(r"\s*₣", " Bits", text).strip()
        text, made, gained = worded(bonus.repository, row, text, row_curve(system, row, bonus.slot, source, bonus.text),
                                    system.curve, system.cut_from)
        entry.update(gained)
        if text:
            entry["text"] = text
        field, _, value = system.mark_where.partition("=")
        marked = not system.mark_where or str(_field(row, field, bonus.slot)) == value
        if made is not None and marked and system.mark == "}":
            entry["secondCurve"] = made.published()
        elif made is not None:
            entry["curve"] = made.published()
            if made.kind in GROWTH:
                entry["growth"] = GROWTH[made.kind]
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
            other = row_curve(System(system.repository, system.system, curve=system.second), row, bonus.slot)
            if other is not None:
                entry["secondCurve"] = other.published()
        held = _field(row, system.marks, bonus.slot) if system.marks else None
        if is_entry(held):
            drawn_marks = {mark: one_mark for mark, one in held.items()
                           if is_entry(one) and (one_mark := _published(LevelCurve.from_entry(one)))}
            if drawn_marks:
                entry["marks"] = drawn_marks
        dollar = _field(row, system.dollar, bonus.slot) if system.dollar else None
        if is_entry(dollar) and "kind" in dollar:
            drawn_dollar = _published(LevelCurve.from_entry(dollar))
            if drawn_dollar is not None:
                entry["dollarCurve"] = drawn_dollar
        entry.update({mark: one.published() for mark, one in fill_curves(source, bonus.repository, row,
                                  place, fills).items()})
        amount = _field(row, system.amount, bonus.slot) if system.amount else None
        if isinstance(amount, int | float) and not isinstance(amount, bool):
            entry["amount"] = amount
        noted = notes[(bonus.repository, bonus.key)] if notes and (bonus.repository, bonus.key) in notes else ""
        marks: dict[str, object] = {"picture": picture.file, "readsSave": reads_save(bonus.repository), "effectNote": noted}
        entry.update({mark: one for mark, one in marks.items() if one})
        vial = _vial_item(source, row, vials)
        if vial:
            entry["vial"] = vial
        drawn[bonus] = entry
    add_total_notes(source, stats, drawn, types, identity)
    read = {identity(grant) for stat in stats for grant in stat.grants if not (grant.into or grant.equipment)}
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
        grant.term: {**entries[names[identity(grant)]], "name": names[identity(grant)],
                     "repository": grant.repository, "key": grant.key}
        for grant in stat.grants if identity(grant) in names
    }


def _worn_text(row: dict[str, Any]) -> str:
    """What a worn item adds to the stats the game totals over what is worn: each
    field that has an amount, in the order ``bonus_terms.toml`` lists the totals."""
    said: dict[str, str] = {}
    for total in equipment_totals():
        if not keeps_where(total.where, row):
            continue
        found = _field(row, total.field, None)
        if isinstance(found, int | float) and not isinstance(found, bool) and found:
            said.setdefault(total.label, f"{'+' if found > 0 else ''}{found:g} {total.label}")
    return ", ".join(said.values())


def _distinct(drawn: dict[BonusKey, dict[str, Any]], feeds: dict[BonusKey, list[str]],
              secondary: set[BonusKey], worn: set[BonusKey]) -> dict[BonusKey, str]:
    """Each bonus's name, told apart where a base name is shared.

    A bonus the formula reads is named among the bonuses it shares a base name
    with as it always was. One that is only stored (a talent's second effect
    that raises another talent's max level) or is a field the game sums over
    what is worn (an item's STR) is named after those: it keeps the base name
    where nothing else has it, and otherwise takes the stat it feeds as its
    qualifier, so a name an article already uses never moves.
    """
    by_base: dict[str, list[BonusKey]] = defaultdict(list)
    for bonus, entry in drawn.items():
        by_base[entry["base"]].append(bonus)
    names: dict[BonusKey, str] = {}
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
        apart = told_apart(other)
        for bonus in other:
            name = chosen[bonus]
            if counted[name] > 1 or name in taken:
                name = f"{name[:-1]}, {apart[bonus]})"
            names[bonus] = name
    return names


def _told_apart(base: str, group: list[BonusKey], feeds: dict[BonusKey, list[str]]) -> dict[BonusKey, str]:
    """The names of the bonuses of one base name, qualified where there are several."""
    if len(group) <= 1:
        return dict.fromkeys(group, base)
    chosen: dict[BonusKey, str] = {}
    apart = told_apart(group)
    for bonus in group:
        if bonus.slot is not None and len({one.key for one in group}) < len(group):
            chosen[bonus] = apart[bonus] if apart[bonus] != bonus.key else f"Bonus {bonus.slot + 1}"
        elif feeds[bonus]:
            chosen[bonus] = feeds[bonus][0]
        else:
            chosen[bonus] = bonus.key
    counted: dict[str, int] = defaultdict(int)
    for qualifier in chosen.values():
        counted[qualifier] += 1
    names: dict[BonusKey, str] = {}
    for bonus in group:
        qualifier = chosen[bonus]
        if counted[qualifier] > 1:
            qualifier = f"{qualifier}, {apart[bonus]}" if qualifier != bonus.key else qualifier
        names[bonus] = f"{base} ({qualifier})"
    return names


def _published(found: LevelCurve) -> dict[str, str | Figure] | None:
    """A curve as the Bonuses page carries it, or None where the page cannot draw it."""
    drawn = fitted_curve(found)
    return None if drawn is None else drawn.published()
