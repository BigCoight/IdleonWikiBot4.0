"""The hand-maintained tables the item types read.

This module exists to be the *only* place under `models/` that names
`repos.overrides`. Nothing else in `models/` imports from `repos/`, and the
architecture's rule -- a model must never reach for a repository -- is what
keeps the stages separable. These tables are not a repository: they are
`overrides/tables/item_tables.toml`, hand-written vocabulary the game never states,
in the same category as `models/common/component.py`'s hardcoded block names.

The import is still in the wrong direction, and the reason is that
`repos/overrides.py` is override *loading* rather than repository code and has
simply never moved out of that package. When it does, this module is the one
line that changes.
"""

from __future__ import annotations

from idleonwikibot.repos.overrides import (
    card_sets,
    display_names,
    name_conflicts,
    obol_families,
    pouches,
    skill_names,
    stamp_books,
    tool_skills,
)

__all__ = [
    "card_sets",
    "display_names",
    "name_conflicts",
    "obol_families",
    "pouches",
    "skill_names",
    "stamp_books",
    "tool_skills",
]
