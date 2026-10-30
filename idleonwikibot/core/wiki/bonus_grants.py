"""A bonus as a page draws it: its row as the writer publishes it, its picture, and one stat's bonuses by term.

The bonus is `BonusEntryRepo`'s, its name, system, family and page `BonusRows`' (``views/``), its
words `bonus_display`'s; the picture is the picture index's.
"""

from __future__ import annotations

import re

from pydantic.alias_generators import to_camel

from idleonwikibot.core.bonuses.resolve import equipment_totals
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.asset_files import asset_file
from idleonwikibot.core.wiki.numbers import whole_or_float
from idleonwikibot.core.wiki.picture_index import PictureIndex, RowPicture
from idleonwikibot.core.wiki.row import Row, published
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.exported_data import exported_dump
from idleonwikibot.models.overrides.wiki.bonus_systems import BonusSystemsFile
from idleonwikibot.models.plumbing.bonus_index.bonus_entry import BonusEntry
from idleonwikibot.models.plumbing.bonus_index.bonus_feeds import feeds_of
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonus, StatBonusPlace
from idleonwikibot.models.plumbing.bonus_index.stat_list import StatList
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.row_paths import field_at
from idleonwikibot.views.plumbing.bonus_index.bonus_display import (
    GROUPED,
    HIDDEN,
    bonus_text,
    listed,
    place_icon,
    place_label,
    shown_at,
)
from idleonwikibot.views.plumbing.bonus_index.bonus_names import (
    BonusName,
    BonusRows,
    bonus_names,
)


def named(source: Source, entry: BonusEntry) -> BonusName:
    """How the page lists the bonus (`BonusRows`)."""
    return source.repo(BonusRows).named(entry.bonus.listed)


def bonus_picture(source: Source, entry: BonusEntry) -> RowPicture:
    """The bonus's row's picture (the picture index's)."""
    return PictureIndex.for_version(source.version).of(entry.repository, entry.key)


#: A bonus's text's leading amount, cut from a group's label: "Items: % Drop Rate".
LEADING_AMOUNT = re.compile(r"^\s*[-+]?[\d.,\[\]/ ]+")


def group_rows(rows: BonusRows, stat: StatList) -> list[dict[str, Json]]:
    """The stat's terms that read more than one bonus, each labelled by its system and the first bonus's
    words without their amount: "Items: % Drop Rate"."""
    shown = {stat.bonuses[at] for at in shown_at(rows, stat.bonuses)}
    out: list[dict[str, Json]] = []
    for group in stat.groups:
        members = [key for key in group.bonuses if key in shown]
        if len(members) < GROUPED:
            continue
        systems = {rows.named(key).system for key in members}
        system = rows.named(members[0]).system if len(systems) == 1 else "Items"
        first = rows.entries.get(members[0])
        text = LEADING_AMOUNT.sub("", shown_text(rows, first)).strip() if first is not None else ""
        out.append({"label": f"{system}: {text}" if text else system, "bonuses": [*listed(rows, group.bonuses, stat.bonuses)]})
    return out


def shown_text(rows: BonusRows, entry: BonusEntry) -> str:
    """The bonus's words as a page writes them: the game's; a worn item's, what it adds to the stats the
    game totals over what is worn."""
    if entry.text or not entry.worn:
        return bonus_text(entry)
    found = rows.item_rows.get(entry.key)
    return worn_text(exported_dump(found)) if found is not None else ""


def worn_text(row: dict[str, Json]) -> str:
    """What a worn item adds to the stats the game totals over what is worn: each field that has an
    amount, in the order ``bonus_terms.toml`` lists the totals."""
    said: dict[str, str] = {}
    for total in equipment_totals():
        found = field_at(row, total.field)
        if isinstance(found, int | float) and not isinstance(found, bool) and found:
            said.setdefault(total.label, f"{'+' if found > 0 else ''}{whole_or_float(found)} {total.label}")
    return ", ".join(said.values())


def bonus_icon(picture: RowPicture, entry: BonusEntry) -> str:
    """``item`` where the bonus is drawn by its item's hover card. A worn item is one of hundreds a
    stat's list draws: its name is plain text, a card each would fill the page's include size."""
    return "item" if picture.item and not entry.worn else ""


def shown_places(source: Source, stat: StatList) -> list[dict[str, Json]]:
    """The stat's places as a list draws them: each as it stands, its bonuses by name, with its world's picture."""
    rows = source.repo(BonusRows)
    out: list[dict[str, Json]] = []
    for one in stat.place_rows:
        drawn = PlaceShown.of(one.place, source, label=place_label(one.place), bonuses=[*listed(rows, one.bonuses)],
                              percent=[*listed(rows, one.percent, one.bonuses)], includes=one.includes)
        out.append(published(drawn, None, source))
    return out


class PlaceShown(Row[StatBonusPlace]):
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

    @classmethod
    def of(cls, one: StatBonusPlace, source: Source, **given: object) -> PlaceShown:
        return super().of(one, source, icon=place_icon(one), **given)


def grant_entries(source: Source, stat: StatBonus) -> dict[str, dict[str, Json]]:
    """Each of one stat's bonuses as a page draws it, by the grant's term, named among that stat's
    bonuses alone, with its ``name``, ``repository`` and ``key``."""
    rows = source.repo(BonusRows)
    held = {grant.bonus: found for grant in stat.grants if (found := rows.entries.get(grant.bonus.listed)) is not None}
    names = bonus_names({bonus: named(source, entry).base for bonus, entry in held.items()}, feeds_of([stat]))
    out: dict[str, dict[str, Json]] = {}
    for grant in stat.grants:
        entry = held.get(grant.bonus)
        if entry is None:
            continue
        name = names[grant.bonus]
        base = named(source, entry).base
        out[grant.term] = {**drawn_entry(source, entry), "name": name, "repository": entry.repository, "key": entry.key}
        if base != name:
            out[grant.term]["item"] = base
    return out


def drawn_entry(source: Source, entry: BonusEntry) -> dict[str, Json]:
    """One bonus as the Bonuses page carries it, under its name: its row, its system, family, page and picture."""
    picture = bonus_picture(source, entry)
    drawn = {name: value for name, value in published(entry, None, source).items()
             if name not in {"name", *(to_camel(one) for one in HIDDEN)}}
    held = named(source, entry)
    shown = {"system": held.system, "family": held.family, "text": shown_text(source.repo(BonusRows), entry),
             "page": held.page, "icon": bonus_icon(picture, entry), "picture": picture.file}
    return drawn | {key: value for key, value in shown.items() if value}


def asset_or_blank(sprite: str) -> str:
    """The wiki's file of a game sprite, "" where the wiki holds none (the module draws no layer)."""
    found = asset_file(sprite)
    return found if found is not None else ""


def vial_sprites() -> tuple[str, str]:
    """The wiki's files of a vial's bottle and overlay."""
    vial = override_file(BonusSystemsFile).vial
    return asset_or_blank(vial.bottle), asset_or_blank(vial.overlay)
