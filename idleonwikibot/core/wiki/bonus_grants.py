"""A bonus's words as a page writes them, and one stat's bonuses by term as the pages draw them.

The bonus is `BonusListing`'s (``views/``): its row with its told name, system, family, page and
picture. What is written here is what a view does not write: numbers (a worn item's words) and
the page's row, through the writer.
"""

from __future__ import annotations

import re

from pydantic.alias_generators import to_camel

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki.numbers import signed_amounts
from idleonwikibot.core.wiki.row import published
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.plumbing.bonus_index.bonus_feeds import feeds_of
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonus
from idleonwikibot.views.plumbing.bonus_index.bonus_display import (
    HIDDEN,
    StatGroup,
    bonus_text,
)
from idleonwikibot.views.plumbing.bonus_index.bonus_listing import (
    BonusListing,
    BonusListingRow,
)
from idleonwikibot.views.plumbing.bonus_index.bonus_names import bonus_names

#: The joined columns a page draws from and does not carry.
JOINED = ("listed_name", "base", "picture_item", "worn_item")

#: A bonus's text's leading amount, cut from a group's label: "Items: % Drop Rate".
LEADING_AMOUNT = re.compile(r"^\s*[-+]?[\d.,\[\]/ ]+")


def group_label(group: StatGroup) -> str:
    """A group's label: its system and its first bonus's words without their amount, "Items: % Drop Rate"."""
    text = LEADING_AMOUNT.sub("", bonus_words(group.first)).strip() if group.first is not None else ""
    return f"{group.system}: {text}" if text else group.system


def bonus_words(row: BonusListingRow) -> str:
    """The bonus's words as a page writes them: the game's; a worn item's, what it adds to the stats the
    game totals over what is worn."""
    return signed_amounts([(one.label, one.amount) for one in row.worn_stats]) if row.worn_stats else bonus_text(row)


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
