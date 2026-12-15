"""The rows of ``overrides/tables/item_tables``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile


class ItemTablesFile(OverrideFile):
    """``overrides/tables/item_tables``."""

    stem: ClassVar[str] = "item_tables"

    skills: list[str]
    stamps: list[str]
    #: Each card set's name by the monster of its first card, in the card album's order.
    card_sets: dict[str, str]
    tool_skills: dict[str, str]
    pouches: dict[str, list[str]]
    obol_families: dict[str, str]
    wiki_names: dict[str, str]
