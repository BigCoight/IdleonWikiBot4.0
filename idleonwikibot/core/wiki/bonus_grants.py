"""A bonus's words as a page writes them, and one stat's bonuses by term as the pages draw them.

The bonus is `BonusListing`'s (``views/``): its row with its told name, system, family, page and
picture. What is written here is what a view does not write: numbers (a worn item's words) and
the page's row, through the writer.
"""

from __future__ import annotations

import re

from pydantic.alias_generators import to_camel

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.asset_files import asset_file
from idleonwikibot.core.wiki.numbers import signed_amounts
from idleonwikibot.core.wiki.row import Row, published
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.overrides.wiki.bonus_systems import BonusSystemsFile
from idleonwikibot.models.plumbing.bonus_index.bonus_feeds import feeds_of
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonus, StatBonusPlace
from idleonwikibot.models.plumbing.bonus_index.stat_list import StatList
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.views.plumbing.bonus_index.bonus_display import (
    GROUPED,
    HIDDEN,
    bonus_text,
    listed,
    place_icon,
    place_label,
    shown_at,
)
from idleonwikibot.views.plumbing.bonus_index.bonus_listing import (
    BonusListing,
    BonusListingRow,
)
from idleonwikibot.views.plumbing.bonus_index.bonus_names import BonusRows, bonus_names

#: The joined columns a page draws from and does not carry.
JOINED = ("listed_name", "base", "picture_item", "worn_item")

#: A bonus's text's leading amount, cut from a group's label: "Items: % Drop Rate".
LEADING_AMOUNT = re.compile(r"^\s*[-+]?[\d.,\[\]/ ]+")


def group_rows(source: Source, stat: StatList) -> list[dict[str, Json]]:
    """The stat's terms that read more than one bonus, each labelled by its system and the first bonus's
    words without their amount: "Items: % Drop Rate"."""
    rows, listing = source.repo(BonusRows), source.repo(BonusListing)
    shown = {stat.bonuses[at] for at in shown_at(rows, stat.bonuses)}
    out: list[dict[str, Json]] = []
    for group in stat.groups:
        members = [key for key in group.bonuses if key in shown]
        if len(members) < GROUPED:
            continue
        systems = {rows.named(key).system for key in members}
        system = rows.named(members[0]).system if len(systems) == 1 else "Items"
        first = listing.get(members[0])
        text = LEADING_AMOUNT.sub("", bonus_words(first)).strip() if first is not None else ""
        out.append({"label": f"{system}: {text}" if text else system, "bonuses": [*listed(rows, group.bonuses, stat.bonuses)]})
    return out


def bonus_words(row: BonusListingRow) -> str:
    """The bonus's words as a page writes them: the game's; a worn item's, what it adds to the stats the
    game totals over what is worn."""
    return signed_amounts([(one.label, one.amount) for one in row.worn_stats]) if row.worn_stats else bonus_text(row)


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
    listing = source.repo(BonusListing)
    held = {grant.bonus: found for grant in stat.grants if (found := listing.get(grant.bonus.listed)) is not None}
    names = bonus_names({bonus: row.base for bonus, row in held.items() if row.base is not None}, feeds_of([stat]))
    out: dict[str, dict[str, Json]] = {}
    for grant in stat.grants:
        row = held.get(grant.bonus)
        if row is None or row.base is None:
            continue
        name = names[grant.bonus]
        out[grant.term] = {**drawn_entry(source, row), "name": name, "repository": row.repository, "key": row.key}
        if row.base != name:
            out[grant.term]["item"] = row.base
    return out


def drawn_entry(source: Source, row: BonusListingRow) -> dict[str, Json]:
    """One bonus as the pages carry it, but its name: its row, its system, family, words, page and picture."""
    shown = {"system": row.system, "family": row.family, "text": bonus_words(row), "page": row.page, "picture": row.picture}
    drawn = {name: value for name, value in published(row, None, source).items()
             if name not in {"name", "item", *shown, *(to_camel(one) for one in (*HIDDEN, *JOINED))}}
    return drawn | {key: value for key, value in shown.items() if value}


def asset_or_blank(sprite: str) -> str:
    """The wiki's file of a game sprite, "" where the wiki holds none (the module draws no layer)."""
    found = asset_file(sprite)
    return found if found is not None else ""


def vial_sprites() -> tuple[str, str]:
    """The wiki's files of a vial's bottle and overlay."""
    vial = override_file(BonusSystemsFile).vial
    return asset_or_blank(vial.bottle), asset_or_blank(vial.overlay)
